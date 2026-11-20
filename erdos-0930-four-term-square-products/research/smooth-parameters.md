# A prime factor of at least 71 in every second balancing index

Let \(B(x)=x(x+1)(x+2)(x+3)\). Suppose \(n,m\) are positive integers, \(n+4\le m\), and \(B(n)B(m)\) is a square. The Pell reduction associates to the pair an integer \(j\). One of the two blocks starts at \((U_j-3)/2\), where
\[
 (3+\sqrt 8)^j=U_j+V_j\sqrt 8 .
\]

**Theorem.** If every prime factor of \(j\) is at most 67, then \((n,m)=(33,1680)\). This holds for every Pell half-index and with both block starts unrestricted. More generally no pair can have \(47,53,\) or \(59\) dividing both \(j\) and its even half-index \(h\). The bounds in the table below on the multiplicities of ten small primes in \(j\) hold even when \(j\) has arbitrarily large prime factors. [Exact certificate](smooth-parameters.py) · [Independent check of local exclusions](smooth-parameters-audit.py)

## Two divisibility tests

Write \(H(x)=x^2+3x+1\), so \(B(x)=H(x)^2-1\) and \(4H(x)+5=(2x+3)^2\). Let \(t\) be the fundamental positive integral Pell half-trace for the common squarefree part of \(B(n)\) and \(B(m)\). Every pair has an odd marked index \(r\) and an even marked index \(2h\). Thus for the odd block start \(o\),
\[
       T_h(t)=V_j,\qquad 4T_r(t)+5=(2o+3)^2 .
\]
Here \(T_i\) is the Chebyshev polynomial of the first kind, \(j\) is odd, \(h<2\cdot10^{14}\), and every prime divisor of \(r\) or \(h\) is at least 37. These results are inputs to the certificate. The small-prime exclusions in degrees 29 and 31 use explicit unconditional class-number certificates. [Odd-index uniqueness](odd-pairs.md) · [Explicit bound on \(h\)](imprimitive-even.md) · [Excluded index primes](prime-indices.md) · [Class-number certificates](class29-31.md)

First, suppose \(\ell\) is an odd prime with \((5/\ell)=-1\) and \(\ell\mid V_d\). If \(d\mid j\), then \(V_d\mid V_j\) by expansion of the powers of \(U_d+V_d\sqrt8\). At \(\ell\) let \(\lambda+\lambda^{-1}=2t\). From \(T_h(t)=0\bmod\ell\) it follows that \(\lambda^h\) has order four. Both \(\lambda\) and \(\lambda^h\) belong to the same split or nonsplit group, of order \(G=\ell-(-1/\ell)\). Indeed \(\lambda^h\ne(\lambda^h)^{-1}\), so its Frobenius action determines that of \(\lambda\). If \((G,h)=1\), then \(\lambda\) itself has order four. The oddness of \(r\) gives \(T_r(t)=0\bmod\ell\), which would make 5 a square modulo \(\ell\). Consequently \(h\) must contain a prime greater than 31 dividing \(G\). The witnesses at \(d=3,7,11,17,19,23,37\) rule out all these divisors of \(j\). [First divisibility test and earlier witnesses](mixed-density.md)

