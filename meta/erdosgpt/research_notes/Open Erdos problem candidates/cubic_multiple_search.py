"""Check cubic earlier projections for later degrees divisible by three.

First trace T fixes C=-27/lc(T)^3. Two entirely marked columns then recover
the entire implicit polynomial. Enumerations, grid checks and discriminant
tests use exact integers and rationals. Run as python cubic_multiple_search.py n r k.
"""
from fractions import Fraction as Fr
from functools import lru_cache
from itertools import combinations_with_replacement
from math import comb, factorial, prod
from collections import defaultdict
import sys
import sympy as sp
from cubic_grid_traces import traces, value


@lru_cache(None)
def root_polys(n,k):
    if n==0: return (((1,), (1,)*k, 0),)
    out = []
    for roots in combinations_with_replacement(range(k),n):
        co=[1]
        for a in roots:
            co=[-a*co[0]]+[u-a*v for u,v in zip(co,co[1:])]+[co[-1]]
        out.append((tuple(co),tuple(prod(i-a for a in roots) for i in range(k)),sum(roots)))
    return tuple(out)


def polynomial_eval(coeff,x):
    ans=0
    for c in reversed(coeff): ans=ans*x+c
    return ans


def strip(coeff,marks):
    P=list(coeff)
    for i in marks:
        while len(P)>1 and polynomial_eval(P,i)==0:
            new=[P[-1]]
            for x in reversed(P[1:-1]): new.append(x+i*new[-1])
            P=new[::-1]
    return P


def one_root(P):
    n=len(P)-1
    if n<=1:return True
    root= -Fr(P[-2],n*P[-1])
    return all(c==P[-1]*comb(n,i)*(-root)**(n-i) for i,c in enumerate(P))


def power_coeff(T):
    L,A=T
    out=[Fr(0)]*len(A)
    fall=[1]
    for j,c in enumerate(A):
        for s,m in enumerate(fall): out[s]+=Fr(m*c,L*factorial(j))
        fall=[-j*fall[0]]+[u-j*v for u,v in zip(fall,fall[1:])]+[fall[-1]]
    return out


@lru_cache(None)
def row_shapes(r):
    rows=defaultdict(list)
    for R in combinations_with_replacement(range(r),3):
        rows[sum(R)].append(tuple(prod(j-u for u in R) for j in range(r)))
    return rows


def run_case(n,r,k):
    if n%3: raise ValueError("requires degree divisible by 3")
    d=n//3
    initial=root_polys(n,k)
    shapes=row_shapes(r)
    cases=[(h,None) for h in range(k)]+[(None,j) for j in range(r)]
    counts=[0,0,0]
    fixed=set()
    for h,exc in cases:
        rows=[i for i in range(k) if i!=h]
        for T in traces(n,r,k,h):
            tv=[value(T,i) for i in range(k)]
            tau=power_coeff(T)
            lam=tau[-1]/3
            C=-1/lam**3
            arr={i:shapes[int(tv[i])] for i in rows}
            counts[0]+=1
            expected={}
            for j in range(r):
                if j==exc:continue
                allowed=[(i,{C*R[j] for R in arr[i]}) for i in rows]
                allowed.sort(key=lambda t:(len(t[1]),0 in t[1]))
                expected[j]=[entry for entry in initial if all(entry[1][i] in v for i,v in allowed)]
                if not expected[j]:break
            else:
                a,b=sorted(expected,key=lambda j:len(expected[j]))[:2]
                pairs=[(i,{(C*R[a],C*R[b]) for R in arr[i]}) for i in rows]
                groups=defaultdict(list)
                for qb in expected[b]:groups[qb[0][2*d+1:]].append(qb)
                for A in expected[a]:
                    for B in groups[A[0][2*d+1:]]:
                        if B[0][2*d]-A[0][2*d]!=(b-a)*3*C*lam**2:continue
                        if any((A[1][i],B[1][i]) not in ss for i,ss in pairs):continue
                        counts[1]+=1
                        # Coefficients of F=C y^3-C*T y^2+U y+V.
                        U=[Fr(v-u,b-a) for u,v in zip(A[0],B[0])]
                        U[0]-=C*(a*a+a*b+b*b)
                        for i,t in enumerate(tau):U[i]+=C*(a+b)*t
                        if any(U[2*d+1:]):continue
                        V=[Fr(u)-a*v for u,v in zip(A[0],U)]
                        V[0]-=C*a**3
                        for i,t in enumerate(tau):V[i]+=C*a*a*t
                        def column(j):
                            co=[v+j*u for v,u in zip(V,U)]
                            co[0]+=C*j**3
                            for i,t in enumerate(tau):co[i]-=C*j*j*t
                            return co
                        for j in range(r):
                            co=column(j)
                            if any(polynomial_eval(co,i) not in {C*R[j] for R in arr[i]} for i in rows):break
                            left=strip(co,range(k))
                            if (j!=exc and len(left)>1) or not one_root(left):break
                        else:
                            if h is not None:
                                row=[polynomial_eval(V,h),polynomial_eval(U,h),-C*tv[h],C]
                                if not one_root(strip(row,range(r))):continue
                            fixed.add((C,tuple(tau),tuple(U[:2*d+1]),tuple(V)))
    counts[2]=len(fixed)
    x,y=sp.symbols('x y')
    survivors=[]
    for C,T,U,V in fixed:
        def seq(p):return sum(sp.Rational(c)*x**i for i,c in enumerate(p))
        F=sp.Rational(C)*(y**3-seq(T)*y**2)+seq(U)*y+seq(V)
        if not sp.Poly(F,x,y).is_irreducible:continue
        disc=sp.Poly(sp.discriminant(F,y),x)
        odd=sum(p.degree() for p,e in disc.sqf_list()[1] if e%2)
        if odd<=2:survivors.append((str(F.expand()),odd))
    return counts,survivors


if __name__=='__main__':
    n,r,k=map(int,sys.argv[1:4])
    print((n,r,k),run_case(n,r,k),flush=True)

