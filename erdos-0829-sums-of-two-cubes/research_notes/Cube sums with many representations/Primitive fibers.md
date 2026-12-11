# Prime supports in a clustered cube multiplier

## How much of a common multiplier can distinct representations share?

### Takeaway

When at least one quarter of the cluster primes remain after the coordinate gcd is removed, each cofactor allocation has at most \(6j+1\) unordered positive representations. Here the cluster contains \(3k\) primes and the reduced denominator contains \(3j\). The bound holds for arbitrary residues of the offsets under the tame-cofactor hypothesis below. Above a fixed fraction \(1/4+\epsilon\), the bound is constant.

### Cited findings

- Take cube-free \(M>1\), \(M\ne2\), \(k,B\ge1\), and \(3k\) distinct primes \(p_i=t+c_i\nmid3M\) with integer \(0\le c_i\le B\). Put \(C=M^2+4M\), \(t>(6000kBC^4)^{12k}\) and \(N=M(\prod_i p_i)^3\). Remove the coordinate gcd of a positive representation and call the resulting coordinates \(u,v\). Let \(b\) be the part of \(u+v\) supported on the primes of \(M\). Every representation gives disjoint index sets \(I,J\) with \(|I|=j\), \(|J|=2j\), monic \(S=\prod_{i\in I}(X+c_i)\), \(R=\prod_{i\in J}(X+c_i)\), and \(u+v=b S(t)^3\). Its quadratic factor \(u^2-uv+v^2=(M/b)R(t)^3\). The other indices are exactly the primes in its gcd. For two rows at the same \(b\) the product of their polynomials \(V=R^3-\delta S^6\), where \(\delta=b^3/(4M)\), is a square over \(\mathbb Q[X]\). If a prime \(p>2k\) divides \(M\), every such polynomial is squarefree and all rows at that \(b\) share exactly the same \(V\) and \(j\). The positive rows satisfy \(0<\delta<1\). Cube-freeness and \(M\ne2\) ensure \(\delta\notin\mathbb Q^3\). These are the input theorems, including the quantitative square-lifting threshold. [Common polynomial and proof of the lifting estimate](../../notes/Tame%20critical%20values%20and%20clustered%20cube%20multipliers.md)

### Inferences

**Proposition.** Consider any collection satisfying this common-polynomial identity, with the same \(j>0\). If \(L\) counts its distinct rows and \(\rho=(6j-3)/8\), then

\[
 L\left(\frac{3j^2}{k}-\rho\right)\le 3j-\rho .
\]

In particular \(L\le 6j+1\) for \(4j\ge k\). For \(j/k\ge1/4+\epsilon\) it gives \(L\le 1/\epsilon\).

**Proof.** No root of any \(R_i\) can be a root of any \(S_l\). Otherwise at this rational root the common identity gives \(R_l^3=-\delta S_i^6\). The two values on the right and left are nonzero by the within-row disjointness, and the ratio would make \(\delta\) a rational cube. In particular all \(I\)-indices in the collection are disjoint from all \(J\)-indices.

For two distinct rows write \(S_i=S_0 A_i\), \(R_i=R_0 B_i\) with monic polynomial gcds \(S_0,R_0\), and put \(u_0=\deg S_0\), \(v_0=\deg R_0\). Their identity gives

\[
 R_0^3(B_1^3-B_2^3)=\delta S_0^6(A_1^6-A_2^6).
\]

At each root of \(S_0\) the \(B_i\) are nonzero rationals, so their equal cubes imply \(B_1=B_2\) there. The factor \(B_1^2+B_1B_2+B_2^2\) is nonzero there. Hence \(S_0^6\mid B_1-B_2\). At each root of \(R_0\) the \(A_i\) are nonzero and their squares have equal cubes. The same argument applied to their squares gives \(R_0^3\mid A_1^2-A_2^2\). The differences are nonzero, since equality in either comparison, monicity and the identity would give identical rows. Their leading terms cancel. Consequently

