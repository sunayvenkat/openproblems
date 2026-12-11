"""Exact checks for Prime collisions across cube representations. Run with Python 3."""

from collections import defaultdict
from fractions import Fraction
from itertools import combinations, product
from math import gcd, lcm, prod


def rotation_modulus(first, second):
    common = gcd(*first, *second)
    a, b = (x // common for x in first)
    c, e = (x // common for x in second)
    value = gcd(a*a + a*c + c*c, b*b + b*e + e*e, a*b - c*e)
    return value // gcd(value, 3)


def cube_root(p, depth):
    """Hensel lift one nonidentity root of z*z+z+1 at a split prime."""
    root = next(z for z in range(2, p) if (z*z + z + 1) % p == 0)
    modulus = p
    for _ in range(1, depth):
        quotient = (root*root + root + 1) // modulus
        digit = -quotient * pow(2*root + 1, -1, p) % p
        root += digit * modulus
        modulus *= p
    return root


def orbit(pair, p, depth):
    modulus = p**depth
    root = cube_root(p, depth)
    a, b = pair
    return {((a * pow(root, j, modulus)) % modulus,
             (b * pow(root, (-j) % 3, modulus)) % modulus) for j in range(3)}


def check_rotation_moduli():
    fibers = defaultdict(list)
    for a in range(1, 321):
        for b in range(a, 321):
            fibers[a**3 + b**3].append((a, b))
    count = 0
    for rows in fibers.values():
        for first, other in combinations(rows, 2):
            for second in (other, other[::-1]):
                count += 1
                value = rotation_modulus(first, second)
                assert all(value % p for p in [2, 3, 5, 11, 17])
                common = gcd(*first, *second)
                a, b = (x // common for x in first)
                c, e = (x // common for x in second)
                for p, depth in product((7, 13, 19, 31, 37, 43, 73), (1, 2)):
                    modulus = p**depth
                    targets = orbit((a, b), p, depth) - {(a % modulus, b % modulus)}
                    assert (value % modulus == 0) == ((c % modulus, e % modulus) in targets)
    assert rotation_modulus((1, 12), (9, 10)) == 13
    assert rotation_modulus((64, 94), (1, 103)) == 73
    print(f"Checked the integer pair formula on {count} oriented pairs.")


def check_exact_example():
    pairs = [(1077082, 8616656), (4846869, 8078115), (7568328, 5920218)]
    n = 19 * 3231246**3
    assert all(a**3 + b**3 == n for a, b in pairs)
    assert {(a % 103, b % 103) for a, b in pairs} == orbit(pairs[0], 103, 1)
    defect = n - sum(prod(column) for column in zip(*pairs))
    minors = []
    for (a, b), (c, e) in zip(pairs, pairs[1:] + pairs[:1]):
        minors.append(a*e - b*c)
    x, y, z = (v // gcd(*minors) for v in minors)
    assert (x, y, z) == (-538541, -528447, 958358)
    result = Fraction(defect, n)
    assert result == 1 - Fraction(x**3 + y**3 + z**3, 3*x*y*z)
    assert result == Fraction(15 * 103**2, 538541) and result.numerator % 103**3
    print(f"Sharp example at n={n}. The reduced defect is {result}.")
    deeper = [(500991050, 11673091465), (5410703340, 11272298625),
              (9388076382, 9138939993)]
    deep_n = 1590713612040530832475982594625
    assert all(a**3 + b**3 == deep_n for a, b in deeper)
    assert {(a % 169, b % 169) for a, b in deeper} == orbit(deeper[0], 13, 2)
    deep_defect = deep_n - sum(prod(column) for column in zip(*deeper))
    deep_result = Fraction(deep_defect, deep_n)
    assert deep_result == Fraction(80 * 13**4, 10019821)
    assert deep_result.numerator % 13**5
    print(f"At depth two modulo 169 the reduced defect is {deep_result}.")


def fermat_add(p, q):
    """Add distinct, noninverse points on x^3+y^3=9 by a projective secant."""
    a, b, w = p
    c, e, v = q
    left = a*a*c + b*b*e - 9*w*w*v
    right = a*c*c + b*e*e - 9*w*v*v
    x, y, z = right*b - left*e, right*a - left*c, right*w - left*v
    assert z and x**3 + y**3 == 9*z**3
    common = gcd(x, y, z) * (1 if z > 0 else -1)
    return x // common, y // common, z // common


def reduction(point, modulus):
    a, b, w = point
    inverse = pow(w, -1, modulus)
    return a * inverse % modulus, b * inverse % modulus


def check_shared_triples():
    generator = (1, 2, 1)
    step, size = 7, 21
    indices = range(1, 1 + step*size, step)
    marks = [None, generator, (20, -17, 7)]
    for _ in range(3, indices[-1] + 1):
        marks.append(fermat_add(marks[-1], generator))
    multiplier = lcm(*(marks[k][2] for k in indices))
    # The primitive-divisor theorem excludes every index beyond the last one.
    full = [marks[k] for k in range(1, len(marks))
            if min(marks[k]) > 0 and multiplier % marks[k][2] == 0]
    data = []
    for p in (13, 31):
        assert multiplier % p
        assert 3 + sum((a**3 + b**3 - 9) % p == 0
                       for a, b in product(range(p), repeat=2)) == 21
        depth = 0
        while True:
            modulus = p**(depth + 1)
            new = reduction(marks[1 + step], modulus)
            targets = orbit((1, 2), p, depth + 1) - {(1, 2)}
            if new not in targets:
                break
            depth += 1
        assert depth > 0
        high = p**(2*depth + 1)
        data.append((p, depth, [reduction(point, high) for point in full]))
    collisions = exact = 0
    for indices3 in combinations(range(len(full)), 3):
        all_collide = all_exact = True
        for p, depth, values in data:
            triple = [values[t] for t in indices3]
            modulus = p**depth
            mod_rows = {(a % modulus, b % modulus) for a, b in triple}
            if mod_rows != orbit(triple[0], p, depth):
                all_collide = False
                break
            defect = 9 - sum(prod(column) for column in zip(*triple))
            assert defect % p**(2*depth) == 0
            all_exact &= defect % p**(2*depth + 1) != 0
        collisions += all_collide
        exact += all_collide and all_exact
    assert collisions and exact
    print(f"On the core 9, the full fiber has {len(full)} unordered positive pairs.")
    print(f"Of its triples, {collisions} cycle at both 13 and 31, "
          f"and {exact} attain exact doubled depth at both.")


if __name__ == "__main__":
    check_rotation_moduli()
    check_exact_example()
    check_shared_triples()
