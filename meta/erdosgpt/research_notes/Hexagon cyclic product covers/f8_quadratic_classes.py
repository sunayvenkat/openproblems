"""Exact F2 Artin--Schreier relations among 18 separated quadratic charts."""
from collections import defaultdict
from itertools import combinations_with_replacement
import json
from pathlib import Path

import sympy as S

Z = S.symbols('z0 z1 z2')

def red(f):
    return S.Poly(S.expand(f), *Z, modulus=2).as_expr()

def mul(a,b):
    c=0
    for _ in range(3):
        if b&1: c^=a
        b>>=1
        a<<=1
        if a&8: a^=11
    return c

def bits(a):
    return [(a>>i)&1 for i in range(3)]

def coords(v,basis):
    mat=S.Matrix.hstack(*(S.Matrix(bits(a)) for a in basis))
    return [red(t) for t in mat.inv_mod(2)*S.Matrix(v)]

def times_z(a):
    out=[0,0,0]
    for i,z in enumerate(Z):
        ab=bits(mul(a,1<<i))
        out=[t+z*b for t,b in zip(out,ab)]
    return out

charts=[]
lines=[2,4,6]
for aa,bb in combinations_with_replacement(lines,2):
    basis=[1,aa,bb if aa!=bb else mul(aa,aa)]
    z=coords(Z,basis)
    for cc in lines:
        h=coords(times_z(cc),basis)
        if aa==bb:
            den=red(h[1]*z[2]+z[1]*(1+h[2]))
            num=red((h[0]*z[2]+z[0]*(1+h[2]))*z[2])
        else:
            k=coords(bits(mul(aa,bb)),basis)
            U=red(k[1]+h[1]); V=red(k[2]+h[2])
            den=red(U*z[2]+V*z[1]+z[0])
            num=red(z[1]*z[2]*(U*V+k[0]+h[0]))
        assert den != 0
        charts.append({'lines':[aa,bb,cc],'num':num,'den':den})

def solve_columns(columns, parity):
    """Find a relation with prescribed last coordinate using bit elimination."""
    monomials=sorted(set().union(*(S.Poly(c,*Z,modulus=2).monoms() for c in columns)))
    rows={m:i for i,m in enumerate(monomials)}
    pivots={}
    for j,(p,last) in enumerate(zip(columns,parity)):
        value=sum(1<<rows[m] for m,c in S.Poly(p,*Z,modulus=2).terms() if c%2)
        value|=last<<len(rows)
        combination=1<<j
        while value:
            pivot=value.bit_length()-1
            if pivot not in pivots:
                pivots[pivot]=(value,combination)
                break
            v,c=pivots[pivot]; value^=v; combination^=c
    target=1<<len(rows); combination=0
    while target:
        pivot=target.bit_length()-1
        if pivot not in pivots: return None
        v,c=pivots[pivot]; target^=v; combination^=c
    return [j for j in range(len(columns)) if (combination>>j)&1]

groups=defaultdict(list)
for i,ch in enumerate(charts): groups[str(ch['den'])].append(i)
monomials=[S.prod(Z[i]**e[i] for i in range(3))
           for e in [(0,0,0),(1,0,0),(0,1,0),(0,0,1),
                     (2,0,0),(0,2,0),(0,0,2),(1,1,0),(1,0,1),(0,1,1)]]
results=[]
for ds,indices in groups.items():
    den=charts[indices[0]]['den']
    boundary=[red(m*m+m*den) for m in monomials]
    cols=[charts[i]['num'] for i in indices]+boundary+[red(den*den)]
    relation=solve_columns(cols,[1]*len(indices)+[0]*(len(boundary)+1))
    # Each denominator is primitive and linear in z0, so irreducible even
    # over the algebraic closure if its leading coefficient and rest are coprime.
    z0,z1,z2=Z
    lead=red(S.diff(den,z0)); rest=red(den.subs(z0,0))
    assert red(lead.subs(z0,0)-lead)==0 and lead!=0
    assert S.Poly(lead,z1,z2,modulus=2).gcd(S.Poly(rest,z1,z2,modulus=2)).total_degree()==0
    num=charts[indices[0]]['num']
    rn,rd=S.fraction(S.together(num.subs(z0,rest/lead)))
    rn,rd=red(rn),red(rd)
    derivatives=[red(S.diff(rn,z)*rd+rn*S.diff(rd,z)) for z in (z1,z2)]
    assert any(t!=0 for t in derivatives)
    results.append({'den':ds,'chart_indices':indices,'odd_relation_mod_AS_and_constant':relation,
                    'geometrically_irreducible_denominator':True,
                    'residue_not_square':True,
                    'residue_derivative_nonzero':[bool(t!=0) for t in derivatives]})

out={'charts':[{'lines':x['lines'],'num':str(x['num']),'den':str(x['den'])} for x in charts],
     'denominator_groups':results}
path=Path(__file__).with_suffix('.json')
path.write_text(json.dumps(out,indent=2)+'\n',encoding='utf-8')
print(json.dumps({'charts':len(charts),'distinct_poles':len(groups),
                  'nonsquare_residues':sum(r['residue_not_square'] for r in results)}))
