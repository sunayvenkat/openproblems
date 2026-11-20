# Class numbers in degrees 29 and 31 and two Pell index exclusions

**Theorem.** For \(n=29,31\), the ordinary class number of \(\mathbb Q(2^{1/n})\) is one. For every integer \(v\ge2\), \(4T_n(v)+5\) is a nonsquare. Consequently neither prime divides the Pell index of a block of four consecutive positive integers.

### The relative explicit formula

Let \(K=\mathbb Q(2^{1/n})\), with one real place, and write \(\eta=1/n\). Suppose its ordinary class number is \(h>1\). Apply Poitou's formula to the ordinary Hilbert class field and to \(K\), subtract, and divide by \(n(h-1)\). The pole terms cancel, the root discriminants agree, and the extra zeros are those of entire Hecke \(L\)-functions. For \(F(x)=g(x)/\cosh(x/2)\) and even positive-definite \(g\), the real part of the zero transform is nonnegative throughout the critical strip. This follows by multiplying \(g\) by \(\cosh((\sigma-1/2)x)/\cosh(x/2)\), whose Fourier transform is positive for \(0<\sigma<1\). Compact Lipschitz autocorrelations are admitted by smoothing, taking the inequality, and passing to the limit in the archimedean integrals and finite prime sums. [Relative formula with normalizations and smoothing argument](class23.md) · [Miller, §4](https://www.impan.pl/shop/publication/transaction/download/product/83125#page=4)

Give the sign \(+1\) to each prime ideal certified principal below and \(-1\) to every other prime ideal. An ideal of class order \(d\) has true coefficient \((h\mathbf 1_{d\mid m}-1)/(h-1)\) at its \(m\)-th power. The signed sum therefore bounds the actual one below. With \(P\) denoting the absolute norm of a prime ideal \(\mathfrak p\), write
\[
 S=\frac4n\sum_{\mathfrak p}\operatorname{sign}(\mathfrak p)
     \sum_{m\ge1}\frac{\log P}{P^m+1}\,g(m\log P).
\]
The relative formula gives \(0\ge A_\infty-E+S\), where
\[
 A_\infty=\gamma+\log(4\pi)+\eta-\log\operatorname{rd}(K),\qquad
 E=\int_0^\infty(1-g(x))\left(\frac1{\sinh x}
                         +\frac{\eta}{2\cosh^2(x/2)}\right)dx .
\]
The polynomial discriminant bounds \(\operatorname{rd}(K)\le n\,2^{1-1/n}\). Thus \(A_\infty>-0.894\) for \(n=29\) and \(A_\infty>-0.965\) for \(n=31\), using \(\gamma>0.57721,\ \pi>3.14159\). [Archimedean integrals](class19.md)

### Two explicit test functions

Put \(d_0=\log2\). Define a nonnegative step function \(\phi\) by its successive heights \(a_i\) on \([id_0,(i+1)d_0)\), zero elsewhere. For \(n=29\) the list starts with
\[
 (7,10,12,14,16,17,18,19,19,20,20,20,20,20)
\]
and is followed by this same list in reverse. For \(n=31\) it starts with
\[
 (7,10,12,13,15,16,17,18,19,19,20,20,20,20,20)
\]
and is followed by the reverse of the first fourteen entries. Let \(M\) be the full length, respectively 28 or 29. The normalized autocorrelation \(g(x)=\int\phi(u)\phi(u+x)\,du/\int\phi^2\) is even, nonnegative, positive definite and supported on \([-Md_0,Md_0]\). It is linear between the knots \(g(kd_0)=C_k/C_0\), where \(C_k=\sum_i a_i a_{i+k}\) and \(C_M=0\).

