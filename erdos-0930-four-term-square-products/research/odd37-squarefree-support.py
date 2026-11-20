"""Check the cyclotomic witnesses and the squarefree-support bounds for 37 | r."""

from math import isqrt, prod


M = 32_057_588_742_379_200
FACTORS = {2: 7, 3: 4, 5: 2, 7: 1, 11: 1, 13: 1, 17: 1, 19: 1,
           23: 1, 29: 1, 31: 1, 37: 1}
WITNESSES = (167, 263, 359, 367, 383, 431, 439, 479, 503, 569, 607,
             719, 727, 743, 809, 823)
EXPECTED_HITS = (30246, 15272, 7588, 3815, 1847, 950, 484, 243, 101, 56,
                 35, 16, 3, 2, 1, 2)
BIT_BOUNDS = (92200, 95000, 100000, 130000, 140000, 150000, 177000)
PRIME_THRESHOLDS = (0, 10**8, 10**9, 10**10, 10**11, 10**12)


def divisors():
    values = [1]
    for p, exponent in FACTORS.items():
        values = [d * p**i for i in range(exponent + 1) for d in values]
    return sorted(values)


def beta_and_powers(q):
    assert all(q % i for i in range(2, isqrt(q) + 1))
    s = next(i for i in range(q) if i * i % q == 8)
    beta = (3 + s) % q
    assert beta == (1 + s * pow(2, -1, q))**2 % q
    assert pow(beta, 2 * M, q) != 1
    return beta, [(pow(beta, e, q) - 1) % q for e in range(q - 1)]


def first_witnesses(values, finite_fields):
    index = {n: i for i, n in enumerate(values)}
    steps = [[(i, index[n // p]) for i, n in reversed(list(enumerate(values)))
              if n % p == 0] for p in FACTORS]
    witnesses = {}
    hits = []
    for q, (_, powers) in finite_fields.items():
        squares = {i * i % q for i in range(q)}
        signs = bytearray(powers[n % (q - 1)] not in squares for n in values)
        for step in steps:
            for i, smaller in step:
                signs[i] ^= signs[smaller]
        before = len(witnesses)
        for i, n in enumerate(values):
            if n > 3078 and signs[i]:
                witnesses.setdefault(n, q)
        hits.append(len(witnesses) - before)
    assert tuple(hits) == EXPECTED_HITS
    return witnesses


def check_witness_directly(n, q, beta, powers):
    """Evaluate the actual normalized cyclotomic integer modulo q."""
    numerator_exponents, denominator_exponents = [n], []
    phi = n
    for p in FACTORS:
        if n % p == 0:
            phi = phi // p * (p - 1)
            add_num = [e // p for e in denominator_exponents]
            add_den = [e // p for e in numerator_exponents]
            numerator_exponents.extend(add_num)
            denominator_exponents.extend(add_den)
    numerator, denominator = 1, pow(beta, phi // 2, q)
    for e in numerator_exponents:
        numerator = numerator * powers[e % (q - 1)] % q
    for e in denominator_exponents:
        denominator = denominator * powers[e % (q - 1)] % q
    value = numerator * pow(denominator, -1, q) % q
    assert pow(value, (q - 1) // 2, q) == q - 1, (n, q)


def divisors_forced_in_d(ordered_lower_bounds, bits):
    # Any k primes assigned to j-sigma cost at least this initial product.
    product = 1
    for i, lower in enumerate(ordered_lower_bounds):
        product *= lower
        if product.bit_length() > bits:
            return len(ordered_lower_bounds) - i
    return 0


if __name__ == "__main__":
    assert prod(p**a for p, a in FACTORS.items()) == 2 * M
    assert pow(2, 36, 37**2) != 1
    assert next(k for k in range(1, 37) if pow(2, k, 37) == 1) == 36
    assert next(k for k in range(1, 37) if pow(3, k, 37) == 1) == 18
    values = divisors()
    eligible = [n for n in values if n > 3078]
    assert len(values) == 61440 and len(eligible) == 60661
    fields = {q: beta_and_powers(q) for q in WITNESSES}
    certificate = first_witnesses(values, fields)
    assert set(certificate) == set(eligible)
    for n, q in certificate.items():
        check_witness_directly(n, q, *fields[q])
    print("divisors and fully verified witnesses:", len(values), len(certificate))
    print("first-witness counts:", list(EXPECTED_HITS))
    print("prime threshold | available | forced at bit bounds", BIT_BOUNDS)
    for threshold in PRIME_THRESHOLDS:
        lower_bounds = [n - 1 for n in eligible if n - 1 >= threshold]
        print(threshold, len(lower_bounds),
              *(divisors_forced_in_d(lower_bounds, b) for b in BIT_BOUNDS))
    product = prod(n - 1 for n in eligible)
    assert product.bit_length() == 1707867
    print("binary length of full lower product:", product.bit_length())

