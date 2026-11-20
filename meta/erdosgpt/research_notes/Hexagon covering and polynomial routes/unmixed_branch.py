"""Exact irreducibility certificate for the new sextic branch divisor."""
from itertools import product
import json
from pathlib import Path

import sympy as S

folder=Path(__file__).parent
source=json.loads((folder/'unmixed_symbolic.json').read_text(encoding='utf-8'))
z0,z1,z2,t=S.symbols('z0 z1 z2 t'); Z=(z0,z1,z2)
D=S.Poly(S.sympify(source['primitive_sqrt_discriminant']),*Z,modulus=2)
assert D.total_degree()==6 and D.eval(dict(zip(Z,(1,0,0))))==0
assert [int(S.diff(D.as_expr(),z).subs(dict(zip(Z,(1,0,0)))))%2 for z in Z]==[1,0,0]
zeros=[v for v in product((0,1),repeat=3) if int(D.as_expr().subs(dict(zip(Z,v))))%2==0]
assert zeros==[(1,0,0)]
K=S.Poly(D.as_expr().subs({z0:t,z1:t**7,z2:t**49}),t,modulus=2)
factorization=S.factor_list(K,modulus=2)[1]

def bits(p):
    return sum((int(c)%2)<<m[0] for m,c in p.terms())

def multiply(a,b):
    out=0
    while b:
        if b&1: out^=a
        a<<=1; b>>=1
    return out

def remainder(a,b):
    while a and a.bit_length()>=b.bit_length(): a^=b<<(a.bit_length()-b.bit_length())
    return a

def gcd(a,b):
    while b: a,b=b,remainder(a,b)
    return a

def primes(n):
    out=[]; d=2
    while d*d<=n:
        if n%d==0:
            out.append(d)
            while n%d==0:n//=d
        d+=1
    if n>1:out.append(n)
    return out

def irreducible(a):
    n=a.bit_length()-1
    powers=[2]
    for _ in range(n): powers.append(remainder(multiply(powers[-1],powers[-1]),a))
    return powers[n]==2 and all(gcd(powers[n//p]^2,a)==1 for p in primes(n))

factors=[]; reconstructed=1
for f,e in factorization:
    b=bits(f); assert e==1 and irreducible(b)
    reconstructed=multiply(reconstructed,b); factors.append(b)
assert reconstructed==bits(K)

small_degree_candidates=[]
for mask in range(1,(1<<len(factors))-1):
    candidate=1
    for i,f in enumerate(factors):
        if (mask>>i)&1:candidate=multiply(candidate,f)
    expr=0; admissible=True
    for i in range(candidate.bit_length()):
        if not (candidate>>i)&1:continue
        e=(i%7,(i//7)%7,i//49)
        if sum(e)>3:
            admissible=False; break
        expr+=S.prod(z**v for z,v in zip(Z,e))
    if not admissible:continue
    cp=S.Poly(expr,*Z,modulus=2)
    quotient,r=D.div(cp)
    assert r!=0
    small_degree_candidates.append({'factor_mask':mask,'candidate':str(expr)})

F=S.Poly(S.sympify(source['all_distinct_sextic']).subs({z0:1,z1:0,z2:0}),t,modulus=2)
expected=S.Poly(t*(t+1)**2*(t**3+t*t+1),t,modulus=2)
assert F==expected
x,y=S.symbols('x y')
variables=(x,y,t)
coordinate_map=[S.sympify(c) for c in source['maps']['124']]
J=S.Poly(S.Matrix([[S.diff(p,v) for v in variables] for p in coordinate_map]).det(),
         *variables,modulus=2)
boundary=[]
for v in variables:
    assert J.degree(v)==2
    assert J.gcd(S.Poly(v**3+v+1,*variables,modulus=2)).total_degree()==0
    boundary.append({'parameter':str(v),'degree':2,'leading_coefficient':str(S.Poly(J.as_expr(),v).LC()),
                     'gcd_with_minimal_polynomial':1})
full_sextic=S.sympify(source['all_distinct_sextic'])
assert int(S.diff(full_sextic,z0).subs({t:1,z0:1,z1:0,z2:0}))%2==1
adj=[z0*z0+z1*z1+z1*z2+z2*z2,z0*z1+z2*z2,z0*z2+z1*z1+z2*z2]
N=z0**3+z0*z1*z1+z0*z1*z2+z0*z2*z2+z1**3+z1*z2*z2+z2**3
inv=S.Poly(sum(c*S.prod(a**e for a,e in zip(adj,m))*N**(6-sum(m))
                for m,c in D.terms()),*Z,modulus=2)
assert inv.total_degree()==18 and inv.div(S.Poly(N,*Z,modulus=2))[1]!=0
out={'D':str(D.as_expr()),'total_degree':6,'smooth_F2_point':[1,0,0],
     'all_F2_zeros':zeros,
     'gradient':[1,0,0],'kronecker_base':7,'kronecker_degree':K.degree(),
     'kronecker_irreducible_factors_hex':[hex(f) for f in factors],
     'factor_degrees':[f.bit_length()-1 for f in factors],
     'subsets_checked':(1<<len(factors))-2,'small_degree_candidates_rejected':small_degree_candidates,
     'F2_irreducible':True,'absolutely_irreducible_by_smooth_point':True,
     'Jacobian':str(J.as_expr()),'Jacobian_boundary_checks':boundary,
     'target_z0_derivative_at_double_root':1,
     'inverse_branch_polynomial':str(inv.as_expr()),'inverse_branch_degree':18,
     'inverse_branch_has_norm_factor':False,
     'single_double_root_specialization':str(expected.as_expr())}
Path(__file__).with_suffix('.json').write_text(json.dumps(out,indent=2)+'\n',encoding='utf-8')
print(json.dumps({k:v for k,v in out.items() if k not in ['D','kronecker_irreducible_factors_hex']},indent=2))
