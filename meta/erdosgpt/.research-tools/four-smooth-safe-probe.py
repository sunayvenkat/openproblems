from math import gcd, isqrt, lcm, log
import sys

base = int(sys.argv[1])
bound = int(sys.argv[2])
small = [p for p in range(2,base+1) if all(p % q for q in range(2,isqrt(p)+1))]
def isprime(n):
    if any(n % q == 0 for q in (3,5,7,11,13,17,19,23,29,31,37,41,43)):
        return False
    return all(pow(a,(n-1)//2,n) in (1,n-1) for a in (2,3,5,7,11,13,17))

def smooth(i, prod):
    if i == len(small):
        yield prod
        return
    while prod <= bound:
        yield from smooth(i+1, prod)
        prod *= small[i]

M = 1
N = 0
for d in smooth(0,4):
    if d < 50010:
        continue
    if isprime(d-1) and isprime(2*d-1):
        N += 1
        M = lcm(M,2*d)
print('count',N,'bits of M',M.bit_length(),'power ten gain',(N*log(9/8)-log(M))/log(10))
