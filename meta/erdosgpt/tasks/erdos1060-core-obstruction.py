"""Refute a proposed auxiliary bound, not Erdos problem 1060.

Write h(k)=k*sigma(k), and let B(n) count powerful divisors P of n with
h(P)|n. For the first t odd primes p, put N_t=product h(p**2).
Every P_S=product_{p in S} p**2 is a counted divisor, so B(N_t)>=2**t.
The prime number theorem gives log N_t=(4+o(1))*t*log(t). Consequently
liminf log B(N_t)*log log N_t/log N_t >= log(2)/4 > 0.
Thus B(n)=exp(o(log n/log log n)) is false, even for odd n.

This is the sufficient-lemma proposal in section 6, equation (6.2), of
https://www.erdosproblemaday.com/report/1060, not the bound in Kominers's
paper and not the actual fibre count f(n) of the catalog problem.
Among these 2**t witnesses, only the full subset can have a squarefree
completion: N_t/h(P_S) is odd, whereas h(s) is even for squarefree s>1.
Other powerful cores may exist; no assertion f(N_t)=1 is made.
"""

from itertools import product
import json
from math import isqrt, log, prod
from pathlib import Path


def check(primes):
    assert len(set(primes)) == len(primes)
    assert all(p > 2 and all(p % d for d in range(2, isqrt(p) + 1)) for p in primes)
    target = prod(p*p*(p*p+p+1) for p in primes)
    witnesses = set()
    completable = []
    for selected in product((False, True), repeat=len(primes)):
        support = [p for p, used in zip(primes, selected) if used]
        core = prod(p*p for p in support)
        divisors = [prod(p**e for p, e in zip(support, exponents))
                    for exponents in product(range(3), repeat=len(support))]
        assert len(set(divisors)) == len(divisors)
        assert all(core % d == 0 for d in divisors)
        value = core * sum(divisors)
        assert target % core == 0 and target % value == 0
        quotient = target // value
        assert quotient % 2 == 1
        if quotient == 1:
            completable.append(core)
        else:
            assert quotient > 1
        witnesses.add(core)
    assert len(witnesses) == 2**len(primes)
    assert completable == [prod(p*p for p in primes)]
    return dict(primes=primes, target=target, counted_witnesses=len(witnesses),
                witnesses_with_possible_squarefree_completion=len(completable),
                known_preimage=completable[0],
                normalized_log_lower_bound=len(primes)*log(2)*log(log(target))/log(target))


if __name__ == "__main__":
    primes = (3, 5, 7, 11, 13, 17, 19, 23)
    rows = [check(primes[:t]) for t in range(1, len(primes) + 1)]
    assert rows[1]["target"] == 90675
    assert rows[1]["counted_witnesses"] == 4
    result = dict(full_solution=False, refuted_statement="auxiliary B(n) little-o bound",
                  exact_witness_checks=rows)
    Path(__file__).with_suffix(".json").write_text(json.dumps(result, indent=2) + "\n",
                                               encoding="utf-8")
    print(json.dumps(result, indent=2))
