"""The63 repeated-line cubic charts collapse to21 identical polynomials."""
from collections import defaultdict
import json
from pathlib import Path

import sympy as S

Z=S.symbols('z0 z1 z2');z0,z1,z2=Z

def red(f):return S.Poly(S.expand(f),*Z,modulus=2).as_expr()

def mul(a,b):
    c=0
    for _ in range(3):
        if b&1:c^=a
        b>>=1;a<<=1
        if a&8:a^=11
    return c

def transform(h,k):
    v=[0,0,0]
    for j,z in enumerate(Z):
        a=mul(h,1<<j)
        for i in range(3):v[i]+=((a>>i)&1)*z
    for _ in range(k):v=[v[0],v[2],v[1]+v[2]]
    return list(map(red,v))

forms=[(z2,z1+1,z0+1),(z2,z0+z2+1,z0+z1+1),
       (z2,z0+z1+z2+1,z1+z2+1)]
groups=defaultdict(list)
for kind,co in enumerate(forms):
    for k in range(3):
        for h in range(1,8):
            sub=dict(zip(Z,transform(h,k)))
            abc=[red(c.subs(sub,simultaneous=True)) for c in co]
            matrix=S.Matrix([[S.diff(c,z) for z in Z] for c in abc])
            assert int(matrix.det())%2==1
            q=red(abc[0]*abc[1]+abc[2])
            groups[str(q)].append({'kind':kind,'frobenius':k,'H_multiplier':h,'abc':abc})
assert len(groups)==21 and all(len(g)==3 for g in groups.values())

adj=[z0*z0+z1*z1+z1*z2+z2*z2,z0*z1+z2*z2,z0*z2+z1*z1+z2*z2]
N=red(z0*adj[0]+z1*adj[2]+z2*adj[1]);pn=S.Poly(N,*Z,modulus=2)
results=[]
for q,charts in groups.items():
    assert all(ch['abc']==charts[0]['abc'] for ch in charts)
    p=S.Poly(S.sympify(q),*Z,modulus=2)
    inv=red(sum(c*S.prod(a**e for a,e in zip(adj,m))*N**(2-sum(m)) for m,c in p.terms()))
    ip=S.Poly(inv,*Z,modulus=2)
    assert ip.total_degree()==6 and ip.div(pn)[1]!=0
    results.append({'pole':q,'abc':list(map(str,charts[0]['abc'])),
                    'charts':[{k:v for k,v in ch.items() if k!='abc'} for ch in charts],
                    'inverse_pole':str(inv),'inverse_pole_degree':6,'inverse_has_norm_factor':False})
out={'chart_count':63,'distinct_cubic_polynomials':21,'groups':results}
Path(__file__).with_suffix('.json').write_text(json.dumps(out,indent=2)+'\n',encoding='utf-8')
print(json.dumps({'chart_count':63,'distinct_cubic_polynomials':21,
                  'inverse_poles':21,'inverse_pole_degree':6}))
