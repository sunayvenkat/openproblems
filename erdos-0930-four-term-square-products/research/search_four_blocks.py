"""Exact searches for equal squarefree parts of two four-term products.

Python 3.10+, standard library only. The default run checks the two regions
described in search.md. Increase the command-line bounds independently.
"""

import argparse
from array import array
from collections import Counter
from fractions import Fraction
from itertools import combinations
from math import comb, gcd, isqrt, prod


def block_trace(n):
    return n * (n + 3) + 1


def block_start(trace):
    value = 4 * trace + 5
    root = isqrt(value)
    if root * root == value and root >= 5 and root % 2:
        return (root - 3) // 2
    return None


def block_product(n):
    return n * (n + 1) * (n + 2) * (n + 3)


def chebyshev(base, index):
    """First-kind Chebyshev trace by binary doubling, including index zero."""
    left, right = 1, base
    for bit in bin(index)[2:]:
        middle = 2 * left * right - base
        if bit == "0":
            left, right = 2 * left * left - 1, middle
        else:
            left, right = middle, 2 * right * right - 1
    return left


def smaller_bases(n_limit):
    """Fundamental traces of all nonfundamental block traces up to Q(n_limit)."""
    trace_limit = block_trace(n_limit)
    descriptions = {}

    # For index two, 4*T_2(a)+5=8*a^2+1. Enumerate the Pell solutions.
    root, base = 3, 1
    while root <= 2 * n_limit + 3:
        n = (root - 3) // 2
        if n >= 1:
            descriptions[n] = (base, 2)
        root, base = 3 * root + 8 * base, root + 3 * base

    # For indices at least three, increasing base and index give two finite loops.
    base = 2
    while 4 * base**3 - 3 * base <= trace_limit:
        left, trace = 2 * base * base - 1, 4 * base**3 - 3 * base
        index = 3
        while trace <= trace_limit:
            n = block_start(trace)
            if n is not None and (n not in descriptions or base < descriptions[n][0]):
                descriptions[n] = (base, index)
            left, trace = trace, 2 * base * trace - left
            index += 1
        base += 1
    return descriptions


def small_primes(start, stop):
    return [p for p in range(start, stop + 1)
            if p >= 2 and all(p % q for q in range(2, isqrt(p) + 1))]


def residue_sieve(max_index):
    """Index bit masks, periodic by the pair (T_i,T_{i+1}) modulo each prime."""
    tables = []
    for prime in small_primes(43, 251):
        squares = {r * r % prime for r in range(prime)}
        rows = []
        for residue in range(prime):
            left, right = 1, residue
            pattern = 0
            period = 0
            while True:
                if (4 * left + 5) % prime in squares:
                    pattern |= 1 << period
                left, right = right, (2 * residue * right - left) % prime
                period += 1
                if (left, right) == (1, residue):
                    break
                assert period <= prime * prime
            repetitions = max_index // period + 1
            repeated = ((1 << (period * repetitions)) - 1) // ((1 << period) - 1)
            rows.append(pattern * repeated)
        tables.append((prime, rows))
    return tables


