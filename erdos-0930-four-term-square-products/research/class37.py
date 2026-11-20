"""Verify the prime sums, backup generators and trace exclusions for X^37-2.

The principal-ideal descent over the complete range is reproduced by class37.gp.
An optional positional argument compares its uncompressed PARI prime table.
"""
from fractions import Fraction as Q
from functools import cache
import gzip
from itertools import product
import json
from math import isqrt, prod
from pathlib import Path
import runpy
import sys

base = Path(__file__).resolve().parent
kernel = runpy.run_path(str(base / "prime-class-kernel.py"))
elementary = kernel["BASE"]
log_interval = kernel["log_interval"]
scale, bins, degree = 10**18, 1024, 37
Y = 2**36
cutoff = 13*2**24
half = [5,14,24,34,45,55,65,75,84,93,101,109,116,122,127,132,136,140,
        143,145,147,148,149,150,150,150]


def floor(x):
    return x.numerator // x.denominator


def ceil(x):
    return -floor(-x)


@cache
def knots():
    lower, upper = log_interval(Q(2))
    brackets = []
    for i in range(bins+1):
        a,b = log_interval(Q(bins+i,bins))
        brackets.append((max(0,floor(scale*a/upper)), min(scale,ceil(scale*b/lower))))
    return floor(scale*lower),ceil(scale*upper),brackets


def index(q):
    j = q.bit_length()-1
    return j*bins + ((q*bins)>>j)-bins


