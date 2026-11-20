# Square classes of individual terms near two four-term blocks

Write \(B(x)=x(x+1)(x+2)(x+3)\) and \(\operatorname{sf}(x)\) for the product of the primes dividing \(x>0\) to odd order. Two positive integers have the same rational square class if their quotient is a rational square. A square-producing pair consists of positive integers \(n+4\le m\) with \(B(n)B(m)\) square.

## How often can a square class occur among products from the two intervals?

### Takeaway

On the fundamental even branch, every square-producing pair other than \((33,1680)\) has the following property. In the array
\[
              (n+a)(m+b),\qquad
       0\le a\le n^{1/19},\quad 0\le b\le m^{1/19},
       \quad a,b\in\mathbb Z,
       \tag{1}
\]
each square class occurs at most twice. In particular, no permutation of the four terms of one block pairs them with the four terms of the other so that all four products have a common square class. The known pair has sixteen different square classes already in the four-by-four array of its original terms. [Exact small case and constant checks](term-square-classes.py)

More generally fix \(0<d<1/9\), \(0<s<(1-9d)/(4-12d)\). Outside finitely many square-producing pairs, the same conclusion holds with widths \(n^d,m^s\). In particular one may use any common exponent strictly below \(1/12\). This assertion permits every even half-index.

### Cited findings

Bennett's Theorem 3.2 gives a simultaneous irrationality measure for three radicals \(\sqrt{1+A_i/N}\), with distinct integer shifts, one zero, provided \(N>(\max|A_i|)^9\). Luca and Walsh give the Pell parametrization. Outside finitely many square-producing pairs, the later start exceeds any fixed power of the earlier start. [Bennett, pp. 13–14](https://personal.math.ubc.ca/~bennett/paper10.pdf#page=13) · [Luca and Walsh, pp. 282–283](https://hrcak.srce.hr/file/27924#page=2) · [Fixed-power separation of the starts](evenindex.md)

### Inferences

