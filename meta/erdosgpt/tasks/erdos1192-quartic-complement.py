"""Check a rational complement to a cubic-moment chart, not an additive basis."""

import json
from itertools import permutations
from pathlib import Path

import sympy as s


d, h, x, y, z = s.symbols('d h x y z')
third_parameter = (d-x)/3
second_parameter = (y-2*d*d/3-2*d*x/3+x*x/3)/(2*x)
first_parameter = second_parameter+d
last_parameter = second_parameter+third_parameter
assert s.simplify(first_parameter+2*second_parameter-3*last_parameter-x) == 0
assert s.simplify(first_parameter**2+2*second_parameter**2-3*last_parameter**2-y) == 0
F = -12*d**4+8*x*d**3+12*x*x*d*d+x**4-36*x*z+27*y*y
assert s.simplify(36*x*(first_parameter**3+2*second_parameter**3
                       -3*last_parameter**3-z)-F) == 0
assert s.expand(s.diff(F, d)+24*d*(d-x)*(2*d+x)) == 0
discriminant = s.factor(s.discriminant(F, d))
expected = -8957952*(x**4-36*x*z+27*y*y)*(x**4-16*x*z+12*y*y)*(x**4-4*x*z+3*y*y)
assert s.expand(discriminant-expected) == 0

root_sum = 2*x/3
pair_sum = root_sum/2+h
pair_product_sum = h*h-5*root_sum**2/2
first_product = pair_product_sum*(2*h+root_sum)/(4*h)
second_product = pair_product_sum*(2*h-root_sum)/(4*h)
factorization = s.expand((d*d-pair_sum*d+first_product)
                        *(d*d-(root_sum-pair_sum)*d+second_product))
constant = s.factor(-12*first_product*second_product)
assert s.simplify(factorization-(d**4-2*x*d**3/3-x*x*d*d-constant/12)) == 0
assert s.simplify(constant+3*(h*h-10*x*x/9)**2*(h*h-x*x/9)/(h*h)) == 0
assert s.simplify(first_product.subs(h, -h)-second_product) == 0

checks = []
for p in [7, 11, 13, 17, 19, 23, 29, 31, 37, 41, 43, 47, 53, 59, 61, 67, 71, 73, 79, 83, 89, 97]:
    squares = {a*a % p for a in range(p)}
    nu = next(a for a in range(1, p) if a not in squares)
    ninth = pow(9, -1, p)
    polynomial_image = {(12*a**4-8*a**3-12*a*a) % p for a in range(p)}
    rational_image = set()
    for a in range(1, p):
        h_squared = nu*a*a % p
        value = -3*(h_squared-10*ninth)**2*(h_squared-ninth)*pow(h_squared, -1, p)
        rational_image.add(value % p)
    assert polynomial_image | rational_image == set(range(p))
    checks.append(dict(p=p, nonsquare=nu, polynomial_image=len(polynomial_image),
                       rational_image=len(rational_image), union=p))

# A rootless quartic has type (4) or (2,2); both exchange complementary pairs.
pairing_checks = 0
for sigma in permutations(range(4)):
    if any(sigma[i] == i for i in range(4)):
        continue
    assert any({sigma[i], sigma[j]} == set(range(4))-{i, j}
               for i in range(4) for j in range(i+1, 4))
    pairing_checks += 1
assert pairing_checks == 9

result = dict(
    scope='Exact auxiliary covering identity only; the rational chart has no certified separated three-summand realization or energy bound.',
    quartic=str(F), quartic_discriminant=str(discriminant),
    complementary_constant=str(constant),
    prime_checks=checks, derangement_checks=pairing_checks,
    full_solution=False, independently_reviewed=False,
)
Path(__file__).with_suffix('.json').write_text(json.dumps(result, indent=2)+'\n')
print(json.dumps(dict(primes_checked=len(checks), targets_checked=sum(c['p'] for c in checks),
                     derangements_checked=pairing_checks, full_solution=False)))
