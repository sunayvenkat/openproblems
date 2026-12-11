"""Check all size-61 partitions in the reciprocal-sum interval for two large primes."""

import argparse
from concurrent.futures import ProcessPoolExecutor
from math import isqrt

from flint import fmpz_mat

from check_witness import is_prime, witness_identities
from odd_support_bounds import product_and_derivative
from size61_five_against_56 import reciprocal_sum
from size61_height import opposite_tails
from size61_tail_placements import tail_bases


CUTOFF = 10**40


def subset_sums(weights, low, high):
    """List all binary subsets in the closed integer interval, using outward bounds."""
    if high < low:
        return [], 0
    n = len(weights)
    target = (low+high)//2
    slack = high-target
    step = 2*max(1,slack)
    radius2 = n*(step//2)**2+slack**2
    basis = fmpz_mat(n,n+1)
    for i,weight in enumerate(weights):
        basis[i,i],basis[i,n] = step,weight
    reduced,transform = basis.lll(transform=True)
    assert transform*basis==reduced and abs(transform.det())==1
    augmented = fmpz_mat([*reduced.tolist(),[step//2]*n+[target]])
    gram = augmented*augmented.transpose()
    perm,_,_,upper = gram.fflu()
    assert perm.is_one()
    rows = [list(map(int,row)) for row in upper.tolist()]
    pivots = [rows[i][i] for i in range(n)]
    assert min(pivots)>0

    # Translate the target by a lattice vector so the remaining coefficients are small.
    centers = [row[n] for row in rows[:n]]
    shift = [0]*n
    for i in reversed(range(n)):
        shift[i] = (2*centers[i]+pivots[i])//(2*pivots[i])
        for j in range(i+1):
            centers[j] -= shift[i]*rows[j][i]

    precision = 1<<22
    centers = [(2*precision*v+p)//(2*p) for v,p in zip(centers,pivots)]
    projections = [[(2*precision*rows[j][i]+pivots[j])//(2*pivots[j])
                    for j in range(i)] for i in range(n)]
    previous = [1,*pivots[:-1]]
    norm_scale = max(64,max((a+b-1)//b for a,b in zip(previous,pivots)))
    norms = [norm_scale*b//a for a,b in zip(previous,pivots)]
    assert min(norms)>0
    coeff = [0]*n
    matches = []
    nodes = 0

    def visit(i, budget, error):
        nonlocal nodes
        nodes += 1
        center = centers[i]
        reach = isqrt(budget*precision**2//norms[i])+error
        first,last = -((reach-center)//precision),(center+reach)//precision
        for x in range(first,last+1):
            coeff[i] = x
            if i==0:
                original = fmpz_mat([[a+b for a,b in zip(shift,coeff)]])*transform
                bits = tuple(map(int,original.tolist()[0]))
                if all(b in (0,1) for b in bits) and low<=sum(b*w for b,w in zip(bits,weights))<=high:
                    matches.append(bits)
                continue
            distance = max(0,abs(x*precision-center)-error)
            cost = norms[i]*distance**2//precision**2
            if x:
                for j,mu in enumerate(projections[i]):
                    centers[j] -= x*mu
            visit(i-1,budget-cost,error+abs(x))
            if x:
                for j,mu in enumerate(projections[i]):
                    centers[j] += x*mu

    visit(n-1,radius2*norm_scale,1)
    return matches,nodes


def same_tails(a,da,b,db):
    product,rem = divmod(db,a)
    if rem:
        return
    total,rem = divmod(b-da*product,a)
    disc = total**2-4*product
    if not rem and total>0 and disc>=0:
        root = isqrt(disc)
        if root**2==disc and (total-root)%2==0:
            return (total-root)//2,(total+root)//2


def check_partition(left,right):
    a,da = product_and_derivative(left)
    b,db = product_and_derivative(right)
    for pair,on_left in ((opposite_tails(a,da,b,db),1),(same_tails(a,da,b,db),2),(same_tails(b,db,a,da),0)):
        if not pair or min(pair)<CUTOFF or pair[0]==pair[1] or not all(map(is_prime,pair)):
            continue
        p,q = (*left,*pair[:on_left]),(*right,*pair[on_left:])
        identities = witness_identities(p,q)
        if all(x==y for x,y in identities):
            assert reciprocal_sum(p)*reciprocal_sum(q)==1
            raise ArithmeticError(f"Witness P={p}, Q={q}, identities={identities}, product=1/1")


def mass_partitions(d,primes,lower,upper,scale):
    weights = [(2*scale+p)//(2*p) for p in primes]
    errors = [w*d-scale*(d//p) for p,w in zip(primes,weights)]
    low = -(-(scale*lower+sum(min(0,e) for e in errors))//d)
    high = (scale*upper+sum(max(0,e) for e in errors))//d
    subsets,nodes = subset_sums(weights,low,high)
    exact = [bits for bits in subsets if lower<=sum(d//p for p,b in zip(primes,bits) if b)<=upper]
    return nodes,len(subsets),exact


def check_base(case):
    d,a,primes = case
    disc = a*a-4*d*d
    assert disc>0
    max_defect = 21*d//(10*CUTOFF)
    lower = (a+isqrt(disc))//2+1
    upper = (a+isqrt(disc+4*d*max_defect))//2
    nodes,rounded,partitions = mass_partitions(d,primes,lower,upper,8*CUTOFF)
    for bits in partitions:
        left = tuple(p for p,b in zip(primes,bits) if b)
        right = tuple(p for p,b in zip(primes,bits) if not b)
        check_partition(left,right)
    return nodes,rounded,len(partitions)


if __name__=="__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--workers",type=int,default=1)
    args = parser.parse_args()
    if not __debug__ or args.workers<1:
        parser.error("use assertions and at least one worker")
    primes = [p for p in range(2,801) if is_prime(p)]
    nodes = subsets = partitions = 0
    with ProcessPoolExecutor(max_workers=args.workers) as workers:
        for count,(visited,rounded,exact) in enumerate(workers.map(check_base,tail_bases(primes,CUTOFF),chunksize=8),1):
            nodes += visited
            subsets += rounded
            partitions += exact
            if count%5000==0:
                print(f"{count} of 49961 bases checked",flush=True)
    assert count==49_961
    print(f"{count} bases, {nodes} nodes, {subsets} rounded subsets, {partitions} exact partitions, zero witnesses")
