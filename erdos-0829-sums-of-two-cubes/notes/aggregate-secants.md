# A determinant identity for a whole fiber of sums of two cubes

Let \(N>0\) and choose \(r=3b\) distinct positive integral points \(P_i=(a_i,b_i)\) on \(F_N:X^3+Y^3=NZ^3\), where \(b\) is a positive integer. The group identity is the rational flex \(O=(1:-1:0)\). Put \(c_i=\gcd(a_i,b_i)\), \(N_i=N/c_i^3\) and

\[
 d_{ij}=\gcd(a_i-a_j,b_i-b_j),\qquad
 B_{ij}=
 \frac{\gcd\bigl((a_i b_j-a_j b_i)^3,\,N d_{ij}^3\bigr)}
 {(c_i c_j)^3}.
\]

All gcds are nonnegative. Each \(B_{ij}\) is a positive integer. Indeed the determinant in its first argument is a multiple of \(c_ic_j\), and \(\operatorname{lcm}(c_i,c_j)^3\mid N\), \(\gcd(c_i,c_j)\mid d_{ij}\). The two projective ratios \(a_i/b_i,a_j/b_j\) differ because their positive points lie on the same cubic.

## The elliptic sum and all pairwise congruences

Let \(D\) be the determinant of the evaluations of \(x^u y^v\) with \(0\le u\le2,\ u+v\le b\) at these points. Set \(C_b=1+3b(b-1)/2\). Then \(D=0\) exactly when \(S=\sum_iP_i=O\). Otherwise write \(S=(U:V:W)\) in primitive integral coordinates with \(W>0\), and set \(c_S=\gcd(U,V)\). For a positive integer \(t\), write \(t_{3'}=t/3^{v_3(t)}\). There is an exact equality

\[
 \boxed{\quad
 (|D|^3N^{C_b})_{3'}
 =\left(\frac{U+V}{c_S}\prod_i c_i^{3b}
                   \prod_{i<j}B_{ij}\right)_{3'} .\quad}                 \tag{1}
\]

The ratio before taking prime-to-three parts is \(3^{O(b^2)}\), with the exponent bounded in absolute value. Therefore

\[
 \log\frac{U+V}{c_S}+\sum_{i<j}\log B_{ij}
 \le b\sum_i\log N_i+O(b^2).                                           \tag{2}
\]

When all the input pairs are primitive, \((B_{ij})_{3'}=(d_{ij}^3\gcd(N,a_i b_j-a_j b_i))_{3'}\). At an agreeing prime \(p^e\parallel N\), the normalized determinant \((a_i b_j-a_j b_i)/d_{ij}\) is divisible by \(p^e\), as proved below. At a disagreeing prime both the determinant and \(d_{ij}\) are units. Also \(c_S=1\) in this case. On writing \(N=dm^3\) with \(d\) cube-free, the input points on \(F_d\) have denominator \(m\), and the formal-group subgroups at the primes of \(m\) show that their sum has denominator divisible by \(m\). A primitive presentation on \(F_d\) has coprime numerators, and scaling back retains them. [Denominator subgroup on the cube-free twist](secants.md)

The underlying divisor formula is the algebraic elliptic alternant of Frobenius and Stickelberger. Formula (1) expresses its values using rational integer data even when the coordinate gcds differ. [Frobenius and Stickelberger, original paper in translation](https://arxiv.org/abs/2603.27466) · [Silverman, Chapters III and VII](https://www.math.ens.psl.eu/~obenoist/refs/Silverman.pdf)

**Proof.** Let \(\gamma^3=N\) and scale to the fixed Fermat cubic \(E:X^3+Y^3=Z^3\). The points have homogeneous coordinates

\[
 R_i=(a_i/c_i:b_i/c_i:\gamma/c_i).
\]

These coordinates are integral and primitive at every finite place, since \(c_i^3\mid N\). The same assertion for \(R_S=(U/c_S:V/c_S:\gamma W/c_S)\) follows from \(\gcd(c_S,W)=1\) and \(c_S^3\mid N W^3\). Normalize the valuation at a place over \(p\) by \(v(p)=1\). For \(p\ne3\) the Fermat cubic is smooth. For two points in primitive projective coordinates the valuation of their intersection with the diagonal is the minimum of the valuations of the three two-by-two minors. This follows by taking a chart with a common unit coordinate when the reductions agree. If the reductions differ, a minor is a unit. Thus for the pair \(R_i,R_j\) this valuation is exactly \(v_p(B_{ij})/3\).

Write \(H\) for the hyperplane bundle on \(E\). Homogenizing the specified monomials to degree \(b\) gives an integral basis of \(H^0(E,bH)\), using the monic cubic relation in \(X\). On \(E^r\) the evaluation determinant has divisor

\[
 \sum_{i<j}\{R_i=R_j\}+\{R_1+\cdots+R_r=O\}.                         \tag{3}
\]

In any smooth geometric fiber, fix \(r-1\) generic entries. Riemann–Roch in degree one gives one section through them up to scalar. The remaining intersection point is minus their sum, since \(H\sim3O\). This describes \(r\) distinct simple zeros in the remaining variable and exhausts its degree. More generally, on the distinct-point locus the determinant can vanish only when \(\sum_iR_i=O\), by the degree-zero divisor criterion. The pair diagonals and the sum locus are irreducible, and the generic-fiber computation gives multiplicity one along each. Over the valuation ring there is no vertical component, since one can choose \(r\) points over the algebraic closure of the residue field on which the evaluation basis is independent. The special fiber is irreducible. These arguments prove (3) integrally at every \(p\ne3\).

The tangent \(X+Y=0\) cuts out \(3O\) on this smooth model, so the last divisor in (3) contributes \(v_p((U+V)/c_S)/3\). The homogeneous determinant at the \(R_i\) is \(D\gamma^{C_b}/\prod_i c_i^b\), since the sum of all column degrees before homogenization is \(3b(b+1)/2-1\). Taking valuations proves (1). Over the rationals the points are distinct, so (3) also proves the stated zero criterion.

For the uniform error at three, the fixed curve \(E\) has \(j=0\) and acquires good reduction over one fixed finite extension of \(\mathbb Q_3\). Embed a smooth good model by \(3O\). The two generic plane embeddings differ by a fixed invertible linear change of homogeneous coordinates. For normalized vectors this changes the minimum valuation of their two-by-two minors by \(O(1)\), using the change and its inverse on the exterior square. The normalized value of the flex tangent likewise changes by \(O(1)\) because the fixed transformation identifies the two tangent lines. For all points these constants are independent of their further field of definition. On each of the two models choose integral coordinates with a unit cubic leading coefficient in one variable; this is possible after one fixed residue extension by choosing a point off the special-fiber cubic. Substitution of a fixed linear change in degree \(b\) has coefficient valuations \(\ge -Cb\), also for the inverse change. Reduction by the monic cubic is integral. The determinants of the degree-\(b\) basis change and its inverse therefore have valuations bounded below by \(-Cbr\). Normalizing the \(r\) projective evaluation vectors costs a further \(O(br)\). Equation (3) on the good model gives total error \(O(r^2)\) in (1) at three. Finally Hadamard gives \(|D|\le r^{r/2}N^{b(b+1)/2-1/3}\), yielding (2). [Silverman, potential good reduction, VII.5.5](https://www.math.ens.psl.eu/~obenoist/refs/Silverman.pdf#page=222)

## Critical branch concentration with unrestricted rank

Let \(T\) be *any* set of \(M\) positive integral representations of \(N\), and \(\overline H=M^{-1}\sum_i\log N_i\). For \(p^j\mid N\), give each primitive pair \((a_i/c_i,b_i/c_i)\) with \(p^j\mid N_i\) its root of \(t^3=-1\bmod p\), recording one common branch at three. Let \(f_{p,j,l}\) be the fraction of all \(M\) points recorded at label \(l\) at this level. Put

\[
 I(T)=\sum_{p^j\mid N,\ j\ge1}(\log p)\sum_l f_{p,j,l}^2 .
\]

The following estimates have absolute constants.

- If \(I(T)\ge 2\overline H/3\), then \(M\ll\log(3N)\), for all gcd strata together.
- If all pairs are primitive, the same hypothesis gives \(M\ll\log(3N)/\log\log(9N)\). This sharper bound in particular applies to every ball of *exact* weighted relative radius \(\delta_0=(2/3)(1-1/\sqrt2)\) in the split-prime ternary code, counting the inert and ramified primes as automatic agreements. [Previously obtained uniform bound strictly below this radius](covered-determinants.md)

Here is an elementary proof for arbitrary \(M\), independent of (1). For \(i\ne j\), let \(A_{ij}\) be the product of the prime powers contributed by their agreeing, jointly recorded levels. Write \(\delta_{ij}=(a_i b_j-a_j b_i)/(c_i c_j)\). Simple-root Hensel lifting gives \(A_{ij}\mid3\delta_{ij}\). At three an occupied primitive level has depth \(k\ge2\), and the sum of the two primitive coordinates has valuation \(k-1\), which accounts for the single factor three. At every \(p\nmid3N\) where the raw coordinate pairs agree modulo \(p\), this \(p\) further divides \(\delta_{ij}\). On the real side \(|\delta_{ij}|\le (N_iN_j)^{1/3}\). Averaging over ordered unequal pairs gives

\[
 \frac{M I(T)-\overline H}{M-1}
 +\sum_{\substack{p\le M\\p\nmid3N}} (\log p)
    \mathbb P_{i\ne j}(P_i\equiv P_j\bmod p)
 \le\tfrac23\overline H+\log3.                                        \tag{4}
\]

For each prime in the sum, Hasse bounds the number of possible residues by \(p+1+2\sqrt p\). Cauchy–Schwarz bounds the probability below by \((M/(p+1+2\sqrt p)-1)/(M-1)\). Mertens' estimate \(\sum_{p\le x}(\log p)/p=\log x+O(1)\) and \(\sum_{p\le x}\log p\ll x\) now bound the sum in (4) below by \(\log M-\log\log(3N)-O(1)\). Indeed the contribution of primes of \(N\) up to \(\log(3N)\) is at most \(\log\log(3N)+O(1)\), while those above the cutoff cost at most \((\log N)/\log(3N)\). Substitution at \(I(T)\ge2\overline H/3\) gives \(\log M\le\log\log(3N)+O(1+\log N/M)\), hence the first assertion. [Hasse's bound, Silverman V.1.1](https://www.math.ens.psl.eu/~obenoist/refs/Silverman.pdf) · [Mertens, *Ein Beitrag zur analytischen Zahlentheorie*](https://doi.org/10.1515/crll.1874.78.46)

In a primitive fiber the stronger pointwise divisibility \(A_{ij}d_{ij}\mid3\delta_{ij}\) holds. At an agreeing prime \(p^k\parallel N\), \(p\ne3\), the cube difference of the ratios \(a_i/b_i,a_j/b_j\) has the valuation of their difference, since the other factor is a unit. It is also \(N(b_j^3-b_i^3)/(b_i b_j)^3\), so the valuation of \(\delta_{ij}\) is \(k+v_p(b_j^3-b_i^3)\ge k+v_p(d_{ij})\). At three that other factor has valuation one, enough for the displayed divisibility. A disagreeing prime has \(v_p(d_{ij})=0\). Now *every* prime \(p\le M\) contributes the raw-coordinate collision probability in (4), including primes of \(N\). Each affine equation has at most \(3p\) solutions modulo \(p\), so the sum is at least \(\tfrac13\log M-O(1)\). The critical assumption gives \((M-1)\log M\ll M+\log N\), proving the sharper bound. For the ball assertion, let \(t_p\) be the fraction agreeing with its center. At each coordinate the collision probability is at least \(t_p^2+(1-t_p)^2/2\). The weighted average of \(t_p\) is at least \(1-\delta_0\) and this convex quadratic takes the value \(2/3\) there. Jensen proves the assertion.

## The three branches in one determinant

For a primitive fiber at \(p^e\parallel N,\ p\ne3\), give the \(3b\) rows label occupancies \(n_0,n_1,n_2\), filling absent labels by zeros. The special case of (1) is

\[
 v_p(D)\ \ge\ e\left\lfloor\frac16\sum_{l=0}^2(n_l-b)^2\right\rfloor
                    +\sum_{i<j}v_p(d_{ij}).                              \tag{5}
\]

At shared labels the two points on the fixed cubic approach the same infinity flex with common chart parameter \(\gamma/b_i\), giving diagonal intersection \(e/3+v_p(d_{ij})\). At different labels the contribution is zero. The flex contribution for the sum is zero or at least \(e/3\), the latter whenever the three occupancies are congruent modulo three. Indeed these three infinity points form a group of order three. When their multiplicities are congruent their sum is \(O\), and the scaled sum reduces to \(O\) with depth at least \(e/3\) since the input points all specialize to these flexes modulo elements of valuation \(e/3\). The sum map over the smooth integral group preserves congruences. Substitution into the proof of (1) gives (5), since \(\frac12\sum_l(n_l-b)^2\bmod3\) is zero when the multiplicities are congruent and one otherwise.

Balanced occupancies \(n_0=n_1=n_2=b\) give no forced power of \(p^e\) in (5). There is a second limitation to symmetrizing the pair contributions. On the good model the map \(\pi:E\to\mathbb P^1\), \((X:Y:Z)\mapsto(X:Y)\), has degree three. The inverse image of the projective-line diagonal under \(\pi\times\pi\) is the sum of the graphs \(Z\mapsto\rho Z\) for \(\rho^3=1\). Over \(p\ne3\) these graphs have generic multiplicity one in every fiber, with no vertical component. At any pair, summing its three possible diagonal intersection valuations after these rotations therefore gives exactly \(v_p(\delta_{ij})\). Averaging this particular additional symmetry recovers the projective determinant already bounded in (4). A uniform upper bound in the case \(I(T)<2\overline H/3\) remains open here.

**Exact checks.** Fraction-free elimination for \(D\) and the plane cubic group law verified (1) on every subset of three and six of the eight ordered representations of \(2724248230569896697541\), and on every subset of three and six of the six ordered representations of \(87539319\). A mixed-gcd test cleared the positive multiples \(\pm j(1,2)\), \(j=1,6,8,13,15\), of \(F_9\) by their least common denominator. The resulting \(N\) has 476 digits. All 120 three-point, 210 six-point and 10 nine-point subsets passed. The nonzero ratios of the untrimmed left and right sides were respectively \(3^{-2},3^{-11},3^{-29}\). Sixteen of the six-point determinants vanished and all of their sums were \(O\). For the full eight-point primitive fiber its independently computed \(I(T)/\log N=0.3853601772\ldots\). The sorted prime occupancies are \((4,4,0)\) at \(7,409\), \((4,2,2)\) at \(19,61,139,547,2053\), and \((3,3,2)\) at \(73,109,661\).
