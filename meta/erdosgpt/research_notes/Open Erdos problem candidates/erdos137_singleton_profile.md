# Ramanujan primes and primes occurring once in a product of consecutive integers

Write \(P_L(m)=\prod_{i=1}^L(m+i)\), where \(m\ge0\) and \(L\ge1\) are integers, and put \(s_L(m)=\#\{p:v_p(P_L(m))=1\}\). Under the ordinary \(abc\) conjecture, the minimum of \(s_L(m)\) over all \(m\ge0\) equals the number of Ramanujan primes at most \(L\), for every sufficiently large \(L\). In particular its asymptotic is \(L/(2\log L)\). The proof gives an unconditional exact minimum for blocks extending up to a specified subexponential height. The unrestricted result answers the many-primes variant of Erdős problem 137 conditionally. [Erdős’s original question, p. 27](https://users.renyi.hu/~p_erdos/1982-08.pdf) · [Sondow’s definition of a Ramanujan prime](https://arxiv.org/abs/0907.5232) · [Granville’s conditional binomial estimate](https://dms.umontreal.ca/~andrew/PDF/powerful.pdf)

Conjectures.io asks about \(M(M+1)\cdots(M+n)\) for every \(M\ge1\). Its pinned statement uses a closed interval. Accordingly \(m=M-1\), \(L=n+1\), and the eventual threshold \(R_j\) for the width in Section 3 is \(R_j-1\) for the catalog parameter \(n\). The status site labels the original fixed-width question open and links Erdős’s many-primes variant separately. [Conjectures.io statement and pinned target](https://conjectures.io/problems/erdos137-erdos-137-variants-multiple-powerful-factors) · [Erdős Problems status](https://erdosproblems.ai/wiki/problems/diophantine_problems/E0137)

## 1. Uniform profile for blocks starting at \(m=O(L)\)

Write \(H_0=0\), \(H_j=\sum_{i=1}^j1/i\), and
\[
J(x)=\sum_{1\le j\le x}(x/j-1)=xH_{\lfloor x\rfloor}-\lfloor x\rfloor ,
\qquad x\ge0.
\]
For \(c\ge0\), define
\[
W(c)=1+2\{J(c+1)-J(c)\}
       -\tfrac12\{J(2c+2)-J(2c)\}.
\tag{1}
\]
For every fixed \(M\ge1\),
\[
\sup_{0\le m\le ML}
\left|\frac{s_L(m)\log L}{L}-W(m/L)\right|\longrightarrow0.
\tag{2}
\]

Indeed \(p\le L/2\) divides at least two terms. For \(p>L/2\) and \(L>4(M+1)\) one has \(p^2>m+L\). Thus the exponent of \(p\) equals the number of multiples of \(p\) in the block. Set \(c=m/L\), \(u=p/L\) and
\[
\Delta_c(u)=\lfloor(c+1)/u\rfloor-\lfloor c/u\rfloor.
\]
For \(u>1\) the singleton indicator is \(\Delta_c(u)\), since it is zero or one. For \(1/2<u\le1\) it is \(2-\Delta_c(u)\), since the latter difference of floors is one or two. The indicator vanishes above \(M+1\).

The prime number theorem gives \(\pi(uL)\log L/L=u+o_M(1)\) uniformly on \([1/2,M+1]\). The indicator is constant between successive breakpoints of the form \(c/j,(c+1)/j\) for \(1\le j\le2(M+1)\), together with \(1/2,1,M+1\). There are \(O(M+1)\) breakpoints, independently of \(m\). Summing the prime estimates over these intervals gives the integral of the indicator with a uniform \(o_M(1)\) error. An endpoint contributes at most one prime, so the argument includes coincident endpoints and all half-integral \(c\).

For \(b>0\),
\[
\int_b^\infty\lfloor x/u\rfloor\,du
=\sum_{j\ge1}(x/j-b)_+=bJ(x/b).
\]
The desired integral is \(1+2\int_1^\infty\Delta_c(u)\,du-\int_{1/2}^\infty\Delta_c(u)\,du\), which gives (1). Each summand in \(J\) starts at zero, so \(J\) and \(W\) are continuous. Between successive half-integers,
\[
W'(c)=\frac2{\lfloor c\rfloor+1}
-\frac1{\lfloor 2c\rfloor+1}
-\frac1{\lfloor 2c\rfloor+2}>0 .
\]
Thus \(W\) is strictly increasing, including across its breakpoints. In particular
\[
W(c)=(1+c)/2\quad(0\le c\le1/2),\qquad
W(c)=(1+7c)/6\quad(1/2\le c\le1).
\]
Integrating \(J'(x)=H_{\lfloor x\rfloor}=\log x+\gamma+O(1/x)\) over the fixed intervals in (1) gives \(W(c)=\log c+\gamma+1-\log2+O(1/c)\) as \(c\to\infty\).

## 2. Escape to infinity under \(abc\)

Let \(N=m+L\). Granville’s Theorem 1′ states that ordinary \(abc\) implies, for every fixed \(\varepsilon>0\),
\[
\prod_{p\parallel\binom NL}p
\gg_\varepsilon\binom NL^{\,1-2/L-\varepsilon}
\qquad (3\le L\le N/2).
\]
The constant is uniform in both \(L\) and \(N\). Here \(p\parallel n\) means \(v_p(n)=1\). [Granville, Theorem 1′, p. 3](https://dms.umontreal.ca/~andrew/PDF/powerful.pdf)

The factors \(p\le L\) contribute at most \(\vartheta(L)=O(L)\) to the logarithm. For \(p>L\), the denominator \(L!\) changes no valuations. Every remaining prime is therefore counted by \(s_L(m)\) and is at most \(N\). Using \(\binom NL=\prod_{i=0}^{L-1}(N-i)/(L-i)\ge(N/L)^L\), we obtain
\[
s_L(m)\log N\ge(1-2/L-\varepsilon)L\log(N/L)-O_\varepsilon(L)
\tag{3}
\]
for \(L\) sufficiently large. Along any sequence \(L\to\infty\), \(m/L\to\infty\), put \(r=\log(N/L)\) and \(B=\log L\). Both tend to infinity and \(rB/(r+B)\ge\tfrac12\min(r,B)\). Taking \(\varepsilon=1/4\) in (3) gives
\[
s_L(m)\log L/L\longrightarrow\infty .
\tag{4}
\]

It follows for every fixed \(a\ge0\) that
\[
\min_{m\ge aL} s_L(m)
=\bigl(W(a)+o(1)\bigr)L/\log L .
\tag{5}
\]
Indeed \(m=\lceil aL\rceil\) gives the upper bound. Equation (4) bounds \(m/L\) along all minimizing sequences. Any convergent subsequence \(m/L\to b\ge a\) has limiting normalized count \(W(b)\) by (2), hence \(b=a\) by strict increase. The same argument shows that a sequence with \(m\ge aL\) attains the asymptotic in (5) if and only if \(m/L\to a\).

There is also a statement about distinct terms of the block. Each \(p>L\) belongs to just one term, and the product of the singleton primes belonging to that term is at most \(N\). Hence (3) holds with the number of terms containing a singleton \(p>L\) on the left in place of \(s_L(m)\). If \(\log N/\log L\to A>1\), at least \((1-1/A-o(1))L\) distinct terms contain such a prime, with \(1/\infty=0\). This follows by taking the limit inferior for each fixed \(\varepsilon\), then letting \(\varepsilon\downarrow0\).

## 3. Exact conditional minimum and the Ramanujan primes

Let \(D(t)=\pi(t)-\pi(t/2)\). For \(L\) large and \(0\le m\le L/2\), one has exactly
\[
s_L(m)=D(L+m).
\tag{6}
\]
Every \(p\le L/2\) divides at least two terms. If \(p>L/2\), then \(p>m\) and \(p^2>m+L\). It occurs once precisely when \((L+m)/2<p\le L+m\).

Fix \(0\le a<1/2\), and put \(t_L=L+\lceil aL\rceil\). By (5), every minimizer among \(m\ge aL\) has \(m/L\to a\). Consequently for all sufficiently large \(L\) the constrained minimum equals \(\min_{t_L\le n\le\lfloor3L/2\rfloor}D(n)\). The prime number theorem gives \(D(t)\sim t/(2\log t)\). Since \(3/2>1+a\) and \(t/\log t\) is increasing for \(t>e\), for large \(L\) every \(t\ge3L/2\) has \(D(t)>D(t_L)\). We can therefore extend the minimum over all real \(t\ge t_L\). The values of \(D(t)\) change only at integers.

Let \(R_j\) be the least positive integer \(u\) such that \(D(t)\ge j\) for every \(t\ge u\). Then \(R_j\le t_L\) precisely when \(j\le\min_{t\ge t_L}D(t)\). Writing \(\pi_R(t)=\#\{j:R_j\le t\}\), this proves under ordinary \(abc\), for every fixed \(0\le a<1/2\) and all sufficiently large \(L\),
\[
\boxed{\min_{m\ge aL}s_L(m)=\pi_R\!\left(L+\lceil aL\rceil\right).}
\tag{7}
\]
In particular the unrestricted minimum is eventually nondecreasing. Its jumps occur at the Ramanujan primes. For all sufficiently large \(j\), the least threshold \(L_0\) such that every width \(L\ge L_0\) and every block of that width contain at least \(j\) singleton primes is exactly \(R_j\). Indeed the property holds from \(R_j\) onward and fails at width \(R_j-1\). [Sondow, *Ramanujan Primes and Bertrand’s Postulate*](https://arxiv.org/abs/0907.5232)

## 4. Unconditional range

Put \(B=\log L\) and \(T=\log N\). There is an absolute constant \(C>0\) such that (4) holds unconditionally along every sequence with \(m/L\to\infty\) and
\[
B^3\ge C T^2\log T.
\tag{8}
\]
The proofs of (5) and (7) are therefore unconditional on restricting their minima to the blocks satisfying (8). All \(m=O(L)\) satisfy (8) for sufficiently large \(L\), so the precise minimizing candidates retained in their proofs remain available.

For \(N\le L^{5/2}\), Legendre’s formula for \(\binom NL\) has at most \(\lfloor\log N/\log p\rfloor\) nonzero summands for each \(p\), each equal to one. Thus each prime contributes at most \(\log N\) to \(\log\binom NL\). If \(p>L\) has exponent at least two, some \(bp^2\) lies in \((N-L,N]\). The number of such primes is at most
\[
\sum_{b\le N/L^2}\left(1+\frac{L}{\sqrt b\,\sqrt N}\right)
\ll N/L^2+1 .
\]
Here the length of the interval available to the integer \(p\) is \((\sqrt N-\sqrt{N-L})/\sqrt b\). Removing each prime at most \(L\) and every exceptional prime above \(L\) yields
\[
s_L(m)\ge L\frac{\log(N/L)}{\log N}-\pi(L)-O(N/L^2+1).
\tag{9}
\]
For \(N\le L^{5/2}\) the last two terms are \(O(L/\log L)\). Multiplying (9) by \(B/L\) and applying the harmonic-mean bound used for (4) proves escape in this range.

For \(N\ge L^{5/2}\) satisfying (8), one has the stronger bound
\[
s_L(m)\gg L(B/T)^2 .
\tag{10}
\]
We detail the deduction from Sander’s prime equidistribution estimate in the form of Granville’s Lemma 2. For \(J=1,2\), \(\epsilon=1/16\), \(y\le N^{1/J}\), that lemma counts primes \(p\le y\) with \(\{N/p^j\}<\sigma_j\) for \(1\le j\le J\). Its main term is \(\pi(y)\prod_{j=1}^J\sigma_j\). Uniformly in \(0\le\sigma_j\le1\), its error in absolute value is at most a fixed constant times
\[
\left(y\exp[-c(\log y)^3/T^2]+y^{1+J/2+1/16}N^{-1/2}\right)T^{4J}.
\]
Take \(c>0\) small enough for both \(J\). [Granville, Lemma 2 and equations (1)–(2), pp. 5–6](https://dms.umontreal.ca/~andrew/PDF/powerful.pdf) · [Sander, *Prime power divisors of binomial coefficients*, Theorem 3](https://d-nb.info/1211032906/34)

Set \(H=B^3/T^2\), choose \(0<\eta<\min(c/2,1/64)\) and consider endpoints \(y=2^jL\) with \(j\ge1\) and \(y\le L\exp(\eta H)\). Since \(H\le B\), \(y\le L^{65/64}<\sqrt N\). Apply the estimate at both \(y\) and \(y/2\) with the same thresholds \(\sigma_1=L/y,\sigma_2=4L/y^2\). Subtract the \(J=2\) count on \((y/2,y]\) from the \(J=1\) count on the same interval. The resulting primes satisfy
\[
N-p\lfloor N/p\rfloor<L,\qquad
N-p^2\lfloor N/p^2\rfloor\ge
p^2(4L/y^2)\ge L.
\]
Each divides exactly one block term and its square divides none. For each of the four estimates the first error term is
\[
\ll L\exp[-(c-\eta)H]T^8 ,
\]
since \(y/2\ge L\). The second is \(\ll L^{(65/64)(2+1/16)-5/4}T^8\), with exponent on \(L\) strictly below one. Condition (8) gives \(T=O(B^{3/2})\) and \(H\ge C\log T\), so all errors are \(o(L/B)\) when \(C\) is large enough. The main term for a band is
\[
(\pi(y)-\pi(y/2))(L/y)(1-4L/y^2)
=(1+o(1))L/(2\log y)
\]
uniformly for \(y\ge2L\). The number of disjoint bands is \(\lfloor\eta H/\log 2\rfloor\gg H\). Since \(\log y\le(65/64)B\), summing proves (10). Its right side, normalized by \(B/L\), is \(\gg H\to\infty\).

In particular, for each fixed \(A>1\) and \(\delta>0\), all heights \(L^{1+\delta}\le N\le L^A\) contain \(\gg_{\delta,A}L\) distinct singleton primes for sufficiently large \(L\). Equations (9) and (10) cover the respective sides of \(L^{5/2}\). In this polynomial-height regime at least a fixed positive fraction of the block terms also have a singleton prime \(p>L\), since a term \(\le L^A\) has at most \(A\) distinct prime divisors exceeding \(L\). The derived lower bounds count only \(p>L\).

## 5. An arbitrarily large loss from choosing the factorial

For every fixed \(K\ge1\) there exists a fixed even integer \(h=h(K)\) for which infinitely many \(L\) satisfy
\[
s_L(0)-s_L(h)\ge K .
\tag{11}
\]
This is unconditional. For any large \(x\) put \(L=2x\) and \(h=2H\), with \(H\) fixed. Equation (6) gives
\[
s_{2x}(0)-s_{2x}(2H)
=\pi(x+H)-\pi(x)-\{\pi(2x+2H)-\pi(2x)\}.
\]
Choose \(k\) large enough for Maynard’s theorem on \(K\) prime values of admissible linear forms. Let \(M\) be the product of the primes at most \(k\), take \(a_i=iM\) for \(1\le i\le k\), and put \(H=kM\). The shifts are admissible. Modulo every \(p\le k\) they occupy one residue, and for \(p>k\) they occupy at most \(k<p\) residues.

For each odd \(j\in[1,2H]\), choose a distinct prime \(q_j>2H\). Fix \(b\) modulo \(Q=\prod_jq_j\) by \(2b+j\equiv0\bmod q_j\). For \(x=Qn+b\) sufficiently large, the integers \(2x+1,\ldots,2x+2H\) are all composite. On the other hand the forms \(Qn+b+a_i\) are admissible. At \(q_j\) the number \(2(b+a_i)\) is congruent to the nonzero integer \(2a_i-j\), whose absolute value is less than \(q_j\). At every prime coprime to \(Q\), admissibility is that of the original shifts after an invertible affine change. Maynard’s Theorem 3.4 supplies infinitely many such \(n\) with at least \(K\) prime values among the forms. These primes belong to \((x,x+H]\). This proves (11). [Maynard, *Dense clusters of primes in subsets*, Theorem 3.4](https://arxiv.org/abs/1405.2593)

## Earlier results and scope

Granville’s Corollary 4(ii) gives, under \(abc\), the minimum of the *product* of the primes \(p\ge L\) dividing \(\binom NL\) to exponent one for \(N\ge2L\). Its proof already computes contributions from dilated prime intervals at \(2L\le N\le4L\) and places the minimizing \(N\) at \(2L+o(L)\). The full block \(P_L(m)\) also has singleton contributions from \(L/2<p\le L\), and its domain includes \(N=L\). Erdős’s 1955 Theorem 2 obtains an unweighted count of block terms having any prime divisor \(>L\), with minimum \((1+o(1))L/\log L\) for \(m\ge L\). The exponent of that divisor is unrestricted. Qian and Hong use a related division into dilated intervals to calculate the logarithm of least common multiples of long arithmetic progressions. Their statistic counts prime divisors regardless of the number of multiples in a block. I found no prior identification of the singleton minimum with \(\pi_R(L)\) in these sources. [Granville, Corollary 4](https://dms.umontreal.ca/~andrew/PDF/powerful.pdf) · [Erdős, *On consecutive integers*](https://combinatorica.hu/~p_erdos/1955-04.pdf) · [Qian and Hong](https://arxiv.org/abs/1204.5415)

The possible existence of a powerful product of a particular fixed length \(L\ge3\) is a separate part of problem 137. The localization argument concerns all sufficiently large \(L\). The proof of escape at arbitrary height uses \(abc\), and the \(L\) threshold in (7) is ineffective through that input.
