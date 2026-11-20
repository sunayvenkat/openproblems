"""Exact identities for the three-curve inverse charts; no finite-field scan."""

import json
from pathlib import Path
import sympy as s


HERE = Path(__file__).resolve().parent
t, x, y, z, lam = s.symbols('t x y z lam')
mu = (1+3*lam**2)/4
inverse_equation = s.expand((x-t)**4+3*(y-lam*t**2)**2
                            -4*(x-t)*(z-mu*t**3))
expected = (3*(lam**2-1)*x*t**3+6*(x*x-lam*y)*t**2
            +4*(z-x**3)*t+x**4-4*x*z+3*y*y)
assert s.expand(inverse_equation-expected) == 0

f2 = s.expand(inverse_equation.subs(lam, 2))
disc2 = s.factor(s.discriminant(f2, t))
disc2_primitive = s.Poly(disc2, x, y, z).primitive()[1].as_expr()
squarefree_check = s.gcd(disc2_primitive, s.diff(disc2_primitive, z))
assert squarefree_check == 1
assert s.Poly(disc2, x, y, z).total_degree() == 10
assert s.Poly(disc2, z).degree() == 3

# Removing the unique signed-pair pole is a genuine generic cubic map.
pole_value = s.factor(f2.subs(t, x))
assert s.expand(pole_value-3*(2*x*x-y)**2) == 0

b, c, d, e, f = s.symbols('b c d e f')
triangular = s.Poly(s.expand((x-t)**4+3*(y-b*t-c*t*t)**2
                            -4*(x-t)*(z-d*t-e*t*t-f*t**3)), t)
quartic_coefficient = triangular.coeff_monomial(t**4)
cubic_coefficient = triangular.coeff_monomial(t**3)
assert s.expand(quartic_coefficient-(1+3*c*c-4*f)) == 0
assert s.expand(cubic_coefficient-((4*f-4)*x+6*b*c-4*e)) == 0
quadratic = s.expand(triangular.as_expr().subs({f: 1, e: 3*b*c/2}))
for sign in (-1, 1):
    qpoly = s.expand(quadratic.subs(c, sign))
    assert s.Poly(qpoly, t).degree() == 2
    qdisc = s.factor(s.discriminant(qpoly, t))
    assert s.Poly(qdisc, x, y, z).total_degree() <= 6

result = dict(
    cubic_chart=str(expected), lambda_two_chart=str(f2),
    lambda_two_discriminant=str(disc2),
    lambda_two_discriminant_total_degree=10,
    lambda_two_discriminant_degree_in_z=3,
    gcd_discriminant_with_z_derivative=str(squarefree_check),
    signed_pair_pole_value=str(pole_value),
    triangular_quartic_coefficient=str(quartic_coefficient),
    triangular_cubic_coefficient=str(cubic_coefficient),
    scope='Symbolic inverse-chart and square-class obstruction only; no coverage theorem.'
)
(HERE/'higher_curve_symbolic.json').write_text(json.dumps(result, indent=2)+'\n')
print(json.dumps(result))