\[
 6u_0+v_0\le2j-1,\qquad 2u_0+3v_0\le2j-1 .
\]

Adding the first inequality to five copies of the second yields \(u_0+v_0\le\rho\). Each combined index set \(I_i\cup J_i\) has size \(3j\), and by the cross-disjointness its intersection with another has exactly \(u_0+v_0\) elements. With \(n_s\) the multiplicity of index \(s\), Cauchy–Schwarz and double counting give

\[
 \frac{(3Lj)^2}{3k}\le \sum_s n_s^2\le3Lj+L(L-1)\rho.
\]

This proves the proposition. When \(4j\ge k\) the coefficient on the left after dividing by \(L\) is at least \(3/8\). In the stronger density range it is at least \(3j\epsilon+3/8\). For \(j=0\) the constant polynomials describe just the scaled base row. The polynomial row recovers \(u+v\), the gcd and finally the unordered original pair.

### Gaps

For \(j/k<1/4\) the intersection estimate alone can have a nonpositive coefficient. It bounds neither every clustered input by a fixed logarithmic power nor the unrestricted Erdős problem. The original target is a bound uniform over every positive integer. [Problem statement](https://www.erdosproblems.com/829)

## When do the auxiliary twists force uniqueness?

### Takeaway

A genuine collision in this common polynomial forces signed nonzero rational cube sums at both \(4M\) and \((4M)^2\), independent of the prime-offset residues. There is a stronger necessary condition involving a difference of two sixth powers at the first twist. With exactly three active primes the count per allocation is at most one, even without a tame prime.

### Cited findings

- The earlier uniqueness theorem used pairwise distinct offsets modulo a tame prime of the cofactor. Its other uniform conclusion for arbitrary residues and every gcd assumed uniformity of rational points on genus-four curves. [Theorems 2 and Corollaries 2a–2b](../../notes/Tame%20critical%20values%20and%20clustered%20cube%20multipliers.md)

### Inferences

**Auxiliary cube sums.** Two common-\(V\) rows must differ in both \(I\) and \(J\). At a root \(a\) of \(R_1\) absent from \(R_2\), the \(S_i(a)\) and \(R_2(a)\) are nonzero by cross-disjointness. The identity gives

\[
 S_2(a)^6-S_1(a)^6=4M\big(R_2(a)/b\big)^3 .
\]

Dividing by \((R_2(a)/b)^3\) gives the claimed signed representation of \(4M\). At a root of \(S_1\) absent from \(S_2\), all \(R_i\) and \(S_2\) have nonzero values. There \((R_2/S_2^2)^3-(R_1/S_2^2)^3=\delta\). Scaling both summands by \(4M/b\) gives the one at \((4M)^2\). Thus the absence of either signed nonzero rational cube sum gives \(L\le1\). The same holds if the displayed difference-of-sixth-powers equation has no nonzero rational solution. There are at most \(2^{\omega(M)}\) cofactor allocations by the existing factorization argument.

**One sum prime.** Restrict to rows at one \(b\) with \(j=0\) or \(1\). For \(j=1\), the derivative of \(R/S^2\) has numerator \(R'S-2RS'\) of degree at most one. It is nonzero as a polynomial since \(R/S^2\) is nonconstant. Thus every finite critical point away from its pole is rational when it exists. A repeated root of \(R^3-\delta S^6\) would supply such a point at which the cube of a rational value equals \(\delta\), which is impossible. The earlier square-product lemma therefore gives the common polynomial for any two \(j=1\) rows with no tame-prime assumption, and excludes simultaneous \(j=0\) and \(j=1\) rows.

Suppose two \(j=1\) rows differ. By translating and scaling \(X\) over \(\mathbb Q\) and dividing both \(S_i\) and both \(R_i\) by the first and second powers of the common scale respectively, arrange \(S_1=X+1\), \(S_2=X-1\) with both \(R_i\) still monic quadratics. Their cube difference has degree five and its only real zero is \(0\). Comparing leading coefficients and the zero gives \(R_1-R_2=4\delta X\). Writing \(H=(R_1+R_2)/2\) and expanding yields

\[
 H^2+\tfrac43\delta^2 X^2=X^4+\tfrac{10}3 X^2+1 .
\]

The cubic term forces \(H=X^2+h\) and the constant term gives \(h=\pm1\). The quadratic coefficient gives \(\delta^2=1\) or \(4\). Both contradict \(0<\delta<1\). This proves that at each \(b\) at most one row has \(j\le1\).

### Gaps

If both auxiliary twists admit the indicated representations, the root evaluations alone do not test whether a polynomial collision actually occurs. The preceding genus-four condition is only necessary.

## What remains without a density or rank condition?

### Takeaway

Factoring the common polynomial counts all rows by a weighted three-letter code. It bounds even the sparse case by \(\exp((0.106463+o(1))k)\) per allocation as \(k\to\infty\), uniformly in the permitted cofactor, offsets and center.

### Cited findings

- A code on \(h\) ternary letters with arbitrary positive coordinate weights, total weight \(W\), and minimum weighted distance at least \(W/3\) satisfies \(|\mathcal C|\ll_\epsilon\exp((c+\epsilon)h)\) for \(c=H(1/9)+(\log2)/9=0.4258484492\ldots\), with \(H(x)=-x\log x-(1-x)\log(1-x)\). A radial trial vector in the Hamming-ball adjacency recurrence proves the bound uniformly in the weights. [Weighted Fourier proof](../../notes/weighted-ternary-code.md) · [Chailloux and Debris-Alazard on the first linear-programming bound](https://arxiv.org/abs/2405.07666)

### Inferences

Let \(F\) range over the monic irreducible factors of the common squarefree \(V\). In the residue field \(L_F=\mathbb Q[X]/(F)\), each ratio \(R_i/S_i^2\) exists and is a cube root of \(\delta\). A factor allowing multiple choices contains both a primitive cube root of unity and a cube root of the positive rational noncube \(\delta\). The resulting splitting field has degree six since its real cubic subfield has degree three and the added quadratic field is imaginary. Each such factor thus has degree at least six. Write \(h\) for the number of factors allowing multiple choices, so \(h\le j\).

For two distinct rows, the nonzero polynomial \(R_1S_2^2-R_2S_1^2\) has degree at most \(4j-1\), by monicity. Nonvanishing follows from coprimality of each fraction and uniqueness of its monic numerator and denominator. The factors where both choices agree divide this polynomial. As \(V\) is squarefree of degree \(6j\), the sum of the degrees of factors where the choices differ is at least \(2j+1\). Giving each of the \(h\) variable choices its degree as weight therefore yields the code above, with \(W\le6j\). Even a direct count gives \(L\le3^{\lceil2h/3\rceil}\) by fixing the heaviest \(\lceil2h/3\rceil\) choices, leaving total free weight at most \(W/3\le2j\). For \(h=0\) there is only one row.

Apply the quoted bound to obtain \(L\ll_\epsilon\exp((c+\epsilon)j)\). When \(j<k/4\) this is at most \(\exp((c/4+o(1))k)\). For \(j\ge k/4\), the first proposition gives \(O(k)\). As all rows at one \(b\) have a single \(j\), summing over the allocations yields \(2^{\omega(M)}\exp((c/4+o(1))k)\) for the **entire unordered positive count** at the tame clustered input. This conclusion makes no assertion about the best constant for arbitrary integers.

### Gaps

The factor-degree code still permits an exponential count on sparse supports. A first-order improvement of the previously recorded \(0.312418\) coefficient for unrestricted inputs does not follow from these estimates. Literature priority for these specific polynomial-support inequalities has not been established.
