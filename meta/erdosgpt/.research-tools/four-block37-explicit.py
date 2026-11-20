"""One-sided explicit formula for K = Q(2^(1/37)), assuming principal ideals up to cap."""
from fractions import Fraction as Q
from functools import cache
from math import isqrt
from pathlib import Path
import runpy
import sys

base = Path("../../erdos-0930-four-term-square-products/research")
kernel = runpy.run_path(str(base / "prime-class-kernel.py"))
elementary = kernel["BASE"]
log_interval = kernel["log_interval"]
scale, bins, degree = 10**18, 1024, 37
Y = 2**36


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
    margin = Q(-11501,10000)-loss+signed
    return floor(margin*scale), ceil(loss*scale),floor(signed*scale)


if __name__ == "__main__":
    counts = [tuple(map(int,line.split())) for line in
              Path(".research-tools/four-block37-full-bins.dat").read_text().splitlines()]
    cap = int(sys.argv[1])
    heights = [int(x) for x in sys.argv[2].split(",")]
    print(bound(cap, heights, counts))