Let \(W\le n^d\), \(Z\le m^s\). Two entries in one row cannot have the same square class for large \(m\). Such a pair would make \((m+b)(m+b')=z^2\), giving
\[
 (2m+b+b'-2z)(2m+b+b'+2z)=(b-b')^2.
\]
The first factor is a positive integer, whereas \(Z^2=o(m)\). The same argument applies to a column. Thus three equal classes give distinct rows and columns. Order the rows by \(a_0<a_1<a_2\), set \(N=n+a_0,\ A_i=a_i-a_0\), and let \(D\) be the common squarefree part. Take the positive integers \(z_i\) with
\[
                Dz_i^2=(n+a_i)(m+b_i),\qquad q=z_0.
\]
Since \(z_i/q=\sqrt{1+A_i/N}\sqrt{1+(b_i-b_0)/(m+b_0)}\), the maximum approximation error is at most \(2Z/m\) for \(W\le n,\ Z\le m\). Also \(q\le2\sqrt{nm}\). These estimates apply for arbitrary \(D\).

Write \(\Delta=|(A_1-A_0)(A_2-A_1)(A_2-A_0)|\le W^3\). Bennett's factor \(\Upsilon\) equals the square of the span times the square of the larger consecutive gap divided by the sum of the span and that gap. Hence \(\Upsilon\le W^3\). His exponent and lower bound give
\[
 \lambda=1+\frac{\log(33N\Upsilon)}
                    {\log(1.7N^2/\Delta^2)},\qquad
       m^{1-s-\lambda/2}<2080\,n^{1+3d+\lambda/2} .      \tag{2}
\]
For (2) use the lower bound \((130N\Upsilon)^{-1}q^{-\lambda}\), \(N\le2n\), and \(\lambda<2\), which holds for sufficiently large \(n\) in the ranges here. The upper bound on \(\lambda\) tends to \(1+(1+3d)/(2-6d)\) or a smaller value. The assumed inequality on \(s\) makes the exponent on the left of (2) bounded below by a positive constant. Thus \(m\) is bounded by a fixed power of \(n\). This contradiction proves the asymptotic theorem. In fact the same argument applies to arbitrary pairs of intervals whose starts satisfy \(\log m/\log n\to\infty\).

For (1), take \(d=s=1/19\). As soon as \(n\ge10^{210}\),
\[
 \frac{\log 66+(22/19)\log n}{\log 1.7+(32/19)\log n}
       <\frac9{13}.
\]
Therefore \(\lambda<22/13\), and (2) gives
\[
       m^{25/247}<2080n^{495/247},\qquad m<n^{20}.
\]
The last step uses \(2080^{247}<n^5\). The prime-index exclusions through 37 imply that the odd index \(r>1\) of any second fundamental pair is at least 41. The case \(r=1\), with an even mark at 2, has just the known positive pair by the integral points on an elliptic curve. The unrestricted block-parameter certificate puts the balancing index \(j\) of a second pair above \(10^8\), so its even-block start exceeds \(10^{210}\). [Index exclusions](prime-indices.md) · [Degree 37](class37.md) · [Index-doubling elliptic curve](https://www.lmfdb.org/EllipticCurve/Q/384h2/) · [Unrestricted parameter certificate](mixed-search.md)

For this fundamental case the even block is earlier because \(2<r\). Write \(t=V_j\), where \((3+\sqrt8)^j=U_j+V_j\sqrt8\), and put \(\alpha=t+\sqrt{t^2-1}\). Then \((2n+3)^2=8t^2+1\), so \(2t>\sqrt2(n+1)\) and \(\alpha>2t-1>\sqrt2\,n\). Consequently
\[
      m>\frac{\alpha^{r/2}}{\sqrt2}-\frac32
        >n^{r/2}\qquad(r\ge41,\ n\ge2).
\]
This contradicts \(m<n^{20}\). [Pell reduction and chronology](evenindex.md)

### Gaps

The product of the four terms of each block can have the same square class even if all sixteen individual cross-products have different classes. The known example realizes this possibility. The proof therefore excludes termwise coincidences without deciding existence of a second pair.

## How large must the squarefree parts of two nearby individual terms be?

### Takeaway

Fix \(K\ge1\) and \(0<\epsilon<1\). Let a fundamental even mark and its odd partner have parameters \(t=V_j\ge2,\ r\ge1\) odd,
\[
             y=2o+3>0,\qquad y^2=4T_r(t)+5,
\]
where \(o\) is the odd-index start. For all integers \(x>0\) with \(|x-o|\le o^{1-\epsilon}\) and \(1\le k\le K\), put \(D=\operatorname{sf}(x(x+k))\). Uniformly in all of these variables,
\[
              j+r\ll_{\epsilon,K}
                   2^{-\omega(D)}\sqrt D\,\log^2(2D).          \tag{3}
\]
All constants are effective. The exponents \(r,j\) may be unrelated primes. In terms of the odd start alone, every such \(x,k\) satisfies
\[
       \operatorname{sf}(x(x+k))\gg_{\epsilon,K}
                 \frac{\log(2o)}{(\log\log(4o))^4}.
\]
Indeed \(\log(2o)\ll jr\le(j+r)^2/4\). Insert (3) and invert the increasing function \(D\log^4(2D)\), or consider separately \(D\ge\log(2o)\) and \(D<\log(2o)\).

For gaps at most three, a separate explicit calculation covers all even half-indices. In any second example, every two terms of the odd block must contribute a prime at least 19 to odd exponent, and this holds throughout a growing neighborhood. [Two logarithms, exact lattices and residue certificate](nearby-pell-cert.md)

### Cited findings

Bugeaud's weighted logarithm estimate permits one distinguished base and bounds the coefficient maximum by ratios of heights. For a real quadratic field and the primes above a fixed \(k\), genus theory, the class-number–regulator bound and an \(S\)-unit basis yield the regulator estimate used below. The two centered positions previously gave bounds on \(r\) in terms of \(\operatorname{sf}(t\pm1)\). [Bugeaud, (1.4)](https://arxiv.org/pdf/2209.00275#page=2) · [Győry, Lemmas 1–2](https://publi.math.unideb.hu/paper/2308/download/10_5486_PMD_2019_8557.pdf) · [Bérczes et al., Lemma 3.1](https://arxiv.org/pdf/2310.09704#page=7) · [Quadratic genus and the centered bounds](kernel-height.md)

### Inferences

Let \(\eta=1+\sqrt2,\ z=(t+\sqrt{t^2-1})^{1/2}>1\), and work in \(F=\mathbb Q(\sqrt D)\). The algebraic integer
\[
       \delta=2x+k+2\sqrt{x(x+k)}
\]
has norm \(k^2\) and is a unit outside the places above \(k\). The case \(D=1\) forces \(x\le k^2\) by taking the difference of squares as in the first section. It then gives bounded \(o,j,r\) in terms of \(K,\epsilon\). We henceforth take \(D>1\).

As \(y\) grows, \(y=\sqrt2\,z^r(1+O(z^{-2r}))\), by the exact identity \(y^2=2z^{2r}+5+2z^{-2r}\). Also
\[
  \delta=4x+2k+O_K(x^{-1})=2y+O_K(y^{1-\epsilon}).
\]
It follows that
\[
           \left|\log\delta-\log\sqrt8-r\log z\right|
                         \ll_K y^{-\epsilon}.                   \tag{4}
\]
The form is nonzero. In a common number field the absolute norm raised to the reciprocal of the field degree is \(k\) on \(\delta\) and \(\sqrt8\) on \(\sqrt8\,z^r\), because \(z\) is an algebraic unit.

Take \(S\) to include the archimedean places and the primes over \(k\). For the ordinary \(S\)-regulator \(R_S\), the quadratic genus argument gives
\[
               R_S\ll_K2^{-\omega(D)}\sqrt D\,\log(2D).
\]
Indeed \(\operatorname{Cl}(F)/2\operatorname{Cl}(F)\) has order \(\gg2^{\omega(D)}\), and quotienting by the classes of at most \(2\omega(k)\) finite places costs a factor at most \(2^{2\omega(k)}\) in this elementary quotient. The regulator formula includes only the product of \(\log N\mathfrak p\) over these places and the corresponding quotient of class numbers.

Choose \(S\)-unit generators \(\epsilon_i\), positive at the selected real place, with \(\prod_i h^*(\epsilon_i)\ll_K R_S\), and write \(\delta=\prod_i\epsilon_i^{b_i}\). Here \(h^*=\max(1,h)\) for absolute logarithmic height \(h\). Cramer's rule in the \(S\)-logarithm matrix gives \(\lvert b_i\rvert h^*(\epsilon_i)\ll_K h^*(\delta)\ll r\log z\). The rank is bounded in terms of \(K\); replacing \(h\) by \(h^*\) costs a bounded factor since non-torsion quadratic numbers have a uniform lower height. This is the usual bounded-degree \(S\)-unit basis calculation. [Detailed determinant and regulator formulas](kernel-height.md)

Apply the weighted logarithm estimate to (4) with distinguished last base \(z\). All bases belong to a field of degree at most 16, \(h^*(z)\asymp\log z\), and the weighted coefficient maximum is \(O_K(2r)\). Thus (4) and \(\log y=r\log z+O(1)\) give
\[
                 r\ll_{\epsilon,K} R_S\log(2r).                 \tag{5}
\]
For the bound on \(j\) use \(2t=\eta^{2j}(1-\eta^{-4j})/\sqrt8\). Taking logarithms in \(z^2=t+\sqrt{t^2-1}\) gives
\[
 \log z=j\log\eta-\tfrac14\log8+O(\eta^{-4j}).
\]
Consequently a second form satisfies
\[
 \left|\log\delta-jr\log\eta+
            \left(\frac{3r}{4}-\frac32\right)\log2\right|
         \ll_K r\eta^{-4j}+y^{-\epsilon}
         \ll_K (r+1)\eta^{-\epsilon j}.                         \tag{6}
\]
Here \(y\gg\sqrt t\gg\eta^j\). For every odd \(r\), the positive number \(2^{3/2-3r/4}\) is irrational. Its value is the normalized absolute norm of \(2^{3/2-3r/4}\eta^{jr}\), whereas that of \(\delta\) is the integer \(k\). Thus (6) is nonzero as well. Apply the weighted estimate with the same \(S\)-unit basis, the fixed base \(2^{1/4}\) with exponent \(3r-6\), and distinguished last base \(\eta\). The product of the height bounds is \(O_K(R_S)\) and the coefficient maximum is \(O_K(2jr)\). Comparing with (6) gives
\[
              j\ll_{\epsilon,K} R_S\log(2jr)+\log(2r).
\]
Together with (5) this gives \(j+r\ll_{\epsilon,K} R_S\log(2+R_S)\), and hence (3).

In particular set \(a_i=\operatorname{sf}(o+i)\), \(0\le i\le3\). Taking two positions \(i,k\) gives \(D_{ik}=a_i a_k/\gcd(a_i,a_k)^2\). Using (3) for the two smallest \(a_i\) shows that at least three satisfy
\[
                        a_i\gg \frac{j+r}{\log^2(2(j+r))}.
\]
For the common block kernel \(d_0=\operatorname{sf}(B(o))\) and any one position \(i\), multiplying (3) over its other three partners yields
\[
 j+r\ll (d_0 a_i^2)^{1/6}
       2^{-(\omega(d_0)+2\omega(a_i))/3}\log^2(2d_0).          \tag{7}
\]
Indeed \(\prod_i a_i\le36d_0\), since only 2 and 3 can divide two different terms and each divides at most two of them. At every prime greater than 3, the exponent in \(\prod_{k\ne i}D_{ik}\) is three for a prime of \(a_i\) and one for a prime of a different \(a_k\). For a fixed \(a_i\), (7) improves the previous \(d_0^{1/4}\) power for \(r\) to \(d_0^{1/6}\).

### Gaps

The estimate permits all four individual squarefree parts to grow. For comparison, Rouse and Yang classify ordinary consecutive triples with three prescribed small kernels. The exclusion in (3) uses two nearby integers of arbitrary squarefree part and the location of a possible odd partner. [Rouse and Yang, Theorems 1–2](https://users.wfu.edu/rouseja/cv/almostsquare.pdf#page=1)

## Does the even Pell equation furnish a small rational square center?

### Takeaway

For a direct application to the two odd-block radicals, the Pell sequence eventually excludes the square centers required by Bennett's size hypothesis.

### Cited findings

For \(t=V_j\), any fixed \(C>0,\varepsilon>0\), and all sufficiently large odd \(j\), every pair \(P,Q\in\mathbb Z,\ 1\le Q\le t^C\), satisfies \(|P^2-tQ^2|>t^{1/2-\varepsilon}\). The threshold comes from the Subspace Theorem. [Balancing-number approximation theorem and proof](odd-pell-exponents.md)

### Inferences

Suppose \(N=P^2\) and the two shifts are \(Q^2(t\pm1)-N\). Their largest absolute value is \(M=|tQ^2-N|+Q^2\). If \(N>M^9\), then \(Q^{18}\le M^9<N\) and \(N\le tQ^2+M\). For large \(N\), \(M<N^{1/9}<N/2\); hence \(N<2tQ^2\), \(Q<(2t)^{1/16}\), and \(M<(2tQ^2)^{1/9}\ll t^{1/8}\). This contradicts the stated lower bound, for example with \(\varepsilon=1/4\). Arbitrary rational scaling by a common square is covered by the variable \(Q\).

### Gaps

The argument concerns this particular three-shift construction. A second pair still could have no repeated termwise square class and no close pair of small squarefree parts near its odd start. Bauer and Bennett exhibit the known pair, and Luca and Walsh study the corresponding quartic over a fixed squarefree field. The cited works give the methods and starting point; priority of the growing-window and individual-position conclusions has not been established independently. [Bauer and Bennett, §4](https://personal.math.ubc.ca/~bennett/Erdos-Graham.pdf#page=4) · [Luca and Walsh](https://hrcak.srce.hr/file/27924)
