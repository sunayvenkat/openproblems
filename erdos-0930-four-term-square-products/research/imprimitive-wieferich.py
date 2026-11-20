"""Small exact checks for exceptional Pell primes and the thirteen factors."""

from math import gcd, prod


def quadratic_power(a, b, d, n, mod=None):
    x, y = 1, 0
    while n:
        if n % 2:
            x, y = x*a + d*y*b, x*b + y*a
            if mod:
                x, y = x % mod, y % mod
        a, b = a*a + d*b*b, 2*a*b
        if mod:
            a, b = a % mod, b % mod
        n //= 2
    return x, y


def uv(n, mod=None):
    return quadratic_power(3, 1, 8, n, mod)


def chebyshev(h, t):
    a, b = 1, t
    for _ in range(h):
        a, b = b, 2*t*b - a
    return a


def finite_checks():
    known = (13, 31, 1546463)
    for p in known:
        n = p - (1 if p % 8 in (1, 7) else -1)
        value = uv(n, p**3)[1]
        assert value % p**2 == 0 and value // p**2 != 0
        print(f'p={p}, (V_(p-(2/p))/p^2) mod p = {value // p**2}')
    assert 3 * prod(known) < 2 * 10**9
    assert 5**49 > (2*10**9 * 50**2)**2
    checked = 0
    for j in range(2, 50):
        v = uv(j)[1]
        h = 2
        while chebyshev(h, 2) <= v:
            low, high = 2, v
            while low < high:
                mid = (low + high) // 2
                if chebyshev(h, mid) < v:
                    low = mid + 1
                else:
                    high = mid
            assert chebyshev(h, low) != v
            checked += 1
            h += 1
    print(f'{checked} index/root checks at 2 <= j < 50; no solution.')


def factor_side(degree, l):
    c, p = quadratic_power(1, 1, 2, l)
    u = uv(l)[0]
    u2 = uv(2*l)[0]
    if degree in (2, 4, 6):
        if l % 2:
            p_part, u_part = [p], [2*p-1, 2*p+1]
        else:
            c_half, p_half = quadratic_power(1, 1, 2, l//2)
            p_part, u_part = [c_half, p_half], [u]
    if degree == 2:
        return [c] + p_part, u_part
    if degree == 4:
        return [c] + p_part + u_part, [u2]
    plus = [2*u+1] if l % 2 else [2*c-1, 2*c+1]
    large = [2*u2-1] if not l % 2 else [8*p*p-4*p-1, 8*p*p+4*p-1]
    if degree == 6:
        return [c] + p_part + [2*u-1] + plus, u_part + large
    assert degree == 12
    return [c, p, u, 2*u-1] + plus + large, [u2, 4*u2*u2-3]


def remove_twos_and_threes(n):
    for prime in (2, 3):
        while n % prime == 0:
            n //= prime
    return n


def factor_checks():
    checked = 0
    low_count = 13
    for j in range(193, 1002, 2):
        if gcd(j, 6) != 1:
            continue
        sides = []
        for n in (j - 1, j + 1):
            degree = next(k for k in (12, 6, 4, 2) if n % k == 0)
            vpart, upart = factor_side(degree, n//degree)
            u, v = uv(n//2)
            assert v % prod(vpart) == u % prod(upart) == 0
            for quotient in (v // prod(vpart), u // prod(upart)):
                assert quotient > 0 and quotient & (quotient-1) == 0
            sides.append((vpart, upart))
        minus = sides[0][0] + sides[1][1]
        plus = sides[0][1] + sides[1][0]
        factors = minus + plus
        low_count = min(low_count, len(minus), len(plus))
        assert len(factors) == 13 and min(len(minus), len(plus)) >= 4
        v = uv(j)[1]
        assert (v-1) % prod(minus) == (v+1) % prod(plus) == 0
        for i, factor in enumerate(factors):
            assert (10*factor)**24 > 2*uv(j-1)[0]
            for other in factors[:i]:
                assert remove_twos_and_threes(gcd(factor, other)) == 1
        checked += 1
    print(f'{checked} thirteen-factor decompositions; minimum sign count {low_count}.')


if __name__ == '__main__':
    finite_checks()
    factor_checks()
