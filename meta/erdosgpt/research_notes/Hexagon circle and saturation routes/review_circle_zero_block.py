"""Generic polynomial coefficient checks and exact circle-certificate replay; no search."""
import itertools
from fractions import Fraction as F
import json
from pathlib import Path
import sys
sys.dont_write_bytecode=True
import sympy as S

HERE=Path(__file__).resolve().parent
ZERO=(F(0),F(0));ONE=(F(1),F(0))

def add(z,w):return z[0]+w[0],z[1]+w[1]
def neg(z):return -z[0],-z[1]
def mul(z,w):return z[0]*w[0]-z[1]*w[1],z[0]*w[1]+z[1]*w[0]
def conjugate(z):return z[0],-z[1]
def div(z,w):
    a=mul(z,conjugate(w));n=w[0]**2+w[1]**2
    return a[0]/n,a[1]/n
def parse(value):
    x=S.expand_complex(S.sympify(value))
    return F(str(S.re(x))),F(str(S.im(x)))

def det(a):
    n=len(a);value=ZERO
    for p in itertools.permutations(range(n)):
        term=ONE
        for i in range(n):term=mul(term,a[i][p[i]])
        if sum(p[i]>p[j] for i in range(n) for j in range(i+1,n))%2:term=neg(term)
        value=add(value,term)
    return value

def block(p,b,rotation):
    return [[add(p[i] if i==j else ZERO,
                 tuple(sum(rotation[i][k]*b[k][t]*rotation[j][k] for k in range(2)) for t in range(2)))
             for j in range(2)] for i in range(2)]

def replay_circle(filename):
    data=json.loads((HERE/filename).read_text())
    a=list(map(parse,data['spectra_a']));b=list(map(parse,data['spectra_b']))
    zeta=parse(data.get('support_multiplier','-1'))
    rows=[];normalized=[]
    for p in itertools.permutations(range(4)):
        z=ONE
        for i in range(4):z=mul(z,add(a[i],b[p[i]]))
        normalized.append(mul(zeta,z));rows.append(z)
    supports=[z[1] for z in normalized]
    expected=data.get('all_twentyfour_support_values',data.get('all_normalized_support_values'))
    assert supports==list(map(F,expected))
    keep=data['preserving_permutation_indices'];assert len(keep)==4
    assert all(supports[i]==0 for i in keep)
    assert all(supports[i]<0 for i in range(24) if i not in keep)
    r1=[[F(3,5),F(-4,5)],[F(4,5),F(3,5)]]
    r2=r1 if filename.startswith('crossing') else [[F(5,13),F(-12,13)],[F(12,13),F(5,13)]]
    base=mul(det(block(a[:2],b[:2],r1)),det(block(a[2:],b[2:],r2)))
    base_normalized=mul(zeta,base)
    assert base_normalized[1]==0
    assert min(normalized[i][0] for i in keep)<base_normalized[0]<max(normalized[i][0] for i in keep)
    field=data.get('curvature_matrix',data.get('curvature_matrix_column_major'))
    matrix=[[parse(v) for v in row] for row in field]
    assert all(matrix[i][j]==conjugate(matrix[j][i]) for i in range(4) for j in range(4))
    minors=[det([[neg(matrix[i][j]) for j in range(k)] for i in range(k)]) for k in range(1,5)]
    assert all(im==0 and re>0 for re,im in minors)
    assert [re for re,im in minors]==list(map(F,data['negative_leading_principal_minors']))
    return {'file':filename,'all24_support_values_recomputed':True,
            'exactly20_strictly_inward':True,'base_in_relative_interior':True,
            'all4_Hermitian_Sylvester_minors_recomputed':True}

def coefficient_two(base,first,second):
    direct=S.Integer(0)
    for p in itertools.permutations(range(4)):
        coeff=[S.Integer(1),S.Integer(0),S.Integer(0)]
        for i in range(4):
            b0,b1,b2=base[i,p[i]],first[i,p[i]],second[i,p[i]]
            coeff=[coeff[0]*b0,coeff[1]*b0+coeff[0]*b1,
                   coeff[2]*b0+coeff[1]*b1+coeff[0]*b2]
        sign=(-1)**sum(p[i]>p[j] for i in range(4) for j in range(i+1,4))
        direct+=sign*coeff[2]
    return S.expand(direct)