Second, if an odd prime \(p\mid h\), composition gives \(V_j=T_p(w)\) for some integer \(w\). We have \(T_p(X)\equiv X^p\bmod p\), by the Laurent polynomial identity for \(2T_p((z+z^{-1})/2)\), and \(p\mid T'_p(X)\) coefficientwise. Thus \(V_j\equiv w\bmod p\), and Taylor expansion gives
\[
                         T_p(V_j)\equiv V_j\pmod {p^2}.
\]
Suppose also \(p\mid j\) and write \(j=pk\). With \(L=p-(2/p)\), the norm-one Pell unit \(\beta=3+\sqrt8\) satisfies \(\beta^L=1\bmod p\). Raising to the \(p\)-th power gives \(\beta^{pL}=1\bmod p^2\). Thus \(V_{pk}\bmod p^2\) depends only on \(k\bmod L\). The forbidden divisors of \(j\), together with oddness, leave the following small finite checks. Both programs reproduce them by integer arithmetic.

| \(p\) | \(L\) | Permitted residues of \(k\) tested | Residues satisfying \(T_p(V_{pk})=V_{pk}\bmod p^2\) |
|---:|---:|---:|---:|
| 47 | 46 | 22 | 0 |
| 53 | 54 | 18 | 0 |
| 59 | 60 | 20 | 0 |

## Bounding the powers in the index

| \(q\) | 13 | 29 | 31 | 41 | 43 | 47 | 53 | 59 | 61 | 67 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Maximum \(v_q(j)\) | 1 | 4 | 8 | 20 | 4 | 14 | 3 | 4 | 4 | 6 |

For example, if \(47^{15}\mid j\), the prime \(289520360419688837729168233\) divides \(V_j\), has \((5/\ell)=-1\), and has \(G=2^3\cdot3\cdot47^{15}\). The first test forces \(47\mid h\), contrary to the second test. Similarly, the prime \(11238927304351193\) at \(d=47^8\cdot59\) has \(G=2^3\cdot47^8\cdot59\), so this product cannot divide \(j\).

The bound at 41 also uses the size of \(h\). If \(41^{21}\mid j\), two witnesses at 41 and one at \(41^3\) force \(41\cdot12611\cdot51691\mid h\). At \(41^{11}\) a further prime in \(\{47,61,3167,165331,268901047\}\) must divide \(h\). At \(41^{21}\) another prime in \(\{461,45632773861643,18545859816270203539\}\) must do so. These five factors are distinct, giving \(h\ge579091379182747>2\cdot10^{14}\). The other entries follow from the same two tests and are checked against the complete factorizations of \(G\). For every large prime used, the certificate proves primality recursively from explicit multiplicative orders modulo that integer. [Witnesses and primality certificates](smooth-parameters.py)

## The remaining power of five

Under the prime-support hypothesis, write \(j=s5^a\), where \(s\) is coprime to 5. The table gives 99,225,000 possible exponent vectors for \(s\). There is no bound on \(a\). For additional tests, let \(N=\prod q^{\max v_q(j)}\) over the ten table primes. For each prime \(\ell\le8,000,000\) inert in \(\mathbb Q(\sqrt5)\), check \(V_d\bmod\ell\) at \(d=(N,\ell-(2/\ell))\). When it vanishes, repeatedly divide \(d\) by a table prime if it continues to vanish. Whenever this index divides \(s\), the first test still applies. If it forbids the index, discard that \(s\). If it forces a single prime into \(h\), retain this requirement together with all the others. Discard a seed when their product reaches \(2\cdot10^{14}\). The large-prime witnesses from the preceding section are applied as well. This leaves 3,266 seeds. Each discard applies to all multiples of the discarded seed, so pruning while enumerating the exponent vectors is valid.

To treat \(a\), first use \(M=3603600\). The integer \(5^{a+60}\) equals \(5^a\bmod M\) for all \(a\ge3\). For each seed, keep the three exponents \(0,1,2\) as individual integers and the next 60 as representatives of infinite progressions. Use primes for which \(\beta^M=1\bmod\ell\). The residue \(v=V_j\bmod\ell\) then depends only on \(j\bmod M\).

For a nondegenerate \(v\), the relevant group has order \(G=\ell-((v^2-1)/\ell)\). When its prime factors are at most 17, \(h\) is invertible modulo \(G\). If the eigenvalue of \(v\) has order dividing a test modulus \(D\) supported on the same small primes, one and the same residue \(e=r h^{-1}\bmod D\) must make \(4T_e(v)+5\) square at every eligible prime. Both zero and nonzero squares are admitted. Later, if \(q\) is already known to divide \(h\) and \(q\mid G\), the additional necessary test is \(T_{G/q}(v)=1\bmod\ell\). All these tests skip \(v=\pm1\). [Derivation of the common-exponent test](mixed-search.md)

The initial tests leave 66 residues of \(j\bmod M\) and 217 pairs of seed and exponent class. For a later modulus \(L\) of the exponent \(a\), a prime of Pell-unit order \(d\) is usable on every tail class as soon as \(5^{3+L}=5^3\bmod d\). A test on a single class \((s,b)\), \(a\equiv b\bmod L\), can use the weaker condition \(d\mid s5^b(5^L-1)\) with \(b\) its first representative at least 3. The three individual exponents need no periodicity condition. Refining \(L\) can increase the class count by splitting one infinite progression into several.

| Modulus for \(a\) | Classes before testing | Classes after testing |
|---:|---:|---:|
| 60 | 217 | 10 |
| 120 | 14 | 11 |
| 240 | 17 | 3 |
| 720 | 3 | 2 |

The final pairs \((s,a)=(1,0),(1,1)\) both have individual exponents. They give \(j=1,5\). The first gives a block starting at zero. The second gives start 1680 and has the unique partner 33 by odd-index uniqueness. Direct evaluation gives \(B(1680)=2378^2B(33)\). [Main certificate](smooth-parameters.py) · [Known pair, Bauer and Bennett, §4](https://www.math.ubc.ca/~bennett/Erdos-Graham.pdf#page=4)

## Counterchecks and comparison with earlier work

A second implementation reconstructs each restrictive mask from the algebra \(\mathbb F_\ell[u]/(u^2-v^2+1)\), using the element \(v+u\). It enumerates its exact order and tests squares with Euler's criterion. It also advances the original Pell pair by \(\beta^2\) to verify the indexing convention. It checked 1,659 restrictive tables, 34,586 distinct entries within them, and every prime-power test used in the final sieve. It recovered the same two parameters. This checks the finite arithmetic separately from the prior bounds on \(r,h\). [Independent arithmetic audit](smooth-parameters-audit.py)

A separate review enumerated the image of \(T_p\) on all inputs modulo \(p^2\). Its cardinalities at \(p=47,53,59\) were \(47,53,59\), respectively. The eligible Pell values took \(22,18,6\) distinct residues, respectively, and all three intersections were empty. The review also reconstructed the split groups with primitive roots and the nonsplit groups by direct quadratic-field multiplication. All 4,538,671 masks checked across 432 primes agreed, including masks that imposed no restriction.

Bauer and Bennett give the pair \((33,1680)\) and construct infinitely many examples with three or more four-term blocks. Tengely proves uniqueness when the gap between two starts is at most \(10^6\). Luca and Walsh bound the number of solutions in a fixed Pell field. I found no classification by the prime factors of \(j\) in these works. The present theorem leaves the possibility of a second pair with a prime at least 71 in its balancing index. [Bauer and Bennett](https://www.math.ubc.ca/~bennett/Erdos-Graham.pdf) · [Tengely, Theorem 2](https://shrek.unideb.hu/~tengely/ErdosGraham-I.pdf#page=2) · [Luca and Walsh](https://hrcak.srce.hr/file/27924)

A fixed list of direct modular square tests cannot remove the support restriction. Put \(\beta=3+\sqrt8\). For any finite list of moduli let \(L\) be a common multiple of the orders of \(\beta\) in the corresponding finite quadratic rings \((\mathbb Z/m\mathbb Z)[X]/(X^2-8)\). There are arbitrarily large primes \(q\equiv1\bmod L\). For \(L>1\), one can take a prime factor of \(\Phi_L(x)\) with \(x\) a large multiple of \(L\) and of the previously chosen primes. The factor divides neither \(x\) nor \(L\), and the order of \(x\) modulo it is \(L\). At \(j=q\), the coefficient of \(X\) gives \(V_j\equiv V_1=1\) at every modulus, so \(4T_r(V_j)+5\equiv9\) for every \(r\). Deciding the square condition over the integers at such prime indices is one remaining case.

