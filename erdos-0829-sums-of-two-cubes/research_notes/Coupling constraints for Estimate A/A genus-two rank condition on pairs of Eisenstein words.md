# A genus-two rank condition on pairs of Eisenstein words

Fix a positive cube-free \(d\). Let \(\mathcal P\) consist of \(M\) distinct positive primitive representations \(a^3+b^3=dq^3\), oriented by \(a\le b\). The denominators may all be equal. For each ordered pair of distinct representations there is a rational point on an auxiliary genus-two curve indexed just by \(d\) and the relative Eisenstein direction \(\gamma\).

**At most \(O(M)\) ordered pairs give torsion under the Abel–Jacobi map below, summed over all relative directions.** The constant is absolute. There is consequently a subset of size at least \(cM\), for an absolute \(c>0\), on which every ordered pair of distinct points gives infinite order. At certain primes of the cube-free core the two shared nonneutral Eisenstein letters are the two signs of a linear image of the auxiliary Jacobian. Their ternary span, over all realizations of a single rotation, has dimension at most its rational rank.

## The curve and the marked point

Use \(\omega^2+\omega+1=0\), \(F(P)=\omega(a+\omega b)\), and \(h(z)=-\operatorname{Tr}(z)\operatorname{Nm}(z)\). Thus \(h(F(P))=a^3+b^3\). Write \(\gamma=i+j\omega\) for a primitive representative of \([F(Q)/F(P)]\) modulo rational scalars, and put \(n=\operatorname{Nm}(\gamma)\) and \(t=\operatorname{Tr}(\gamma)\). Distinct oriented primitive pairs have \(j\ne0\).

On the projective line of directions \([z]\) in \(\mathbb Q(\omega)\), take the smooth projective model \(H_{d,\gamma}\) of
\[
 x^3=\frac{n\operatorname{Tr}(z)\operatorname{Tr}(\gamma z)}
                 {d^2\operatorname{Nm}(z)}.                                      \tag{1}
\]
The two simple zeros are rational and distinct, and the two simple poles are conjugate over \(\mathbb Q(\omega)\). The four branch points of this cyclic cubic cover give genus two by Riemann–Hurwitz. Denote the ramification point over \(\operatorname{Tr}(z)=0\) by \(B_0\) and use it as base point for the Abel–Jacobi map into \(J_{d,\gamma}\).

