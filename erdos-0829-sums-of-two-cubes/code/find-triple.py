from collections import defaultdict
from itertools import combinations, product
from math import gcd, lcm

twists = defaultdict(list)
cutoff = 260
cubes = [a**3 for a in range(2, 2*cutoff) if a**3 <= 2*cutoff**3]
for a in range(1, cutoff+1):
    for b in range(a, cutoff+1):
        if gcd(a,b)>1:
            continue
        n=a**3+b**3
        w=1
        for i,c in enumerate(cubes,2):
            if c>n:
                break
            if n%c==0:
                w=i
        twists[n//w**3].append((a,b,w))

def reduced(row):
    a,b,w=row
    if w==0:
        return None
    k=gcd(gcd(a,b),w)*(1 if w>0 else -1)
    return a//k,b//k,w//k

def add(p,q,d):
    a,b,w=p
    c,e,v=q
    if p==q:
        return reduced((b*(2*a**3+b**3), -a*(a**3+2*b**3), w*(b**3-a**3)))
    u=a*a*c+b*b*e-d*w*w*v
    t=a*c*c+b*e*e-d*w*v*v
    return reduced((t*b-u*e,t*a-u*c,t*w-u*v))

def unsigned(row):
    a,b,w=row
    return (min(a,b),max(a,b),w)

for d,rows in list(twists.items()):
    if len(rows)<2 and d!=9:
        continue
    old=list(rows)
    for base in old:
        for other in old:
            for start in (other,(other[1],other[0],other[2])):
                p=start
                for _ in range(8):
                    p=add(p,base,d)
                    if p is None:
                        break
                    assert p[0]**3+p[1]**3==d*p[2]**3
                    if min(p)>0 and p[2]<10**25 and unsigned(p) not in rows:
                        rows.append(unsigned(p))

hits=[]
split=[7,13,19,31,37,43,61,67,73,79,97,103,109,127,139,151,157,163,181,193,199]
for d,rows in twists.items():
    for raw in combinations(rows,3):
        m=lcm(*(w for a,b,w in raw))
        n=d*m**3
        clears=[(a*(m//w), b*(m//w)) for a,b,w in raw]
        for bits in [(0,0,0),(0,0,1),(0,1,0),(0,1,1)]:
            pts=[pair[::-1] if bit else pair for pair,bit in zip(clears,bits)]
            a,b=zip(*pts)
            defect=n-a[0]*a[1]*a[2]-b[0]*b[1]*b[2]
            for p in split:
                if n%p==0 or defect%(p*p):
                    continue
                root=next(z for z in range(2,p) if (z*z+z+1)%p==0)
                orbit={(a[0]*pow(root,j,p)%p, b[0]*pow(root,(-j)%3,p)%p) for j in range(3)}
                if {(x%p,y%p) for x,y in pts} != orbit:
                    continue
                budget=defect//gcd(n,defect)
                hits.append((n,p,pts,defect,budget,d,raw,defect%(p**3)!=0))
print('Triples',sum(len(r)*(len(r)-1)*(len(r)-2)//6 for r in twists.values()),'hits',len(hits))
for item in sorted(hits)[:12]:
    print(item)
deep=[]
for n,p,pts,defect,budget,d,raw,sharp in hits:
    if budget%p**4:
        continue
    modulus=p*p
    root=next(z for z in range(2,modulus) if (z*z+z+1)%modulus==0)
    a,b=pts[0]
    residues={(a*pow(root,j,modulus)%modulus,b*pow(root,(-j)%3,modulus)%modulus) for j in range(3)}
    if residues=={(x%modulus,y%modulus) for x,y in pts}:
        deep.append((n,p,pts,budget,budget%p**5!=0))
print('deep',len(deep),sorted(deep)[:2])
