import json
from math import gcd, lcm, prod
from pathlib import Path

work = Path(".research-tools")
forbidden = 2*3*7*11*17*19*23*37*149
def rough(n):
    for p in (2,3,5,7,11,13,17,19,23,29,31):
        while n % p == 0:
            n //= p
    return n

def cheb(t, e, p):
    a,b = 1,t
    for s in bin(e)[2:]:
        mid=(2*a*b-t)%p
        a,b=((2*a*a-1)%p,mid) if s=="0" else (mid,(2*b*b-1)%p)
    return a

def choices(p):
    S,T=rough(p-1),rough(p+1)
    u,b=1,0
    valid=[]
    k=0
    while True:
        if cheb(b,S,p) in (1,p-1) or cheb(b,T,p) in (1,p-1):
            valid.append(k)
        u,b=(3*u+8*b)%p,(u+3*b)%p
        k+=1
        if b==0:
            return k,[j for j in [0,*valid] if gcd(j,gcd(k,forbidden))==1]

def poly(a,v,p):
    y=0
    for c in reversed(a):
        y=(y*v+c)%p
    return y

rows=[]
for line in (work/"four-block37-localfactors.jsonl").read_text().splitlines():
    p,data=json.loads(line)
    squares={v*v%p for v in range(p)}
    allowed=list(range(p))
    used=[]
    # Use the least expensive witnesses first.
    for f,a in sorted(data,key=lambda fg:len(fg[0])):
        new=[v for v in allowed if poly(a,v,p) in squares]
        if len(new)<len(allowed):
            used.append(f)
            allowed=new
    if allowed==[1,p-1]:
        D,js=choices(p)
        rows.append((p,D,js,used))

small_count=len(rows)
for line in (work/"four-block37-targets.txt").read_text().splitlines():
    p,roots=json.loads(line)
    if not any(r[0]==p for r in rows):
        D,js=choices(p)
        rows.append((p,D,js,[]))

bound=1
families=[]
stages=[]
unused=list(rows)
while True:
    best=None
    for row in unused:
        p,D,js,_=row
        if D<3 or any(D and f%D==0 for f in families):
            continue
        if any(all((j-e)%D!=0 for e in (1,-1)) and
               all(any((j-s)%gcd(D,f)==0 for s in (1,-1)) for f in families)
               for j in js):
            continue
        gain=lcm(bound,D)//bound
        bridges=sum(gcd(f,D)>2 for f in families)
        quality=(gain,bridges)
        if (gain>1 or bridges>1) and (best is None or quality>best[0]):
            best=(quality,row)
    if best is None:
        break
    gain,row=best
    p,D,*_=row
    unused.remove(row)
    stages.append((p,D,len(row[2])))
    connected=[f for f in families if gcd(f,D)>2]
    for f in connected:
        families.remove(f)
    families.append(lcm(D,*connected))
    bound=lcm(bound,D)
print("complete small primes",small_count,"stages",stages,"components",families)
print("individual",[(p,D) for p,D,js,_ in rows if set(js)<={1,D-1} and D>2])
print("all q", [r[0] for r in rows])
(work/"four-block37-small-stages.json").write_text(json.dumps(stages))
chosen={s[0] for s in stages}
(work/"four-block37-small-targets.txt").write_text("".join(json.dumps([p,fs])+"\n" for p,_,_,fs in rows if p in chosen and fs))
