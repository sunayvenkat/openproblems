"""Exact local cancellation and final norm-residual linear algebra over F2."""
from collections import defaultdict
from itertools import product
import json
from pathlib import Path

import sympy as S

folder=Path(__file__).parent
Z=S.symbols('z0 z1 z2')
mons=sorted((e for e in product(range(11),repeat=3) if sum(e)<=10),
            key=lambda e:(sum(e),e))
index={e:i for i,e in enumerate(mons)}

def entries(bits):
    while bits:
        low=bits&-bits; yield low.bit_length()-1; bits^=low

def poly(expr):
    return sum(1<<index[e] for e,c in S.Poly(expr,*Z,modulus=2).terms() if c%2)

def expression(bits):
    return sum(S.prod(z**e for z,e in zip(Z,mons[i])) for i in entries(bits))

def multiply(a,b):
    out=0
    for i in entries(a):
        e=mons[i]
        for j in entries(b):
            f=mons[j]; g=tuple(e[k]+f[k] for k in range(3))
            assert sum(g)<=10
            out^=1<<index[g]
    return out

def square(a):
    return sum(1<<index[tuple(2*v for v in mons[i])] for i in entries(a))

def nullspace(columns):
    pivots={}; kernel=[]
    for j,value in enumerate(columns):
        combination=1<<j
        while value:
            pivot=value.bit_length()-1
            if pivot not in pivots:
                pivots[pivot]=(value,combination); break
            v,c=pivots[pivot]; value^=v; combination^=c
        if not value: kernel.append(combination)
    return kernel

def solve(columns,last):
    bit=1<<len(mons); pivots={}
    for j,(value,parity) in enumerate(zip(columns,last)):
        value|=parity*bit; combination=1<<j
        while value:
            pivot=value.bit_length()-1
            if pivot not in pivots:
                pivots[pivot]=(value,combination); break
            v,c=pivots[pivot]; value^=v; combination^=c
    value=bit; combination=0
    while value:
        pivot=value.bit_length()-1
        if pivot not in pivots: return None
        v,c=pivots[pivot]; value^=v; combination^=c
    return combination

def negative_dual(columns,last):
    """Return F with F(column)=last, certifying augmented target exclusion."""
    pivots={}
    for value,rhs in zip(columns,last):
        while value:
            pivot=value.bit_length()-1
            if pivot not in pivots:
                pivots[pivot]=(value,rhs); break
            row,bit=pivots[pivot]; value^=row; rhs^=bit
        assert value or rhs==0
    dual=0
    for pivot,(row,rhs) in sorted(pivots.items()):
        if rhs^((dual&row).bit_count()%2): dual|=1<<pivot
    assert all(((dual&column).bit_count()%2)==rhs for column,rhs in zip(columns,last))
    return dual

adj=list(map(poly,[Z[0]**2+Z[1]**2+Z[1]*Z[2]+Z[2]**2,
                   Z[0]*Z[1]+Z[2]**2,Z[0]*Z[2]+Z[1]**2+Z[2]**2]))
N=poly(Z[0]**3+Z[0]*Z[1]**2+Z[0]*Z[1]*Z[2]+Z[0]*Z[2]**2+
       Z[1]**3+Z[1]*Z[2]**2+Z[2]**3)
N2=square(N)
one=1<<index[(0,0,0)]

def substitute_adj(p):
    out=0
    for j in entries(p):
        term=one
        for a,e in zip(adj,mons[j]):
            for _ in range(e): term=multiply(term,a)
        out^=term
    return out

def inverse_num(p):
    out=0
    for j in entries(p):
        e=mons[j]; degree=sum(e)
        assert 2<=degree<=4
        term=one
        for a,power in zip(adj,e):
            for _ in range(power): term=multiply(term,a)
        for _ in range(4-degree): term=multiply(term,N)
        out^=term
    return out

linear=[poly(a*Z[0]+b*Z[1]+c*Z[2])
        for a,b,c in product((0,1),repeat=3) if a or b or c]
