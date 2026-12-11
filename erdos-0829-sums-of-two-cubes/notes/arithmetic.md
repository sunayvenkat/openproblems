# Sums of two cubes on rank-one cubic twists

## What does Erdős problem 829 ask?

**Takeaway.** For \(n>0\), let \(R(n)\) count ordered pairs of nonnegative integers \((x,y)\) satisfying \(x^3+y^3=n\). The question asks for absolute constants \(A,C\) with \(R(n)\le A(\log n)^C\) for every sufficiently large \(n\). [Conjectures.io problem 829](https://conjectures.io/problems/erdos829-erdos-829) · [Formal Conjectures statement](https://github.com/google-deepmind/formal-conjectures/blob/main/FormalConjectures/ErdosProblems/829.lean)

**Cited findings.** Silverman obtained a uniform exponential-in-rank bound when \(n\) is cube-free. Everest, Ingram and Stevens prove that a cube-free rank-one curve has at most two integral solutions. Their primitive divisor theorem concerns the reduced Fermat denominators of the multiples of a single rational point. [Silverman's account, pp. 337–338](https://sites.math.rutgers.edu/~tunnell/courses/574/574-S19/taxi.pdf) · [Everest, Ingram and Stevens, Theorem 1.1 and Corollary 1.3](https://arxiv.org/html/math/0703553)

**Inference.** Write \(n=Db^3\) with \(D>0\) cube-free. For \(C_D:U^3+V^3=DW^3\), normalize each rational affine point by choosing primitive integral homogeneous coordinates and \(W>0\). Every integer representation of \(n\) corresponds to precisely one point with \(u=U/W\ge0,\ v=V/W\ge0\) and \(W\mid b\), via \(x=bu,\ y=bv\). Indeed \(\gcd(U,W)=\gcd(V,W)=1\) since a prime common to either pair would divide the third coordinate.

**Gap.** The cited cubefree bound treats \(b=1\). The argument below treats all cube multipliers uniformly when \(C_D\) has rank one. It also bounds each separate cyclic subgroup in a higher-rank curve. The unrestricted question allows many such subgroups.

## How many representations fit on a single cyclic subgroup?

**Takeaway.** There is an absolute \(K\) such that for every cube-free positive \(D\) with \(\operatorname{rank} C_D(\mathbb Q)=1\), and every \(b\ge1\),

\[
 R(Db^3)\le K\left[1+\left(\frac{\log(2b)}{\log(2D)}\right)^{1/3}\right].
\]

**Cited findings.** The group \(C_D(\mathbb Q)\) has trivial torsion at positive rank, its inverse interchanges \(U\) and \(V\), and its origin is \((-1:1:0)\). On its Weierstrass model \(y^2=x^3-432D^2\), a nontorsion point has canonical height at least \((\log D)/27-0.1173\). For any integral Weierstrass model the sequence of reduced denominators of the \(x\)-coordinates of multiples satisfies \(\gcd(B_i,B_j)=B_{\gcd(i,j)}\), including at bad primes. [Everest, Ingram and Stevens, §1 and Lemma 4.3](https://arxiv.org/html/math/0703553) · [Streng, Chapter IV, Lemma 3.1](https://pub.math.leidenuniv.nl/~strengtc/mthesis.pdf)

**Proof.** Fix a nontorsion point \(P\in C_D(\mathbb Q)\). There is an isogeny

\[
 \phi:C_D\longrightarrow E_D,\qquad E_D:Y^2-DY=X^3,\qquad
 (X,Y)=(-uv,\,u^3).
\]

The identity follows from \(u^3(u^3-D)=-u^3v^3\). The rational map extends between smooth projective curves, and \(X\) has a pole at \((-1:1:0)\), so the map preserves the origin. Its generic fiber has three points because \(u^3=Y\), \(v=-X/u\). Hence it has degree three. If \(Q=\phi(P)\), then \(H=\widehat h(Q)=3\widehat h(P)\gg\log(2D)\) by the cited estimate and the positive minimum of the height on each of the finitely many small-\(D\) Mordell–Weil lattices.

Write \(X(jQ)=A_j/B_j^2\) in lowest terms with \(B_j>0\) for \(j\ge1\), and write \(W_j\) for the reduced Fermat denominator of \(jP\). From \(X=-UV/W^2\) and the coprimality proved above,

\[
 B_j=W_j.
\]

For every rational affine point \(T\) of \(E_D\),

\[
 \left|\tfrac12 h(X(T))-\widehat h(T)\right|\ll\log(2D).
\]

To see uniformity, use \((X,Y)\mapsto(X/D^{2/3},Y/D)\) over \(\overline{\mathbb Q}\) to identify \(E_D\) with \(E_1\). The canonical height is invariant under this isomorphism. On the fixed curve \(E_1\) its difference from half the absolute logarithmic \(X\)-height is bounded, and \(h(D^{2/3})=(2/3)\log D\).

For every \(j\), the identity \(2\log B_j=h(X(jQ))-\log^+|X(jQ)|\) gives \(\log B_j\le j^2H+O(\log(2D))\). For \(jP\) in the nonnegative arc, \(|X(jQ)|\le D^{2/3}\), giving also \(\log B_j\ge j^2H-O(\log(2D))\).

For each prime power \(p^e\) which occurs in the sequence, let \(i(p,e)\) be its least index of occurrence. Strong divisibility implies \(p^e\mid B_j\) precisely when \(i(p,e)\mid j\). Put

\[
 w_i=\sum_{i(p,e)=i}\log p.
\]

Thus \(\log B_j=\sum_{i\mid j}w_i\). If \(J\) is any set of indices representing \(Db^3\), then \(B_j\mid W_j\mid b\) for \(j\in J\), and the prime-power levels used by \(w_j,\ j\in J\), are disjoint. Consequently \(\sum_{j\in J}w_j\le\log b\). Every proper divisor of \(j\) divides \(j/q\) for a prime \(q\mid j\), so

\[
 \begin{aligned}
 w_j &\ge \log B_j-\sum_{q\mid j,\ q\ {\rm prime}}\log B_{j/q}\\
 &\ge j^2H\left(1-\sum_{q\mid j,\ q\ {\rm prime}}\frac{1}{q^2}\right)
        -O((1+\omega(j))\log(2D)),\qquad j\in J .
 \end{aligned}
\]

The sum of reciprocal prime squares is at most \(\sum_{k\ge2}k^{-2}=\pi^2/6-1<1\). Since \(\omega(j)\le\log_2 j\) and \(H\gg\log(2D)\), all represented \(j\) beyond an absolute threshold satisfy \(w_j\gg j^2H\). If \(t\) indices in \(J\) exceed this threshold, their square sum is at least \(\sum_{k=1}^t k^2\ge t^3/3\). This gives \(t^3\ll\log b/H\). In rank one choose \(P\) to generate the group. Each index \(j\ge1\) yields at most the two ordered pairs from \(jP,-jP\). The origin is at infinity. This proves the bound.

**Gap.** This argument uses a new prime-power level on a fixed sequence of multiples. For independent \(P_1,P_2\), the first indices depend on the chosen cyclic subgroup. The same prime-power level of \(b\) can enter both counts. A sum of all the single-direction lower bounds would count these levels repeatedly.

## Can the exponent \(1/3\) be improved on a fixed rank-one twist?

**Takeaway.** For every fixed positive cube-free \(D\) with rank one,

\[
 0<\limsup_{b\to\infty}\frac{R(Db^3)}{(\log b)^{1/3}}<\infty .
\]

The lower-bound construction also gives exponent \(r/(r+2)\) for positive cubes on every fixed twist with at least \(r\) independent rational points.

**Cited findings.** Silverman records the positive-cube lower bound with exponent \(1/3\). Stewart records the rank-dependent construction for signed integer cubes and gives \(11/13\) from an Elkies–Rogers rank-eleven twist. The real-arc argument below gives the same lower exponent for positive pairs on that twist. [Silverman's account, p. 337](https://sites.math.rutgers.edu/~tunnell/courses/574/574-S19/taxi.pdf) · [Stewart, p. 3](https://uwaterloo.ca/pure-mathematics/sites/default/files/uploads/documents/rnn040.pdf) · [Elkies and Rogers](https://arxiv.org/abs/math/0403116)

**Proof.** Let \(P_1,\ldots,P_r\) be independent and take the \(J^r\) distinct combinations \(T=\sum_{i=1}^r t_iP_i\) with \(1\le t_i\le J\). Each has \(\widehat h(\phi T)\ll_{D,P_1,\ldots,P_r}J^2\). The denominator identity and height comparison yield \(\log W(T)\ll_{D,P_1,\ldots,P_r}J^2\). Their least common multiple \(b_J\) therefore satisfies \(\log b_J\ll_{D,P_1,\ldots,P_r}J^{r+2}\).

The real locus of \(C_D\) is a circle because the cubic defining its Weierstrass model has exactly one real root. The points \(T\) are equidistributed there. For any nontrivial circle character, the normalized sum factors as a product of \(r\) finite geometric averages. The first tends to zero since \(P_1\) has infinite order. A positive proportion of the points therefore have both affine coordinates positive. Clearing denominators gives \(\gg_{D,P_1,\ldots,P_r}J^r\) distinct positive ordered representations of \(Db_J^3\). The integers \(b_J\) tend to infinity since there are only finitely many bounded real affine points with rational coordinates of bounded denominator. This proves the lower bound. At \(r=1\) the preceding upper bound supplies the finite limsup.

**Gap.** The denominator construction gives lower exponents below one for every fixed \(r\). Across varying ranks the fixed-curve constants depend on the selected points. The general upper bound in problem 829 remains open.

## What can be checked across several independent directions?

**Takeaway.** If \(S\subset E_D(\mathbb Q)\) is a finite nonempty set of affine rational points and \(B(T)\) is the positive square root of the reduced \(X\)-denominator, then

\[
 \prod_{T\in S} B(T)\quad\bigg|\quad
 \operatorname{lcm}_{T\in S}B(T)
 \prod_{H\in(S-S)\setminus\{O\}}B(H).
\]

Here \(S-S\) is a set of distinct group elements. For each prime power \(p^e\), let \(k\) be the number of points of \(S\) with \(p^e\mid B(T)\). Their images lie in the same formal subgroup \(E_e(\mathbb Q_p)\). When \(k\ge1\), subtracting any one of them from the other \(k-1\) yields distinct nonzero differences in the subgroup. Thus the lcm and the differences together include at least \(k\) occurrences of that prime-power level. Summing over \(e\) proves the displayed divisibility prime by prime. [Streng, Chapter IV, §3](https://pub.math.leidenuniv.nl/~strengtc/mthesis.pdf)

**Exact check.** Run \(\texttt{node check_829.mjs}\) in this directory. The standalone script computes the chord and tangent law on \(U^3+V^3=DW^3\), checks incidence on the Weierstrass image, recovers the source coordinates by exact cube roots and checks that \(X\) has reduced denominator \(W^2\). It then clears the common denominator for each positive point and verifies the resulting integer equation. All computations use integer arithmetic. Independence of the two chosen points is unnecessary.

| Test | Affine points | Distinct nonzero differences | Positive ordered pairs | Digits of the lcm |
| --- | ---: | ---: | ---: | ---: |
| \(D=9,\ P=(1,2),\ 1\le \lvert j\rvert\le24\) | 48 | 96 | 16 | 1,330 |
| \(D=1729,\ P=(1,12),\ Q=(9,10),\ (i,j)\in[-3,3]^2\) | 48 | 168 | 16 | 155 |
| Positive points in the preceding grid | 16 | 70 | 16 | 64 |

All three product divisibilities and all 576 indexed strong-divisibility identities for \(1\le i,j\le24,\ D=9\), passed.
