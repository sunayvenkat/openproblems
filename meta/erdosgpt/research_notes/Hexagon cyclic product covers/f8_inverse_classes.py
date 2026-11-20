"""Check overlapping poles after target inversion, exactly over F2(z)."""
from itertools import product
import json
from pathlib import Path

import sympy as S
from f8_quadratic_classes import Z, charts, red, solve_columns

z0,z1,z2=Z
adj=[z0**2+z1**2+z1*z2+z2**2,
     z0*z1+z2**2, z0*z2+z1**2+z2**2]
N=red(z0*adj[0]+z1*adj[2]+z2*adj[1])
sub=dict(zip(Z,adj))

def homogeneous(f,degree):
    return sum(c*S.prod(z**e for z,e in zip(Z,m))
               for m,c in S.Poly(f,*Z,modulus=2).terms() if sum(m)==degree)

def inverse_numerator(f):
    out=0
    for m,c in S.Poly(f,*Z,modulus=2).terms():
        out+=c*S.prod(z**e for z,e in zip(adj,m))*N**(4-sum(m))
    return red(out)

monomials=[S.prod(z**e for z,e in zip(Z,m))
           for m in product(range(6),repeat=3) if sum(m)<=5]
results=[]
for i,ch in enumerate(charts):
    b=ch['den']; quad=homogeneous(b,2); linear=homogeneous(b,1)
    ell=next(l for l in [z1,z2,z1+z2]
             if red(l.subs(sub,simultaneous=True)-quad)==0)
    bp=red(linear.subs(sub,simultaneous=True)+ell)
    assert red(quad.subs(sub,simultaneous=True)+N*linear.subs(sub,simultaneous=True)+N*bp)==0
    j=next((j for j,c in enumerate(charts) if c['den']==bp),None)
    if j is None: continue
    numerator=red(inverse_numerator(ch['num'])+charts[j]['num']*N*N)
    den=red(N*bp)
    lead=red(S.diff(bp,z0)); rest=red(bp.subs(z0,0))
    rn,rd=S.fraction(S.together(numerator.subs(z0,rest/lead)))
    rn,rd=red(rn),red(rd)
    residue_derivatives=[red(S.diff(rn,z)*rd+rn*S.diff(rd,z)) for z in (z1,z2)]
    # N^2 is a square unit at this divisor, so it does not change this test.
    assert any(t!=0 for t in residue_derivatives)
    boundary=[red(m*m+m*den) for m in monomials]
    selected=solve_columns([numerator]+boundary+[red(den*den)], [1]+[0]*(len(boundary)+1))
    result={'inverse_chart':i,'original_chart':j,'pole':str(bp),'relation_found':selected is not None,
            'combined_leading_residue_not_square':True}
    if selected is not None:
        g=red(sum(monomials[k-1] for k in selected if 1<=k<=len(boundary)))
        constant=int(len(boundary)+1 in selected)
        assert red(numerator+g*g+g*den+constant*den*den)==0
        result.update({'AS_numerator':str(g),'AS_denominator':str(den),'constant':constant})
    results.append(result)

out={'norm':str(N),'overlapping_poles':len(results),'relations':results}
Path(__file__).with_suffix('.json').write_text(json.dumps(out,indent=2)+'\n',encoding='utf-8')
print(json.dumps({'overlapping_poles':len(results),
                  'combined_nonsquare_residues':sum(r['combined_leading_residue_not_square'] for r in results),
                  'AS_relation_constants':[r.get('constant') for r in results]},indent=2))
