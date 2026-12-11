# Integer squares on balanced square-free products

Let \(N\) be a product of distinct primes \(p\equiv1\bmod3\). Write \(P_N(1)\) for its number of unordered positive cube pairs. Every such pair is coprime. Its sum \(s\mid N\) satisfies \(N<s^3\le4N\), and its difference satisfies \(z^2=\Delta_s=(4N/s-s^2)/3\). A global square bound follows on a class with widely separated primes in a single dyadic interval. A second bound applies to averages in which an arbitrary three quarters of the primes are prescribed. Uniform Estimate A on every balanced input remains open. [Project statement](../../reports/Coupling%20constraints%20for%20Estimate%20A.md) · [Erdős 829](https://github.com/google-deepmind/formal-conjectures/blob/main/FormalConjectures/ErdosProblems/829.lean)

## A pointwise exclusion

**Theorem 1.** Let \(h=3k\ge3\). Suppose \(p_i=1+12a_iT\) are distinct primes in \([P,2P]\), where \(P=\min_i p_i\), \(T\) is a positive power of a single prime, and \(1\le a_i\le A\) are integers. Put \(L=256hA\). If
\[
                         T>(4k+8)L^{2k},
\]
then no divisor \(s\) in the real window has \(\Delta_s\) an integer square. In particular \(P_N(1)=0\) even if the graph, descent and spherical tests discard no candidates. The slopes \(a_i\) may all differ. They need only put the primes in the specified interval.

**Proof.** For a divisor with \(j\) prime factors,
\[
           2^{-h}P^{3j-h}\le s^3/N\le 2^{3j}P^{3j-h}.
\]
The hypothesis implies \(P>4\cdot2^h\), so the real window forces \(j=k\). The same inequalities show that if \(3\nmid h\) and \(P>4\cdot2^h\), the window is empty without a square test.

For a surviving \(k\)-set \(I\), use an indeterminate \(X\) and put
\[
 S(X)=\prod_{i\in I}(1+12a_i X),\quad
 V(X)=\prod_{i\notin I}(1+12a_i X),\quad
 W(X)=\frac{4V(X)-S(X)^2}{3}.
\]
Then \(\deg W\le2k\) and \(W(T)=\Delta_s\). Two facts about this interpolation hold for **every** choice of \(I\).

1. \(W\in1+4X\mathbb Z[X]\). Thus the branch \(\sqrt{W(X)}=\sum_{j\ge0}e_jX^j\) with \(e_0=1\) has **integer coefficients**. Indeed \(4^m\binom{1/2}{m}=2(-1)^{m-1}C_{m-1}\) for \(m\ge1\), where \(C_j\) is a Catalan number.
2. \(W\) is **never** a polynomial square over the reals. For any \(i\notin I\), evaluation at \(X=-1/(12a_i)\) gives \(W(X)=-S(X)^2/3<0\). Distinctness of the slopes guarantees strictness.

Let \(E=\sum_{j=0}^k e_jX^j\). On \(|X|\le1/L\), both \(V\) and \(S^2\) are products of \(2k\) factors within \(12A/L\) of 1. Each product differs from 1 by at most \(\exp(24kA/L)-1<1/10\). Consequently \(|W-1|<1/6\). Cauchy's bound on that disk gives \(|e_j|\le2L^j\) and \(|[X^j]W|\le2L^j\).

Suppose \(W(T)=z^2\), \(z\ge0\). Truncation gives
\[
       T^{k+1}\mid (z-E(T))(z+E(T)).
\]
Write \(T=\ell^v\). Since \(E(T)\equiv1\bmod\ell\), at odd \(\ell\) one factor absorbs all of \(T^{k+1}\). At \(\ell=2\), both \(z,E(T)\) are odd and one of their sum and difference has valuation exactly one, unless equality up to sign already holds. In either case some choice of sign has \(z\pm E(T)=0\) or \(|z\pm E(T)|\ge T^{k+1}/2\).

However \(|E(T)|\le4(LT)^k\) and \(z\le2(1+12AT)^k\le2(LT)^k\). Our threshold gives \(T>12L^k\). It follows that \(z=\pm E(T)\). This uses both the size of an **integer** square root at the real place and its divisibility at \(\ell\).

Finally \(R=W-E^2\in\mathbb Z[X]\) is nonzero by fact 2, and has degree at most \(2k\). Every coefficient has absolute value at most \((4k+6)L^{2k}\), by the coefficient bounds and convolution for \(E^2\). If \(R(T)=0\), divide out its lowest power of \(X\). The nonzero constant coefficient of the resulting integer polynomial is divisible by \(T\), contradicting the coefficient bound. This proves the theorem.

The earlier clustered-prime argument takes a square-root expansion at infinity with monic leading terms. Here the square branch is at \(X=0\), where every factor equals 1. Macroscopic gaps between consecutive primes are allowed. The proof needs enough divisibility at one prime to fix a single sign. For a general composite modulus different prime factors can choose different signs. [Earlier expansion at infinity](../../notes/Runge%20exclusion%20for%20clustered%20prime%20powers.md)

## An exact test with 18 separated split primes

Take \(T=2^{512}\), and take the slopes in increasing order as
\[
\begin{split}
&100884,\ 104919,\ 110238,\ 115188,\ 119349,\ 124248,\\
&128925,\ 133731,\ 138924,\ 143490,\ 148680,\ 152898,\\
&158256,\ 163425,\ 168126,\ 172830,\ 176934,\ 181668.
\end{split}
\]
The product \(N\) has 2,887 decimal digits. The largest prime is less than \(1.81\) times the smallest, and every successive gap exceeds \(0.03P\). The stated threshold holds with \(k=6\). The verifier certifies primality for each factor \(p\) by exhibiting \(u^{(p-1)/2}\equiv-1\bmod p\). For every prime divisor of \(p\), the order of \(u\) contains the full 2-part of \(p-1\), which is larger than \(\sqrt p\). It then enumerates every divisor and uses an integer square root.

| Test | Divisors passing |
|---|---:|
| \(N<s^3\le4N\) | 7,289 |
| Real window and \(\Delta_s\) a local square at every prime dividing \(6N\) | 131 |
| Real window and \(\Delta_s\) an integer square | 0 |

The local count checks the exact discriminant. At \(p\mid N/s\) the residue is \(-s^2/3\), a nonzero square because \(p\equiv1\bmod3\). At \(p\mid s\) its character is that of \(3N/s\). All primes in the example are \(1\bmod9\), giving \(\Delta_s\equiv1\bmod3\), and \(\Delta_s\equiv1\bmod8\) as well. These unit square tests lift at all the stated primes. The 131 is a count before the additional graph and higher descent restrictions. Existence of arbitrarily large prime configurations with the threshold in Theorem 1 is not needed for the implication and is not proved here. [Reproducible verifier and primality witnesses](../../code/check_829_prime_power_square_lift.mjs)

## Arbitrary balanced primes with three quarters prescribed

**Theorem 2.** Let \(Y>4\), \(k\ge1\), and prescribe **any** \(3k\) distinct split primes in \([Y,2Y]\), with product \(M\). Let \(Q\) range over products of \(k\) distinct other split primes in that interval. Then
\[
                   \sum_Q P_{MQ}(1)\ \le\ \frac{27^k-1}{2}.
\]
The sum counts actual square discriminants with their multiplicity at each completion.

**Proof.** For an ordered positive pair at any such \(MQ\), the coordinates are coprime to each other and to \(M\). Its residue \(\rho=-a/b\bmod M\) satisfies \(\rho^3=1\). Put \(B=(M(2Y)^k)^{1/3}\). Both coordinates are less than \(B\). Since \(M\ge Y^{3k}>(2Y)^{2k}\), we have \(B^2<M\). Pairs with the same residue satisfy \(M\mid ab'-ba'\) and \(|ab'-ba'|<B^2\), forcing \(ab'=ba'\). Primitivity and positivity recover the same ordered pair, whose cube sum recovers \(Q\). Thus each residue can be used at most once across **all** completions. CRT gives \(3^{3k}\) residues. Swapping endpoints exchanges \(\rho\) and \(\rho^{-1}\), with no diagonal pair. The self-inverse residue 1 cannot be occupied, by the same injectivity. This proves the bound.

In particular, let \(D\) be the number of split primes in \([Y,2Y]\), and take \(k=\lfloor D/60\rfloor\ge1\). Regardless of the prescribed \(3k\) primes, at least \(\binom{D-3k}{k}\ge57^k\) completions are available. The fraction with even one square is at most \(\tfrac12(27/57)^k\). By the prime number theorem in the fixed progression \(1\bmod3\), these inputs have \(4k\asymp\log N/\log\log N\) prime factors. No common progression for the primes or assumption on Selmer rank enters this argument.

## A whole family on which every square is excluded

**Corollary.** In any pool of at least \(1028k\) split primes in \([Y,2Y]\), prescribe **any** \(4k\) primes, forming a set \(F\). Among the others one can select a set \(G\) of \(2k\) primes such that
\[
 P_N(1)=0
 \quad\text{for every}\quad
 N=\prod_{p\in I\cup J}p,\qquad
 I\in\binom F{3k},\quad J\in\binom Gk .
\]
In fact a uniformly sampled \(G\) succeeds with probability at least \(1-2^{-k-1}\). One choice of \(G\) works simultaneously for every \(I\) and \(J\).

For a fixed \(I\), Theorem 2 gives fewer than \(27^k/2\) represented completions. Across all \(I\), the number of bad pairs \((I,J)\) is at most \(256^k/2\), since
\[
 \binom{4k}{k}(1/4)^k(3/4)^{3k}\le1.
\]
There are at least \(1024k\) primes available outside \(F\). Each particular bad \(k\)-set \(J\) is contained in a uniformly random \(2k\)-set \(G\) with probability at most \((2/1024)^k\), by sampling without replacement. The expected number of bad pairs retained is at most \(2^{-k-1}\). This proves the simultaneous assertion.

The exclusions can also be certified before choosing \(G\). For each \(I\) and each cubic root \(\rho\bmod M\), the lattice of pairs \(a+\rho b\equiv0\bmod M\) can be enumerated in the box \(0<a,b<B\) used in Theorem 2 (use \(\rho=-a/b\)). Retain coprime pairs and record a forbidden \(J\) only when \((a^3+b^3)/M\) is exactly a product of \(k\) available primes. Avoiding the resulting list suffices. This construction makes no efficiency claim.

**Size of the surviving divisor list.** Take \(3\mid k\) and put \(u=4k/3\). In each product \(N\), sort the primes into \(u\) consecutive triples. Choose one prime per triple to form \(s\). For endpoints \(a\le b\le c\) and any choice \(x\) from that triple, \(x^3/(abc)\le (c/a)^2\). The triple intervals have disjoint interiors, so multiplying these bounds gives \(s^3/N\le(\max p/\min p)^2\le4\). Cyclically rotating all choices at once partitions the \(3^u\) divisors into orbits of size three. The product of the three divisors in each orbit equals \(N\), which is not a cube. Hence at least \(3^{u-1}\) distinct divisors satisfy the real window at **every** input in the corollary. All of their discriminants fail to be integer squares. With the pool of all split primes in \([Y,2Y]\), choose \(k=3\lfloor D/(3\cdot1028)\rfloor\). Then \(p\asymp\log N\) for every prime factor. This gives an unconditional infinite family at the dense end of the balanced regime. [Earlier consecutive-triple construction](../../notes/pure-cubic.md)

**Keeping the quadratic graph and cubic equations.** Instead use the already constructed pool of \(\gg\log Y\) mutually sixth-power-compatible primes in \([Y,2Y]\), congruent to one common unit modulo \(\operatorname{lcm}(72,\prod_{\ell\le c\log Y}\ell)\). The project proves that both of the first-order character matrices vanish on every subproduct, with the diagonal and unit conditions included. Choose \(k\) a multiple of three proportional to the pool size, with \(1028k\) primes available. For the \(3^{u-1}\) sums just counted, \(N/s\) has \(2u\) factors and \(s\) has \(u\), so \(N\equiv s^3\) modulo the common modulus. The exact discriminant is a local square at every auxiliary prime through \(c\log Y\) and at every prime dividing \(N\), by the mutual sixth-power and unit conditions. Every orientation also passes the Eisenstein graph and ordinary cubic rows. Thus the corollary excludes actual squares simultaneously on a whole family **even with these candidate lists present**. This version has \(\omega(N)\asymp\sqrt{\log N}\) when using a pool of size \(\asymp\log Y\). At maximal density the preceding paragraph only asserts the real-window count. Neither count supplies a lower bound after the ninth-division rows and spherical tests. [Compatible prime pools and local lifting proof](../../notes/joint%20quadratic%20and%20cubic%20filters.md)

For one prescribed exceptional completion, the reconstruction proof bounds how many short rational pairs share a residue, but the number of *distinct* residues giving that very same cube sum is still uncontrolled at logarithmic-power scale. Theorem 1 rules them all out when the common prime-power hypothesis holds. A bound for that multiplicity without the hypothesis would address the remaining pointwise problem.
