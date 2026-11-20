# Equal marked fibres for unramified coverings

Let \(V,H\) be blocks of \(k_1,k_2\ge3\) consecutive integers in their respective affine coordinates. Write \(Y_1=\mathbb P^1\setminus(V\cup\{\infty\})\) and \(Y_2=\mathbb P^1\setminus(H\cup\{\infty\})\).

**Proposition.** Let \(U=\overline C\setminus E\) be a connected complex curve of finite type with two finite holomorphic unramified coverings \(f_i:U\to Y_i\). Suppose the inverse images on \(\overline C\) of the two distinguished punctures \(\infty\) are the same set \(I\). For each \(i\), suppose the ramification index of the compactified \(f_i\) has one value \(m_i\) throughout \(I\). Then the affine image of \((f_1,f_2)\) lies on a plane curve of degree at most two.

For an infinite sequence of ordinary rational integer pairs on a birational parameter curve, the hypotheses on \(I\) follow from integrality. The normalization has genus zero and one rational pole or two conjugate real quadratic poles. This last classification is for ordinary integral points over \(\mathbb Q\), with no finite primes inverted. A nonconstant rational function has a pole somewhere, so both coordinate functions then have these same poles. In the two-pole case Galois conjugation also equates the local orders for each coordinate. Thus the fixed-conic theorem excludes a solution of the ordered Erdős 931 from any pair of genuine unramified covers of the indicated punctured spheres with exactly matching marked preimages. [Alvanos, Bilu and Poulakis on integral points](https://arxiv.org/abs/0907.2097)

### A polynomial whose entire inverse image is a progression

Suppose \(L^{-1}(T)\) is a complete arithmetic progression in the complex plane and \(T\) consists of at least two distinct finite points. Then \(\deg L\le2\). By an affine change in the input assume the progression consists of consecutive integers. After dividing by the leading coefficient and subtracting a constant, the fibre polynomial at one target has only real roots and is monic. This normalization makes \(L\) real, and all the new target values are real.

Write \(d=\deg L\). Its \(d-1\) critical points are real by Rolle, counting multiplicities in one real-rooted fibre. A multiple critical point would have to be a root in every real-rooted fibre, because the derivative has a single simple zero in each open interval between successive distinct roots of a real-rooted polynomial. Two distinct fibres are disjoint, so all critical points are simple. There are \(d\) monotone branches, including the two unbounded ones. Every marked target is attained on every branch: its \(d\) real roots, counted with a critical endpoint once on each adjacent branch, must fill the \(d\) branches.

Select two consecutive values \(a<b\) in the sorted target set. On branch \(j\) the two preimages must occupy adjacent lattice sites \(i_j,i_j+1\), since every intervening grid point would take a target value strictly between \(a,b\). Their order alternates from branch to branch and \(i_j\) strictly increase. If \(d\ge3\) is odd, the first power sums on the two fibres differ by \(\pm\sum_{j=1}^{d}(-1)^j\ne0\). If \(d\ge4\) is even, the second power sums differ by \(\pm\sum_{j=1}^{d}(-1)^j(2i_j+1)\ne0\), as seen by grouping consecutive terms. The fibre polynomials differ only in the constant term, so Newton's identities give equality of both power sums when \(d\ge3\). This proves the lemma.

### A common quotient from the distinguished cusp

The universal cover of \(U\) is the hyperbolic upper half-plane \(\mathbb H\). Composing it with the covering maps to \(Y_i\) gives finite-area torsion-free groups \(\Gamma_U\subseteq\Gamma_i\subset\mathrm{PSL}_2(\mathbb R)\), with \(U=\mathbb H/\Gamma_U\) and \(Y_i=\mathbb H/\Gamma_i\). At each puncture, a canonical local coordinate \(q\) is defined up to a factor of modulus one. Explicitly, send a lift of the cusp to infinity, write the positive stabilizer translation as \(z\mapsto z+w\), and put \(q=\exp(2\pi i z/w)\). Covering a cusp with ramification \(m\) gives \(|q_{\rm target}|=|q_{\rm source}|^m\) exactly. This follows either from the index \(m\) between cusp stabilizers or from the uniquely normalized cusp coordinates. [Wolpert, *Cusps and the family hyperbolic metric*](https://math.umd.edu/~swolpert/preprints/Cusps.pdf)

For sufficiently small \(\delta>0\), take the target neighbourhood \(|q_i|<\delta^{m_i}\) of the distinguished cusp of each \(Y_i\). Its pullback to \(U\) is the union of \(|q_p|<\delta\) for \(p\in I\), the same union for the two maps. Pulling this set back to \(\mathbb H\) gives a common disjoint collection \(\mathcal B\) of open horoballs. The group \(\Gamma_i\) preserves \(\mathcal B\) and acts transitively on it, since its target neighbourhood is attached to one cusp.

The full orientation-preserving stabilizer \(G\) of \(\mathcal B\) is discrete. There are two balls with different ideal centres, since a cofinite hyperbolic surface group is non-elementary. An element sufficiently close to the identity fixes each of these balls: a chosen interior point remains in its ball and distinct balls are disjoint. An isometry fixing two such balls is the identity. Indeed upon moving their centres to zero and infinity it is a positive dilation, and preserving the height of the ball at infinity forces its dilation factor to be one. This proves discreteness. Each \(\Gamma_i\) has finite index in \(G\) by the hyperbolic area formula. Concretely, an embedded disk away from stabilizers in \(\mathbb H/G\) would have infinitely many disjoint lifts of identical positive area in the finite-area quotient \(\mathbb H/\Gamma_i\) if the index were infinite.

The quotient \(W=\mathbb H/G\) is therefore a finite-area hyperbolic orbifold. The \(Y_i\) cover it as orbifolds. Adjoining their cusps extends these maps to finite holomorphic maps of compact surfaces. Each \(\overline Y_i\) is a sphere, so \(\overline W\) is a sphere by Riemann–Hurwitz. By transitivity, the ideal centres of the packed balls form a single cusp of \(W\) whose preimage on each \(\overline Y_i\) consists exactly of its distinguished cusp. Use a target coordinate taking this cusp of \(W\) to infinity. Both quotient maps \(P_i:\overline Y_i\to\overline W\) are polynomials, since their only pole is infinity, and the two composites agree:
\[
P_1(f_1)=P_2(f_2).
\]
Let \(T\) be the set of all other cusps of \(W\). Since the preimages of cusps under an orbifold cover are precisely cusps, \(P_1^{-1}(T)=V\) and \(P_2^{-1}(T)=H\).

If \(|T|\ge2\), the polynomial lemma gives \(\deg P_1,\deg P_2\le2\), as desired. The set \(T\) cannot be empty since \(V\) is nonempty. Suppose \(T=\{a\}\). A hyperbolic finite-area genus-zero orbifold with exactly two cusps has an elliptic point \(b\): without an elliptic point its orbifold Euler characteristic would be zero. Write \(e\ge2\) for its stabilizer order. Both \(\Gamma_i\) are torsion-free, so every point over \(b\) has ramification exactly \(e\). Consequently \(P_i=b+A_i^e\) for polynomials \(A_i\) over \(\mathbb C\). The finite set \(T'=\{z:z^e=a-b\}\) has \(e\) distinct points, and the two inverse images under \(A_i\) are precisely \(V,H\). The lemma gives \(\deg A_i\le2\). The identity of composites implies
\[
A_1(f_1)=\zeta A_2(f_2)
\]
for some \(e\)-th root of unity \(\zeta\), because the meromorphic functions on \(U\) form a field. This is a plane equation of degree at most two and finishes the proof.

This addresses modular correspondences that are unramified outside their matching marked values, including covers defined on a common noncongruence surface. A rational map with additional critical values need not be a covering of the indicated punctured sphere.

### Equal-degree projections with interior ramification and two poles

Suppose an ordered integral family had a rational normalization with two real Galois-conjugate poles, and let both coordinate projections \(f,g\) have degree \(d=2m\). Both have order \(m\) at both poles. Put \(E=f^{-1}(V)=g^{-1}(H)\); exact equality follows from Siegel as above. Allow arbitrary interior ramification. Write \(L_1,L_2\) for the nonzero real limits of \(g/f\) at the two poles.

For each \(v\), draw a geometric point in \(f^{-1}(v)\) with probability its ramification index divided by \(d\); then read off \(g\) there. This gives a stochastic transition \(V\to H\). Use the analogous \(g\)-fibres for \(H\to V\). Every edge in one direction has positive probability in the reverse direction. On functions let \(A\) take a function of \(f\) to its average on \(g\)-fibres, and \(B\) the converse, so \(M=BA\) is the resulting stochastic operator on functions of \(V\).

For \(j\ge1\), the average \(A(X^j)\) extends to a polynomial in the \(g\)-coordinate of degree at most \(j\). Indeed the sum over a generic fibre is the field trace divided by \(d\), a rational function. It is regular above finite values: locally the branches permute, and all their values of \(f\) are bounded. At ramified fibres the continuous extension counts each point with its local multiplicity. At a large \(g\)-value there are \(m\) inverse branches near each of the two poles, and \(f/g\to L_i^{-1}\) there. Thus the coefficient of degree \(j\) is \(b_j=(L_1^{-j}+L_2^{-j})/2\). Likewise \(B\) sends \(X^j\) to a polynomial of degree at most \(j\) with leading coefficient \(a_j=(L_1^j+L_2^j)/2\).

Since both output blocks have at least three values, restrictions of \(1,X,X^2\) are independent on each block. On this three-dimensional subspace \(M\) is triangular with diagonal \(1,a_1b_1,a_2b_2\). Its eigenvalues have absolute value at most one because a stochastic operator contracts the supremum norm. But \(a_2b_2\ge1\) by Cauchy–Schwarz, with equality exactly when \(|L_1|=|L_2|\). For these pole ratios the degree-two diagonal entry is one. The stochastic operator is power bounded, so its eigenvalue one has no nontrivial Jordan block even on this invariant subspace. Thus a monic quadratic \(q\) is fixed by \(M\). To see this last conclusion directly, if \(a_1b_1\ne1\) the eigenvalue one has multiplicity two and its two eigenvectors cannot both have degrees at most one. If \(a_1b_1=1\), all three diagonal entries are one and the operator restricts to the identity.

Each finite connected component of the bipartite support graph has reciprocal positive transitions. Its \(V\)-vertices therefore form an irreducible class for \(M\). A fixed real function is constant on each class by the maximum principle. Accordingly \(q(f(t))=p(g(t))\) at every \(t\in E\), with \(p=Aq\) quadratic having leading coefficient \(1/L_1^2=1/L_2^2\). At each pole of \(f,g\) the leading pole of \(q(f)-p(g)\) cancels. Its total pole order is at most \(2d-2\). On the other hand, Riemann–Hurwitz for \(g\) gives at most \(d\) total finite ramification because its two poles already account for \(2(m-1)=d-2\) of the \(2d-2\) critical multiplicity. Thus \(|E|\ge |H|d-d\ge 2d\). The difference vanishes identically and the image is contained in a conic.

### Equal-degree polynomial projections

Let \(f,g\) be polynomials of common degree \(d\). On an unbounded ordered positive branch their leading-coefficient ratio \(a=\operatorname{lc}(g)/\operatorname{lc}(f)\) satisfies \(a\ge1\). The fibre average of \(g\) on \(f=v\) equals \(av+b\), since the average of \(g-af\), of degree below \(d\), is independent of the fibre by Newton's identities. The converse average has slope \(1/a\).

If \(f^{-1}(V)\subseteq g^{-1}(H)\), the range of the first average has span \(a(k_1-1)\le k_2-1\). Thus \(a=1,k_1=k_2\). Both extrema of the means are the respective endpoints of \(H\), so every point over either endpoint of \(V\) has the corresponding single endpoint value of \(g\). The polynomial \(g-af-b\) vanishes on the union of these two fibres, which has at least \(2d-(d-1)=d+1\) distinct points. Hence \(f,g\) are affinely dependent.

Otherwise the one-puncture bound gives \(f^{-1}(V)=g^{-1}(H)\cup\{t_0\}\), with \(v_0=f(t_0)\). If \(v_0\) is internal, the same endpoint argument still applies. If \(v_0\) is an endpoint, the \(k_1-1\) clean consecutive values give \(a(k_1-2)\le k_2-1\), and equality again forces affine dependence using the two extreme clean fibres. In particular \(k_1>k_2\) leaves no possible ordered infinite family. If \(k_1=k_2\) and \(a=1\), apply the converse trace on the completely clean marked \(g\)-fibres to force affine dependence. The remaining equal-degree one-pole case therefore requires \(k_1=k_2=k\), exactly one additional \(f\)-point at an endpoint, and \(1<a<(k-1)/(k-2)\).

## A cyclotomic construction ruled out in all degrees

Let \(D_m\) be the monic polynomial satisfying \(D_m(t+t^{-1})=t^m+t^{-m}\). Consider a norm-one real quadratic unit \(t\), an early coordinate \(f=A+a(t^m+t^{-m})\) with \(A,a\in\mathbb Q\), \(a\ne0\), and a later Laurent polynomial \(g(t)\) with real coefficients. Suppose every point of the common marked inverse set \(E=f^{-1}(V)=g^{-1}(H)\) is a root of unity. Assume \(g\) is rational-valued at infinitely many powers of the unit and its coefficients belong to the real quadratic field. Then the later coordinate either is a polynomial in the early coordinate or is a single harmonic \(B+b(t^n+t^{-n})\). The graph and two-harmonic results already exclude an ordered infinite family in both cases.

Write \(n\) for the common pole order of \(g\) at zero and infinity. The Laurent polynomial \(g(t)-g(1/t)\) vanishes on every point of \(E\), since \(g\) takes real values there. Riemann–Hurwitz for the degree-\(2n\) map \(g\), with ramification contribution \(2n-2\) already at the two poles, gives \(|E|\ge 2n(k_2-1)>2n\). Thus \(g(t)=g(1/t)\), so it is a polynomial \(R(z)\) in \(z=t+t^{-1}\). For the norm-one unit, infinitely many distinct \(z\)'s are rational, and so are their images. Interpolation gives \(R\in\mathbb Q[z]\).

The normalized early levels \((V-A)/a\) form an arithmetic progression of at least three members of \(\{-2,-1,0,1,2\}\). Indeed, every value \(\tau+\tau^{-1}\) with \(\tau=t^m\) is both rational and an algebraic integer of modulus at most two. Let \(S\) be the resulting set of phase values \(\tau\), and let \(b=|S|\). The allowable phases above \(2,-2,0,-1,1\) are respectively \(1,-1,\pm i\), the primitive third roots, and the primitive sixth roots. Thus \(|E|=bm\) and

\[
2n\le \frac{bm}{k_2-1}.
\]

For any marked later value \(h_0\), the monic polynomial \(P=(R-h_0)/\operatorname{lc}(R)\) has algebraic-integer roots and rational coefficients, hence integral coefficients. Applying this at \(h_0+1\), after choosing adjacent levels, gives \(q=|1/\operatorname{lc}(R)|\in\mathbb Z_{>0}\). The normalized marked levels of \(P\) span \(q(k_2-1)\). The complete fibres above the smallest and largest levels lie in \([-2,2]\). This gives \(n+1\) successively alternating points in that interval for the two levels. To see this even with multiple roots, all intermediate levels have \(n\) distinct real roots by Rolle and the monotone branch decomposition. The intervening extrema and the two outer branches each reach the appropriate boundary level.

The span is at most four. Subtract the midpoint of the two levels from \(P\) and compare with the monic \(D_n\), whose magnitude is at most two on \([-2,2]\). A larger span would force a polynomial of degree at most \(n-1\) to change sign at least \(n\) times. At span four the signs are weak. For alternating nodes \(z_0<\cdots<z_n\), the last divided difference of that polynomial is zero, and its terms have the same weak sign because the denominators \(\prod_{r\ne j}(z_j-z_r)\) alternate. All terms vanish. Hence at span four \(P\) is a translate of \(D_n\).

At span three we must have \(k_2=4\) and \(q=1\). Every eligible initial progression with at least four levels contains either the phases \(\tau^3=1\) or the phases \(\tau^3=-1\). Hence \(E\) contains an entire coset \(t^{3m}=\pm1\). Since \(2n\le 8m/3<3m\), Fourier orthogonality on that coset gives

\[
\operatorname{Var}\bigl(P(t+t^{-1})\bigr)
=2\sum_{j=1}^{n}a_j^2,
\qquad
P(t+t^{-1})=a_0+\sum_{j=1}^{n}a_j(t^j+t^{-j}).
\]

Here \(a_j\in\mathbb Z\) and \(a_n=1\). Values in an interval of length three have variance at most \(9/4\). Thus \(a_j=0\) for \(1\le j<n\) and \(P\) is again a translate of \(D_n\).

At span two we have \(k_2=3\) and \(q=1\). Put \(a_{-j}=a_j\). On each coset \(t^m=\tau\) the variance is at most one. Choose \(t_0^m=\tau\) with \(|t_0|=1\). The Fourier coefficient in residue class \(r\pmod m\) is

\[
t_0^r C_r(\tau),\qquad C_r(T)=\sum_{q:\,|r+qm|\le n}a_{r+qm}T^q.
\]

The squared magnitude is an integer, since \(C_r(\tau)\) is an algebraic integer in \(\mathbb Q\), \(\mathbb Q(i)\), or \(\mathbb Q(\sqrt{-3})\). For real-valued samples the coefficients at \(r\) and \(-r\) are conjugates. Every pair with \(r\not\equiv-r\pmod m\) must vanish by the variance bound. The only nonconstant self-conjugate class is \(r=m/2\) for even \(m\). Pairing positive and negative exponents shows that its Fourier coefficient is an integer combination of \(2\cos((j+1/2)\arg\tau)\). For \(\tau=1,-1,\pm i\), or a primitive sixth root, these belong respectively to \(2\mathbb Z,\{0\},\sqrt2\mathbb Z\), or \(\sqrt3\mathbb Z\). It too must vanish, except possibly above a primitive third root.

Each \(C_r\), \(r\ne0\), now vanishes on at least \(b-2\) distinct phases, while the difference of its extreme exponents is at most \(\lfloor 2n/m\rfloor\le\lfloor b/2\rfloor\). This forces \(C_r=0\) for \(b\ge5\). At \(b=4\) the unique eligible progression is \(\{-2,0,2\}\), which contains no primitive third phase, so all four phases give zeros and the same conclusion follows. The remaining frequencies are multiples of \(m\). Inversion symmetry gives \(P\in\mathbb Z[t^m+t^{-m}]=\mathbb Z[D_m(z)]\), as claimed.
