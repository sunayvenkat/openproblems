"""Small exact identity checks; these cases prove no uniform covering theorem."""
from collections import Counter, defaultdict
from itertools import product
import json
from math import factorial
from pathlib import Path


class Field:
    def __init__(self, p, modulus):
        self.p, self.modulus = p, modulus
        self.n, self.order = len(modulus) - 1, p ** (len(modulus) - 1)
        self.digits = [self.decode(a) for a in range(self.order)]

    def decode(self, a):
        out = []
        for _ in range(self.n):
            out.append(a % self.p)
            a //= self.p
        return out

    def encode(self, digits):
        return sum((a % self.p) * self.p ** i for i, a in enumerate(digits))

    def add(self, a, b):
        if self.p == 2:
            return a ^ b
        return self.encode([x + y for x, y in zip(self.digits[a], self.digits[b])])

    def neg(self, a):
        return a if self.p == 2 else self.encode([-x for x in self.digits[a]])

    def mul(self, a, b):
        if self.p == 2:
            out, reduction = 0, self.encode(self.modulus[:-1])
            while b:
                if b & 1:
                    out ^= a
                b >>= 1
                a <<= 1
                if a & self.order:
                    a ^= self.order | reduction
            return out
        out = [0] * (2 * self.n - 1)
        for i, x in enumerate(self.digits[a]):
            for j, y in enumerate(self.digits[b]):
                out[i + j] = (out[i + j] + x * y) % self.p
        for degree in range(2 * self.n - 2, self.n - 1, -1):
            for i, coefficient in enumerate(self.modulus[:-1]):
                out[degree - self.n + i] -= out[degree] * coefficient
        return self.encode(out[:self.n])

    def power(self, a, exponent):
        out = 1
        while exponent:
            if exponent & 1:
                out = self.mul(out, a)
            a = self.mul(a, a)
            exponent >>= 1
        return out

    def inverse(self, a):
        assert a
        return self.power(a, self.order - 2)

    def poly_mul(self, a, b):
        out = [0] * (len(a) + len(b) - 1)
        for i, x in enumerate(a):
            for j, y in enumerate(b):
                out[i + j] = self.add(out[i + j], self.mul(x, y))
        return out

    def evaluate(self, coefficients, x):
        out = 0
        for coefficient in reversed(coefficients):
            out = self.add(self.mul(out, x), coefficient)
        return out