def bound(cap, heights, counts):
    c = [sum(a*b for a,b in zip(heights, heights[k:])) for k in range(len(heights)+1)]
    assert min(c[k]-c[k+1] for k in range(len(heights))) >= 0
    # Both cutoffs fall at the left endpoint of a bin and are composite.
    for cut in [cap,Y]:
        j,i = divmod(index(cut),bins)
        assert cut*bins == (2**j)*(bins+i) and cut%2==0
    lnlo, lnhi, brackets = knots()
    lo, hi = [], []
    for j in range(len(heights)):
        drop = c[j]-c[j+1]
        for i in range(bins):
            left,right = brackets[i][0],brackets[i+1][1]
            lower = 4*lnlo*(j*scale+left)*(c[j]*scale-drop*right)*bins
            upper = 4*lnhi*(j*scale+right)*(c[j]*scale-drop*left)*bins
            den = degree*c[0]*scale**2
            lo.append(lower // (den*((2**j)*(bins+i+1)+bins)))
            hi.append(-(-upper // (den*((2**j)*(bins+i)+bins))))

    def tail_terms(cut, theta_upper, theta_lower):
        j,i = divmod(index(cut),bins)
        frac = Q(brackets[i][0],scale)
        at_cut = (c[j]-(c[j]-c[j+1])*frac)/c[0]
        integral = (1-frac)*(at_cut+Q(c[j+1],c[0]))/2
        integral += Q(sum(c[k]+c[k+1] for k in range(j+1,len(heights))),2*c[0])
        return (theta_upper-theta_lower)*at_cut + theta_upper*integral*lnhi/scale

    capbin, last = index(cap),index(Y)
    prime_units = 0
    for i, ordinary, progression, split in counts:
        if i<capbin:
            prime_units += (ordinary-progression+37*split)*lo[i]
        elif i<last:
            prime_units += progression*lo[i]-37*split*hi[i]
    s = isqrt(cap)
    for q in elementary["primes_through"](s):
        for f,mult in elementary["residue_degrees"](q,degree):
            m = 2 if f==1 else 1
            p = q**f
            power = p**m
            while power <= cap:
                prime_units += mult*(lo[index(power)]//m)
                power *= p
                m += 1
    tails = tail_terms(cap,Q(1002,1000),Q(998,1000))
    tails += 36*tail_terms(Y,Q(1,36)+Q(1,3840),Q(1,36)-Q(1,3840))
    # FM >= 2, q^(fm)>cap. For q<=s sum its geometric series from its first
    # term <= 1/cap; for q>s bound the full series by (1+1/s)/q^2.
    higher_tail = 4*(Q(2004,1000)*s/cap + Q(2004,1000)*(1+Q(1,s))/s)
    signed = Q(prime_units,scale)-Q(4,degree)*tails-higher_tail
    loss = kernel["arch_loss_upper"](degree,c)
    # gamma > .57721, pi > 3.14159 and rd(K) <= 37*2^(36/37).
    constant = (Q(57721,100000)+Q(1,37)
                +log_interval(Q(16*314159,37*100000))[0]
                -(2+Q(36,37))*Q(lnhi,scale))
    assert constant > -Q(11501,10000)
    margin = Q(-11501,10000)-loss+signed
    return floor(margin*scale), ceil(loss*scale),floor(signed*scale)


def backup_generators():
    polynomial = [-2]+[0]*36+[1]
    seen = set()
    for row in (base/"class37-generators.txt").read_text().splitlines():
        q,f,g = json.loads(row)
        assert f[-1] == 1 and len(g) == 37 and q**(len(f)-1) <= cutoff
        assert q >= 2 and all(q % t for t in range(2,isqrt(q)+1))
        key = q,tuple(f)
        assert key not in seen
        seen.add(key)
        for poly in (polynomial,g):
            assert not any(kernel["polynomial_remainder"](poly,f,q))
        assert abs(elementary["norm"](g)) == q**(len(f)-1)
    assert len(seen) == 1066
    return len(seen)


def three_prime_sieve():
    primes = [11471,13099,18797]
    for q in primes:
        assert all(q%p for p in range(2,isqrt(q)+1))
        roots = [r for r in range(q) if pow(r,37,q) == 2]
        assert len(roots) == 37
        sq = {x*x%q for x in range(q)}
        values = list(range(q))
        for r in roots:
            values = [v for v in values if (1+2*v*r+r*r)%q in sq]
        assert values == [1,q-1]
    modulus = 2*prod(primes)
    switches = [-2*(modulus//q)*pow(modulus//q,-1,q) for q in primes]
    residues = {(1+sum(b*s for b,s in zip(bits,switches)))%modulus
                for bits in product((0,1),repeat=3)}
    first = min(z if z>=2 else z+modulus for z in residues)
    assert len(residues)==8 and first == 724915741095
    assert 4*first > 34*37**2*10**6
    runpy.run_path(str(base/"odd-index-traces.py"))["mixed_trace_intervals"](37,10**6)
    return first


if __name__ == "__main__":
    ranges = [json.loads(line) for line in (base/"class37-intervals.txt").read_text().splitlines()]
    assert len(ranges)==219 and ranges[0][0]==2 and ranges[-1][1]==cutoff
    assert all(r[0]<=r[1] for r in ranges)
    assert all(a[1]+1==b[0] for a,b in zip(ranges,ranges[1:]))
    assert [sum(r[k] for r in ranges) for k in range(2,6)]==[12029514,1066,940,1272998370725907]
    with gzip.open(base/"class37-prime-bins.json.gz","rt",encoding="ascii") as file:
        table = json.load(file)
    assert len(table)==3 and all(len(col)==36*bins for col in table)
    if len(sys.argv)==2:
        assert table == json.loads(Path(sys.argv[1]).read_text())
        print("Every bin agrees with the independent enumeration.")
    else:
        assert len(sys.argv)==1
    assert [sum(col) for col in table]==[12023890,79844454,2155057]
    assert [sum(col[:index(cutoff)]) for col in table]==[12023890,333940,9152]
    assert all(0<=s<=a for a,s in zip(table[1],table[2]))
    values = [(i,*row) for i,row in enumerate(zip(*table)) if any(row)]
    result = bound(cutoff,half+half[-2::-1],values)
    assert result==(5114514702158110,18409973917197508,1173624488619355617)
    print("Relative explicit-formula lower bound =", Q(result[0],scale))
    print("Exact backup norms and factor memberships checked:",backup_generators())
    print("Least allowed odd coordinate above 1:",three_prime_sieve())