def polynomial_checks():
    M=S.Matrix(3,3,S.symbols('m0:9'));T=S.Matrix(3,3,S.symbols('t0:9'))
    v=S.Matrix(S.symbols('v0:3'));w=S.Matrix(1,3,S.symbols('w0:3'));s=S.symbols('s')
    adj=M.adjugate();dm=S.expand(M.det())
    assert (adj*M-dm*S.eye(3)).applyfunc(S.expand)==S.zeros(3)
    first=S.BlockMatrix([[S.zeros(3),T*v],[w*T,S.zeros(1)]]).as_explicit()
    second=S.diag((v*w*T+T*v*w)/2,-(w*T*v)[0])
    direct=coefficient_two(S.diag(M,s),first,second)
    Q=s*(T*adj+adj*T)/2-dm*T-T*adj*T
    assert S.expand(direct-(w*Q*v)[0])==0
    # In the zero-isolated-eigenvalue gauge T=-B and A=M-B.
    B=T;A=M-B
    zero_Q=dm*B-B*adj*B
    assert (zero_Q-B*adj*A).applyfunc(S.expand)==S.zeros(3)
    # The two-by-two-block identity is also polynomial before imposing Y=X*.
    H1=S.Matrix(2,2,S.symbols('h0:4'));H2=S.Matrix(2,2,S.symbols('g0:4'))
    B1=S.Matrix(2,2,S.symbols('b0:4'));B2=S.Matrix(2,2,S.symbols('c0:4'))
    X=S.Matrix(2,2,S.symbols('x0:4'));Y=S.Matrix(2,2,S.symbols('y0:4'))
    E=X*B2-B1*X;G=B2*Y-Y*B1
    N1=X*B2*Y-(X*Y*B1+B1*X*Y)/2
    N2=Y*B1*X-(Y*X*B2+B2*Y*X)/2
    first=S.BlockMatrix([[S.zeros(2),E],[G,S.zeros(2)]]).as_explicit()
    direct=coefficient_two(S.diag(H1,H2),first,S.diag(N1,N2))
    C1,C2=H1.adjugate(),H2.adjugate()
    expected=H2.det()*S.trace(C1*N1)+H1.det()*S.trace(C2*N2)-S.trace(C1*E*C2*G)
    assert S.expand(direct-expected)==0
    # Independently verify the fixed-U coefficient evaluator used by the zero-block menu.
    u=S.Matrix([[0,S.Rational(5,13),S.Rational(12,13)],
                [S.Rational(3,5),-S.Rational(48,65),S.Rational(4,13)],
                [S.Rational(4,5),S.Rational(36,65),-S.Rational(3,13)]])
    aa=list(S.symbols('a0:3'))+[S.Integer(0)]
    bb=list(S.symbols('b0:3'))+[S.Integer(0)]
    weighted=S.zeros(3)
    for p in itertools.permutations(range(4)):
        if p[3]==3:continue
        i,j=p.index(3),p[3]
        sign=(-1)**sum(p[k]>p[l] for k in range(4) for l in range(k+1,4))
        factor=-sign*S.prod(u[k,p[k]] for k in range(3) if k!=i)/u.det()
        f=S.zeros(3);f[:,i]=factor*u[:,j]
        monomial=S.prod(aa[k]+bb[p[k]] for k in range(4))
        weighted+=monomial*(f+f.T)/2
    A=S.diag(*aa[:3]);B=u*S.diag(*bb[:3])*u.T
    assert (weighted-B*(A+B).adjugate()*A).applyfunc(S.expand)==S.zeros(3)
    return {'all_entries_symbolically_independent':True,'generic3plus1_coefficient':True,
            'generic2plus2_coefficient':True,'zero_block_identity':True,
            'fixed_U_weighted_zero_block_polynomial_identity':True,
            'no_inverse_or_nonzero_determinant_assumption':True}

def run():
    poly=polynomial_checks()
    circles=[replay_circle(f) for f in ['crossing_circle_curvature.json',
                                      'concentric_circle_curvature.json','concentric_circle_nested.json']]
    out={'passed':True,'terminal':True,'new_optimizer_starts':0,'polynomial_checks':poly,
         'independent_Gaussian_rational_replays':circles,
         'scope':'Formula and finite certificate review; no full MOC solution or optimizer candidate.'}
    (HERE/'review_circle_zero_block_checks.json').write_text(json.dumps(out,indent=2)+'\n')
    print(json.dumps(out),flush=True)

if __name__=='__main__':run()
