# Consecutive powerful integers and the fundamental Pell unit

**Result.** Suppose \(t-1,t,t+1\) are positive powerful integers, and write \(t^2-1=Dz^2\) with \(D\) squarefree. Every branch with \(D<10^6\) has \(t\ge 10^{20000}\). The same lower bound holds, without any bound on \(D\), if \(\gcd(D,v)\le150\), where \(u+v\sqrt D\) is the fundamental positive Pell unit. This is an unconditional lower bound, backed by the exact finite calculation below.

**Conditional consequence.** Under Baker's explicit \(abc\) conjecture, any triple must have \(D\ge10^6\) and satisfy

\[
  \frac{D}{\gcd(D,v)}\log_{10}D<28000.
\]

In particular \(\gcd(D,v)>214\), and the actual exponent of the fundamental Pell unit is an odd integer at most 4665. The sharper constant uses the published bound \(t<10^{14000}\). The earlier bound \(t<10^{20000}\) gives \(40000\) in the display. Both are conditional on the explicit form of \(abc\). Two specific discriminants that Reinhart left for further investigation also have \(t\ge10^{20000}\). [Chim, Nair and Shorey, section 3.B and footnote 2](https://hrj.episciences.org/5117/pdf) · [Reinhart, pp. 6–7](https://imsc.uni-graz.at/reinhart/mordell.pdf)

## Eligibility and previous results

A positive integer is powerful if each prime dividing it divides it at least twice. A single triple would refute the exact catalog item. Both requested sites list it as open. The four publicly reachable commits of `sunayvenkat/openproblems` were searched for the number, the name of the conjecture, and consecutive powerful triples. The hits were catalog exports. [Conjectures.io](https://conjectures.io/problems/erdos364-erdos-364) · [Erdős Problems AI](https://erdosproblems.ai/wiki/problems/diophantine_problems/E0364) · [pinned repository](https://github.com/sunayvenkat/openproblems/tree/0190ac86db932b3b5d891698cf54ef724c16cb78)

Mollin and Walsh established the Pell formulation and treated \(D=7\). Stephens and Williams explained why small obstructions to powerful terms can force a large index, and computed which squarefree \(D<10^8\) divide the coefficient of their fundamental unit. Chim, Shorey and Sinha obtained conditional exclusions for eight individual values of \(D\). The unrestricted problem remains open. The two computations here use those ideas and make their parameter ranges explicit. [Stephens and Williams](https://doi.org/10.1090/S0025-5718-1988-0929558-3) · [Chim, Shorey and Sinha, pp. 4–5](https://archive.mpim-bonn.mpg.de/id/eprint/3173/1/preprint_2018_51.pdf) · [Mollin and Walsh's characterization summarized by Reinhart](https://imsc.uni-graz.at/reinhart/mordell.pdf)

## Reduction and divisibility

Among three consecutive integers with odd middle term, one even endpoint is \(2\bmod4\). A powerful triple therefore has \(4\mid t\). Its odd endpoints are coprime, so their product is powerful exactly when both endpoints are powerful. Write \(t^2-1=Dz^2\). Then \(z\) is odd, \(D\equiv7\bmod8\), and the endpoint condition is equivalent to \(D\mid z\). In particular \(D>1\).

Let \(u+v\sqrt D\) be the smallest unit above 1 with \(u,v>0\) and \(u^2-Dv^2=1\). Every positive Pell solution is

\[
   t+z\sqrt D=(u+v\sqrt D)^m,\qquad m\ge1.
\]

If \(u\) is odd, then \(v\) is even, so \(z\) is always even. If \(u\) is even, then \(4\mid u\), \(v\) is odd, and precisely the odd exponents have \(z\) odd. Write \(t=T_m(u)\), where \(T_m\) is the usual Chebyshev polynomial with \(T_0=1,T_1=X\). For each \(p\mid D\), binomial expansion gives \(z\equiv m u^{m-1}v\bmod p\) and \(p\nmid u\). Since \(D\) is squarefree,

\[
 D\mid z\quad\Longleftrightarrow\quad d_0=\frac{D}{\gcd(D,v)}\mid m.
\]

Hence this branch has precisely the candidate indices \(m\in d_0(2\mathbb Z_{\ge0}+1)\). Both outer numbers are powerful at every such index. The real coordinate satisfies \(T_m(u)\ge u^m>D^{m/2}\) by binomial expansion. Thus, for any positive threshold \(H\),

\[
 d_0\log_{10}D\ge2H\quad\Longrightarrow\quad t>10^H.
\]

For any odd \(k\), \(T_k(X)=(-1)^{(k-1)/2}kX+X^3C_k(X)\) with integer \(C_k\), as follows from the Chebyshev recurrence or \(T_k'(0)\). Suppose \(b\mid m\), with \(m\) odd, and an odd prime satisfies \(p\parallel T_b(u)\). From \(T_m(u)=T_{m/b}(T_b(u))\), powerfulness of \(T_m(u)\) forces \(p\mid m/b\). Replacing \(b\) by \(bp\) preserves the necessary divisibility condition. This permits a search for small prime factors of sums of hundreds or thousands of digits without constructing them.

In particular, define \(J(u)=\prod_{p\parallel (u-1)u(u+1)}p\). The prime divisors from \(u^2-1=Dv^2\) contribute exactly \(d_0\). Every odd prime \(p\parallel u\) contributes a further factor of \(m\) by the forcing lemma with \(b=1\), and \(4\mid u\). These sets of primes are disjoint, so \(J(u)\mid m\). For \(D\ge10^6\) we have \(u>\sqrt D\ge10^3\). The conditional upper bound \(u^m\le t<10^{14000}\) now gives \(m<14000/3\), or \(m\le4665\) since it is odd. Consequently the product of *all* primes appearing only once in the fundamental triple \((u-1,u,u+1)\) divides an odd integer no bigger than 4665.

## Complete finite computation for \(D<10^6\)

The companion `pell_powerful_discriminants.mjs` enumerates squarefree \(D\equiv7\bmod8\) with the indicated bound. It computes the fundamental solution by the simple continued fraction of \(\sqrt D\). All possible positive Pell solutions pass through the convergents, and the first with norm 1 is the fundamental positive solution. The code tests the norm exactly when the next complete denominator is 1, which is necessary for a convergent of norm 1. It computes \(\ell=\lfloor\log_{10}(u^{10})\rfloor\) from the length of the exact integer. Once \(\ell b\ge200000\) for a necessary divisor \(b\mid m\), the lower bound \(t\ge u^m\) certifies \(t\ge10^{20000}\).

| Filter or certificate | Count |
| --- | ---: |
| Squarefree \(D\equiv7\bmod8\), \(D<10^6\) | 101,329 |
| Even fundamental real part \(u\) | 69,211 |
| Already exceed the height threshold with \(b=d_0\) | 68,878 |
| Excluded using prime witnesses at most 1,139,353 | 331 |
| Excluded using explicit larger prime certificates | 2 |
| Residual discriminants | 0 |

The 331 branches use 403 prime witnesses in total. For every witness the program independently computes the same nonzero multiple of \(p\bmod p^2\) by Chebyshev doubling and by multiplication in \((\mathbb Z/p^2)[\sqrt D]\). The two larger primes are divisors of the fundamental real part itself.

| \(D\) | \(u\) | Prime \(p\parallel u\) | Element of order \(p-1\bmod p\) |
| ---: | ---: | ---: | ---: |
| 2,935 | 90,461,809,170,123,218,535,124 | 22,615,452,292,530,804,633,781 | 2 |
| 19,815 | 48,828,124 | 12,207,031 | 6 |

The full factorizations of \(p-1\) are respectively \(2^2\cdot3\cdot5\cdot7\cdot229\cdot383\cdot1277\cdot1637\cdot7433\cdot39511\) and \(2\cdot3\cdot5\cdot11\cdot71\cdot521\). Every small listed factor is trial-divided. The script verifies the full-order certificate using modular exponentiation and greatest common divisors, which proves the primality of each larger \(p\). Such \(p\) must divide \(m\) and makes the height exceed the threshold. Running `node pell_powerful_discriminants.mjs` reproduces the table in a few seconds.

For \(D\ge10^6\), if \(\gcd(D,v)\le150\), then \(d_0\log_{10}D\ge(10^6/150)\cdot6=40000\). This proves the unconditional infinite-family assertion. These discriminants form an infinite set even with \(\gcd(D,v)=1\). For positive \(s\) with \(D=(4s)^2-1\) squarefree, the fundamental solution is \(u=4s,v=1\). Among \(s\le S\), the number excluded by \(p^2\mid 4s-1\) or \(p^2\mid 4s+1\), for some odd prime \(p\), is at most \(2S\sum_{j\ge3,\ j\ {\rm odd}}j^{-2}+O(\sqrt S)\). The coefficient \(2(\pi^2/8-1)\) is less than 1, proving positive lower density of the admissible \(s\).

## Two large discriminants

Reinhart's 2024 paper found that the arithmetic tests in its Table 1 left \(D=4{,}099{,}215\) and \(D=39{,}028{,}039{,}587{,}479\) as possible discriminants for a powerful triple. The second is a counterexample to Mordell's Pellian equation conjecture, hence \(D\mid v\) can occur for a prime \(D\equiv7\bmod8\). [Reinhart, p. 6 and Example 3.1](https://imsc.uni-graz.at/reinhart/mordell.pdf)

- At \(D=4{,}099{,}215\), the fundamental real part \(u\) has 228 decimal digits and \(u\bmod701^2=169642=242\cdot701\). Powerfulness forces \(701\mid m\). Therefore \(t\ge u^{701}>10^{20000}\).
- At \(D=39{,}028{,}039{,}587{,}479\), the numerator of the 40,000th continued-fraction convergent already has 20,521 decimal digits, before the fundamental solution is reached. Thus \(u>10^{20000}\), so the same lower bound holds at every index.

The companion script recomputes both certificates. Together with the published explicit-\(abc\) upper bound this excludes both branches conditionally. The unconditional bound for prime \(D\) also covers all \(D\equiv7\bmod8\) through \(1.5\times10^{12}\) using the reported verification \(D\nmid v\) in that range. [Reinhart's account of the verified prime range](https://imsc.uni-graz.at/reinhart/mordell.pdf) · [conditional upper bound](https://hrj.episciences.org/5117/pdf)

## How far can an arbitrary finite prime sieve reach?

Fix any eligible \(D\). At the least multiple of \(d_0\) passing a finite list of tests for valuation one, both neighbors are genuinely powerful. An arbitrary finite list of local tests always permits some index. Indeed take \(m=d_0\prod_{p\in S,\ p\ {\rm odd}}p\), where \(S\) is the list. For \(p\in S\) odd dividing \(T_m(u)\), the identity \(T_p(X)\equiv X^p\bmod p\) shows that \(p\mid T_{m/p}(u)\). The linear term of \(T_p\) then shows that \(p^2\mid T_m(u)\). At 2, \(4\mid u\) and \(u\mid T_m(u)\). This gives actual integer triples with two powerful neighbors for which the middle is locally powerful at any prescribed finite set of primes.

There is an exact least index for any prescribed finite list. Begin with \(b=d_0\) and multiply \(b\) by each odd \(p\) with \(p\parallel T_b(u)\) on the list. The forcing lemma shows the new \(b\) divides every successful index. A prime already dividing the index cannot occur to valuation one there, by the preceding argument. Therefore this process terminates and its final index itself passes every listed test. For increasing prime cutoffs, the resulting indices form a divisibility chain. The branch contains a genuinely powerful middle if and only if those indices stay bounded. In that case they stabilize at the least successful index. The reverse implication follows because a stabilized index would eventually be tested against every prime.

For \(D=7\), \(u=8\), \(v=3\) and \(d_0=7\). The companion `pell_powerful_triples.mjs` checks every prime through \(10^6\). The least locally successful \(m\) is the following 101-digit integer.

~~~text
10573296089000930911797551073044172570828245475717127811428564115228901789524530187503246925873766317
~~~

The first four stages force respectively 3, 7, 10 and 2 additional prime factors of the index. Since \(8+3\sqrt7>10\), any genuinely powerful middle on this branch has at least \(m\) decimal digits. The problem of proving the chain unbounded for every eligible \(D\), or exhibiting a genuinely powerful middle on one of them, remains open. A finite stage or a neighborhood of a Pell orbit does not settle problem 364.