Set \(D_r=C_r-C_{r+1}\ge0\), checked directly from the two lists. Integration by parts gives, for \(k>0\),
\[
 I(k)=\int_0^\infty (1-g(x))e^{-kx}\,dx
 =\frac{1-2^{-k}}{d_0 C_0 k^2}\sum_{r=0}^{M-1}D_r2^{-rk}.
\]
Expanding \(1/\sinh x=2\sum_{k\text{ odd}} e^{-kx}\), bounding the second archimedean kernel by \(2\eta e^{-x}\), and using \(I(k)\le\max D_r/(d_0 C_0 k^2)\) give
\[
 E\le2\sum_{\substack{k<100\\k\ {\rm odd}}}I(k)
       +\frac{2\max D_r}{100d_0 C_0}+2\eta I(1).
\]

### Prime ideals and reproducible inequalities

At 2 and \(n\) there is one totally ramified prime. For the latter, shift \(X^n-2\) by 2 and check \(n^2\nmid2^{n-1}-1\). Away from these two primes the polynomial discriminant is a unit. If \(q\not\equiv1\bmod n\), there is one linear root and all other factors have degree \(\operatorname{ord}_n(q)\). If \(q\equiv1\bmod n\), the binomial splits into \(n\) linear factors when \(2^{(q-1)/n}\equiv1\bmod q\) and is irreducible otherwise. These descriptions follow from the Frobenius action on the \(n\) roots. [Factorization argument](class23.md)

For both fields every degree-one prime over \(q\le10^6,\ q\not\equiv1\bmod n\) has a generator in the supplied list. Its norm is verified as the exact determinant of multiplication in the power basis. For degree 31, additional witnesses cover every remaining prime ideal of norm at most \(10^6\). Each supplies \(q\), a distinct monic factor \(f\) of \(X^{31}-2\bmod q\), and an integral polynomial whose reduction vanishes modulo \(f\) and whose absolute norm is \(q^{\deg f}\). A factor of that degree is irreducible here. At a nonsplit prime with a linear root the remaining irreducibles all have the same degree greater than one, and there is only one simple linear factor. At completely split primes the supplied factors are linear. The verifier compares the number of distinct witnesses of each degree to the exact factor counts. [Degree 29 witnesses](class29-witnesses.jsonl.gz) · [Degree 31 witnesses](class31-witnesses.jsonl.gz) · [Additional degree 31 ideals](class31-extra.jsonl.gz) · [PARI witness discovery](prime-class-witnesses.gp)

The verifier enumerates every \(P^m<2^M\) by a segmented sieve and the residue degrees. Each dyadic interval for \(P^m\) is divided into 512 equal subintervals. The numerator logarithm, the factor \(g\), and the reciprocal denominator are bounded in the appropriate directions at their endpoints. For logarithms of \(1\le u\le2\), it uses the first 18 terms of \(2\operatorname{atanh}((u-1)/(u+1))\) with a rational geometric bound for the tail. All sign-sensitive rounding uses integers or rationals. The following entries are rounded outwards. [Exact verifier, run once with each degree](prime-class-kernel.py)

| \(n\) | Singleton generators | Additional generators | Upper bound for \(E\) | Lower bound for \(S\) | Lower bound for \(A_\infty-E+S\) |
|---:|---:|---:|---:|---:|---:|
| 29 | 75,682 | 0 | 0.058687 | 0.976695 | 0.0240 |
| 31 | 75,906 | 2,233 | 0.055487 | 1.033835 | 0.0133 |

Both lower bounds are positive, contradicting \(h>1\).

### Pell marks at these degrees

The descent now shows that \(4T_n(v)+5=y^2\) forces \(4v+2(2^{1/n}+2^{-1/n})\) to be a square in \(K\). The integral trace estimate and the case of equal signs are proved in the general prime-index argument. In degree 29 the 16,383 mixed sign patterns have distance \(>1/26000\) from the nearest integer in that estimate. In degree 31 the 32,767 distances exceed \(1/21000\). These two rational bounds exclude \(v\ge190{,}000{,}000\) and \(v\ge175{,}000{,}000\), respectively. Below those limits the congruence filters leave 43,551 and 39,867 exact integer square tests. In each case only \(v=1\) gives a square. Composition \(T_{ab}=T_a\circ T_b\) gives the exclusions for all multiples. [Descent and trace inequalities](prime-indices.md) · [Exact trace isolation and square tests](odd-index-traces.py)