def check(p, m, r, modulus):
    field, q = Field(p, modulus), p ** m
    assert field.order == q ** r
    assert all(field.power(a, field.order - 1) == 1 for a in range(1, field.order))
    base = [a for a in range(field.order) if field.power(a, q) == a]
    assert len(base) == q
    nonzero = base[1:]
    theta = next(a for a in range(1, field.order)
                 if all(field.power(a, q ** j) != a for j in range(1, r)))
    minimal, conjugate = [1], theta
    for _ in range(r):
        minimal = field.poly_mul(minimal, [field.neg(conjugate), 1])
        conjugate = field.power(conjugate, q)
    assert minimal[-1] == 1 and minimal[0] and all(a in base for a in minimal)
    coordinates = {field.evaluate(coefficients, theta): coefficients
                   for coefficients in product(base, repeat=r)}
    assert len(coordinates) == field.order
    summaries = {}
    for kind in ('positive', 'inverse'):
        curve = {lam: (field.mul(lam, field.add(theta, lam)) if kind == 'positive'
                       else field.mul(lam, field.inverse(field.add(theta, lam))))
                 for lam in nonzero}
        assert len(set(curve.values())) == q - 1 and 0 not in curve.values()
        counts, observed_products = Counter(), defaultdict(set)
        for parameters in product(nonzero, repeat=r):
            target, parameter_product, polynomial = 1, 1, [1]
            for lam in parameters:
                target = field.mul(target, curve[lam])
                parameter_product = field.mul(parameter_product, lam)
                polynomial = field.poly_mul(polynomial, [lam, 1])
            counts[target] += 1
            observed_products[target].add(parameter_product)
            coefficients = coordinates[target if kind == 'positive' else field.inverse(target)]
            for i in range(r + 1):
                z_i = coefficients[i] if i < r else 0
                if kind == 'positive':
                    assert field.mul(parameter_product, polynomial[i]) == field.add(
                        z_i, field.mul(parameter_product, minimal[i]))
                else:
                    assert polynomial[i] == field.add(minimal[i], field.mul(parameter_product, z_i))
        bound = (2 if kind == 'positive' else 1) * factorial(r)
        assert max(counts.values()) <= bound
        energy = sum(value * value for value in counts.values())
        assert energy <= bound * (q - 1) ** r
        for target, values in observed_products.items():
            z_0 = coordinates[target if kind == 'positive' else field.inverse(target)][0]
            if kind == 'positive':
                admissible = {x for x in nonzero if field.mul(x, x) ==
                              field.add(field.mul(minimal[0], x), z_0)}
                assert values <= admissible and len(admissible) <= 2
            else:
                assert z_0 != 1
                assert values == {field.mul(minimal[0], field.inverse(field.add(1, field.neg(z_0))))}
        summaries[kind] = dict(covered=len(counts), maximum=max(counts.values()), energy=energy)
        if kind == 'positive':
            for a in nonzero:
                assert {field.mul(lam, field.add(theta, field.mul(a, lam))) for lam in nonzero} == {
                    field.mul(field.inverse(a), value) for value in curve.values()}
            positive_curve = set(curve.values())
    if p == 2 and q >= 4:
        u = next(a for a in base if a not in (0, 1))
        scalars = {1, field.inverse(u), field.inverse(field.add(1, u))}

        def trace(x):
            out = 0
            for _ in range(m):
                out, x = field.add(out, x), field.mul(x, x)
            assert out in (0, 1)
            return out

        denominator = field.mul(minimal[0], minimal[0])
        for coefficient in base:
            assert any(trace(field.mul(coefficient, field.inverse(field.mul(d, denominator)))) == 0
                       for d in scalars)
        enlarged = {field.mul(d, value) for d in scalars for value in positive_curve}
        counts = Counter()
        for parameters in product(enlarged, repeat=r):
            value = 1
            for parameter in parameters:
                value = field.mul(value, parameter)
            counts[value] += 1
        summaries['three_scalar_trace_family'] = dict(size=len(enlarged), covered=len(counts),
                                                     missing=field.order - 1 - len(counts))
    if p == 2 and r == 3:
        depressed_theta = field.add(theta, minimal[2])
        depressed = [field.add(minimal[0], field.mul(minimal[1], minimal[2])),
                     field.add(minimal[1], field.mul(minimal[2], minimal[2])), 0, 1]
        assert field.evaluate(depressed, depressed_theta) == 0
        chart_coordinates = {field.evaluate(coefficients, depressed_theta): coefficients
                             for coefficients in product(base, repeat=3)}
        actual = Counter()
        for x, y, z in product(nonzero, base, base):
            target = field.mul(x, field.add(depressed_theta, x))
            for parameter in (y, z):
                target = field.mul(target, field.add(depressed_theta, parameter))
            actual[target] += 1
        predicted, feasible = Counter(), 0
        for target in range(1, field.order):
            z0, z1, z2 = chart_coordinates[target]
            for x in nonzero:
                quartic = [z0, field.add(depressed[0], z1), field.add(depressed[1], z2), 0, 1]
                if field.evaluate(quartic, x):
                    continue
                feasible += 1
                inverse_x = field.inverse(x)
                pair_sum = field.add(x, field.mul(z2, inverse_x))
                pair_product = field.add(field.add(depressed[1], field.mul(x, x)),
                                         field.add(z2, field.mul(z1, inverse_x)))
                for y in base:
                    if field.mul(y, field.add(pair_sum, y)) == pair_product:
                        predicted[target] += 1
        assert predicted == actual
        summaries['one_positive_two_lines'] = dict(covered=len(actual),
                                                  feasible_quartic_pairs=feasible,
                                                  maximum=max(actual.values()))
        cubes = {field.power(a, 3) for a in nonzero}
        if len(cubes) < q - 1:
            constant = next(a for a in nonzero if a not in cubes)
            radical = next(a for a in range(1, field.order) if field.power(a, 3) == constant)
            omega = next(a for a in nonzero if a != 1 and field.power(a, 3) == 1)
            image = set()
            for u in nonzero:
                value = u
                for parameter in (u, field.mul(u, omega), field.mul(u, field.mul(omega, omega))):
                    value = field.mul(value, field.add(radical, parameter))
                assert value == field.add(field.power(u, 4), field.mul(constant, u))
                image.add(value)
            assert image == set(nonzero)
            summaries['binomial_base_field_slice'] = dict(covered=len(image))
    return dict(p=p, m=m, q=q, r=r, theta=theta, minimal=minimal, results=summaries)


cases = [(2, 1, 3, [1, 1, 0, 1]), (3, 1, 2, [1, 0, 1]),
         (5, 1, 3, [2, 3, 0, 1]), (2, 2, 3, [1, 1, 0, 0, 0, 0, 1]),
         (2, 3, 3, [1, 0, 0, 0, 1, 0, 0, 0, 0, 1])]
output = dict(scope='Five fixed small identity checks, including characteristic two; no asymptotic search.',
              cases=[check(*case) for case in cases])
Path(__file__).with_name('torus_energy_checks.json').write_text(json.dumps(output, indent=2) + '\n')
print(json.dumps(output))
