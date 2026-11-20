"""Exact identities for cyclic-product charts; no coverage search."""
import json
from pathlib import Path

import sympy as S

T, u, a, lam, x, y = S.symbols('T u a lam x y')
z0, z1, z2, m0, m1, m2 = S.symbols('z0 z1 z2 m0 m1 m2')
M = T**3 + m2*T**2 + m1*T + m0
z = z0 + z1*T + z2*T**2
A, B = z1/z2, z0/z2
K = z2*(B-m1-A**2+m2*A)
L = z2*(B*(m2-A)-m0)
F = u**3-A*u**2+(B-a*K)*u+a*L
res = S.rem(z*(T+y)-lam*(T+a*lam)*(T+x), M, T)
sub = {y: lam/z2-A+m2, x: A-a*lam+K/lam}
assert S.simplify(res.coeff(T, 2).subs(sub)) == 0
assert S.simplify(res.coeff(T, 1).subs(sub)) == 0
assert S.simplify(res.coeff(T, 0).subs(sub)-F.subs(u,a*lam)/a) == 0

def mod2(poly, *variables):
    return S.Poly(S.expand(poly), *variables, modulus=2).as_expr()

# R(t)^2 R(x)/R(y), where R(t)=theta+t, characteristic two.
U = z1+m2*(1+z2)
V = z0+m1*(1+z2)
qa = z1*z2
qb = U*z1+V*z2+z0
qc = U*V+m0*(1+z2)
char2_remainder = S.rem(z*(T+y)-(T**2+u)*(T+x), M, T)
char2_sub = {x: U+z2*y, u: V+z1*y}
for degree in (1,2):
    assert mod2(char2_remainder.coeff(T,degree).subs(char2_sub),
                z0,z1,z2,m0,m1,m2,y) == 0
assert mod2(char2_remainder.coeff(T,0).subs(char2_sub)
            -(qa*y*y+qb*y+qc), z0,z1,z2,m0,m1,m2,y) == 0

# Fixed M=T^3+T+1; valid over F_(2^m) exactly when 3 does not divide m.
v = S.symbols('v')
B1 = z2+z0
B2 = z1**2+z2**2+z2*z0
C1 = z1+z2
C2 = z1*(z2+z0)
special = {m2:0, m1:1, m0:1}
scaled = {z0:v*z0,z1:v*z1,z2:v*z2}
assert mod2(qb.subs(special).subs(scaled, simultaneous=True)
            -v*(v*B2+B1), z0,z1,z2,v) == 0
assert mod2(qc.subs(special).subs(scaled, simultaneous=True)
            -(v*v*C2+v*C1+1), z0,z1,z2,v) == 0
N0 = mod2(C2*B1**2+C1*B1*B2+B2**2, z0,z1,z2)

# Berlekamp invariant for a cubic t^3+A t^2+C t+D.
r,s,t = S.symbols('r s t')
aa,cc,dd = r+s+t, r*s+r*t+s*t, r*s*t
Q = aa*cc+dd
num = sum([r*s*(r+t)**2*(s+t)**2,
           r*t*(r+s)**2*(s+t)**2,
           s*t*(r+s)**2*(r+t)**2])
assert mod2(num-(aa**3*dd+aa*cc*dd+cc**3+dd**2),r,s,t) == 0
assert mod2(Q-(r+s)*(r+t)*(s+t),r,s,t) == 0

# At order four, the natural Frobenius exponent chart has a cubic stage.
z3, pp, ss, vv, yy, tau = S.symbols('z3 pp ss vv yy tau')
M4 = T**4+T+1
Z4 = z0+z1*T+z2*T*T+z3*T**3
N4 = (T*T+ss*T+pp)*(T*T+vv)
rem4 = S.rem(Z4*(T+yy)-N4, M4, T)
A4=z2+yy*z3; B4=z1+yy*z2
C4=z0+z3+yy*z1+1; D4=z3+yy*z0+1
for degree, expected in [(3,A4+ss),(2,B4+pp+vv),
                         (1,C4+ss*vv),(0,D4+pp*vv)]:
    assert mod2(rem4.coeff(T,degree)-expected,
                z0,z1,z2,z3,ss,pp,vv,yy)==0
E4=mod2(C4*C4+A4*B4*C4+A4*A4*D4,z0,z1,z2,z3,yy)
assert mod2(E4.subs({z0:1,z3:1,z2:0,z1:tau})-(yy**3+tau*yy+1),tau,yy)==0

out = {
    'proposed_cubic_verified': True,
    'characteristic_two_quadratic_verified': True,
    'quadratic_coefficients': list(map(str,(qa,qb,qc))),
    'scaled_trace_chart': {
        'B1':str(B1),'B2':str(B2),'C1':str(C1),'C2':str(C2),
        'N0':str(N0)
    },
    'berlekamp_cubic_invariant_verified':True,
    'order_four_Frobenius_cubic_stage_verified':True,
    'order_four_cubic':str(E4)
}
path = Path(__file__).with_suffix('.json')
path.write_text(json.dumps(out,indent=2)+'\n',encoding='utf-8')
print(json.dumps(out,indent=2))
