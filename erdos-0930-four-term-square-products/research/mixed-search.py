"""All-height certification of mixed Pell-index pairs with smaller start <= 10^8.

Python 3 standard library for --local-only. The independent logarithmic
cross-check uses NumPy. Put beside search_four_blocks.py and odd-pairs-small.py.
Use --limit to reproduce the same exact check on a smaller prefix.
"""

import argparse
from array import array
from fractions import Fraction
from math import gcd, isqrt
from pathlib import Path
from runpy import run_path

HERE = Path(__file__).resolve().parent
FIELD = run_path(str(HERE / "search_four_blocks.py"))
LOGS = run_path(str(HERE / "odd-pairs-small.py"))
SCALE = LOGS["SCALE"]


def index_classes(period, forbidden):
    """T_h(t)^2 is invariant under h -> -h, h -> L/2+h for ord(t) | L."""
    assert period % 4 == 0
    return [h for h in range(1, period // 4 + 1) if gcd(h, gcd(period, forbidden)) == 1]


def prime_table(prime, period, classes):
    """An index mask for each start modulo p. Unused groups leave all bits set."""
    full = (1 << len(classes)) - 1
    squares = {i * i % prime for i in range(prime)}
    base_masks = [full] * prime
    for order in (prime - 1, prime + 1):
        generator = FIELD["group_generator"](order, prime, squares)
        subgroup = gcd(order, period)
        base = FIELD["modular_chebyshev"](generator, order // subgroup, prime)
        traces = []
        left, right = 1, base
        for _ in range(subgroup):
            traces.append(left)
            left, right = right, (2 * base * right - left) % prime
        for exponent in range(subgroup // 2 + 1):
            trace = traces[exponent]
            allowed = 0
            for bit, h in enumerate(classes):
                value = traces[exponent * h % subgroup]
                if (8 * value * value + 1) % prime in squares:
                    allowed |= 1 << bit
            base_masks[trace] = allowed
    return [base_masks[(n * (n + 3) + 1) % prime] for n in range(prime)]


def unrestricted_residues(prime):
    """Possible odd-block starts modulo p for arbitrary fundamental trace, h, s, and j."""
    squares = {i * i % prime for i in range(prime)}
    odd_pell_coefficients = bytearray(prime)
    left, right = 1, 35 % prime
    while True:
        odd_pell_coefficients[left] = 1
        left, right = right, (34 * right - left) % prime
        if (left, right) == (1, 35 % prime):
            break
    allowed = bytearray(prime)
    for order in (prime - 1, prime + 1):
        generator = FIELD["group_generator"](order, prime, squares)
        rough = order
        for factor in (2, 3):
            while rough % factor == 0:
                rough //= factor
        smooth = order // rough
        accepted_classes = set()
        traces = []
        left, right = 1, generator
        for i in range(order // 2 + 1):
            key = smooth // gcd(smooth, i)
            if odd_pell_coefficients[left]:
                accepted_classes.add(key)
            traces.append((left, key))
            left, right = right, (2 * generator * right - left) % prime
        for value, key in traces:
            if key in accepted_classes:
                allowed[value] = 1
    return bytearray(allowed[(n * (n + 3) + 1) % prime] for n in range(prime))


def unrestricted_sieve(limit):
    """No assumptions on whether the odd index is 1 or the half even index is 1."""
    tables = []
    density = Fraction(1)
    for prime in FIELD["small_primes"](3, 1000):
        row = unrestricted_residues(prime)
        if 0 in row:
            density *= Fraction(sum(row), prime)
            tables.append((prime, row))
    # The wheel initially removes most starts and keeps the standard-library
    # run small. Store one period, then examine every translated residue.
    wheel = 1
    residues = [0]
    remaining = []
    for prime, row in tables:
        if prime not in (7, 11, 13, 17, 29, 41):
            remaining.append((prime, row))
            continue
        residues = [candidate for offset in range(0, wheel * prime, wheel)
                    for residue in residues if row[(candidate := offset + residue) % prime]]
        wheel *= prime
    assert residues == sorted(residues)
    live = []
    for offset in range(0, limit + 1, wheel):
        for residue in residues:
            n = offset + residue
            if n > limit:
                break
            if n > 0 and all(row[n % prime] for prime, row in remaining):
                live.append(n)
    print(f"Unrestricted filter through p=997: {len(tables)} nontrivial primes, "
          f"density floor times 10^15 {10**15 * density.numerator // density.denominator}, "
          f"{len(live)} surviving odd starts.", flush=True)
    last = 997
    for prime in FIELD["small_primes"](1001, 30000):
        if not live or live == [33]:
            break
        row = unrestricted_residues(prime)
        live = [n for n in live if row[n % prime]]
        last = prime
    print(f"Unrestricted filter through p={last}: {len(live)} surviving odd starts, "
          f"{live[:20]}.", flush=True)
    return live


EXCLUDED_INDEX_PRIMES = {2, 3, 5, 7, 11, 13, 17}


def relative_phase(parameters, period, prime_limit):
    """A common odd-block exponent divided by even half-index, modulo period."""
    assert set(FIELD["prime_divisors"](period)) <= EXCLUDED_INDEX_PRIMES
    units = [i for i in range(1, period // 2 + 1) if gcd(i, period) == 1]
    full = sum(1 << i for i in units)
    tables = []
    for prime in FIELD["small_primes"](3, prime_limit):
        orders = [g for g in (prime - 1, prime + 1)
                  if set(FIELD["prime_divisors"](g)) <= EXCLUDED_INDEX_PRIMES]
        if not orders:
            continue
        squares = {i * i % prime for i in range(prime)}
        marked = bytearray((4 * v + 5) % prime in squares for v in range(prime))
        pell = []
        a, b = 1, 35 % prime
        while True:
            pell.append(a)
            a, b = b, (34 * b - a) % prime
            if (a, b) == (1, 35 % prime):
                break
        needed = set(pell) if len(parameters) > 256 else {pell[(j // 2) % len(pell)] for j in parameters}
        allowed = {}
        for order in orders:
            generator = FIELD["group_generator"](order, prime, squares)
            subgroup = gcd(order, period)
            base = FIELD["modular_chebyshev"](generator, order // subgroup, prime)
            traces = []
            a, b = 1, base
            for _ in range(subgroup):
                traces.append(a)
                a, b = b, (2 * base * b - a) % prime
            for k in range(1, subgroup // 2 + 1):
                v = traces[k]
                if v in (1, prime - 1) or v not in needed:
                    continue
                cycle = subgroup // gcd(k, subgroup)
                if cycle <= len(units):
                    pattern = sum(1 << i for i in range(cycle) if marked[traces[k * i % subgroup]])
                    repeat = ((1 << period) - 1) // ((1 << cycle) - 1)
                    mask = (pattern * repeat) & full
                else:
                    mask = sum(1 << i for i in units if marked[traces[k * i % subgroup]])
                if mask != full:
                    allowed[v] = mask
        if allowed:
            tables.append((len(pell), [allowed.get(v, full) for v in pell]))
    result = []
    for offset in range(0, len(parameters), 10_000):
        live = [(j // 2, full) for j in parameters[offset:offset + 10_000]]
        for size, row in tables:
            live = [(v, new_mask) for v, mask in live if (new_mask := mask & row[v % size])]
        result.extend(2 * v + 1 for v, _ in live)
    return result


def periodic_even_candidates(limit):
    import numpy as np

    density = run_path(str(HERE / "mixed-density.py"))
    primes = FIELD["small_primes"](3, 10000)
    periods = (720720, 831600, 1029600, 942480, 1071000)
    wheel_counts = (3470, 5798, 92654, 6437, 43199)
    wheels = []
    for step, expected in zip(periods, wheel_counts):
        fields = [p for p in primes if FIELD["pell_eight"](2*step, p) == (1, 0)]
        live = range(step)
        for period in density["PHASES"]:
            live = density["apply_phase"](live, fields, period, arbitrary_half_index=True)
        assert len(live) == expected
        mask = np.zeros(step, dtype=np.bool_)
        mask[live] = True
        wheels.append((step, np.array(live, dtype=np.int64), mask))

    # Enumerate the sparsest wheel in increasing order, then test the four others.
    wheels.sort(key=lambda w: Fraction(len(w[1]), w[0]))
    step, rows, _ = wheels[0]
    last = (limit-1)//2
    candidates = array("Q")
    for start in range(0, last+1, 80*step):
        offsets = np.arange(start, min(start+80*step, last+1), step, dtype=np.int64)
        k = (offsets[:, None]+rows[None, :]).ravel()
        k = k[(k > 0) & (k <= last)]
        for m, _, mask in wheels[1:]:
            k = k[mask[k % m]]
        candidates.extend((2*k+1).tolist())
    if limit == 10_000_000_000:
        assert len(candidates) == 5053612
    print(f"Periodic filters leave {len(candidates)} parameters.", flush=True)
    return candidates


def even_parameter_certificate(limit):
    phases = [(720, 5000), (2520, 5000), (7920, 5000), (10080, 10000),
              (9360, 4679), (12240, 10000), (21840, 10000), (18480, 10000)]
    if limit > 100_000_000:
        live = periodic_even_candidates(limit)
        phases += [(27720, 15000), (15840, 15000), (3600, 15000),
                   (2520, 30000), (12240, 30000)]
    else:
        live = range(3, limit + 1, 2)
    counts = []
    for period, prime_limit in phases:
        live = relative_phase(live, period, prime_limit)
        counts.append(len(live))
        print(f"Relative-period sieve L={period}, p<={prime_limit}: {len(live)} parameters"
              + (f" {live}." if len(live) <= 12 else "."), flush=True)
        if not live or live == [5]:
            break
    assert live == ([5] if limit >= 5 else [])
    if limit == 10_000_000_000:
        assert counts == [891433, 268572, 47160, 5999, 1186, 244, 49, 17, 8, 4, 3, 2, 1]
    if limit in (100_000_000, 10_000_000_000):
        beta = LOGS["log_interval"](3 * SCALE + isqrt(8 * SCALE**2), 1)
        ten = LOGS["log_interval"](10 * SCALE, 0)
        two = LOGS["LOG_TWO"]
        # For j >= 3, beta^j > 60 gives 9 beta^j/40 < b_j < beta^j/4.
        lower = LOGS["log_interval"](9*SCALE, 0)[0] - LOGS["log_interval"](40*SCALE, 0)[1]
        digits_low = 1 + (limit * beta[0] + lower) // ten[1]
        digits_high = 1 + (limit * beta[1] - 2 * two[0]) // ten[0]
        expected = 76_555_137 if limit == 100_000_000 else 7_655_513_707
        assert digits_low == digits_high == expected
        print(f"Decimal digits of the last even-block start: {digits_low}.")


def fast_sieve(limit):
    import numpy as np

    period = 720
    classes = index_classes(period, 6)
    assert len(classes) == 60
    tables = []
    for prime in FIELD["small_primes"](3, 1500):
        row = prime_table(prime, period, classes)
        if min(row) != (1 << len(classes)) - 1:
            tables.append((prime, np.asarray(row, dtype=np.uint64)))
    survivors = []
    for start in range(1, limit + 1, 250_000):
        ns = np.arange(start, min(start + 250_000, limit + 1), dtype=np.int64)
        masks = np.full(len(ns), (1 << len(classes)) - 1, dtype=np.uint64)
        for i, (prime, row) in enumerate(tables):
            masks &= row[ns % prime]
            if i < 20 or i % 10 == 0:
                keep = masks != 0
                ns, masks = ns[keep], masks[keep]
        survivors.extend(ns[masks != 0].tolist())
    return survivors


def second_sieve(ns):
    period = 2520
    classes = index_classes(period, 6)
    full = (1 << len(classes)) - 1
    live = [(n, full) for n in ns]
    for prime in FIELD["small_primes"](3, 3000):
        row = prime_table(prime, period, classes)
        if min(row) < full:
            live = [(n, new_mask) for n, mask in live if (new_mask := mask & row[n % prime])]
    return [n for n, _ in live]


def reduce_exponent(a):
    """For W_j=T_h(a), certify alpha^(2h)<1000q at this specific trace a."""
    center = a * SCALE + isqrt((a * a - 1) * SCALE**2)
    al, ah = LOGS["log_interval"](center, 1)
    beta_center = 3 * SCALE + isqrt(8 * SCALE**2)
    bl, bh = LOGS["log_interval"](beta_center, 1)
    ceil = LOGS["ceiling"]
    gamma = (SCALE * al // bh, ceil(SCALE * ah, bl))
    eta = (3 * SCALE * LOGS["LOG_TWO"][0] // (2 * bh),
           ceil(3 * SCALE * LOGS["LOG_TWO"][1], 2 * bl))
    assert 8 * bl > 9 * SCALE
    return LOGS["separate"](gamma, eta)


def direct_checks():
    for p in FIELD["small_primes"](3, 41):
        period = 120
        classes = index_classes(period, 6)
        table = prime_table(p, period, classes)
        squares = {u * u % p for u in range(p)}
        for n, mask in enumerate(table):
            a = (n * (n + 3) + 1) % p
            if FIELD["modular_chebyshev"](a, period, p) != 1:
                assert mask == (1 << len(classes)) - 1
                continue
            for h in range(1, 2 * period, 2):
                if h % 3 == 0:
                    continue
                residue = h % (period // 2)
                canonical = min(residue, period // 2 - residue)
                bit = classes.index(canonical)
                term = FIELD["chebyshev"](a, h)
                assert bool(mask & (1 << bit)) == ((8 * term**2 + 1) % p in squares)
    assert [n for n, x in enumerate(unrestricted_residues(7)) if not x] == [1, 2, 3]
    assert [n for n, x in enumerate(unrestricted_residues(17)) if x] == [0, 14, 15, 16]
    for p in FIELD["small_primes"](3, 41):
        odd_y = set()
        previous, current = 0, 1
        for j in range(1, 2 * (p * p - 1) + 1):
            if j % 2:
                odd_y.add(current)
            previous, current = current, (6 * current - previous) % p
        admissible = set()
        for a in range(p):
            previous, current = 1, a
            orbit = []
            while True:
                orbit.append(previous)
                previous, current = current, (2 * a * current - previous) % p
                if (previous, current) == (1, a):
                    break
            subgroup_test = gcd(6, len(orbit))
            options = {v for i, v in enumerate(orbit) if gcd(i, subgroup_test) == 1}
            if options & odd_y:
                admissible.update(options)
        direct = [int((n * (n + 3) + 1) % p in admissible) for n in range(p)]
        assert list(unrestricted_residues(p)) == direct
    assert FIELD["block_product"](33) == FIELD["pell_eight"](4)[1] * FIELD["pell_eight"](6)[1]
    for j in range(5, 200, 2):
        if gcd(j, 6) == 1:
            half = FIELD["pell_eight"](j)[1]
            assert (half * half - 1) % FIELD["block_product"](33) == 0
            assert (half - (1 if j % 4 == 1 else -1)) % 1188 == 0


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--limit", type=int, default=100_000_000)
    parser.add_argument("--local-only", action="store_true",
                        help="Run only the unrestricted prime-order filters.")
    parser.add_argument("--even-only", action="store_true",
                        help="Certify the unrestricted partner for the even parameter range.")
    parser.add_argument("--even-limit", type=int, default=100_000_000)
    args = parser.parse_args()
    limit = args.limit
    if not 1 <= limit <= 100_000_000:
        parser.error("the stated Matveev constants cover 1 <= limit <= 100000000")
    if not 1 <= args.even_limit <= 10_000_000_000:
        parser.error("the certified parameter range is 1 <= j <= 10000000000")
    direct_checks()
    if args.even_only:
        even_parameter_certificate(args.even_limit)
        return
    local = unrestricted_sieve(limit)
    if args.local_only:
        return
    imprimitive = FIELD["smaller_bases"](limit)
    assert all(i == 2 for _, i in imprimitive.values())
    print(f"Smaller starts through {limit}; imprimitive traces {len(imprimitive)}.", flush=True)
    first = fast_sieve(limit)
    print(f"After period 720: {len(first)} candidate starts.", flush=True)
    live = second_sieve(first)
    print(f"After period 2520: {len(live)} candidate starts.", flush=True)
    max_q = max_h = 0
    min_epsilon = 2 * SCALE
    tested = 0
    pairs = set()
    for n in live:
        if n in imprimitive:
            continue
        a = n * (n + 3) + 1
        q, epsilon = reduce_exponent(a)
        max_q = max(max_q, q)
        min_epsilon = min(min_epsilon, epsilon)
        h, power = 0, 1
        while power * a * a < 1000 * q:
            h += 1
            power *= a * a
            if gcd(h, 6) != 1:
                continue
            tested += 1
            half = FIELD["chebyshev"](a, h)
            square = 8 * half**2 + 1
            root = isqrt(square)
            m = (root - 3) // 2
            if root * root == square and n + 4 <= m:
                FIELD["record_pair"](pairs, n, m)
        max_h = max(max_h, h)
    real, coefficient, j = 3, 1, 1
    even_parameters = []
    while real <= 2 * limit + 3:
        if j > 1:
            even_parameters.append(j)
        real, coefficient = 3 * real + 8 * coefficient, real + 3 * coefficient
        j += 1
    assert all(j <= 5000 for j in even_parameters)
    # The independent all-height even-parameter certificate leaves exactly
    # the field of j=5. Its unique odd partner starts at 33, before 1680.
    print(f"Parameters of even-index earlier starts: {even_parameters}", flush=True)
    print(f"Maximum q {max_q}; maximum remaining h {max_h}; "
          f"minimum separation floor in millionths {10**6 * min_epsilon // (2 * SCALE)}.")
    print(f"Exact admissible exponents checked {tested}; pairs {sorted(pairs)}.")
    assert all(n in local for n, _, _ in pairs)
    assert pairs == ({(33, 1680, 3361826160)} if limit >= 33 else set())


if __name__ == "__main__":
    main()
