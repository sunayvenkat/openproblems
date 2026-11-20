# Primes occurring exactly once in a block of consecutive integers

Assume the ordinary \(abc\) conjecture over \(\mathbb Q\). Then the minimum number of primes occurring to exponent one in a product of \(L\) consecutive positive integers is

\[
                         \left(\frac12+o(1)\right)\frac{L}{\log L}.
\tag{1}
\]

This proves the full \(abc\)-conditional version of Erdős's 1982 conjecture that the number grows without bound, uniformly in the starting integer. The constant \(1/2\) is attained asymptotically by \(L!\). For every fixed \(r\), however, the true minimum falls at least \(r\) below the factorial count for infinitely many lengths. This last assertion is unconditional.

The proof of (1) combines two published theorems of Erdős and Granville. Further statements below locate every exact minimizing start under \(abc\), and give an unconditional range extending beyond every fixed power of \(L\). The full-range result remains conditional. Priority for the extremal counting consequences is unverified.

## The selected problem

The pinned Conjectures.io target asks for each \(k\), for all sufficiently large \(n\), and for every \(m>0\), for \(k\) distinct primes dividing \(\prod_{t=m}^{m+n}t\) to exponent one. Write \(L=n+1\) and \(s=m-1\). This gives all blocks

\[
 B_L(s)=\prod_{j=1}^L(s+j),\qquad s\ge0.
\]

