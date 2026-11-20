"""Test F8-unit translates for exact complementary AS relations."""
from collections import defaultdict
import json
from pathlib import Path

import sympy as S
from f8_quadratic_classes import Z, charts, red, mul, bits, solve_columns

translated=[]
for h in range(1,8):
    hz=[0,0,0]
    for j,z in enumerate(Z):
        v=bits(mul(h,1<<j))
        hz=[x+z*c for x,c in zip(hz,v)]
    sub=dict(zip(Z,hz))
    for i,ch in enumerate(charts):
        translated.append({'multiplier':h,'base_chart':i,
                           'num':red(ch['num'].subs(sub,simultaneous=True)),
                           'den':red(ch['den'].subs(sub,simultaneous=True))})

groups=defaultdict(list)
for i,ch in enumerate(translated): groups[str(ch['den'])].append(i)
monomials=[S.prod(Z[i]**e[i] for i in range(3))
           for e in [(0,0,0),(1,0,0),(0,1,0),(0,0,1),
                     (2,0,0),(0,2,0),(0,0,2),(1,1,0),(1,0,1),(0,1,1)]]
results=[]
for ds,indices in groups.items():
    den=translated[indices[0]]['den']
    boundary=[red(m*m+m*den) for m in monomials]
    cols=[translated[i]['num'] for i in indices]+boundary+[red(den*den)]
    result={'den':ds,'chart_indices':indices,'relations':[]}
    # Pull each shared pole back by the first F8 multiplier.  Its base
    # equation is linear in z0, which supplies explicit residue coordinates.
    first=translated[indices[0]]
    hi=next(k for k in range(1,8) if mul(k,first['multiplier'])==1)
    hz=[0,0,0]
    for j,z in enumerate(Z):
        hz=[x+z*c for x,c in zip(hz,bits(mul(hi,1<<j)))]
    pullback=dict(zip(Z,hz))
    base_den=red(den.subs(pullback,simultaneous=True))
    base_nums=[red(translated[i]['num'].subs(pullback,simultaneous=True)) for i in indices]
    z0,z1,z2=Z
    lead=red(S.diff(base_den,z0)); rest=red(base_den.subs(z0,0))
    assert lead!=0 and not lead.has(z0)
    nonsquare_masks=[]
    for mask in range(1,1<<len(indices)):
        combined=red(sum(n for j,n in enumerate(base_nums) if (mask>>j)&1))
        rn,rd=S.fraction(S.together(combined.subs(z0,rest/lead)))
        rn,rd=red(rn),red(rd)
        if any(red(S.diff(rn,z)*rd+rn*S.diff(rd,z))!=0 for z in (z1,z2)):
            nonsquare_masks.append(mask)
    result['nonempty_residue_masks']=(1<<len(indices))-1
    result['nonsquare_residue_masks']=nonsquare_masks
    for m_parity in (0,1):
        selected=solve_columns(cols,[1]*len(indices)+[0]*len(boundary)+[m_parity])
        if selected is None: continue
        chart_ids=[indices[k] for k in selected if k<len(indices)]
        g=red(sum(monomials[k-len(indices)] for k in selected
                  if len(indices)<=k<len(indices)+len(boundary)))
        c=int(len(cols)-1 in selected)
        num=red(sum(translated[i]['num'] for i in chart_ids))
        assert red(num+g*g+g*den+c*den*den)==0
        assert (len(chart_ids)+m_parity*c)%2==1
        result['relations'].append({'extension_degree_parity':m_parity,
                                    'charts':chart_ids,'AS_numerator':str(g),
                                    'constant':c})
    results.append(result)

out={'translated_charts':[{'multiplier':c['multiplier'],'base_chart':c['base_chart'],
                          'num':str(c['num']),'den':str(c['den'])} for c in translated],
     'pole_groups':results}
Path(__file__).with_suffix('.json').write_text(json.dumps(out,indent=2)+'\n',encoding='utf-8')
print(json.dumps({'translated_charts':len(translated),'distinct_poles':len(groups),
                  'all_nonempty_residue_combinations_nonsquare':all(len(r['nonsquare_residue_masks'])==r['nonempty_residue_masks'] for r in results),
                  'residue_combinations_checked':sum(r['nonempty_residue_masks'] for r in results),
                  'complementary_relations':sum(len(r['relations']) for r in results)},indent=2))
