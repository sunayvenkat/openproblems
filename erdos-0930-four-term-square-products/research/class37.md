# The class number of \(\mathbb Q(\sqrt[37]{2})\) and the four-term Pell indices

Let \(T_0=1,\ T_1=X,\ T_{i+1}=2XT_i-T_{i-1}\). The ordinary ideal class number of \(K=\mathbb Q(\theta)\), where \(\theta^{37}=2\), is one. It follows that \(4T_{37}(v)+5=y^2\) has no integral solution with \(v\ge2\). In particular **no block \(n,n+1,n+2,n+3\) of positive integers has Pell index divisible by 37**. The exclusion covers either block in a square-producing pair and every cofactor of 37. [Pell parametrization of four consecutive factors](https://hrcak.srce.hr/file/27924) · [Exact verifier](class37.py) · [Full prime-ideal calculation](class37.gp)

## Certifying prime ideals by descent on their norms

Put \(C=13\cdot2^{24}=218\,103\,808\). For a prime ideal \(\mathfrak p\) of absolute norm \(P\le C\), it suffices to exhibit a nonzero \(g(\theta)\in\mathfrak p\), with \(g\in\mathbb Z[X]\), such that
\[
       |\operatorname{Res}(X^{37}-2,g)|=P m,\qquad
       \ell^{v_\ell(m)}<P\quad\text{for every rational prime }\ell\mid m .
\]
Indeed, the ideal \((g(\theta))/\mathfrak p\) is integral, of norm \(m\). Each of its prime ideal divisors has norm \(\ell^f\) dividing \(\ell^{v_\ell(m)}\). Strong induction on the integer \(P\) therefore makes the quotient ideal principal and then makes \(\mathfrak p\) principal. This also covers other ideals over the same rational prime dividing the quotient. When \(m<P\), the test needs no factorization.

The polynomial discriminant is a unit away from 2 and 37, so the prime ideals over \(q\nmid74\) correspond to the monic irreducible factors of \(X^{37}-2\bmod q\). Membership means that the corresponding factor divides \(g\bmod q\). At 2 and 37 there is one totally ramified prime, since the polynomial and its shift by 2 are Eisenstein at the respective primes. For \(q\not\equiv1\bmod37\) outside these ramified primes, there is one linear root \(r=2^{37^{-1}\bmod(q-1)}\bmod q\). All other factors have degree \(\operatorname{ord}_{37}(q)\). For \(q\equiv1\bmod37\) there are either 37 linear factors or a single factor of degree 37, according as \(2^{(q-1)/37}\equiv1\bmod q\) or otherwise. These statements follow from Frobenius acting on the 37 roots.

For a linear factor the verifier reduces bases of the coefficient lattices \(\{\mathbf a:\sum_j a_jr^j=0\bmod q\}\) in dimensions 12, 16 and 20. Each selected element passes the membership, resultant and cofactor tests above. The remaining 1,066 ideals have supplied integral generators of absolute norm exactly \(P\). These include all 940 higher-degree ideals. An independent determinant calculation verifies all 1,066 fallback generators. The complete count through \(C\) is 12,028,574 linear ideals and 940 higher-degree ideals. [Exact descent and enumeration](class37.gp) · [Integer fallback witnesses](class37-generators.txt) · [Independent determinant implementation](prime-class-check.py)

## The relative explicit formula

Suppose \(h=h(K)>1\) and take the ordinary Hilbert class field \(H\). Its root discriminant and proportion \(\eta=1/37\) of real embeddings agree with those of \(K\). Subtract Poitou's formula for \(K\) from the one for \(H\), and divide by \(37(h-1)\). The poles cancel. For a prime ideal of class order \(d\), the coefficient of its \(m\)-th power is \((h{\bf1}_{d\mid m}-1)/(h-1)\). This equals one for a principal ideal and is always at least minus one. For \(F(x)=g(x)/\cosh(x/2)\), with \(g\) the even, nonnegative autocorrelation below, the zeros of the extra entire Hecke \(L\)-functions contribute with nonnegative real part. In fact the Fourier transform of \(\cosh((\sigma-1/2)x)/\cosh(x/2)\) is nonnegative for \(0<\sigma<1\). Multiplication by a positive-definite \(g\) preserves that property. Smooth approximation gives the inequality for the compact, piecewise-linear test. [Explicit formula and normalization](https://www.impan.pl/shop/publication/transaction/download/product/83125#page=4) · [Relative zero contribution and smoothing](class23.md)

Write \(P=N\mathfrak p\). Assign coefficient \(+1\) at \(P^m\le C\) and \(-1\) elsewhere. This gives a lower bound \(S\) for the prime sum and the necessary inequality
\[
 0\ \ge\ A_\infty-E+S,\qquad
 S=\frac4{37}\sum_{\mathfrak p}\sum_{m\ge1}
       \operatorname{sign}(P^m)\frac{\log P}{P^m+1}g(m\log P),
\]
where
\[
 A_\infty=\gamma+\log(4\pi)+\eta-\log\operatorname{rd}(K)>-1.1501,\qquad
 E=\int_0^\infty(1-g(x))
     \left(\frac1{\sinh x}+\frac{\eta}{2\cosh^2(x/2)}\right)dx .
\]
The discriminant of \(X^{37}-2\) gives \(\operatorname{rd}(K)\le37\cdot2^{36/37}\).

Let \(\phi\) be constant on successive intervals of length \(\log2\), zero outside them. Its first 26 heights are
\[
5,14,24,34,45,55,65,75,84,93,101,109,116,122,127,132,136,140,143,145,147,148,149,150,150,150.
\]
Append the first 25 entries in reverse order. The normalized autocorrelation \(g(x)=\int\phi(u)\phi(u+x)\,du/\int\phi^2\) is linear between \(g(k\log2)=C_k/C_0\), with \(C_k=\sum_i a_i a_{i+k}\) and \(C_{51}=0\). Its successive drops are nonnegative. The Laplace bounds of the degree-29 and degree-31 calculation, applied to these integer heights, give \(E<0.018409973917197509\). [Archimedean integral bounds](class29-31.md) · [Rational implementation](prime-class-kernel.py)

## Bounding the unverified prime powers

Let \(Y=2^{36}\), and let \(A(q)\) indicate \(q\equiv1\bmod37\) and \(L(q)\) indicate complete splitting. For \(C<q\le Y\) the exact linear multiplicity is \(1-A(q)+37L(q)\). Beyond \(Y\) it is at most \(1+36A(q)\). The calculation counts every prime \(q\le C\) and every prime \(q\le Y\) in \(1\bmod74\). Of the 12,023,890 rational primes up to \(C\), 333,940 belong to the progression and 9,152 split completely. Up to \(Y\) the progression contains 79,844,454 primes and 2,155,057 split completely. A segmented sieve and a separate PARI progression enumeration give identical bin counts.

For a collection of rational primes with \(k_-x\le\vartheta(x)\le k_+x\) for \(x\ge B\), partial summation with \(g(\log x)/(x+1)\) gives
\[
 \sum_{p>B}\frac{\log p}{p+1}g(\log p)
 \le (k_+-k_-)g(\log B)+k_+\int_{\log B}^\infty g(t)\,dt.
\]
Indeed the weight decreases to zero. Integration by parts bounds the endpoint contribution by \((k_+-k_-)B g(\log B)/(B+1)\). For all rational primes beyond \(C\) use \(k_-=0.998,\ k_+=1.002\). For the progression beyond \(Y\) use \(k_\pm=1/36\pm1/3840\), since \(\log Y>24\). The signed correction between \(C\) and \(Y\) adds the progression term once and subtracts the complete-splitting term 37 times. [Rosser and Schoenfeld, (5.1)–(5.2)](https://www.ams.org/journals/mcom/1975-29-129/S0025-5718-1975-0457373-7/S0025-5718-1975-0457373-7.pdf) · [Bennett, Martin, O'Bryant and Rechnitzer, Theorem 1.2](https://arxiv.org/abs/1802.00085)

For powers \(q^{fm}>C\) with \(fm\ge2\), the total absolute contribution is at most
\[
 4\left(\frac{2.004s}{C}+\frac{2.004(1+1/s)}s\right),\qquad s=\lfloor\sqrt C\rfloor.
\]
For each fixed \(k=fm\), the sum of the residue degrees of the participating ideals over \(q\) is at most 37. Bound \(g\le1\). For \(q\le s\), the geometric tail with \(q^k>C\) is at most \(2/C\). For \(q>s\), it is at most \((1+1/s)/q^2\). Partial summation of the global upper bound \(\vartheta(x)<1.002x\) gives \(\sum_{q>s}\log(q)/q^2\le2.004/s\).

Each dyadic interval is divided into 1,024 equal subintervals. At their two endpoints the verifier bounds \(\log x\), \(g(\log x)\) and \(1/(x+1)\) in the directions required by the sign. Logarithms on \([1,2]\) use 18 terms of the rational atanh series and a geometric tail. The resulting inequalities are
\[
 S\ge1.173624488619355617,\qquad A_\infty-E+S\ge0.005114514702158110>0 .
\]
This contradicts the explicit formula under \(h>1\), proving \(h(K)=1\). [Interval arithmetic](class37.py) · [Exact prime bins](class37-prime-bins.json.gz)

## Excluding every multiple of 37

If \(4T_{37}(v)+5\) is a square, reduction modulo 8 makes \(v\) odd. Write \(c=1+2v\theta+\theta^2\). Its norm is the given square, and \(K(\sqrt c)\) is unramified at every finite place and split at the real place. The local proof uses the square at the dyadic place and the unique possible prime dividing \(c\) above each odd rational prime. The class-number result therefore makes \(c\) a square in \(K\). [Local norm descent, including 2, 3 and 37](class37-local.md)

At each of \(q=11471,13099,18797\), the polynomial \(X^{37}-2\) has 37 roots in \(\mathbb F_q\). For each root \(r\), \(1+2vr+r^2\) must be a square in \(\mathbb F_q\), allowing zero. Direct enumeration at each prime leaves exactly \(v=1,-1\bmod q\). Among the eight combined odd residue classes, the first integer \(v>1\) is \(724\,915\,741\,095\).

For the complementary height range put \(z^2=4v+2(\theta+\theta^{-1})=\theta^{36}c\). The trace estimate for this algebraic integer bounds its error by \(34\cdot37^2/(4v)\). All \(2^{18}-1\) mixed conjugate sign choices have limiting distance from the nearest integer greater than \(10^{-6}\), certified by isolating the real cyclotomic roots with rational endpoints. The equal-sign choice forces \(v\) to be a square and then gives the nonzero algebraic integer \(z-2\sqrt v\) absolute norm below one. Thus every \(v>11\,636\,500\,000\) is excluded. The two ranges overlap. Finally \(T_{37k}=T_{37}\circ T_k\), and a positive four-term block has \(4T_i(t)+5=(2n+3)^2\) for its positive Pell index \(i\) and fundamental coordinate \(t\ge2\). This excludes every index \(37k\). [Trace estimate and equal-sign argument](prime-indices.md) · [Exact sign-pattern verification](odd-index-traces.py)

## Reproduction and scope

From this directory, run the following in PARI/GP, using a 64 MB initial stack. The computations used version 2.19.1. The first call returns the number of ideals, the number of supplied generators used, the number of higher-degree ideals and the sum of the ideal norms. The interval arguments allow the calculation to be split into disjoint consecutive ranges and the outputs added componentwise.

~~~gp
read("class37.gp");
class37ideals(2,218103808)
class37bins("prime-table.json")
~~~

The 219 completed ranges give \([12\,029\,514,1066,940,1\,272\,998\,370\,725\,907]\). An independent sum using just the residue degrees gives the same number of ideals and the same total norm. As failure checks, replacing a generator \(\theta\) at 2 by \(2\theta\) triggers the strict descent test, and a false linear root at 3 triggers the membership-factor test. [Counts and norm sums for every interval](class37-intervals.txt)

Running Python 3 on the following command compares every independently generated bin, verifies all supplied fallback elements by integer determinants, recomputes the explicit inequality and performs the three-prime and trace checks. Verification uses exact positive-norm descent and is independent of the provisional class-group data used to discover the 1,066 generators.

~~~text
python class37.py prime-table.json
~~~

The implication for two four-term blocks removes 37 from both Pell indices. The earlier exclusions through 31 still apply. A second pair can still have odd index or even half-index divisible by a prime at least 41. Bauer and Bennett published the example \((33,1680)\), and Luca and Walsh studied the quartic for fixed squarefree part. The literature search located no earlier unconditional calculation for this particular degree-37 field or this index exclusion. Priority remains unverified. [Bauer and Bennett](https://www.math.ubc.ca/~bennett/Erdos-Graham.pdf) · [Luca and Walsh](https://hrcak.srce.hr/file/27924) · [Status of the full catalogue problem](https://erdosproblems.ai/wiki/problems/diophantine_problems/E0930)