The printed 1982 conjecture appears on page 27. The Erdős Problems AI catalog marks the parent problem \(\#137\) open and links the statement about arbitrarily many exponents equal to one in its library. The related question whether a product of any particular length \(L\ge3\) can ever be powerful includes short lengths outside the 1982 eventual quantifier. The result here concerns the separately listed 1982 variant. Status and statements checked November 18, 2026. [Pinned catalog target](https://conjectures.io/problems/erdos137-erdos-137-variants-multiple-powerful-factors) · [Erdős Problems AI entry](https://erdosproblems.ai/wiki/problems/diophantine_problems/E0137) · [AI library entry for the specific conjecture](https://erdosproblems.ai/wiki/library/factorials_binomials/erdos_1982_miscellaneous_problems_number_theory) · [Erdős, *Miscellaneous problems in number theory*, p. 27](https://renyi.hu/~p_erdos/1982-08.pdf)

Let \(\omega_1(D)=\#\{p:\nu_p(D)=1\}\), with \(p\) always prime. Put \(a(L)=\min_{s\ge0}\omega_1(B_L(s))\), \(N=L+s\), and let \(\pi(u)\) count primes at most \(u\). All logarithms are natural.

## 1. A conditional bound for every starting position

**Theorem 1.** Ordinary \(abc\) implies (1). Further, along any sequence \(L\to\infty\),

\[
 \omega_1(B_L(s))\sim\frac{L}{2\log L}
 \quad\Longleftrightarrow\quad s=o(L).
\tag{2}
\]

Here ordinary \(abc\) means that for each \(\epsilon>0\) one has \(c\ll_\epsilon\operatorname{rad}(abc)^{1+\epsilon}\) whenever \(a+b=c\) are coprime positive integers.

**Small starting positions.** Suppose \(0\le s\le L\), so that \(N/2\ge s\). Each prime in \((N/2,N]\) is a member of the block, and its only multiple in the block is that prime. By the prime number theorem,

\[
 \omega_1(B_L(s))\ge\pi(N)-\pi(N/2)
     =\left(1+o(1)\right)\frac{N}{2\log N}
\tag{3}
\]

uniformly for \(L\le N\le2L\). In fact when \(0\le s\le L/2\) one has

\[
                     \omega_1(B_L(s))=\pi(N)-\pi(N/2).
\tag{4}
\]

Indeed, every \(p\le L/2\) has at least two multiples among \(L\) consecutive integers. Every \(p>L/2\) exceeds \(s\) and therefore has the same exponent as in \(N!\). A prime occurs exactly once in \(N!\) precisely when \(N/2<p\le N\).

**Intermediate starting positions.** Erdős's 1955 Theorem 2 proves uniformly for \(s\ge L\) that at least \((1-o(1))L/\log L\) distinct members of the block have a prime factor exceeding \(L\). For \(2L\le N\le L^2\), any such prime \(p\) has \(p^2>N\), so its exponent in its block member equals one. Two members cannot be divisible by the same \(p>L\). Consequently

\[
        \omega_1(B_L(s))\ge(1-o(1))L/\log L \qquad(2L\le N\le L^2).
\tag{5}
\]

This range and (3)–(4) are unconditional. [Erdős, *On consecutive integers*, Theorem 2, pp. 126–127](https://renyi.hu/~p_erdos/1955-04.pdf)

**Large starting positions.** For \(3\le L\le N/2\), Granville's Theorem \(1'\) proves under ordinary \(abc\), with a constant depending only on \(\epsilon>0\),

\[
   \prod_{p:\,\nu_p(\binom NL)=1}p
          \gg_\epsilon \binom NL^{\,1-2/L-\epsilon}.
\tag{6}
\]

For \(p>L\), divisibility to the first power is the same for \(\binom NL\) and \(B_L(s)=L!\binom NL\). The logarithm of the product of all primes at most \(L\) is \(O(L)\) by Chebyshev's estimate. Each prime in (6) is at most \(N\). Finally,
\(\binom NL=\prod_{i=0}^{L-1}(N-i)/(L-i)\ge(N/L)^L\). These facts give, for \(0<\epsilon<1\) and sufficiently large \(L\),

\[
 \#\{p>L:\nu_p(B_L(s))=1\}
 \ \ge\
 (1-2/L-\epsilon)L
       \left(1-\frac{\log L}{\log N}\right)
       -O_\epsilon\!\left(\frac{L}{\log N}\right).
\tag{7}
\]

In particular \(N\ge L^2\) gives a positive constant times \(L\), uniformly for arbitrarily large \(N\). The same argument gives \((1-1/A-o(1))L\) for \(N\ge L^A\), for each fixed \(A>1\), by first fixing and then letting \(\epsilon\) tend to zero. [Granville, *On the scarcity of powerful binomial coefficients*, Theorem \(1'\)](https://dms.umontreal.ca/~andrew/PDF/powerful.pdf)

Combining (3), (5) and (7) bounds the minimum from below by \((1/2-o(1))L/\log L\). Taking \(s=0\) in (4) gives the matching upper bound. Given any prescribed \(k\), (1) guarantees at least \(k\) such primes for every \(s\) and for all sufficiently large \(L\). Selecting any \(k\) of them supplies the exact cardinality in the pinned statement.

If \(s=o(L)\), equality (4) proves the forward asymptotic in (2). Conversely any subsequence with \(s\ge\delta L\) for fixed \(\delta>0\) has a strictly higher limiting lower bound. For \(s\le L\), this follows from (3) with \(N\ge(1+\delta)L\). For \(s\ge L\), it follows from (5) and (7). This proves (2).

## 2. Locating the exact minimum

**Theorem 2.** Under ordinary \(abc\), for every fixed \(0<\epsilon<1-17/30\) and all sufficiently large \(L\), every minimizing offset satisfies \(0\le s<L^{17/30+\epsilon}\). Thus

\[
 a(L)=\min_{0\le s<L^{17/30+\epsilon}}
          \{\pi(L+s)-\pi((L+s)/2)\}.
\tag{8}
\]

The minimum is over integer offsets. In particular

\[
 0\le \pi(L)-\pi(L/2)-a(L)
   \ll_\epsilon \frac{L^{17/30+\epsilon}}{\log L}.
\tag{9}
\]

**Proof.** By (2), any sequence of minimizers eventually has \(s\le L/2\). In this range subtract (4) at zero from (4) at \(s\). The result is

\[
    [\pi(L+s)-\pi(L)]-
       [\pi((L+s)/2)-\pi(L/2)].
\tag{10}
\]

When \(L^{17/30+\epsilon}\le s\le L/2\), the prime number theorem in short intervals makes (10) asymptotic to \(s/(2\log L)>0\), uniformly in \(s\). For example Guth and Maynard's Corollary 1.3 applies directly to lengths between \(x^{17/30+\epsilon/2}\) and \(x^{0.99}\). Longer intervals up to \(x\) can be partitioned into pieces of comparable lengths of order \(x^{0.9}\), and the starting points remain comparable to \(x\). Use this for \(x=L\) and \(x=L/2\). The fixed exponent slack absorbs the factor of two. This proves (8). The maximum number of primes lost at the lower endpoint in (10) for \(s<L^{17/30+\epsilon}\) is bounded by the count for a window of that full length. The same prime number theorem gives (9). [Guth and Maynard, *New large value estimates for Dirichlet polynomials*, Corollary 1.3](https://arxiv.org/html/2405.20552v2#S1)

**Corollary (exact Ramanujan-prime formula).** Let \(R_j\) be the least positive integer such that \(\pi(u)-\pi(u/2)\ge j\) for every real \(u\ge R_j\). For all sufficiently large \(L\), ordinary \(abc\) implies

\[
 a(L)=\min_{u\ge L}\{\pi(u)-\pi(u/2)\}
     =\#\{j\ge1:R_j\le L\}.
\tag{10a}
\]

Indeed (8) already identifies \(a(L)\) with the minimum of \(F(u)=\pi(u)-\pi(u/2)\) on the initial part of this tail. In the rest of \(L\le u\le3L/2\), (10) is positive relative to \(F(L)\) by the short-interval calculation. For \(u\ge3L/2\), ordinary PNT, uniform for \(u\ge3L/2\), gives \(F(u)=(1+o(1))u/(2\log u)> F(L)\) for all sufficiently large \(L\), since \(u/\log u\) is increasing. The function \(F\) is constant on each \([j,j+1)\) with \(j\) an integer. Its tail minimum therefore equals the number of positive thresholds \(j\) for which the defining property of \(R_j\) holds at \(L\). By Theorem 4, (10a) also holds unconditionally for the minimum restricted to (12). [Sondow, *Ramanujan Primes and Bertrand's Postulate*](https://arxiv.org/abs/0907.5232)

## 3. The factorial count can exceed the minimum by arbitrarily much

**Theorem 3 (unconditional).** For all positive integers \(r,B\) there is a fixed \(H>B\) and infinitely many even lengths \(L\) for which

\[
 \omega_1(B_L(s))=\omega_1(L!)\quad(0\le s\le B),\qquad
 \omega_1(B_L(2H))\le\omega_1(L!)-r .
\tag{11}
\]

In particular the gap \(\omega_1(L!)-a(L)\) is unbounded. For every fixed \(B\), infinitely many lengths have all their minimizing offsets greater than \(B\).

**Proof.** Take the number \(k\) of forms large enough that the Maynard–Tao theorem for admissible tuples of distinct linear functions supplies at least \(r\) simultaneous primes infinitely often. Choose distinct positive shifts \(B<h_1<\cdots<h_k=H\) divisible by every prime \(\le k\). These shifts form an admissible tuple. For primes \(\le k\) the shifts occupy just the zero residue. For primes greater than \(k\) there are too few shifts to occupy every residue.

For each odd \(1\le d\le2H\), choose a distinct prime \(q_d>2H\) and impose \(2t+d\equiv0\bmod q_d\). For each \(1\le j\le B\), choose a further distinct prime \(q'_j>2H\) and impose \(t+j\equiv0\bmod q'_j\). By the Chinese remainder theorem these conditions give one class \(t\equiv b\bmod M\), where \(M\) is the product of all the chosen primes. Choose \(0\le b<M\).

The forms \(Mn+b+h_i\) are admissible. A prime dividing \(M\) divides none of them. At \(q_d\) this follows because the nonzero odd integer \(2h_i-d\) has absolute value below \(q_d\). At \(q'_j\) one uses \(0<h_i-j<q'_j\). At every other prime, multiplication by \(M\) and translation by \(b\) permute the residue classes, so admissibility follows from that of the shifts. The forms have distinct constant terms and a common positive leading coefficient. Maynard's Theorem 3.4, with its interval length \(y=x\) and the coefficients fixed, now gives arbitrarily large \(t\) in the chosen progression such that at least \(r\) of the \(t+h_i\) are prime. [Maynard, *Dense clusters of primes in subsets*, Theorem 3.4](https://doi.org/10.1112/S0010437X16007296)

For such \(t\) sufficiently large, every \(2t+d\), \(1\le d\le 2H\), is composite. Even \(d\) gives an even integer and odd \(d\) gives the fixed proper divisor \(q_d\). Similarly \(t+1,\ldots,t+B\) are composite. Set \(L=2t\), so (4) applies throughout \(0\le s\le2H\). Formula (10) compares counts in \((2t,2t+s]\) and \((t,t+s/2]\). The former interval contains no primes. The latter contains none when \(s\le B\), and at least \(r\) when \(s=2H\). This gives (11).

For a small instance, compare \(L=114\) at \(s=0\) and \(s=8\). The factorial has 14 simple primes. The interval \((114,122]\) contributes none and \((57,61]\) contributes \(59,61\). Equation (10) therefore gives 12 simple primes in \(9\cdot10\cdots122\).

**Corollary (consecutive non-Ramanujan primes).** For every \(r\ge1\), the sequence of primes contains infinitely many runs of at least \(r\) consecutive primes none of which is a Ramanujan prime.

Keep the lengths \(L\) from (11), so \(F(L+2H)\le F(L)-r\). For any of the last \(r\) primes \(p\le L\),
\[
 F(L)-F(p)=\pi(L)-\pi(p)-[\pi(L/2)-\pi(p/2)]
             \le \pi(L)-\pi(p)\le r-1.
\]
Thus \(F(L+2H)<F(p)\). A Ramanujan prime \(R_j\) has \(F(R_j)=j\): the integer just below \(R_j\) fails its threshold, and the increment at \(R_j\) is at most one. All later values of \(F\) are at least \(j\). This rules out every such \(p\). Taking \(L\to\infty\) gives infinitely many runs. This proves the non-Ramanujan clause of Sondow's 2009 Conjecture 2. The other clause concerns runs of Ramanujan primes. The 2011 paper of Sondow, Nicholson and Noe makes a stronger quantitative conjecture on the longest runs, and Hegarty gives a probabilistic model. [Sondow, Conjecture 2](https://arxiv.org/pdf/0907.5232) · [Sondow, Nicholson and Noe, §3](https://arxiv.org/abs/1105.2249) · [Hegarty's heuristic](https://arxiv.org/abs/1201.3847)

## 4. An unconditional range beyond every fixed power

**Theorem 4.** There is an absolute \(c>0\) such that the asymptotic minimum (1), the characterization (2) and the exact minimization (8) hold unconditionally when the allowed starts satisfy

\[
   N=L+s\le
   \exp\!\left(c\,\frac{(\log L)^{3/2}}{\sqrt{\log\log L}}\right).
\tag{12}
\]

For each fixed \(A>1+\delta>1\), the stronger uniform bound
\(\#\{p>L:\nu_p(B_L(s))=1\}\gg_{\delta,A}L\)
holds unconditionally when \(L^{1+\delta}\le N\le L^A\).

**Step 1.** For \(L^{1+\delta}\le N\le L^3\) let \(Z=L(\log L)^{1/3}\). If \(p^a\parallel\binom NL\) then \(p^a\le N\). This follows directly from Legendre's factorial formula, since the summand at each power \(p^j\le N\) in the valuation of \(\binom NL\) is either zero or one.

There are \(O(L/(\log L)^{2/3})\) primes at most \(Z\). If \(p>Z\) and \(p^2\mid\binom NL\), the unique multiple of \(p\) in the full block is \(bp^2\), for some positive integer \(b\le N/Z^2\). There are no such primes for \(N\le L^2\). For \(N>L^2\), each \(b\) permits at most one such \(p\). Indeed the gap between any two consecutive squares above \((N-L)/b\) is greater than \(2\sqrt{(N-L)/b}\), which exceeds \(L/b\). Thus at most \(N/Z^2\le L/(\log L)^{2/3}\) additional primes have to be discarded. Each discarded prime power contributes at most \(\log N\) to the logarithm of the binomial coefficient. All remaining prime divisors occur just once and exceed \(L\). Using \(\binom NL\ge(N/L)^L\) gives

\[
 \#\{p>L:\nu_p(B_L(s))=1\}
     \ge L\left(1-\frac{\log L}{\log N}\right)
                 -O\!\left(\frac L{(\log L)^{2/3}}\right).
\tag{13}
\]

This is the count form of Granville's unconditional argument in the large- and medium-\(k\) parts of §4. [Granville, §§2–4](https://dms.umontreal.ca/~andrew/PDF/powerful.pdf)

**Step 2.** For \(N\ge L^3\), write \(D=\log N/\log L\). We prove that in the range (12)

\[
                 \#\{p>L:\nu_p(B_L(s))=1\}\gg L/D^2 .
\tag{14}
\]

We use Sander's distribution estimate in the form of Granville's Lemma 2. For \(j=1,2\), \(Y\le N^{1/j}\), and \(0\le\sigma_i\le1\), the number of primes \(p\le Y\) with \(\{N/p^i\}<\sigma_i\) for all \(1\le i\le j\) is \((\prod_{i=1}^j\sigma_i)\pi(Y)\) with error at most a constant times

\[
 \left(Y^{\,1-c_j(\log Y/\log N)^2}
          +Y^{\,1+j/2+1/10}N^{-1/2}\right)(\log N)^{4j}
\tag{15}
\]

for constants \(c_j>0\). Braces are fractional parts. [Granville, Lemma 2, quoting Sander](https://dms.umontreal.ca/~andrew/PDF/powerful.pdf) · [Sander, *Prime power divisors of binomial coefficients*](https://d-nb.info/1211032906/34)

Set \(c_0=\min(1,c_1,c_2)\), \(d=c_0/(4D^2)\). Use disjoint ranges \(P<p\le2P\), for \(P=2^iL\), \(i\ge0\), and \(2P\le L^{1+d}\). For each range impose

\[
       \{N/p\}<L/(2P), \qquad \{N/p^2\}\ge L/P^2 .
\tag{16}
\]

A prime satisfying (16) has \(N\bmod p<L\), so it divides a term in \((N-L,N]\). It has \(N\bmod p^2\ge p^2L/P^2>L\), so its square divides no term there. Because \(p>L\), it occurs just once in the product.

Take \(Y=P,2P\) in (15). All these endpoints satisfy \(Y\le N^{1/2}\). Subtract the two-dimensional count with thresholds \(L/(2P),L/P^2\) from the one-dimensional count with threshold \(L/(2P)\), and difference at the endpoints. The main term for (16) is

\[
 \frac{L}{2P}\left(1-\frac{L}{P^2}\right)[\pi(2P)-\pi(P)]
                  \gg \frac{L}{\log L},
\]

uniformly by the ordinary prime number theorem, since \(L\le P\le L^{1+d}\).

For all these endpoints,
\(Y^{1-c_j(\log Y/\log N)^2}\le
L^{(1+d)(1-c_0/D^2)}\le L\exp(-3c_0\log L/(4D^2))\).
If necessary replace \(c_j\) by \(c_0\) first. In (12) one has \(D\le c\sqrt{\log L/\log\log L}\) and \((\log N)^8\le(\log L)^{12}\) for large \(L\). Choosing \(c\) so small that \(3c_0/(4c^2)>16\) makes the first error term \(O(L/(\log L)^4)\). For the second term use \(D\ge3\), \(d\le1/36\) and \(Y\le L^{1+d}\). Then \(Y^{2+1/10}N^{-1/2}\le L^{(37/36)(21/10)-3/2}<L^{0.7}\). All four errors are therefore \(o(L/\log L)\) uniformly.

The number of selected disjoint ranges is \(\lfloor d\log L/\log 2\rfloor\gg \log L/D^2\), by (12) and the choice of \(c\). Summing their counts proves (14). Granville already applied (15) to primes in the single range \(L<p\le2L\) when proving his Theorem 2. Here the additional counts come from the disjoint ranges above \(2L\).

For fixed \(D\le A\), (14) gives \(\gg_A L\). Across (12) it gives \(\gg L\log\log L/\log L\) for \(D\ge3\). Combining (13), (14), (3) and (5) proves every assertion in Theorem 4. The proof of (8) applies verbatim once these unconditional estimates replace (7).

## Relation to earlier results

Granville's Theorem \(1'\) gives the uniform \(abc\)-conditional product estimate (6). His Corollary 4 determines the minimum *product* of simple primes in binomial coefficients, both over all primes and over primes at least the block length. Formula (1) concerns the minimum *count* of simple primes in unnormalized consecutive products and allows the block starting at \(1\). Granville's Theorem 2 and the estimates in its proof also underlie the unconditional range (12). [Granville, Theorems 1′ and 2, Corollary 4](https://dms.umontreal.ca/~andrew/PDF/powerful.pdf)

Scott D. Hughes gives related conditional reductions for intervals whose product is powerful, by combining fixed short blocks and controlling small prime factors. Tao's Theorem 1.8 gives an unconditional asymptotic count of integers in intervals with powerful product. Theorem 1 of the present note bounds an integer-valued function below in every interval under \(abc\). The current Conjectures.io entry lists one contribution about valuations and small starting positions. I found no statement in these sources of (1), (8), (11) or the dyadic count (14). The conditional implication itself follows directly from the classical published inputs. [Hughes's source and attribution](https://github.com/scottdhughes/erdos137) · [Tao, *Products of consecutive integers with unusual anatomy*, §1.2](https://arxiv.org/html/2603.27990v2#S1.SS2) · [Conjectures.io entry](https://conjectures.io/problems/erdos137-erdos-137-variants-multiple-powerful-factors)
