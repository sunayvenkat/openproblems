"""Exact checks of the elementary155 reductions; no extremal search."""
from bisect import bisect_right
import json
from pathlib import Path

def sidon(values):
    differences=set()
    for j,b in enumerate(values):
        for a in values[:j]:
            if b-a in differences:return False
            differences.add(b-a)
    return True

for m in range(1,11):
    M=10**m
    A=sorted({0,*(10**i for i in range(m+1)),3*M,3*M+2})
    assert len(A)==m+4 and sidon(A)
    assert A[1]-A[0]==1 and A[-1]-A[-2]==2

def toy_length(m):
    if m==1:return 0
    return m*m+(2*m if m%2==0 else 1)

records=[toy_length(m)+1 for m in range(1,204)]
assert all(a<b for a,b in zip(records,records[1:]))
for j in range(1,101):
    m=2*j
    assert toy_length(m+1)-toy_length(m)==2
    N=toy_length(m)
    assert bisect_right(records,N+3)-bisect_right(records,N)==2
    assert abs(toy_length(m)-m*m)<=2*m

out={'arbitrarily_large_boundary_pattern_proof_checked_examples':10,
     'boundary_gaps':[1,2],'toy_record_gap_examples':100,
     'toy_asymptotic':'L_m=m^2+O(m)',
     'scope':'Elementary Sidon family and abstract record sequence only; no optimality claim and no155 solution.'}
Path(__file__).with_suffix('.json').write_text(json.dumps(out,indent=2)+'\n',encoding='utf-8')
print(json.dumps(out,indent=2))
