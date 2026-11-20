from functools import cache
from itertools import product
from math import gcd, isqrt
from functools import reduce
import sys
import os
from pathlib import Path
from runpy import run_path

notes = Path("../../erdos-0930-four-term-square-products/research")
sieve = run_path(str(notes / "mixed-density.py"))
helper = run_path(str(notes / "binary-neighbors.py"))
primes_through = run_path(str(notes / "prime-class-check.py"))["primes_through"]
pell = helper["quadratic_power"]
cheb = helper["chebyshev"]
tail = 8
prime_cap = 50000
primes = primes_through(prime_cap)
forbidden = (3, 7, 11, 17, 19, 23, 37)
bases = tuple(map(int,sys.argv[1:])) if len(sys.argv)>1 else (2,3)
offsets = tuple(map(int,os.getenv("FOUR_BLOCK_OFFSETS","-1,1").split(",")))
first_exp = 1 if bases[0]==2 else 0


@cache
def prime_divisors(n):
    result = []
    for p in primes:
        if p*p > n:
            break
        if n % p == 0:
            result.append(p)
            while n % p == 0:
                n //= p
    if n > 1:
        result.append(n)
    return result


def fields(period):
    modulus = reduce(gcd, (q**tail*(q**period-1) for q in bases))
    result = []
    for p in primes[1:]:
        g = p - (1 if p % 8 in (1,7) else -1)
        o = gcd(modulus,g)
        if pell(3,8,o,p) != (1,0):
            continue
        for q in prime_divisors(o):
            while o % q == 0 and pell(3,8,o//q,p) == (1,0):
                o //= q
        if min(max(prime_divisors(p-1)), max(prime_divisors(p+1))) <= 37:
            result.append((p,o))
    return modulus,result


@cache
def local(p,o,j):
    v = pell(3,8,j,p)[1]
    if v in (1,p-1):
        return None
    g = p - (1 if pow((v*v-1)%p,(p-1)//2,p)==1 else -1)
    qs = prime_divisors(g)
    if max(qs)>37:
        return None
    for q in qs:
        while g % q == 0 and cheb(v,g//q,p)==1:
            g //= q
    return g,p,v


def filter_one(j,fs):
    rules = [rule for p,o in fs if (rule:=local(p,o,j%o))]
    rules.sort()
    live, modulus = [0],1
    while rules:
        best = min(range(len(rules)),key=lambda i: rules[i][0]//gcd(rules[i][0],modulus))
        d,p,v = rules.pop(best)
        extra=d//gcd(d,modulus)
        if len(live)*extra > 12000:
            return False
        new_mod=modulus*extra
        outcomes = {}
        next_live = []
        for u in live:
            for x in range(u,new_mod,modulus):
                k=x%d
                k=min(k,(-k)%d)
                if k not in outcomes:
                    if gcd(k,d)>1: outcomes[k]=False
                    else:
                        n=(5+4*cheb(v,k,p))%p
                        outcomes[k]=not n or pow(n,(p-1)//2,p)==1
                if outcomes[k]: next_live.append(x)
        if not next_live:
            return True
        live,modulus=next_live,new_mod
    return False


def initial():
    L=3603600
    low=sieve["generated_residues"](L,2 if first_exp else 1,bases)
    vals={((x+s)%L-1)//2 for x in low for s in offsets}
    fs=[p for p in primes[1:] if p<=5000 and pell(3,8,L,p)==(1,0)]
    for phase in (*sieve["PHASES"],600):
        vals=sieve["apply_phase"](sorted(vals),fs,phase,True)
    fs=[419,991,313,131,911,937,71,571,659,1429]
    vals=sieve["apply_phase"](sorted(vals),fs,360360,True)
    adm={2*k+1 for k in vals}
    ret=[]
    power_lists=[[pow(q,a,L) for a in range(tail+60)] for q in bases]
    def visit(i,exps,x):
        if i==len(bases):
            for s in offsets:
                if (x+s)%L in adm: ret.append((*exps,s))
        else:
            for a in range(first_exp if i==0 else 0,tail+60):
                visit(i+1, (*exps,a), x*power_lists[i][a]%L)
    visit(0,(),1)
    return ret


def main():
    live=initial()
    old=60
    for period in (60,120,240,720):
        L,fs=fields(period)
        def lift(k):
            return [k] if k<tail else range(k,tail+period,old)
        cand=[(*tup,x[-1]) for x in live for tup in product(*(lift(k) for k in x[:-1]))]
        live=[]
        outcomes={}
        for x in cand:
            j=reduce(lambda a,b:a*b,(pow(q,k,L) for q,k in zip(bases,x)),1)+x[-1]
            j%=L
            if any(L%q==0 and j%q==0 for q in forbidden):
                continue
            if j not in outcomes:
                outcomes[j]=j in (1,5) or not filter_one(j,fs)
            if outcomes[j]: live.append(x)
        print(period,len(fs),len(cand),len(outcomes),len(live),live[:20],flush=True)
        old=period
        if all(all(e<tail for e in x[:-1]) and
               reduce(lambda a,b:a*b,(q**e for q,e in zip(bases,x)),1)+x[-1] <=5
               for x in live): break


if __name__=="__main__": main()