Take \(z=F(P)/q_P\) and \(F(Q)/q_Q=\lambda\gamma z\) with \(\lambda\in\mathbb Q^\times\). Then \(h(z)=d\), \(h(\gamma z)=d/\lambda^3\), so \(x=1/(\lambda\operatorname{Nm}(z))\) satisfies (1). At fixed \(\gamma\), the direction \([z]\) recovers the primitive anchor and \([\gamma z]\) recovers the target. In particular the number of realizations on the entire twist is at most \(C^{1+\operatorname{rank}J_{d,\gamma}(\mathbb Q)}\) by uniform Mordell–Lang for genus two. [Dimitrov, Gao and Habegger](https://annals.math.princeton.edu/2021/194-1/p04)

For an explicit hyperelliptic model write \(y\) for the \(\omega\)-coefficient of \(\gamma z/\bar z\). This element has norm \(n\) and trace \(d^2x^3/n-t\), by expansion of the two traces in (1). Thus
\[
                 3y^2=4n-(d^2x^3/n-t)^2.                          \tag{2}
\]
Conversely its trace and its \(\omega\)-coefficient determine the element and hence \([z]\). The constant on the right at \(x=0\) is \(3j^2\), and the leading coefficient is nonzero. The sextic is separable because its two roots in \(x^3\) are distinct and nonzero.

## A single exceptional correspondence for all twists

First, an absolute integer \(L\) annihilates the rational torsion of every \(J_{d,\gamma}\). For any smooth curve \(y^2=A x^6+B x^3+C\) with \(AC\ne0\), adjoining a sixth root of \(C/A\) and a square root of \(C\) gives, in degree at most 12, the model \(v^2=u^6+k u^3+1\). Its involution \((u,v)\mapsto(1/u,v/u^3)\) and the product of that involution with the hyperelliptic involution each have two fixed points and elliptic quotients (use their Jacobians). For the quotient maps \(f_1,f_2\), the sum of \(f_i^* f_{i*}\) on the Jacobian is multiplication by two, since the hyperelliptic involution acts by minus one. Merel gives a uniform exponent \(L_0\) annihilating elliptic torsion over all fields of degrees at most 12. Applying the two pushforwards to a rational torsion point gives \(L=2L_0\). [Merel's uniform boundedness theorem](https://doi.org/10.1007/s002220050059)

Now work geometrically, with \(j=1\) by rational rescaling and \(d=1\) by a geometric rescaling of \(x\). These changes preserve the marked branch point, the anchor direction and the torsion test. Over the parameter line of \(\gamma\), omitting the degenerate fibers, (1) gives a smooth family of curves with section \(B_0\). In its relative Jacobian take the inverse image of the \(L\)-torsion under the marked Abel–Jacobi map. This closed locus has finite fibers because the Abel–Jacobi map on each curve is injective and the \(L\)-torsion is finite. Its image in the surface of \(([\gamma],[z])\) has dimension at most one. The map
\[
              ([\gamma],[z])\longmapsto ([z],[\gamma z])
\]
is birational on the open set of nonzero norms, with inverse given by division. The image therefore lies in a fixed proper closed subset of the product of the two direction lines after taking its closure. All its degrees are absolute, regardless of \(d\), \(q\) and the number of rotated pairs.

A fixed nonzero bihomogeneous polynomial vanishes on this subset. On a grid of \(M\) distinct directions in each variable it has \(O(M)\) zeros. Indeed only boundedly many first coordinates can make it identically zero in the second variable, and every other first coordinate allows at most its degree in that variable. This proves the total bound for torsion edges. Apply it to every subset of vertices and join two vertices when either orientation gives torsion. Every induced subgraph has bounded average degree, so greedy coloring in reverse order of minimum-degree removal uses an absolute number of colors. A largest color class gives the asserted subset.

## Reading the common signs at the cube-free core

Let \(S=\{p:p\mid d,\ p\nmid6nj\}\), now using integral primitive \(i,j\). At \(p\in S\), multiplication by \(\gamma\) is invertible. Its only geometric eigenlines are the two norm-zero lines, since \(j\) is a unit. Both endpoint directions reduce to zeros of \(h\), by primitivity. If the first were the trace-zero line, its image could neither be a norm-zero line (those lines and their inverse images are preserved) nor the trace-zero line itself. Therefore \(p\) splits and the two endpoints reduce to the same norm-zero line. Choose an ordering \(+,-\) of these lines at each \(p\). These signs are exactly the two nonneutral letters, up to reversing that ordering.

Over \(\mathbb Q_p(\omega,\sqrt[3]{d})\) scaling \(x\) in (1) identifies the curve with \(H_{1,\gamma}\), which has good reduction: its four branch sections are disjoint modulo \(p\), and the cubic cover is tame. Indeed the trace-line determinant is a unit times \(j\) away from 3, and multiplication by \(\gamma\) preserves the two distinct norm lines and is invertible. The local ramification index is three since \(v_p(d)\) is one or two. Inertia acts on the untwisted model through a generator \(\sigma\) of the deck group. Consequently the reductions of rational Jacobian points belong to \(\ker(1-\sigma)\).

Write \(B_1\) for the other zero and \(B_+,B_-\) for the poles, on either the geometric generic or good special fiber. In the Jacobian put \(a=[B_1-B_0]\) and \(b=[B_+-B_-]\). These classes form a basis of \(\ker(1-\sigma)\) over \(\mathbb F_3\). To see this, triple differences are principal by functions from the line, and the divisor of \(x\) gives \(B_0+B_1-B_+-B_-\sim0\). These generate all relations among degree-zero branch divisors: a function with invariant divisor is a deck eigenfunction, hence is a rational function of the line times \(x^k\), \(0\le k<3\). The resulting branch subgroup has order nine. It exhausts the kernel since \(1+\sigma+\sigma^2=0\) by the genus-zero quotient, whence \((1-\sigma)^2=-3\sigma\) and \(\deg(1-\sigma)=9\).

If \(S\ne\varnothing\), the entire rational torsion subgroup is \(\langle a\rangle\). At any such \(p\), torsion specialization is injective over the above local extension since \(3<p-1\). For a rational torsion point \(T\), \((1-\sigma)T\) reduces to zero there, so vanishes globally. Complex conjugation fixes \(a\) and negates \(b\) in the characteristic-zero kernel, giving the assertion. [Katz, appendix on torsion specialization](https://collaborate.princeton.edu/en/publications/galois-properties-of-torsion-points-on-abelian-varieties/)

Reduce \(J_{d,\gamma}(\mathbb Q)\) at the primes of \(S\) as above, project to the \(b\)-coordinate and multiply by two. This homomorphism to \(\mathbb F_3^S\) kills rational torsion. For the marked point of an actual pair, its good-model reduction lies at \(B_+\) or \(B_-\), since there is only one point over the corresponding base direction. The branch relation gives \(2[B_\pm-B_0]=a\pm b\). The homomorphism therefore returns exactly the vector of common signs. In particular:

- One prime in \(S\) certifies infinite order for every realization of this rotation.
- All realized sign vectors belong to a linear subspace of dimension at most \(\operatorname{rank}J_{d,\gamma}(\mathbb Q)\). Rank one permits only one sign pattern up to simultaneous reversal.
- Any localization bound on this image applies directly to the common coordinates of surviving quadratic-graph and cubic or ninth-division words. With a rank bound \(r\), at most \(2^r\) distinct full sign patterns occur on \(S\), by projection to pivot coordinates.

For example \(20683=10^3+27^3=19^3+24^3\). The rotation from the first pair to the second is represented by \(25-21\omega\); \(13\) belongs to \(S\). This proves positive rational rank of that auxiliary Jacobian. Enumerating \(1\le a<b\le450\) with \(\gcd(a,b)=1\) gives 77 unordered equal-sum collisions. Integer cross multiplication verified (1) and (2) on all 77. In 36 collisions \(S\) was nonempty, with 42 eligible primes counted with multiplicity across collisions. At every one both endpoints reduced to norm-zero lines.

## What is still needed for Estimate A

At fixed \(N=dq^3\), form the candidate graph on the words surviving the quadratic graph and available cubic and ninth-division rows. Retain edges passing the existing spherical tests, and require positive auxiliary rational rank in both orientations. Actual representations contain a clique of size at least \(cP_d(q)\) in this graph. Thus a polylogarithmic clique bound would suffice even though genuine edges may be discarded. At qualifying core primes one can impose the sign-image restriction as well. The torsion argument bounds discarded actual edges for every \(N\); it gives no uniform bound for the clique of positive-rank rotations. For the denominator question, the same proof applies on choosing one witness for each occupied \(q\mid m\).
