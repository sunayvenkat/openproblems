# A conditional bound from one place

## Which established conjecture suffices?

### Takeaway

Lang’s weak logarithmic-error conjecture for the fixed Fermat elliptic curve over fields of degree at most three gives a full conditional affirmative answer. A direct real-circle argument identifies a smaller sufficient hypothesis and removes the degree factor in the associated rank inequality. Bounded twist ranks and the qualitative connection with Pasten already appear in the earlier project.

### Cited Findings

- Pasten's Conjecture 2.3 allows the additive constant in the logarithmic-error estimate to depend on the point's residue field. His Theorem 3.3 deduces a uniform rank bound in bounded-degree extensions from this conjecture for one fixed elliptic curve with the origin as divisor. [Pasten, §§2–3](https://arxiv.org/html/1805.11205v2#S3)
- The Fermat cubic has origin the flex \(O=[1:-1:0]\). The projective diagonal curve \(x^3+y^3=d\) becomes isomorphic to \(E:x^3+y^3=1\) by division of both affine coordinates by \(\sqrt[3]d\). The classical height-height comparison for these twists and cube representations is treated by Silverman. [Taxicabs and sums of two cubes](https://doi.org/10.1080/00029890.1993.11990409)

### Inferences

Let \(n=dm^3\) with \(d>0\) cube-free, \(E_d:x^3+y^3=d\), \(K_d=\mathbb Q(\sqrt[3]d)\), and \(r_d=\operatorname{rank}E_d(\mathbb Q)\). An ordered representation \((a,b)\) gives the point \(P=(a/\sqrt[3]n,b/\sqrt[3]n)\) in the image \(G_d\) of \(E_d(\mathbb Q)\) in \(E(K_d)\). The coordinate \(u=X/Z\) on the fixed plane cubic has pole divisor a hyperplane section, linearly equivalent to \(3O\). Thus \(h(u)=3\hat h(P)+O_E(1)\), and \(3h(u)=h(a^3/n)\le\log n\). In particular all represented points satisfy \(\hat h(P)\le(\log n)/9+O_E(1)\). Northcott on the fixed curve in degree at most three gives an absolute positive lower bound for \(\hat h\) on nontorsion points and an absolute bound on the torsion count. Balls of a fixed positive radius about distinct elements of \(G_d/G_{d,\rm tors}\) are disjoint in its canonical height norm. Comparison with a Euclidean ball of radius \(O(\sqrt{1+\log n})\) therefore gives

\[
 R(n)\le T_E\left(1+c_E\sqrt{1+\log n}\right)^{r_d}.
\]

Every constant here is independent of \(d,m,r_d\). This proves the full assertion if \(r_d\le R_*\) uniformly, with exponent \(R_*/2\), also accounting for axes. The project's more intricate common-denominator argument gives smaller exponents at fixed rank.

Use the distance \(\delta(Q,O)\) on \(E(\mathbb C)\) induced from a flat metric, normalized along the real circle. Multiplication by a cube root of unity on both affine coordinates fixes \(O\) and acts by an isometry. All archimedean conjugates of any \(Q\in G_d\) are thus equidistant from \(O\). The absolute archimedean proximity to \(O\) equals \(\log^+(1/\delta(Q,O))+O_E(1)\), where the error is uniform and the normalized place weights sum to one.

For positive rank define

\[
 L_{\infty,d}=\liminf_{H\to\infty}\frac{\max\{\log^+(1/\delta(Q,O)):Q\in G_d,\ 0<\hat h(Q)\le H\}}{\log H}.
\]

Set it to zero in rank zero. Take \(r_d\) independent points. The \((J+1)^{r_d}\) group sums with coefficients in \(\{0,\ldots,J\}\) are distinct on the real elliptic circle. Two cyclic neighbors have distance at most \(C(J+1)^{-r_d}\). Their difference is nontorsion and has height at most \(c_d J^2\) by the quadratic height pairing. Taking \(J=\lfloor\sqrt{H/c_d}\rfloor\) proves \(L_{\infty,d}\ge r_d/2\). Pasten's conjecture with the archimedean place, divisor \(O\), the height of an ample line bundle and degree bound three implies \(L_{\infty,d}\le C\) with uniform leading constant. For fixed \(d\) the weak conjecture's residue-field intercept is bounded over the finitely many subfields of \(K_d\). Its finitely many exceptional points do not affect this limit. Thus a weaker, sparse-cutoff estimate \(\sup_d L_{\infty,d}\le C\) would suffice for the pointwise bound \(R(n)\ll_C(1+\log n)^C\).

### Gaps

Uniform control of this exponent across all cube-free cores remains an unproved hypothesis. The implication forces bounded ranks in this family. A local estimate of size \(\epsilon\hat h(P)\), as in the usual Vojta inequality, gives no finite bound for this logarithmic quotient.

## What does the corresponding criterion at one finite prime detect?

### Takeaway

A fixed rational prime detects the rank obstruction as well. Its sparse-cutoff approximation exponent is exactly one half of the rank through rank two, unconditionally. The proof uses the determinant of two successive, independent shortest vectors.

### Cited Findings

- The formal logarithm identifies a sufficiently deep open subgroup of an elliptic curve over \(\mathbb Q_p\) with an open additive subgroup of \(\mathbb Q_p\). [Silverman, The Arithmetic of Elliptic Curves, Chs. IV and VII](https://www.math.ens.psl.eu/~obenoist/refs/Silverman.pdf)
- The analogous one-variable uniform rational approximation exponent for an irrational \(p\)-adic number is discussed in the Diophantine-approximation literature. [Bugeaud, classical and uniform exponents of multiplicative p-adic approximation](https://arxiv.org/abs/2105.11779)

### Inferences

Fix \(p=5\), for example, and, for each \(d\), use the Weierstrass curve \(Y^2=X^3-432d^2\) for \(E_d\). Let \(U_d\subset E_d(\mathbb Q_p)\) be an open subgroup on which the formal logarithm \(\ell_d\) gives an isomorphism onto an additive ball contained in \(p\mathbb Z_p\). Put \(\Gamma_d=E_d(\mathbb Q)\cap U_d\). This is free of rank \(r_d\) and has finite index in the rational group. For \(r_d>0\) set

\[
 L_{p,d}=\liminf_{H\to\infty}\frac{\max_{P\in\Gamma_d,\ 0<\hat h(P)\le H}v_p(\ell_d(P))\log p}{\log H}.
\]

It equals zero by convention in rank zero. Changing the invariant differential rescales \(\ell_d\) by a constant and changes its valuations by an additive constant. Changing the open subgroup leaves sufficiently deep local points unaffected.

For a basis \(G_1,\ldots,G_r\) of \(\Gamma_d\), rescale the logarithm by a power of \(p\) so that \(\alpha_i=\ell_d(G_i)\) belong to \(\mathbb Z_p\) and one is a unit. The coefficients are independent over \(\mathbb Q\) by injectivity of the formal logarithm. Pigeonholing \(\alpha\cdot v\bmod p^k\) for \(v\in\{0,\ldots,J\}^r\) and \(p^k<(J+1)^r\) gives a nonzero difference with height at most \(c_dJ^2\) and valuation at least \(k\). Thus \(L_{p,d}\ge r_d/2\) for all cores. A uniform finite bound at this one prime suffices for the full Erdős assertion by the preceding packing argument.

If \(r=1\), \(v_p(\ell_d(jG))=v_p(j)+O_d(1)\) and \(\hat h(jG)=j^2\hat h(G)\), giving \(L_{p,d}=1/2\). If \(r=2\), define \(\Lambda_k=\{v\in\mathbb Z^2:\alpha\cdot v\equiv0\bmod p^k\}\). This lattice has index \(p^k\). Let \(u_k\) be a nonzero shortest vector in its Euclidean norm. Minkowski gives \(\|u_k\|\ll p^{k/2}\). On any fixed rational line with primitive generator \(v\), the length of its shortest vector in \(\Lambda_k\) equals \(p^{\max(0,k-v_p(\alpha\cdot v))}\|v\|\), eventually too large to be shortest. Hence infinitely often \(u_k,u_{k+1}\) are independent. At those indices both belong to \(\Lambda_k\), and \(pu_k\in\Lambda_{k+1}\), giving

\[
p^k\le |\det(u_k,u_{k+1})|\le \|u_k\|\|u_{k+1}\|\le p\|u_k\|^2.
\]

Choose \(a_d>0\) so that \(\hat h(v_1G_1+v_2G_2)\ge a_d\|v\|^2\). The cutoff \(H_k=a_d\|u_k\|^2/2\) tends to infinity with \(\log H_k=k\log p+O_d(1)\) along the switches. Every nonzero point below it has normalized log valuation strictly below \(k\). This gives \(L_{p,d}\le1\), proving equality in rank two. In particular \(L_{p,d}\le1\) characterizes twists of rank at most two. This conclusion is a specialization of ordinary uniform rational \(p\)-adic approximation in two coefficients.

### Gaps

Two independent vectors in a higher-rank congruence lattice need not have a two-dimensional minor divisible by its entire index. The shortest-vector switch only supplies the upper bound in rank two. No uniform upper bound on \(L_{p,d}\) in growing rank follows.

## Do distributional results or the cube-sum lower bound settle the remaining case?

### Takeaway

Known statistics control the proportion of high ranks. They permit isolated cores of arbitrarily high rank. The known lower bound from a fixed elliptic curve is compatible with a universal logarithmic exponent.

### Cited Findings

- Stewart proved the lower exponent \(11/13\) infinitely often using a high-rank cubic twist. [Cubic Thue equations with many solutions](https://doi.org/10.1093/imrn/rnn040)
- Alpöge, Bhargava and Shnidman obtained average 2-Selmer size three on cubic twists, and Koymans and Smith determined a 3-Selmer rank distribution. [Alpöge, Bhargava and Shnidman](https://arxiv.org/abs/2210.10730) [Koymans and Smith](https://arxiv.org/abs/2405.09311)
- Schmidt's integral-point conjecture gives \(O_\epsilon(H^\epsilon)\) in the ordinary multiplicative coefficient height, which here grows as a power of \(n\). [Poulakis on Schmidt’s conjecture](https://www.cambridge.org/core/journals/bulletin-of-the-australian-mathematical-society/article/note-on-schmidts-conjecture/BCD6DB22F511E14569862D71EED61483)

### Inferences

The project's note `geometry.md` already incorporates these Selmer statistics in an all-multipliers result outside an exceptional set of cube-free cores. A counterexample to Erdős 829 would force ranks unbounded even within this one cubic-twist family. It would also force the one-place approximation exponents above to be unbounded at every prescribed rational prime as well as at the real place.

### Gaps

This gives no converse to the last two obstructions. In particular, the existence of large ranks would by itself yield only the fixed-curve lower exponent \(r/(r+2)\) by taking a box of independent points and clearing all their denominators.
