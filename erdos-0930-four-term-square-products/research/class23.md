# An unconditional certificate for \(\mathbb Q(\sqrt[23]{2})\) and the exclusion of index 23

**Theorem.** The ordinary class number of \(K=\mathbb Q(\theta)\), \(\theta^{23}=2\), is one. For every integer \(v\ge2\), \(4T_{23}(v)+5\) is a nonsquare. Thus 23 divides no marked Pell index.

## Subtracting two explicit formulas

Put \(n=23\), \(\eta=1/n\), \(Q=400000\), \(L=\log Q\), and
\[
                 F(x)=(1-|x|/L)_+\,\operatorname{sech}(x/2).
\]
Suppose that the ordinary class number \(h>1\), and let \(H\) be the ordinary Hilbert class field. The root discriminant and the proportion of real places are the same for \(H\) and \(K\). Subtract Poitou's formula for \(K\) from the formula for \(H\), then divide by \(n(h-1)\). The pole terms cancel. Every nontrivial zero of \(\zeta_K\) occurs in \(\zeta_H\) with at least its original multiplicity, since \(H/K\) is abelian and the quotient factors into entire nontrivial Hecke \(L\)-functions. The remaining zero contribution is nonnegative with this test function. [General explicit formula in Miller, §4](https://www.impan.pl/shop/publication/transaction/download/product/83125#page=4) · [Brauer on divisibility of Dedekind zeta functions](https://matwbn.icm.edu.pl/ksiazki/aa/aa24/aa2438.pdf)

For a smooth test of the form \(g(x)\operatorname{sech}(x/2)\) with \(g\) even and positive definite, the real part of the transform at \(\sigma+it\) is the Fourier transform of \(g(x)\cosh((\sigma-1/2)x)/\cosh(x/2)\). For \(0<\sigma<1\) the second factor has nonnegative Fourier transform. Indeed its transform is \(2\pi\Re\operatorname{sech}(\pi(t+i(\sigma-1/2)))\), which is positive. The triangular \(g\) is the autocorrelation of an interval indicator, up to a positive constant. To obtain the displayed inequality for \(F\), convolve this \(g\) with a smooth compactly supported approximate identity which is itself the autocorrelation of a nonnegative smooth bump, then normalize at zero. The regularized functions remain positive definite and have uniformly bounded Lipschitz constants and supports. The archimedean integrals converge by dominated convergence and only finitely many prime powers occur in their supports. Thus the inequality survives in the limit.

For a prime ideal \(\mathfrak p\) of \(K\) with norm \(N\), let \(d\) be the order of its ideal class. Its coefficient at the \(m\)-th power in the difference of the formulas, after dividing the multiplicity by \(h-1\), is \((h\mathbf1_{d\mid m}-1)/(h-1)\). This follows from the \(h/d\) primes of norm \(N^d\) above it in \(H\). It is 1 for principal primes and at least \(-1\) for every other prime. With a sign \(+1\) on the certified principal ideals below and \(-1\) on every remaining prime ideal, the explicit formula implies
\[
 0\ \ge\ A+S,\qquad
 S=\frac4n \sum_{\mathfrak p}\operatorname{sign}(\mathfrak p)
       \sum_{N^m<Q}\frac{\log N}{N^m+1}\left(1-\frac{m\log N}{L}\right).
\]
The archimedean term \(A\) has the same expression as in the degree-19 proof, with this \(F\) and \(\eta\). Its limiting value for \(g=1\) is \(\gamma+\log(4\pi)+\eta-\log\operatorname{rd}(K)\). The extra integral is at most
\[
 \frac2L\int_0^\infty u\bigl(2\operatorname{csch}(2u)+\eta\operatorname{sech}^2u\bigr)\,du
   =\frac{\pi^2/4+2\eta\log2}{L}.
\]
Here \(1-(1-2u/L)_+\le 2u/L\). The integral of \(u\operatorname{sech}^2u\) is \(\log2\), and expansion in odd exponentials gives the other integral. The polynomial discriminant gives \(\operatorname{rd}(K)\le23\cdot2^{22/23}\). Consequently \(A>-0.844\). [Archimedean normalization and integrals](class19.md)

## Exact prime witnesses and the signed sum

For each prime \(q\le80000\) with \(q\not\equiv1\bmod23\), an integer polynomial of degree at most 22 is provided whose value at \(\theta\) has absolute norm \(q\). The 7,494 norms are checked by integer determinants. Each of these primes has a unique degree-one prime above it. At \(q=2,23\), total ramification follows by Eisenstein, shifting \(X\) by 2 at 23 and using \(23^2\nmid 2^{22}-1\). For other \(q\not\equiv1\bmod23\), the map \(x\mapsto x^{23}\) is invertible in \(\mathbb F_q^\times\). Fixing the resulting linear root, Frobenius multiplies the exponents of the other roots of unity by \(q\); they form \(22/f\) orbits of length \(f=\operatorname{ord}_{23}(q)\). If \(q\equiv1\bmod23\), the binomial has 23 linear factors when \(2^{(q-1)/23}\equiv1\bmod q\), and one factor of degree 23 otherwise, by translation on the 23 roots. Away from 2 and 23 the polynomial discriminant is a unit so these are the prime-ideal residue degrees.

The verifier covers every rational prime through 400,000 and every corresponding \(N^m<Q\). It assigns the negative sign even to unverified ideals which might have been principal. It bounds \(\log q\) and \(\log Q\) above and below by rationals, rounds each positive weight down and every unsigned subtracted weight up, then adds integers. It obtains \(S\ge8859489772/10^{10}>0.8859\). This contradicts \(0\ge A+S\) and proves \(h=1\). The procedure used to find the generators contributes no hypothesis to their exact norm verification. [Witness integers](class23-witnesses.jsonl.gz) · [Independent verifier](prime-class-check.py) · [Reproduce the witness search](prime-class-witnesses.gp)

## All heights at index 23

By the established descent, class number one and \(23^2\nmid2^{22}-1\) give a square in \(K\) when \(4T_{23}(v)+5\) is a square. The 2,047 mixed trace-sign patterns have distance exceeding \(1/3500\) from their nearest integers, by rational isolations of the conjugates. The trace inequality excludes mixed signs at \(v\ge16\,000\,000\), and the all-equal sign argument excludes that sign pattern there. Below this limit the exact residue sieve leaves 3,667 positive bases for direct square tests. Only \(v=1\) gives a square. This excludes 23 and all its multiples as block indices at every integer base \(v\ge2\). [Descent and trace inequality](prime-indices.md) · [Trace intervals and complete finite check](odd-index-traces.py)