def surviving_indices(base, lower, upper, tables, *, odd=False):
    if lower > upper:
        return
    bits = (1 << (upper + 1)) - (1 << lower)
    if odd:
        bits &= 2 * ((1 << (2 * (upper // 2 + 1))) - 1) // 3
    for prime, rows in tables:
        bits &= rows[base % prime]
        if not bits:
            return
    while bits:
        lowest = bits & -bits
        yield lowest.bit_length() - 1
        bits ^= lowest


def record_pair(pairs, n, m):
    if n + 4 <= m:
        product = block_product(n) * block_product(m)
        root = isqrt(product)
        assert root**2 == product
        pairs.add((n, m, root))


def rectangle(earlier_limit, later_limit, tables):
    trace_limit = block_trace(later_limit)
    descriptions = smaller_bases(earlier_limit)
    exact_tests = 0
    pairs = set()
    for n in range(1, earlier_limit + 1):
        base, early_index = descriptions.get(n, (block_trace(n), 1))
        # T_i(a) >= a^i >= 2^(floor(log2(a))*i) by convexity.
        max_index = (trace_limit.bit_length() - 1) // (base.bit_length() - 1)
        for index in surviving_indices(base, early_index + 1, max_index, tables):
            exact_tests += 1
            trace = chebyshev(base, index)
            if trace <= trace_limit:
                m = block_start(trace)
                if m is not None:
                    record_pair(pairs, n, m)
    return pairs, Counter(index for _, index in descriptions.values()), exact_tests


def base_box(base_limit, index_limit, tables):
    hits = Counter()
    pairs = set()
    higher_hits = []
    exact_tests = 0
    for base in range(2, base_limit + 1):
        blocks = []
        for index in surviving_indices(base, 1, index_limit, tables):
            exact_tests += 1
            m = block_start(chebyshev(base, index))
            if m is not None:
                blocks.append(m)
                hits[index] += 1
                if index > 2:
                    higher_hits.append((base, index, m))
        for n, m in combinations(blocks, 2):
            record_pair(pairs, n, m)
    return pairs, hits, higher_hits, exact_tests


def integer_root(value, degree):
    """Floor of the positive integer root, using only integer arithmetic."""
    if degree == 2:
        return isqrt(value)
    bits = (value.bit_length() + degree - 1) // degree
    if bits <= 12:
        low, high = 0, 1 << bits
        while high - low > 1:
            middle = (low + high) // 2
            if middle**degree <= value:
                low = middle
            else:
                high = middle
        return low
    shift = bits // 2
    upper = (integer_root(value >> (degree * shift), degree) + 1) << shift
    while True:
        refined = ((degree - 1) * upper + value // upper**(degree - 1)) // degree
        if refined >= upper:
            return upper
        upper = refined


def primitive_base(trace, primes):
    """Find the smallest integral trace generating trace by composition."""
    power = 1
    for prime in primes:
        while True:
            # For a>=2, (2a-1)^p < 2*T_p(a) < (2a)^p.
            root = integer_root(2 * trace, prime)
            if root < 3:
                return trace, power
            candidate = (root + 1) // 2
            if root % 2 == 0 or chebyshev(candidate, prime) != trace:
                break
            trace = candidate
            power *= prime
    return trace, power


def pell_eight(index, modulus=None):
    """Coefficients of (3+sqrt(8))^index, optionally modulo an integer."""
    real, irrational = 1, 0
    for bit in bin(index)[2:]:
        real, irrational = real * real + 8 * irrational * irrational, 2 * real * irrational
        if bit == "1":
            real, irrational = 3 * real + 8 * irrational, real + 3 * irrational
        if modulus is not None:
            real %= modulus
            irrational %= modulus
    return real, irrational


def mixed_box(parameter_limit, primitive_limit, index_limit, tables):
    # B_j is the sqrt(8)-coefficient. Its trace T_2(B_j) always yields a block
    # except at j=1. Search for every odd-index block over the specified base.
    modulus = prod(p for p, _ in tables)
    prior, current = 0, 1
    pairs = set()
    imprimitive = []
    exact_tests = 0
    _, largest = pell_eight(primitive_limit)
    primes = small_primes(2, (2 * largest).bit_length())
    for j in range(1, parameter_limit + 1):
        residue = current
        prior, current = current, (6 * current - prior) % modulus
        if j == 1:
            continue
        exact = None
        if j <= primitive_limit:
            exact = pell_eight(j)
            base, power = primitive_base(exact[1], primes)
            assert chebyshev(base, power) == exact[1]
            if power > 1:
                imprimitive.append((j, power))
            residue = base
        if j % 2 == 0:
            # B_j is then even. Its primitive trace is even, so all odd-index
            # traces are even. Every block trace is odd.
            continue
        for index in surviving_indices(residue, 1, index_limit, tables, odd=True):
            # On a large false positive, more small moduli avoid a giant square root.
            if j * index > 20_000:
                failed = False
                for prime in small_primes(257, 1009):
                    reduced = residue % prime if exact is not None else pell_eight(j, prime)[1]
                    left = modular_chebyshev(reduced, index, prime)
                    if pow((4 * left + 5) % prime, (prime - 1) // 2, prime) == prime - 1:
                        failed = True
                        break
                if failed:
                    continue
            if exact is None:
                real, actual_base = pell_eight(j)
            else:
                real, _ = exact
                actual_base = residue
            exact_tests += 1
            partner = block_start(chebyshev(actual_base, index))
            if partner is not None:
                even_block = (real - 3) // 2
                record_pair(pairs, min(even_block, partner), max(even_block, partner))
    return pairs, imprimitive, exact_tests


def prime_divisors(value):
    divisors = []
    factor = 2
    while factor * factor <= value:
        if value % factor == 0:
            divisors.append(factor)
            while value % factor == 0:
                value //= factor
        factor += 1
    if value > 1:
        divisors.append(value)
    return divisors


def modular_chebyshev(base, index, prime):
    left, right = 1, base
    for bit in bin(index)[2:]:
        middle = (2 * left * right - base) % prime
        if bit == "0":
            left, right = (2 * left * left - 1) % prime, middle
        else:
            left, right = middle, (2 * right * right - 1) % prime
    return left


def group_generator(order, prime, squares):
    """Half-trace of an element of order p-1 or p+1."""
    if order == 2:
        return prime - 1
    split = order == prime - 1
    factors = prime_divisors(order)
    for candidate in range(prime):
        if candidate in (1, prime - 1):
            continue
        if (((candidate * candidate - 1) % prime in squares) == split
                and all(modular_chebyshev(candidate, order // q, prime) != 1 for q in factors)):
            return candidate
    raise AssertionError("A finite cyclic group has a generator.")


def trace_masks(prime, period):
    """Allowed index masks for every half-trace whose period divides period."""
    squares = {i * i % prime for i in range(prime)}
    masks = {}
    for order in (prime - 1, prime + 1):
        generator = group_generator(order, prime, squares)
        subgroup = gcd(order, period)
        base = modular_chebyshev(generator, order // subgroup, prime)
        values = []
        a, b = 1, base
        for _ in range(subgroup):
            values.append(a)
            a, b = b, (2 * base * b - a) % prime
        for h, trace in enumerate(values):
            if trace in masks:
                continue
            cycle = subgroup // gcd(subgroup, h)
            pattern = sum(1 << i for i in range(cycle)
                          if (4 * values[h * i % subgroup] + 5) % prime in squares)
            masks[trace] = pattern * (((1 << period) - 1) // ((1 << cycle) - 1))
    return masks


def all_odd_partners(parameters, prime_limit, period):
    """Any removed j has no odd partner of any size over its given base B_j."""
    if not parameters:
        return []
    assert period % 2 == 0
    odd_indices = 2 * ((1 << period) - 1) // 3
    live = dict.fromkeys(parameters, odd_indices)
    for prime in small_primes(3, prime_limit):
        masks = trace_masks(prime, period)
        if len(live) >= max(live) // 8:
            residues = []
            previous, current = 1, 35 % prime
            for j in range(3, max(live) + 1, 2):
                if j in live:
                    residues.append((j, current))
                previous, current = current, (34 * current - previous) % prime
        else:
            residues = [(j, pell_eight(j, prime)[1]) for j in live]
        for j, residue in residues:
            if residue in masks:
                live[j] &= masks[residue]
                if not live[j]:
                    del live[j]
        if not live or set(live) == {5}:
            break
    return sorted(live)


def shifted_positive(polynomial, start):
    """Positive constant and nonnegative other coefficients after X -> start+X."""
    for j in range(len(polynomial)):
        shifted = sum(comb(i, j) * start**(i - j) * polynomial[i]
                      for i in range(j, len(polynomial)))
        if shifted < (1 if j == 0 else 0):
            return False
    return True


def runge_polynomials(index):
    """Return P=D*S and R=D^2*H-P^2, with H the monic square transform."""
    assert index >= 3 and index % 2
    previous, current = [2], [-5, 1]
    for _ in range(1, index):
        following = [0] * (len(current) + 1)
        for i, coefficient in enumerate(current):
            following[i + 1] += coefficient
            following[i] -= 5 * coefficient
        for i, coefficient in enumerate(previous):
            following[i] -= 4 * coefficient
        previous, current = current, following
    current[0] += 5 * (1 << (index - 1))
    half = (index - 1) // 2
    coefficients = [Fraction(1)]
    for i in range(1, half + 1):
        convolution = sum(coefficients[j] * coefficients[i - j] for j in range(1, i))
        coefficients.append((Fraction(current[index - i]) - convolution) / 2)
    denominator = coefficients[-1].denominator
    approximation = [0] * (index + 1)
    for i, coefficient in enumerate(coefficients):
        assert denominator % coefficient.denominator == 0
        approximation[index - 2 * i] = int(denominator * coefficient)
    assert sum(approximation) % 2  # P(X) is odd at every odd X, while D>=2.
    remainder = [0] * (2 * index + 1)
    for i, coefficient in enumerate(current):
        remainder[2 * i] = denominator**2 * coefficient
    for i, left in enumerate(approximation):
        for j, right in enumerate(approximation):
            remainder[i + j] -= left * right
    assert all(x == 0 for x in remainder[index:])
    return denominator, approximation, remainder[:index]


def runge_threshold(approximation, remainder):
    """Certify a bound by putting D^2*H strictly between (P-1)^2 and (P+1)^2."""
    remainder = remainder + [0]
    barriers = [[2 * v + sign * e for v, e in zip(approximation, remainder)]
                for sign in (-1, 1)]
    for barrier in barriers:
        barrier[0] -= 1

    def positive_after(start):
        return all(shifted_positive(barrier, start) for barrier in barriers)

    upper = 5
    while not positive_after(upper):
        upper *= 2
    lower = 0
    while upper - lower > 1:
        middle = (lower + upper) // 2
        if positive_after(middle):
            upper = middle
        else:
            lower = middle
    return upper


def runge_tail(index, lower_x):
    """All odd X>=lower_x with 4*T_index((X^2-5)/4)+5 square."""
    denominator, approximation, remainder = runge_polynomials(index)
    threshold = runge_threshold(approximation, remainder)
    if lower_x >= threshold:
        return threshold, 0, 0, []
    leading = 2 * approximation[-1]
    error_constant = abs(remainder[-1]) // leading + 1
    shifted_p = [0] + approximation
    shifted_r = [0, 0] + remainder
    while True:
        positive = shifted_p.copy()
        positive[0] -= error_constant
        barriers = [[2 * error_constant * p + sign * r for p, r in zip(shifted_p, shifted_r)]
                    for sign in (-1, 1)]
        for barrier in barriers:
            barrier[0] -= error_constant**2
        if all(shifted_positive(row, lower_x) for row in [positive] + barriers):
            break
        # For small lower_x the approximation can have the wrong sign. The
        # advertised large-region run uses a lower boundary at least 2*10^7.
        if not shifted_positive(shifted_p, lower_x):
            raise ValueError("Increase --earlier for this Runge tail.")
        error_constant *= 2
        if error_constant > (lower_x**2 + threshold**2):
            raise ValueError("Increase --earlier for this Runge tail.")
    error_limit = (error_constant - 1) // lower_x
    scale = denominator << ((index - 1) // 2)
    modulus = 2 * scale
    mask = modulus - 1
    assert modulus & mask == 0
    # The odd linear term and even higher coefficients make P a bijection
    # modulo every power of two. Invert modulo the low half once, then lift.
    bits = modulus.bit_length() - 1
    half_bits = (bits + 1) // 2
    low_modulus = 1 << half_bits
    high_modulus = modulus // low_modulus
    low_mask, high_mask = low_modulus - 1, high_modulus - 1
    # Compact arrays keep the Hensel table below 9 MiB even at ratio 29.
    # The residue and inverse derivative are sufficient. The base input can
    # be recovered separately as its low-half preimage.
    if bits > 64 or half_bits > 32:
        raise ValueError("The finite Hensel table supports modulus up to 2^64.")
    low_roots = array("I", [0]) * (low_modulus // 2)
    polynomial_values = array("Q", [0]) * (low_modulus // 2)
    inverse_derivatives = array("I", [0]) * (low_modulus // 2)
    odd_coefficients = approximation[1::2]
    assert odd_coefficients[0] % 2 and all(c % 2 == 0 for c in odd_coefficients[1:])
    for x in range(1, low_modulus, 2):
        square = x * x
        value, derivative = 0, 0
        for j in range(len(odd_coefficients) - 1, -1, -1):
            coefficient = odd_coefficients[j]
            value = (value * square + coefficient) & mask
            derivative = (derivative * square + (2 * j + 1) * coefficient) & high_mask
        value = (value * x) & mask
        slot = (value & low_mask) // 2
        assert low_roots[slot] == 0
        low_roots[slot] = x
        polynomial_values[slot] = value
        inverse_derivatives[slot] = pow(derivative, -1, high_modulus)
    tests = 0
    hits = []
    for absolute in range(1, error_limit + 1, 2):
        for error in (-absolute, absolute):
            target = (scale - error) & mask
            slot = (target & low_mask) // 2
            x, value = low_roots[slot], polynomial_values[slot]
            adjustment = (((target - value) // low_modulus) * inverse_derivatives[slot]) & high_mask
            x += low_modulus * adjustment
            x += ((lower_x - x + modulus - 1) // modulus) * modulus
            for candidate in range(x, (error_constant - 1) // absolute + 1, modulus):
                tests += 1
                base = (candidate * candidate - 5) // 4
                partner = block_start(chebyshev(base, index))
                if partner is not None:
                    hits.append(((candidate - 3) // 2, partner))
    return threshold, error_limit, tests, hits


def direct_check(tables):
    # This independent sorted-kernel calculation uses no Pell recurrence or sieve.
    limit = 2000
    groups = {}
    for n in range(1, limit + 1):
        remaining = block_product(n)
        kernel = 1
        for divisor in range(2, n + 4):
            count = 0
            while remaining % divisor == 0:
                remaining //= divisor
                count += 1
            if count % 2:
                kernel *= divisor
            if remaining == 1:
                break
        assert remaining == 1
        groups.setdefault(kernel, []).append(n)
    direct_pairs = set()
    for blocks in groups.values():
        for n, m in combinations(blocks, 2):
            record_pair(direct_pairs, n, m)
    assert direct_pairs == rectangle(limit, limit, tables)[0] == {(33, 1680, 3361826160)}
    for base in range(2, 30):
        left, right = 1, base
        hits = set(surviving_indices(base, 0, 40, tables))
        for index in range(41):
            assert left == chebyshev(base, index)
            if block_start(left) is not None:
                assert index in hits
            left, right = right, 2 * base * right - left
    primes = small_primes(2, 100)
    for base in range(2, 10):
        for power in range(1, 12):
            trace = chebyshev(base, power)
            fundamental, actual_power = primitive_base(trace, primes)
            assert fundamental <= base and chebyshev(fundamental, actual_power) == trace
            assert all(chebyshev(smaller, k) != fundamental
                       for smaller in range(2, fundamental)
                       for k in range(2, fundamental.bit_length() + 1))
            value = base**power
            for neighbour in (value - 1, value, value + 1):
                root = integer_root(neighbour, max(2, power))
                assert root**max(2, power) <= neighbour < (root + 1)**max(2, power)
    for p in small_primes(3, 23):
        masks = trace_masks(p, 24)
        for residue, mask in masks.items():
            for i in range(24):
                value = (4 * chebyshev(residue, i) + 5) % p
                assert bool(mask & (1 << i)) == any(x * x % p == value for x in range(p))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--earlier", type=int, default=100_000_000)
    parser.add_argument("--later-power", type=int, default=2000,
                        help="Largest later start is 10 raised to this power.")
    parser.add_argument("--base", type=int, default=2_000_000)
    parser.add_argument("--index", type=int, default=20000)
    parser.add_argument("--mixed", type=int, default=1_000_000)
    parser.add_argument("--primitive", type=int, default=5000)
    parser.add_argument("--runge", type=int, default=29,
                        help="Certify thresholds for odd index ratios up to this value.")
    args = parser.parse_args()
    if min(args.earlier, args.later_power, args.base, args.index, args.primitive) < 1:
        parser.error("all bounds must be positive")
    if args.mixed < args.primitive:
        parser.error("--mixed must be at least --primitive")
    later_limit = 10**args.later_power
    max_index = max(40, args.index, block_trace(later_limit).bit_length())
    tables = residue_sieve(max_index)
    direct_check(tables)
    print("Direct comparison through start 2000 passed.", flush=True)
    pairs, nonfundamental, tests = rectangle(args.earlier, later_limit, tables)
    print(f"Rectangle n <= {args.earlier}, m <= 10^{args.later_power}: "
          f"nonfundamental earlier starts {dict(sorted(nonfundamental.items()))}; "
          f"exact tests {tests}; pairs {sorted(pairs)}", flush=True)
    pairs, hits, higher, tests = base_box(args.base, args.index, tables)
    print(f"Base 2..{args.base}, index 1..{args.index}: "
          f"individual block hits by index {dict(sorted(hits.items()))}; "
          f"hits above index two {higher}; exact tests {tests}; pairs {sorted(pairs)}",
          flush=True)
    pairs, imprimitive, tests = mixed_box(args.mixed, args.primitive, args.index, tables)
    print(f"Even-block parameter 2..{args.mixed}, odd partner index <= {args.index}; "
          f"primitive bases verified to parameter {args.primitive}; "
          f"imprimitive half-traces {imprimitive}; exact tests {tests}; pairs {sorted(pairs)}",
          flush=True)
    # For imprimitive bases the period sieve on B_j would cover only its odd
    # powers. Leave any such parameter out of this unrestricted certificate.
    omitted = {j for j, _ in imprimitive}
    live = [j for j in range(3, args.primitive + 1, 2) if j not in omitted]
    for period, prime_bound in ((720, 5000), (2520, 5000), (7920, 5000), (10080, 10000)):
        live = all_odd_partners(live, prime_bound, period)
        details = live if len(live) <= 12 else f"{len(live)} parameters"
        print(f"Unbounded odd-partner sieve L={period}, p<={prime_bound}: {details}", flush=True)
    for index in range(3, args.runge + 1, 2):
        lower_x = 2 * args.earlier + 5
        boundary, errors, tests, hits = runge_tail(index, lower_x)
        print(f"Ratio {index}: elementary threshold X >= {boundary}; "
              f"above X >= {lower_x}, error limit {errors}, tests {tests}, hits {hits}.")


if __name__ == "__main__":
    main()
