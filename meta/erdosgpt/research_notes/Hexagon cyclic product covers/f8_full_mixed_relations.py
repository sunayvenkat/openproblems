"""Bounded exact AS-complement check for 252 H-translated mixed charts."""
from collections import defaultdict
from itertools import product
import json
from pathlib import Path

import sympy as S
from f8_quadratic_classes import Z, red, solve_columns

folder=Path(__file__).parent
data=json.loads((folder/'f8_translate_relations.json').read_text(encoding='utf-8'))
translated=[{**c,'num':S.sympify(c['num']),'den':S.sympify(c['den'])}
            for c in data['translated_charts']]
z0,z1,z2=Z
adj=[z0**2+z1**2+z1*z2+z2**2,z0*z1+z2**2,z0*z2+z1**2+z2**2]
N=red(z0*adj[0]+z1*adj[2]+z2*adj[1])
sub=dict(zip(Z,adj))

def homogeneous(f,degree):
    return sum(c*S.prod(z**e for z,e in zip(Z,m))
               for m,c in S.Poly(f,*Z,modulus=2).terms() if sum(m)==degree)

def inverse_numerator(f):
    return red(sum(c*S.prod(z**e for z,e in zip(adj,m))*N**(4-sum(m))
                   for m,c in S.Poly(f,*Z,modulus=2).terms()))

linear=[a*z0+b*z1+c*z2 for a,b,c in product((0,1),repeat=3) if a or b or c]
charts=[]
for i,ch in enumerate(translated):
    charts.append({'base':i,'inverted':False,'num':red(ch['num']*N*N),'pole':ch['den']})
    quad=homogeneous(ch['den'],2); lin=homogeneous(ch['den'],1)
    ell=next(l for l in linear if red(l.subs(sub,simultaneous=True)-quad)==0)
    bp=red(lin.subs(sub,simultaneous=True)+ell)
    assert red(quad.subs(sub,simultaneous=True)+N*lin.subs(sub,simultaneous=True)+N*bp)==0
    charts.append({'base':i,'inverted':True,'num':inverse_numerator(ch['num']),'pole':bp})

groups=defaultdict(list)
for i,ch in enumerate(charts): groups[str(ch['pole'])].append(i)
monomials=[S.prod(z**e for z,e in zip(Z,m))
           for m in product(range(6),repeat=3) if sum(m)<=5]
results=[]
for ds,indices in groups.items():
    den=red(N*charts[indices[0]]['pole'])
    boundary=[red(m*m+m*den) for m in monomials]
    cols=[charts[i]['num'] for i in indices]+boundary+[red(den*den)]
    result={'pole':ds,'charts':indices,'relations':[]}
    for parity in (0,1):
        selected=solve_columns(cols,[1]*len(indices)+[0]*len(boundary)+[parity])
        if selected is None: continue
        ids=[indices[k] for k in selected if k<len(indices)]
        g=red(sum(monomials[k-len(indices)] for k in selected
                  if len(indices)<=k<len(indices)+len(boundary)))
        c=int(len(cols)-1 in selected)
        combined=red(sum(charts[i]['num'] for i in ids))
        assert red(combined+g*g+g*den+c*den*den)==0
        assert (len(ids)+parity*c)%2==1
        result['relations'].append({'m_parity':parity,'charts':ids,
                                    'AS_numerator':str(g),'AS_denominator':str(den),
                                    'constant':c})
    results.append(result)

out={'charts':[{'base':c['base'],'inverted':c['inverted'],'pole':str(c['pole'])} for c in charts],
     'pole_groups':results}
Path(__file__).with_suffix('.json').write_text(json.dumps(out,indent=2)+'\n',encoding='utf-8')
print(json.dumps({'mixed_charts':len(charts),'distinct_poles':len(groups),
                  'complementary_relations':sum(len(g['relations']) for g in results)},indent=2))
