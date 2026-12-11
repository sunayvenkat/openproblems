# Three split primes and the cyclic square system

**Status, December 1, 2026.** This note works on estimate A of the [Erdős 829 proof checklist](../reports/Erd%C5%91s%20829%20proof%20checklist.md): prove \(P_d(q)\ll(\log(2dq^3))^A\), with absolute constants, for every cube-free \(d\) and every \(q\). **A is still open.** Nothing here proves it. The note closes part of one gap left in the small-support results and records why the remaining part cannot be closed by congruences.

Write \(N=dq^3\), let \(P(N)=P_d(q)\) count unordered positive coprime pairs \(a^3+b^3=N\), and let \(s_+\) count the distinct primes \(p\equiv1\bmod3\) dividing \(N\). The [small-support argument](primitive-meridians-and-units.md#an-exact-small-support-consequence) gives \(P(N)\le1\) when \(s_+\le2\). When \(s_+=3\) it gives \(P(N)\le2\), except possibly when

\[
 N=9u_1u_2u_3,\qquad u_i \text{ the three full split prime powers},
\]

and, for each cyclic permutation \((i,j,k)\) of \((1,2,3)\),

\[
 4u_ju_k-3u_i^2 \text{ is a perfect square.}\tag{1}
\]

In that case three pairs can occur, with coordinate sums \(3u_1,3u_2,3u_3\).

## Why the exception has exactly this shape

This section re-derives the exception, so the computation below rests on a checked statement.

For a coprime positive pair put \(s=a+b\) and \(Q=a^2-ab+b^2\). Every full prime power of \(N\) other than at 3 lies in exactly one of \(s,Q\), and only split primes can divide \(Q\). If \(3\mid N\) then \(3\mid s\) and \(3\parallel Q\). So \(Q=c_3\prod_{p\in S}p^{v_p(N)}\), where \(c_3\in\{1,3\}\) depends only on \(N\) and \(S\) is the set of split primes in \(Q\). The set \(S\) determines \(Q\), then \(s=N/Q\), then the pair.

Since \(s^2/4\le Q<s^2\), every \(Q\) lies in \([4^{-1/3}N^{2/3},N^{2/3})\). Distinct pairs have nested-free, pairwise intersecting sets \(S\). On three primes, three such sets must be \(\{1,2\},\{1,3\},\{2,3\}\). Write \(N=I'c_3u_1u_2u_3\), where \(I'\) collects the factors common to every \(s\). Then \(Q_i=c_3u_ju_k\) and \(s_i=I'u_i\).

Multiplying the three lower bounds \(Q_i\ge(N^2/4)^{1/3}\) gives \(I'^2\le4c_3\). Multiplying the three upper bounds \(Q_i<N^{2/3}\) gives \(I'^2>c_3\).

- If \(c_3=1\), then \(I'=2\). The lower bounds become \(u_ju_k\ge u_i^2\) for all \(i\). Their product is an equality, so each is an equality. That forces \(a_i=b_i\), so \(N=2\).
- If \(c_3=3\), then \(3\mid I'\) and \(3<I'^2\le12\), so \(I'=3\). Hence \(N=9u_1u_2u_3\), \(s_i=3u_i\), \(Q_i=3u_ju_k\), and \((4Q_i-s_i^2)/3=4u_ju_k-3u_i^2\). This is (1).

Conversely, a solution of (1) in pairwise coprime split prime powers gives three coprime positive pairs at \(9u_1u_2u_3\). Positivity holds because \(u_ju_k<3u_i^2\) whenever (1) holds, as shown next.

**Size constraint.** Order \(x=\min u_i\le y\le z=\max u_i\). The equation for \(z\) needs \(4xy>3z^2\), and \(y\le z\) gives \(z<4x/3\). So all three \(u_i\) lie within a ratio of \(4/3\).

## The Eisenstein form of the system

Let \(\omega^2+\omega+1=0\). Equation (1) says \(4u_ju_k=t_i^2+3u_i^2\), so \(\rho_i=(t_i+u_i\sqrt{-3})/2\) is an Eisenstein integer of norm \(u_ju_k\). When the \(u\)'s are pairwise coprime powers of split primes, \(\rho_i\) is divisible by no rational prime. Hence

\[
 \rho_i=\varepsilon\,\alpha_j\,\alpha_k^{\pm1\,\text{(conjugate)}},\qquad N(\alpha_j)=u_j,\ N(\alpha_k)=u_k,
\]

with \(\varepsilon\) one of the six units. If \(\alpha_j\alpha_k^{(\pm)}=X+Y\sqrt{-3}\), the three unit classes give \(u_i\in\{|2Y|,|X-Y|,|X+Y|\}\). Thus any two of the prime powers determine the third up to six choices. This turns a search over triples into a search over pairs.

## No congruence obstruction exists

A direct search over all triples \(x\le y\le z\) with \(x\le10^5\), \(\gcd(x,z)=1\), found the following primitive solutions of (1):

| \(x\) | \(y\) | \(z\) | Residues mod 3 |
|---:|---:|---:|---|
| 1 | 1 | 1 | trivial |
| 39 | 49 | 49 | not pairwise coprime |
| 201 | 217 | 223 | \(3\mid x\) |
| 211 | 273 | 277 | \(3\mid y\) |
| 1821 | 1939 | 1957 | one is \(0\) |
| 4429 | 5239 | 5529 | one is \(0\) |
| 8697 | 9211 | 9709 | one is \(0\) |
| 11023 | 13081 | 13449 | one is \(0\) |
| **13237** | **17581** | **17593** | **all \(1\)** |
| 18361 | 19417 | 21243 | one is \(0\) |
| 21349 | 22981 | 25023 | one is \(0\) |
| 24301 | 30451 | 31341 | one is \(0\) |
| 37297 | 42753 | 43729 | one is \(0\) |
| 60409 | 67053 | 68857 | one is \(0\) |
| 67327 | 68961 | 78673 | one is \(0\) |
| **73261** | **93457** | **95119** | **all \(1\)** |
| 97969 | 97969 | 112879 | not pairwise coprime |

Two rows are pairwise coprime with every entry \(\equiv1\bmod3\), which is what split prime powers satisfy. Both give integers with exactly three coprime positive pairs whose sums are \(3u_i\):

- \(N=9\cdot13237\cdot17581\cdot17593=36\,848\,138\,663\,889=3^2\cdot7\cdot31\cdot61\cdot73\cdot241\cdot17581\). Pairs \((6518,33193),(25342,27401),(25625,27154)\).
- \(N=9\cdot73261\cdot93457\cdot95119=5\,861\,306\,924\,594\,667=3^2\cdot7\cdot13^2\cdot61\cdot73\cdot79\cdot1201\cdot1303\). Pairs \((40148,179635),(119744,160627),(134866,150491)\).

Here \(13237=7\cdot31\cdot61\) and \(17593=73\cdot241\), so these inputs have six and seven split primes, not three. Consequence: (1) is solvable in pairwise coprime integers \(\equiv1\bmod3\). No argument using only congruences can exclude the exception. What remains is whether (1) has a solution in which **each \(u_i\) is a single prime power**.

## The prime-power search

For every pair of split prime powers \(u_j<u_k<4u_j/3\) up to \(B\), the Eisenstein form gives the six candidates for \(u_i\). Each candidate that is a split prime power, at a prime different from the other two, is tested against all of (1). The direct search above serves as a control: with \(u_i\) left unrestricted, the method recovers \(273\) from \((211,277)\).

First result, for \(B=2\cdot10^6\): there are 74,541 split prime powers. The search tested 194,157,683 candidate triples and found **no** prime-power solution of (1). The run used double-precision arithmetic, which is exact here because every product stays below \(2^{53}\). It used a slightly looser ratio cutoff than the verifier, so it tested a superset of the verifier's candidates.

A second run extended this to \(B=4.5\cdot10^7\). It tested 25,217,057,259 further candidate triples with largest entry in \((2\cdot10^6,4.5\cdot10^7]\) and found **no** prime-power solution. It ran on parallel worker threads and took 9,177 seconds. Every product stays below \(2^{53}\) while \(B\le4.7\cdot10^7\), so double precision is still exact.

**Consequence.** Suppose \(N\) has exactly three distinct split prime divisors and \(P(N)\ge3\). Then the largest \(u_i\) exceeds \(B\), and the other two exceed \(3B/4\). So \(N>9B(3B/4)^2=81B^3/16\). With \(B=4.5\cdot10^7\): **every \(N\le4.6\cdot10^{23}\) with exactly three split prime divisors has \(P(N)\le2\).** The value \(2\) is attained at \(1729=7\cdot13\cdot19\).

## Large solutions from an elliptic fibration

Equation (1) defines a K3 surface: three quadrics \(t_i^2=4u_ju_k-3u_i^2\) in \(\mathbb P^5\). The difference of the first two gives
\[
 t_1^2-t_2^2=(u_2-u_1)(4u_3+3u_1+3u_2),
\]
so the pencil \(u_1-u_2=\lambda(t_1-t_2)\), \(t_1+t_2=-\lambda(4u_3+3u_1+3u_2)\) is an elliptic fibration. Each fiber is a conic in \((u_1,u_3,t_1)\) with the third quadric on top, which is a quartic \(Y^2=F(m)\) in the conic parameter. Every known solution and its 48 sign and order symmetries lie on such fibers. Parabolas through three known points of a fiber give a fourth point. Iterating this from the 16 solutions in the table produced several hundred new positive primitive solutions with 10 to 400 digits. The smallest new ones are
\[
 (8340773401,\ 10890800881,\ 10890800881),\qquad (1007211426481,\ 1027034233141,\ 1041759378961).
\]

None of these is a prime-power solution. Prime-power entries are rarer than chance would suggest. In a sample of 360 generated solutions only 8 had any prime-power entry, and only \((211,273,277)\) had two pairwise coprime ones, with \(3\mid273\). A separate search with \(u_1\) unrestricted and \(u_2,u_3\) split prime powers up to \(1.5\cdot10^7\) found two such triples, \((211,273,277)\) and \((585273,660379,717841)\). In both the free entry is divisible by 3, which excludes it. The coordinate quadratics on the 192 fibers tested are irreducible, so the fibration itself does not force composite entries. The cause of the scarcity is not known.

## What the heuristic says

The primitive solutions of (1) with \(\min u_i\le X\) number 4, 12 and 17 at \(X=1500,\ 3\cdot10^4,\ 10^5\). This fits \(0.011(\log X)^3\), which gives 4.3, 12.1 and 16.8. Suppose a solution near \(X\) has all three entries prime powers with probability about \((c/\log X)^3\). Then the expected number of prime-power solutions up to \(X\) grows like \(0.033\,c^3\log\log X\). This diverges, but \(\log\log X\) increases by only 2.6 between \(4.5\cdot10^7\) and \(10^{100}\). With the observed eligible fraction of about \(1/8\) and \(c\approx2\), the expected count in that range is below one.

So the heuristic predicts that prime-power solutions exist, but possibly only beyond any searchable range. It also predicts that no finite search can settle the question. Neither a solution nor a proof of non-existence is in hand. **Whether \(P(N)\le2\) for every \(N\) with exactly three split primes remains open.**

## Four and five split primes: what sizes alone allow

The two size bounds on each \(Q_S\) are linear in the logarithms \(y_i=\log u_i\) and \(w=\log I'\). For a family \(\mathcal F\) of supports to occur, the system
\[
 -\log4<3\Bigl(\log c_3+\sum_{i\in S}y_i\Bigr)-2\Bigl(\sum_i y_i+w+\log c_3\Bigr)<0\qquad(S\in\mathcal F),
\]
with \(y_i\ge\log7\) and \(w\ge0\) (\(w\ge\log3\) when \(c_3=3\)), must be feasible over the reals. Feasibility is inherited by subfamilies, so a pruned depth-first search finds the largest feasible family. The linear program is solved by HiGHS with margin \(10^{-6}\).

| Split primes \(h\) | 3 | 4 | 5 |
|---|---:|---:|---:|
| Largest feasible family | 3 | 4 | 7 |
| Milner's bound for intersecting antichains | 3 | 4 | 10 |

At \(h=5\) the extremal family is the six 3-sets through one prime plus the 4-set of the other four. So \(P(N)\le4\) for four split primes and \(P(N)\le7\) for five, for any inert part and any exponents. Real feasibility ignores integrality. At \(h=3\) with \(3\nmid N\) the integer argument above gives two, while the linear program allows three. Equal weights make all \(\binom h{2h/3}\) middle sets feasible once \(3\mid h\). So these size constraints grow exponentially in \(h\) and say nothing about estimate A.

[Run the search with Python and SciPy](../code/check_829_split_support_lp.py) as `python check_829_split_support_lp.py 5`.

## What this does not do

Estimate A asks for a fixed logarithmic power uniformly. Small-support results control inputs with few split primes. The open case has \(s_+\) of order \(\log N/\log\log N\), with no prime carrying a large share of \(\log N\). There the strongest unconditional bound in these notes is \(\log P(N)\le(0.312418+o(1))\log N/\log\log N\). Every method recorded so far loses a factor exponential in the number of split primes or in the rank. A is a special case of Stewart's conjecture for binary cubic forms, and it is beyond the methods recorded in these notes.

## Exact checks

[`check_829_three_split_primes.mjs`](../code/check_829_three_split_primes.mjs) checks with exact integers that both composite rows satisfy (1), that each \(N\) has exactly three coprime pairs with sums \(3u_i\), and the split-prime counts six and seven. It also checks the two pairs at 1729. It then runs the prime-power search up to a bound given on the command line. The default \(2\cdot10^5\) takes a few seconds and finds no solution.