data=json.loads((folder/'f8_translate_relations.json').read_text(encoding='utf-8'))
charts=[]
for base,ch in enumerate(data['translated_charts']):
    num=poly(S.sympify(ch['num'])); den=poly(S.sympify(ch['den']))
    charts.append({'base':base,'inverted':False,'num':multiply(num,N2),'pole':den})
    quad=sum(1<<i for i in entries(den) if sum(mons[i])==2)
    lin=den^quad
    ell=next(l for l in linear if substitute_adj(l)==quad)
    bp=substitute_adj(lin)^ell
    assert substitute_adj(quad)^multiply(N,substitute_adj(lin))^multiply(N,bp)==0
    charts.append({'base':base,'inverted':True,'num':inverse_num(num),'pole':bp})

groups=defaultdict(list)
for i,ch in enumerate(charts): groups[ch['pole']].append(i)
gm=[1<<i for i,e in enumerate(mons) if sum(e)<=5]
qm=[1<<i for i,e in enumerate(mons) if sum(e)<=6]
hm=[1<<i for i,e in enumerate(mons) if sum(e)<=3]
local_basis=[]; group_stats=[]
for group,(pole,ids) in enumerate(groups.items()):
    den=multiply(N,pole); pole2=square(pole)
    boundaries=[square(g)^multiply(g,den) for g in gm]
    cols=[charts[i]['num'] for i in ids]+boundaries+[multiply(q,pole2) for q in qm]
    kernels=nullspace(cols)
    for vec in kernels:
        selected=0; correction=0; residual=0
        for j in entries(vec):
            if j<len(ids): selected^=1<<ids[j]
            elif j<len(ids)+len(gm): correction^=gm[j-len(ids)]
            else: residual^=qm[j-len(ids)-len(gm)]
        combined=0
        for i in entries(selected): combined^=charts[i]['num']
        assert combined^square(correction)^multiply(correction,den)^multiply(residual,pole2)==0
        local_basis.append({'group':group,'charts':selected,'g':correction,'Q':residual})
    group_stats.append({'pole':str(expression(pole)),'charts':ids,'kernel_dimension':len(kernels)})
    print(json.dumps({'local_group':group+1,'total_groups':len(groups),'kernel':len(kernels)}),flush=True)

global_columns=[v['Q'] for v in local_basis]+[square(h)^multiply(h,N) for h in hm]+[N2]
answers=[]
for parity in (0,1):
    last=[v['charts'].bit_count()%2 for v in local_basis]+[0]*len(hm)+[parity]
    selected=solve(global_columns,last)
    answer={'m_parity':parity,'complementary_relation':selected is not None}
    if selected is None:
        dual=negative_dual(global_columns,last)
        answer['negative_dual_hex']=hex(dual)
        answer['negative_dual_monomials']=[mons[i] for i in entries(dual)]
    if selected is not None:
        chosen=0; corrections=defaultdict(int); Qsum=0; H=0
        for j in entries(selected):
            if j<len(local_basis):
                v=local_basis[j]; chosen^=v['charts']; corrections[v['group']]^=v['g']; Qsum^=v['Q']
            elif j<len(local_basis)+len(hm): H^=hm[j-len(local_basis)]
        constant=int(bool(selected&(1<<(len(global_columns)-1))))
        assert Qsum^square(H)^multiply(H,N)^(N2 if constant else 0)==0
        assert (chosen.bit_count()+parity*constant)%2==1
        answer.update({'charts':[i for i in entries(chosen)],'H':str(expression(H)),
                       'constant':constant,'local_corrections':[
                           {'group':i,'g':str(expression(g))} for i,g in corrections.items() if g]})
    answers.append(answer)

out={'charts':[{'base':c['base'],'inverted':c['inverted']} for c in charts],
     'groups':group_stats,'local_kernel_basis_dimension':len(local_basis),
     'polynomial_monomial_order':mons,
     'local_kernel_basis':[{'group':v['group'],'charts_hex':hex(v['charts']),
                            'g_hex':hex(v['g']),'Q_hex':hex(v['Q'])} for v in local_basis],
     'global_equations':len([e for e in mons if sum(e)<=6])+1,
     'answers':answers}
Path(__file__).with_suffix('.json').write_text(json.dumps(out,indent=2)+'\n',encoding='utf-8')
print(json.dumps({'local_kernel_basis_dimension':len(local_basis),'answers':[
    {'m_parity':a['m_parity'],'complementary_relation':a['complementary_relation'],
     'negative_dual_checked':'negative_dual_hex' in a} for a in answers]},indent=2),flush=True)
