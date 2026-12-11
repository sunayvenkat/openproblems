from math import isqrt

def add(P,Q,p):
    if P is None:
        return Q
    if Q is None:
        return P
    x,y=P
    u,v=Q
    if x==u and (y+v)%p==0:
        return None
    k=3*x*x*pow(2*y,-1,p) if P==Q else (y-v)*pow(x-u,-1,p)
    s=(k*k-x-u)%p
    return s,(k*(x-s)-y)%p

def mul(P,k,p):
    result=None
    while k:
        if k&1:
            result=add(result,P,p)
        P=add(P,P,p)
        k//=2
    return result

for p in range(7,200,6):
    if any(p%i==0 for i in range(2,isqrt(p)+1)):
        continue
    order=3+sum((a**3+b**3-9)%p==0 for a in range(p) for b in range(p))
    if order%9==0:
        continue
    val=mul((36%p,-108%p),order//3,p)
    if val is not None:
        print(p,order,val)
