"""Exact unmixed order-three line products, over F2; no field coverage scan."""
import json
from pathlib import Path

import sympy as S

T,x,y,t,z0,z1,z2=S.symbols('T x y t z0 z1 z2')
Z=(z0,z1,z2)

def red(f,*variables):
    return S.Poly(S.expand(f),*variables,modulus=2).as_expr()

M=T**3+T+1
maps={}
for name,cs in [('111',[T,T,T]),('112',[T,T,T*T]),
                ('114',[T,T,T*T+T]),('124',[T,T*T,T*T+T])]:
    f=S.rem(S.prod(c+a for c,a in zip(cs,[x,y,t])),M,T)
    f=red(f,T,x,y,t)
    maps[name]=[S.Poly(f,T).coeff_monomial(T**i) for i in range(3)]

F111=t**3+z2*t*t+(z1+1)*t+z0+1
F112=t**3+z2*t*t+(z0+z2+1)*t+z0+z1+1
F114=t**3+z2*t*t+(z0+z1+z2+1)*t+z1+z2+1
for name,F in [('111',F111),('112',F112),('114',F114)]:
    assert red(F.subs(dict(zip(Z,maps[name])),simultaneous=True),t,x,y)==0

D=t**3+t+1
P=z0+t*z2+t*t*(z1+z2)
X=(z1+z2)*D+t*P
Y=(1+z1+z2)*D+(t+1)*P
R=(z2+t*(z1+z2)+1)*D+(t*t+1)*P
F124=red(X*Y+R*D,t,*Z)
assert S.degree(F124,t)==6
assert red(F124.subs(dict(zip(Z,maps['124'])),simultaneous=True),t,x,y)==0
# Replacing xy by R/M verifies sufficiency of the rational inverse, not
# merely the necessary sextic identity.
for e in [z0*D+t*R+t*D+X+Y+D,
          z1*D+(t+1)*Y+t*D+R,
          z2*D+(t+1)*X+Y+R]:
    assert red(e,t,*Z)==0

ring=S.GF(2).poly_ring(*Z)
p=S.Poly(F124,t,domain=ring)
resultant=p.resultant(p.diff()).as_expr()
resultant=red(resultant,*Z)
assert all(all(e%2==0 for e in m) for m,c in S.Poly(resultant,*Z).terms())
sqrt_disc=sum(c*S.prod(z**(e//2) for z,e in zip(Z,m))
              for m,c in S.Poly(resultant,*Z).terms())
N=z0**3+z0*z1*z1+z0*z1*z2+z0*z2*z2+z1**3+z1*z2*z2+z2**3
assert red(p.resultant(S.Poly(D,t,domain=ring)).as_expr()+N*N,*Z)==0
disc_primitive=S.Poly(sqrt_disc,*Z,modulus=2)
pn=S.Poly(N,*Z,modulus=2); order=0
while True:
    quotient,remainder=disc_primitive.div(pn)
    if remainder: break
    disc_primitive=quotient; order+=1

out={'maps':{k:list(map(str,v)) for k,v in maps.items()},
     'cubic_stages':{'111':str(F111),'112':str(F112),'114':str(F114)},
     'all_distinct_sextic':str(F124),
     'rational_inverse_sufficiency_identities_verified':True,
     'sextic_sqrt_discriminant':str(sqrt_disc),
     'norm_factor_order_in_sqrt_discriminant':order,
     'sextic_parameter_denominator_resultant_is_norm_squared':True,
     'primitive_sqrt_discriminant':str(disc_primitive.as_expr())}
Path(__file__).with_suffix('.json').write_text(json.dumps(out,indent=2)+'\n',encoding='utf-8')
print(json.dumps(out,indent=2),flush=True)
