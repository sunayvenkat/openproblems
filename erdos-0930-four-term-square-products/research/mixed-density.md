# Gaps between possible Pell parameters for two four-term blocks

Write \((3+\sqrt8)^j=U_j+V_j\sqrt8\). Call an index \(j\ge1\) admissible if \(4T_r(V_j)+5\) is a square for some positive odd integer \(r\). Outside an effectively finite set, every pair of four-term blocks with square product has an earlier start \((U_j-3)/2\) with an admissible odd index \(j\), and each such index supports at most one pair. The first assertion uses the uniform bound for the even half-index, and the second uses uniqueness of the odd block. [Pell reduction and earlier-start count](evenindex.md) · [Odd-index uniqueness](odd-pairs.md)

## A second pair requires a prime at least 29 in its Pell parameter

**Theorem.** For arbitrary positive starts and arbitrary Pell indices, the only parameter composed of primes through 23 that supports a pair is \(j=5\), for the known pair \((33,1680)\). In particular every other parameter has some prime divisor at least 29. This classifies infinitely many possible even-block starts with no bound on their partners. [Run the exact verifier with `--smooth`](mixed-density.py) · [Known example](https://personal.math.ubc.ca/~bennett/Erdos-Graham.pdf)

Let \(t\) denote the fundamental integral Pell half-trace. The even and odd blocks yield \(V_j=T_h(t)\) and \(4T_s(t)+5=(2o+3)^2\). Both \(s,h\) are coprime to every prime in \(S=\{2,3,5,7,11,13,17\}\), and \(j\) is odd. If \(p\mid V_q\), then \(p\mid V_j\) whenever \(q\mid j\). The following rows use \(p\) with \((5/p)=-1\). The final column is the order of the finite-field group containing an eigenvalue of half-trace zero, namely \(G=p-({-1}/p)\). The table follows by the recurrence for \(V_j\) and Euler's criterion. [Prime-index exclusions](prime-indices.md) · [Cubic and quartic exclusions](indices.md)

| \(q\) | \(p\) | \(G\) |
|---:|---:|---:|
| 3 | 7 | 8 |
| 7 | 13 | 12 |
| 11 | 23 | 24 |
| 17 | 103 | 104 |
| 19 | 37 | 36 |
| 23 | 47 | 48 |
| 169 | 1013 | 1012 |

If \(q\mid j\), the fundamental eigenvalue \(\lambda\) has \(\lambda^h\) of order four. This nondegenerate half-trace selects the same group for \(\lambda\) and \(\lambda^h\). In the first six rows \(h\) is coprime to \(G\), so \(\lambda\) also has order four. Its odd power then has trace zero, contradicting \((5/p)=-1\). In the last row \(G=4\cdot11\cdot23\). The same reasoning forces \(23\mid h\) whenever \(169\mid j\). Necessarily \(j=5^a13^b\), with \(a,b\ge0\), if its primes are at most 23.

The especially simple test \((5/p)=-1\) at a divisor of \(V_j\) cannot exclude a single power of 5 on the fundamental branch. Indeed
\[
 V_{5m}/V_m=(4U_m^2-2U_m-1)(4U_m^2+2U_m-1),\qquad
 4(4U_m^2\pm2U_m-1)+5=(4U_m\pm1)^2.
\]
Thus the set of prime divisors inert in \(\mathbb Q(\sqrt5)\), with their multiplicities, is identical for \(V_{5m}\) and \(V_m\). Since \(V_1=1\), all powers of 5 escape this test.

For the complete test take \(Q=3{,}603{,}600\). Close the residues 1 and 13 under multiplication by 5 modulo \(Q\) to represent \(b=0,1\). Their union has 124 residues. Close 169 under multiplication by 5 and 13 to represent \(b\ge2\), obtaining 480 residues. The positive exponents run to infinity and each finite closure is exhaustive by induction. For each odd prime \(p\le5000\), iterate \(V_{2k+1}\) with initial values 1 and 35 and recursion \(v_{k+2}=34v_{k+1}-v_k\). Use \(p\) only if the period of this pair divides \(Q/2\). Thus every test depends only on the residue of \(j\pmod Q\).

In the second set, \(23\mid h\). At a nondegenerate half-trace \(v=V_j\bmod p\), its eigenvalue belongs to the group of order \(G=p-((v^2-1)/p)\). If \(23\mid G\), a necessary condition is \(T_{G/23}(v)=1\): the eigenvalue is an \(h\)-th power in that group. This leaves 38 of the 480 residues. Reunite the two sets and apply the common exponent test for each modulus \(L\) in the table. Use a local trace only when \(G\) has all its prime factors in \(S\) and the eigenvalue's order divides \(L\). With \(e=sh^{-1}\pmod L\), the same unit \(e\) must make \(4T_e(v)+5\) square, allowing zero, at all such primes. Here \(e\) and \(-e\) give the same trace. Degenerate traces impose no test. This is a necessary test with arbitrary \(s,h,t\). [Proof of the common exponent test](mixed-search.md)

| \(L\) | 720 | 2520 | 7920 | 10080 | 9360 | 12240 | 21840 | 18480 | 600 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Residues remaining | 46 | 18 | 15 | 10 | 8 | 8 | 4 | 3 | 2 |

The last two residues are 1 and 5. Since \(13\cdot25\mid Q\), the only integers \(5^a13^b\) in these classes are the actual integers 1 and 5. The first yields even-block start zero. The second yields start 1680, and the odd-index uniqueness in its field gives its unique partner 33. An independent enumeration generated the full Pell pair modulo each prime and counted the period of each half-trace directly by the Chebyshev recurrence. It reproduced the 38 survivors of the 23rd-power test and all nine entries in the table. [All-height odd-index proof](odd-pairs.md) · [Periodic residue calculation](mixed-density.py)

## The 47-smooth parameters

**Theorem.** Suppose that every prime divisor of \(j\) is at most 47. Any pair other than \((33,1680)\) then has even half-index \(h\) divisible by at least one of
\[
                       41,\quad953,\quad1931,\quad11353,\quad42473 .
\]
In particular, when \(h=1\), the known example is the only pair in this infinite family. A second pair on that branch requires a prime divisor of \(j\) at least 53. [Exact verifier, option \(\texttt{--smooth47}\)](mixed-density.py)

For each row below a rational prime \(\ell\) divides \(V_q\) and has \((5/\ell)=-1\). If \(q\mid j\), then \(\ell\mid V_j\). An eigenvalue of \(T_h(t)\bmod\ell\) has order four, as in the preceding proof. Unless \(h\) shares a prime with \(G=\ell-(-1/\ell)\), the odd partner would give a square congruent to the nonresidue 5. All prime divisors of \(h\) exceed 23 by the marked-index theorem. The table records every remaining possibility in \(G\). [Prime-index theorem](prime-indices.md)

| Divisor \(q\) of \(j\) | Witness \(\ell\) | Possible prime divisor of \(h\) from \(G\) |
|---:|---:|---:|
| \(13^2\) | 1,013 | none |
| \(29^2\) | 45,413 | 11,353 |
| \(31\) | 865,087 | 1,931 |
| \(37\) | 223 | none |
| \(41\) | 2,297 | 41 |
| \(43\) | 11,437 | 953 |
| \(47^3\) | 1,868,813 | 42,473 |

Assume \(h\) avoids the five stated primes. Combining this table with the earlier rows for \(3,7,11,17,19,23\) gives \(j=5^a13^b29^c47^d\), with \(a\ge0\), \(0\le b,c\le1\), \(0\le d\le2\). For each of the twelve seeds \(13^b29^c47^d\), close its residue modulo \(M=3,603,600\) under multiplication by 5. Their union has 744 elements. The finite exponent tests above apply to arbitrary \(h\). Use the primes through 5,000 and the three additional primes 5,281, 7,699 and 13,859 for which \((3+\sqrt8)^M\equiv1\). Only fields satisfying this periodicity condition enter the test. The successive counts for the eight moduli in the earlier table, ending at 18,480, are \(170,50,23,14,12,12,8,4\). The four surviving residues are \(1,5,976625,2778425\).

For the last check take exponent modulus \(360360\) and the ten rational primes \(419,991,313,131,911,937,71,571,659,1429\). For each of the two larger residues there are successively \(12960,5184,2160,864,340,128,40,12,4,0\) compatible units \(e\) up to sign. Thus only 1 and 5 survive. Among the twelve complete orbits only the seed 1 meets these residues. Since \(25\mid M\), the only powers of 5 in those classes are 1 and 5 themselves. The former gives start zero and the latter gives the known pair. This proves the theorem.

## A limit on searching for small prime obstructions

**Proposition.** Fix a modulus \(M\ge1\). For infinitely many primes \(q\equiv1\bmod M\), every prime factor of \(V_{5q}/V_5\) exceeds \(c_M q\log q/\log\log q\) for some \(c_M>0\). The parameters \(j=5q\) can simultaneously agree with \(j=5\) in any prescribed finite collection of modular tests for the even block. Thus a search for an inert prime of size \(O(j)\) in \(V_j\) can miss arbitrarily large parameters that also pass those tests.

**Proof.** For an odd prime \(\ell\), let \(z_\ell\) be the least positive index with \(\ell\mid V_{z_\ell}\). In \(\mathbb F_{\ell^2}\) this is the multiplicative order of \((3+\sqrt8)^2\). Frobenius fixes \(3+\sqrt8\) or inverts it according to \((2/\ell)\), so \(z_\ell\mid\ell-(2/\ell)\). If \(\ell\mid V_{5q}\), then \(z_\ell\mid5q\). The known factors \(V_5=29\cdot41\) have \(z_\ell=5\). For \(q>41\), the binomial expansion of \((U_5+\sqrt8 V_5)^q\) gives \(V_{5q}/V_5\equiv qU_5^{q-1}\not\equiv0\bmod\ell\) at both of them. The quotient is odd. Since \(V_1=1\), every prime divisor of the quotient has \(z_\ell=q\) or \(5q\), hence \(\ell\equiv\pm1\bmod q\). [Rank of apparition and lifting](imprimitive-even.md)

Fix a large integer \(A\). For each of the \(2A\) forms \(aX\pm1\), \(1\le a\le A\), choose a distinct auxiliary prime above \(A\) coprime to \(M\). They may all be chosen \(\ll_M A\log(2A)\) by the prime number theorem. Prescribe a nonzero residue of \(X\) making its assigned form vanish at that prime. Also prescribe \(X\equiv1\bmod M\) and \(X\equiv-1\bmod b\) for a further prime \(b\) more than twice the largest auxiliary prime and of comparable size. The Chinese remainder theorem gives a reduced residue class. Its least prime \(q\) exceeds every auxiliary prime by at least two. Hence every \(aq\pm1\) in the list is composite. Each prime \(\ell\mid V_{5q}/V_5\) therefore has \(\ell>Aq-1\). For each fixed \(A\), Dirichlet's theorem also gives infinitely many primes in the same progression.

The progression modulus has logarithm \(O_M(A\log(2A))\). Linnik's least-prime theorem therefore gives \(\log q\ll_M A\log(2A)\), which implies \(A\gg_M\log q/\log\log q\). The constructed primes tend to infinity with \(A\), proving the bound. For finitely many even-block congruences, enlarge \(M\) by their Pell periods. Then \(5q\equiv5\bmod M\). Finitely many joint square tests can also be met with arbitrarily large prime odd indices \(r\), by taking \(r\equiv1\) modulo the Chebyshev periods at \(V_5\). Both recurrence matrices have determinant one, so their periods exist modulo every test modulus. These congruences provide no square in the integers. [Xylouris, least primes in arithmetic progressions](https://arxiv.org/abs/0906.2749)

## An explicit upper density for the earlier start

Let \(N(X)\) count pairs with earlier start at most \(X\), allowing any later start. Then
\[
 N(X)\le\frac{D}{\log(3+\sqrt8)}\log X+O(1),\qquad
 D=\frac{23879158770762153070965815327}{251324446930571546967772262425500}<0.000095014.
\]
This is a periodic upper bound on the permissible indices of the earlier block. The estimate counts all heights because there are only finitely many exceptions to the branch \(h=1\), the map \(j\mapsto(U_j-3)/2\) increases, and the number of available \(j\) through \(X\) is \((\log X)/\log(3+\sqrt8)+O(1)\). [Uniform reduction](evenindex.md) · [Run the exact density calculation without arguments](mixed-density.py)

For reproducibility, set \(k=(j-1)/2\) and \(B=720720\). For each modulus \(D'\) of \(k\) used below, take all odd primes through 5000 for which the period of \(V_{2k+1}\) modulo \(p\) divides \(D'\). Apply the first eight exponent moduli in the preceding table. Because \(h=1\), every nondegenerate local trace of order dividing \(L\) can now be tested, regardless of the other prime factors of the full group order. This leaves 4,984 classes \(a\bmod B\). For each
\[
 F\in\{8,9,25,7,11,13,17,19,23,29,31,37,41,43,47,53,59,61,67,71\}
\]
repeat the tests at modulus \(D'=BF\), and let \(c_F(a)\) count the surviving lifts of \(a\bmod B\). The integers \(F\) are pairwise coprime. Conditional on \(k\equiv a\pmod B\), the residue of \((k-a)/B\) is uniform and independent across these moduli. Therefore the exact density of the computed periodic superset, including the factor \(1/2\) for odd \(j\), is
\[
 \frac1{2B}\sum_{a\bmod B}\prod_F\frac{c_F(a)}F=D.
\]
Each exponent modulus and each lift test is necessary individually, so allowing different representatives of the exponent across these tests preserves the upper bound. The earlier coefficient from the simple coprimality test was \(40/161\) in place of \(D\). [Earlier-state count](evenindex.md) · [Exact fractions and recurrences](mixed-density.py)

## Every arithmetic progression has arbitrarily long inadmissible runs

For any fixed \(M\ge1\), any residue \(a\), and any finite list of integer offsets \(h_1,\ldots,h_k\), there is an infinite arithmetic progression of integers \(b\) such that every positive \(a+M(b+h_i)\) is inadmissible. Moreover, for any \(0<c<1/4\) every interval of \(J\) consecutive positions in \(a+M\mathbb Z\) contains at least \(\lfloor c\log J/\log\log J\rfloor\) consecutive inadmissible positions, once \(J\) is sufficiently large in terms of \(M,c\). Both statements concern all positive odd exponents simultaneously.

**A prime excluding a multiple.** If \(p\equiv7\pmod{40}\), then \((2/p)=1\), \((5/p)=-1\), and \(d_p=(p-1)/2\) is odd. Choose a square root of 2 in \(\mathbb F_p\). The two images of \(3+\sqrt8\) are \((1\pm\sqrt2)^2\), so their orders divide \(d_p\). It follows that \(p\mid V_j\) whenever \(d_p\mid j\). Since every odd Chebyshev polynomial \(T_r(x)\) is divisible by \(x\), a square \(4T_r(V_j)+5\) would give a square congruent to 5 modulo \(p\), which is impossible. The same proof works whenever the actual rank of appearance of \(p\) divides \(j\).

**Qualitative proof.** Given a positive integer \(D\), require \(p\equiv7\pmod{40}\) and \(p\equiv-1\pmod\ell\) for each prime \(\ell\mid D\) other than 2 and 5. These congruences form a reduced residue class, so Dirichlet's theorem gives infinitely many such primes. Then \(\gcd(d_p,D)=1\), including at 2 and 5. Starting with \(D=M\), adjoin successive \(d_p\) to the product to obtain \(k\) pairwise coprime \(d_i\), each coprime to \(M\). The Chinese remainder theorem solves \(a+M(b+h_i)\equiv0\pmod{d_i}\) simultaneously in \(b\). In particular every residue class allowed by any nonempty finite modular sieve loses the same positive proportion \(1/d_p\) on adding a suitable new prime. The excluded runs give lower Banach density zero for the admissible indices inside every progression.

**Quantitative proof.** Fix \(c<\eta<1/4\). Among primes \(p\in[x/2,x]\) congruent to 7 modulo 40, there are \(\gg_\eta x/(\log x)^2\) for which every prime divisor of \(d_p\) exceeds \(x^\eta\). Here are the parameters in the lower-bound linear sieve. For squarefree \(d\) coprime to 10, the condition \(d\mid d_p\) picks the single reduced prime class \(p\equiv1\pmod d,\ p\equiv7\pmod{40}\). Its relative density is \(1/\varphi(d)\). The primes 2 and 5 never divide \(d_p\). Bombieri–Vinogradov at the moduli \(40d\) gives level \(x^\theta\) for any fixed \(\theta<1/2\); subtraction at the endpoints gives the same level on the dyadic interval. The local sieve product \(\prod_{3\le q\le z,\ q\ne5}(1-1/(q-1))\asymp1/\log z\), since comparison with the prime Mertens product changes it by a convergent positive factor. Choose \(2\eta<\theta<1/2\); the linear sieve's lower function is positive at \(s=\theta/\eta>2\). Its main term has the claimed size. [Matomäki and Zuniga-Alterman, Lemma 2.5 and its shifted-prime application](https://www.cambridge.org/core/journals/mathematical-proceedings-of-the-cambridge-philosophical-society/article/weighted-sieves-with-switching/986429394BA969687D48224E177E2F1C)

Each selected \(d_p\) has at most \(1/\eta\) distinct prime factors, all greater than \(x^\eta\). A given such factor \(q\) occurs for at most \(x/q+1\le x^{1-\eta}+1\) possible primes \(p'\le x\), since \(p'\equiv1\pmod q\). Greedy selection therefore produces \(\gg_\eta x^\eta/(\log x)^2\) pairwise coprime \(d_i\), all coprime to the fixed \(M\) for large \(x\). For \(k=\lfloor c\log J/\log\log J\rfloor\), set \(x=(k(\log k)^3)^{1/\eta}\). There are at least \(k\) such choices, and their product is at most \(x^k=J^{c/\eta+o(1)}\). The CRT solution with offsets \(0,\ldots,k-1\) recurs with period at most this product. Since \(x^k+k\le J\) eventually, every interval of \(J\) positions contains the entire run.

For the original question this produces multiplicatively long intervals without a smaller block from any pair. Write \(\beta=3+\sqrt8\). For each \(0<C<(\log\beta)/4\) and sufficiently large \(X\), there is a \(Y\in[X,X^2]\) such that
\[
 [Y,\;Y\exp\{C\log\log X/\log\log\log X\}]
\]
contains no earlier start, with the later start unrestricted. Indeed the consecutive indices for which \((U_j-3)/2\) is between \(X\) and \(X^2\) form an interval of length \(\asymp\log X\). Across \(k\) consecutive excluded indices the ratio of the last corresponding candidate start to the first is \(\beta^{k-1}(1+o(1))\), and the finitely many exceptional pairs are below \(X\) for sufficiently large \(X\).

## What the prime argument says about natural density

Arbitrarily long gaps in every progression leave the upper natural density undetermined. Indeed if the test uses \(d_p=(p-1)/2\) itself for \(p>z\), then \(d_p\mid j\) implies \(p-1\mid 2j\). Ford's bound consequently shows that the upper density of the union of these multiples tends to zero as \(z\to\infty\). The true ranks can be proper divisors of \(d_p\), so the same estimate does not apply to the stronger rank test. A density-zero proof using true ranks would follow, for example, from a subset of pairwise coprime obstructing ranks \(e_i\) with \(\sum_i1/e_i=\infty\), since the finite sifted proportions are then \(\prod_i(1-1/e_i)\to0\). The construction above guarantees pairwise coprimality but does not prove that divergence. [Ford, *Integers divisible by a large shifted prime*, pp. 1–2](https://arxiv.org/abs/1604.00281)
