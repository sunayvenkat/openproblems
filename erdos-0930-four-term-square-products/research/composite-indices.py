"""Check the finite composite-index range from the integral-trace bound."""

from math import isqrt

from search_four_blocks import chebyshev, integer_root, modular_chebyshev, small_primes


def check_pair(p, q, limit, squares):
    exponent = p * q
    tables = {}
    survivors = 0
    hits = []
    for start in range(3, limit + 1, 100_000):
        live = range(start, min(start + 100_000, limit + 1), 2)
        for modulus, residues in squares.items():
            if not live:
                break
            if modulus not in tables and len(live) < modulus:
                live = [s for s in live if (4 * modular_chebyshev(s, exponent, modulus) + 5) % modulus in residues]
                continue
            if modulus not in tables:
                tables[modulus] = [(4 * modular_chebyshev(s, exponent, modulus) + 5) % modulus in residues
                                   for s in range(modulus)]
            allowed = tables[modulus]
            live = [s for s in live if allowed[s % modulus]]
        survivors += len(live)
        for s in live:
            value = 4 * chebyshev(s, exponent) + 5
            if isqrt(value) ** 2 == value:
                hits.append(s)
    return survivors, hits


def main():
    # 3^p/p^16 increases for p >= 19. An odd base exceeds one, hence is >= 3.
    assert 3 * 19**16 > 20**16 and 3**337 > 10**120 * 337**16
    moduli = [9, 25] + small_primes(7, 251)
    squares = {m: {x * x % m for x in range(m)} for m in moduli}
    exponent_primes = small_primes(19, 336)
    pairs = bases = survivors = largest = 0
    for index, p in enumerate(exponent_primes):
        bound = 10**120 * p**16
        for q in exponent_primes[index:]:
            limit = integer_root(bound - 1, q)
            assert limit**q < bound <= (limit + 1)**q
            if limit < 3:
                break
            count, hits = check_pair(p, q, limit, squares)
            assert not hits, (p, q, hits)
            pairs += 1
            bases += (limit - 1) // 2
            survivors += count
            largest = max(largest, limit)
    print(f"Prime pairs {pairs}, odd bases counted with multiplicity {bases:,}, "
          f"largest base bound {largest:,}, final square tests {survivors}, square hits 0.")


if __name__ == "__main__":
    main()
