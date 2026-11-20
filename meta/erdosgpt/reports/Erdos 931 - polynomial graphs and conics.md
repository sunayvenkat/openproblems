# Erdős problem 931 on polynomial graphs and affine conics

Fix integers \(k_1\ge k_2\ge3\). Put
\[
F(x)=\prod_{i=1}^{k_1}(x+i),\qquad
G(y)=\prod_{j=1}^{k_2}(y+j).
\]
Call a pair of integers with \(x\ge0\) admissible if
\[
y\ge x+k_1,\qquad \operatorname{rad}F(x)=\operatorname{rad}G(y).
\]
Here \(\operatorname{rad}(n)\) is the product of the distinct prime divisors of \(n\). Problem 931 asks whether there are finitely many admissible pairs for each choice of \(k_1,k_2\). [Bloom's formulation of problem 931](https://www.erdosproblems.com/latex/931) · [Erdős Problems AI, quantified statement and open standing](https://erdosproblems.ai/wiki/problems/diophantine_problems/E0931)

**Theorem.** Each fixed affine plane curve of degree at most two contains only finitely many admissible pairs. Each fixed graph \(y=P(x)\) or \(x=P(y)\), for any \(P\in\mathbb Q[X]\), also contains only finitely many. The result applies to each curve separately. Finiteness in the whole plane remains open.

The boundary \(x=0\) gives the fixed support of \(F(0)=k_1!\). The consecutive integers \(y+1,y+2\) then have all their prime factors in this fixed set. The \(S\)-unit equation for their difference has finitely many solutions, by Siegel on \(\mathbb P^1\setminus\{0,1,\infty\}\). Thus the remainder can take \(x\ge1\). [Alvanos, Bilu and Poulakis on integral points](https://arxiv.org/abs/0907.2097)

## 1. Which places of a curve can an admissible point approach?

Write \(V=\{-k_1,\ldots,-1\}\), \(H=\{-k_2,\ldots,-1\}\). On the smooth projective normalization \(\widetilde C\) of a geometrically irreducible curve defined over \(\mathbb Q\), regard its nonconstant coordinates \(x,y\) as morphisms to \(\mathbb P^1\). Let \(I\) be the union of their poles. Outside \(I\) put \(E=x^{-1}(V)\), \(D=y^{-1}(H)\), and take these as sets of distinct geometric points. If \(C\) has infinitely many admissible points, all but finitely many are smooth, hence lift to \(\widetilde C(\mathbb Q)\). We claim
\[
|I|+|E\mathbin{\triangle}D|\le 2. \tag{1}
\]

Pass to a number field \(K\) over which the finitely many marked points and their images are rational. Enlarge a finite set \(S\) of places to include the archimedean places, primes of bad reduction of the curve or the coordinate maps, and primes at which distinct marked points or distinct designated values coalesce. Such an \(S\) exists by spreading out the smooth projective curve, the two morphisms and the marked sections. In particular, at each \(T\in E\setminus D\) the finite value \(y(T)\) reduces outside \(H\) for every place outside \(S\). Include the analogous exclusions for \(x(T)\) at \(T\in D\setminus E\).

An admissible lift cannot reduce to a pole at \(\mathfrak p\notin S\) because its two coordinates are rational integers. Suppose it reduces to \(T\in E\setminus D\). Its \(x\)-coordinate then reduces to some \(v\in V\), so the rational prime \(p\) below \(\mathfrak p\) divides \(F(x)\). The equality of radicals gives \(p\mid G(y)\). Thus \(y\) reduces to a member of \(H\) at \(\mathfrak p\), contradicting the prescribed reduction of \(y(T)\). The same reasoning interchanging \(x,y\) excludes \(D\setminus E\). A prime at which both coordinates hit marked values is allowed. The argument excludes it only from reductions to the specified unmatched points on the normalization.

The lifts are consequently \(S\)-integral on the complement of \(I\cup(E\triangle D)\). By Siegel's theorem, a curve with at least three geometric points removed from its smooth projective completion has finitely many \(S\)-integral points. This proves (1). [Alvanos, Bilu and Poulakis, *Characterizing algebraic curves with infinitely many integral points*](https://arxiv.org/abs/0907.2097)

In the special case \(y=P(x)\), the same reduction is visible directly over \(\mathbb Q\). For each distinct irreducible factor \(A\) of \(F\) whose roots are absent from \(G(P(X))\), clear denominators in the second polynomial. The resultant of \(A\) with that polynomial is a fixed nonzero integer after integral scaling. A prime of \(A(x)\) at an admissible integer \(x\) divides that resultant, up to the finitely many denominator primes. Apply the same argument to every factor exclusive to \(G(P(X))\). Over a splitting field, outside finitely many additional primes, this excludes reductions to each unmatched root. Together with the pole at infinity two distinct unmatched roots would contradict Siegel. In particular, conjugate unmatched roots count separately in (1).

## 2. A polynomial cannot pull back a consecutive block to nearly another block

**Lemma.** Let \(V_0,H_0\) be finite intervals of consecutive integers, with \(|H_0|=h\ge3\). If \(P\in\mathbb Q[X]\) has degree \(d\ge2\), then \(W=P^{-1}(H_0)\), taken in \(\mathbb C\) without multiplicity, satisfies
\[
|V_0\mathbin{\triangle} W|\ge2.
\]

Suppose the difference has size at most one. A nonintegral member of \(W\) would be the only member of \(W\setminus V_0\), so Galois invariance makes it a rational number \(z\). Write \(b\) for its multiplicity in its fibre. The monic polynomials for different fibres differ only in their constant terms. Newton's identities therefore give identical power sums of orders \(1,\ldots,d-1\), with multiplicity, in each fibre. The other members of this fibre and every member of every other fibre are integers. Hence \(bz^{d-1}\) is an integer. If \(q\ge2\) is the reduced denominator, then \(q^{d-1}\mid b\), impossible for \(d\ge3\) since \(2^{d-1}>d\ge b\). When \(d=2\), it forces \(b=2\), making \(z\) the vertex. The vertex value must be at one end of \(H_0\) since the other fibres have real roots. The distances from \(z\) to preimages of the nearest two other levels have ratio \(\sqrt2\). These distances are nonzero rational numbers, a contradiction. Thus every member of \(W\) is integral.

Let \(r=hd-|W|\), the sum of each root's multiplicity minus one over these fibres. These multiplicities contribute \(r\) zeros of \(P'\), counted with multiplicity, so \(r\le d-1\). There are at least \(|W|-2\) pairs \(u,u+1\) in \(W\cap V_0\). If \(W\) is missing one point of \(V_0\), the remaining points form at most two runs. If \(W\) has one additional point, the whole of \(V_0\) remains. This also gives the bound under exact equality.

For each such pair the intermediate value theorem gives
\[
\Delta P(u)=P(u+1)-P(u)\in\{-1,0,1\}.
\]
A larger jump in either direction would cross an intermediate level of \(H_0\) at a nonintegral member of \(W\). Every zero difference gives by Rolle's theorem a critical point in \((u,u+1)\), away from \(W\). These intervals are disjoint. At most \(d-1-r\) differences are zero, so at least
\[
(hd-r-2)-(d-1-r)=(h-1)d-1\ge2d-1
\]
differences are \(1\) or \(-1\). Each of the two equations \(\Delta P=\pm1\) has at most \(d-1\) roots, since \(\Delta P\) has degree \(d-1\). This proves the lemma.

For \(y=P(x)\) of degree at least two, (1) and the lemma are incompatible. For \(x=P(y)\) of degree at least two, positive \(y\) sufficiently large gives either \(P(y)<0\) or \(P(y)>y\), which violates admissibility.

Consider a line with both coordinates nonconstant. If infinitely many admissible points lie on it then its slope and intercept are rational. Write \(y=ax+b\). The required positive unbounded branch gives \(a>0\). Equation (1) gives \(|V\triangle W|\le1\) for \(W=(H-b)/a\). Since \(|V|=k_1\ge k_2=|W|\), it follows that \(W\subseteq V\) and \(k_1-k_2\le1\). The common difference of the ordered elements of \(W\) is a positive integer. A difference of at least two would give span \(2(k_2-1)>k_1-1\), so \(a=1\). The only possibilities are \(b=0\) or \(b=1\), which violate \(y\ge x+k_1\). A horizontal line bounds \(x\). On a vertical line with \(x\) fixed, the prime support is fixed, so \(y+1\) and \(y+2\) are units outside a fixed finite set of primes. The \(S\)-unit equation with their difference equal to one has finitely many solutions, also by Siegel on \(\mathbb P^1\setminus\{0,1,\infty\}\).

## 3. Conics with two places at infinity

For a conic containing infinitely many admissible points it suffices to consider a smooth geometrically irreducible projective conic defined over \(\mathbb Q\). Indeed a reducible conic is a union of lines, and a line through two rational points is defined over \(\mathbb Q\). Any geometrically irreducible curve of degree two containing infinitely many rational points is itself defined over \(\mathbb Q\), as follows either by projective interpolation or by Bézout applied to its field conjugates. A smooth conic with a rational point has normalization \(\mathbb P^1\).

If either coordinate projection has degree one, the other coordinate is a rational function \(R(t)\in\mathbb Q(t)\) of the first. Write \(R=P+Q\) with \(P\in\mathbb Q[t]\) and \(Q\) proper. At an unbounded sequence of integral inputs with \(R(t)\) integral, a fixed integer multiple of \(Q(t)\) is integral and tends to zero. This forces \(Q=0\) since a nonzero rational function has only finitely many zeros. Section 2 covers the resulting polynomial graph in either orientation.

Assume both projections have degree two. If the line at infinity meets the conic in two distinct points, these must both be real. An unbounded real branch has a real limit point at infinity and complex conjugation preserves the two-point set. Both coordinates have simple poles at both points. Indeed the denominator in the projective expressions \(x=X/Z\), \(y=Y/Z\) has simple zeros there, and cancellation in either coordinate would lower its degree.

Use a real projective parameter \(u\) taking the two poles to \(0,\infty\). There are real constants with \(abcd\ne0\) such that
\[
x=A+au+b/u,\qquad y=B+cu+d/u.
\]
Equation (1) gives the exact equality \(E=D\). This is a finite nonempty subset of \(\mathbb C^\times\). The two fibre involutions \(u\mapsto b/(au)\) and \(u\mapsto d/(cu)\) preserve it, so their composition multiplies it by a root of unity. The multiplier \(bc/(ad)\) is real, hence is \(1\) or \(-1\). For \(bc=ad\) the two coordinate functions are affinely dependent. For \(bc=-ad\) they satisfy
\[
(x-A)^2-L(y-B)^2=4ab,\qquad L=(a/c)^2>0.
\]
The first involution fixes \(x\) and sends \(y\) to \(2B-y\). The second fixes \(y\) and sends \(x\) to \(2A-x\). The exact equality of the fibres implies \(2B-H=H\) and \(2A-V=V\). Thus \(A,B\) are their respective block midpoints. Moreover
\[
\{(v-A)^2:v\in V\}=L\{(h-B)^2:h\in H\}+4ab.
\]
The span of such a square set for \(k\) successive integers is \(R(k)=\lfloor(k-1)^2/4\rfloor\), strictly increasing for \(k\ge2\). The equality gives \(L=R(k_1)/R(k_2)\). With \(k_1=k_2\) the square sets are identical, whence \(L=1\) and \(4ab=0\), impossible. With \(k_1>k_2\) it gives \(L>1\). On an unbounded positive branch the conic equation gives \(x/y\to\sqrt L>1\), contrary to the required order.

## 4. Conics with one place at infinity

With both projections of degree two and a single place at infinity, the coordinates on the normalization are quadratic polynomials \(f(u),g(u)\). Their fibre involutions are reflections. If their centres agree the quadratics are affinely dependent. Otherwise normalize the parameter by an affine change to make these involutions \(R(u)=-u\) and \(S(u)=1-u\).

The sets \(E=f^{-1}(V)\), \(D=g^{-1}(H)\) are finite, nonempty, invariant under \(R,S\) respectively, and satisfy \(|E\triangle D|\le1\) by (1). If they are equal their common set is invariant under the nonzero translation \(S\circ R\), which is impossible. Up to interchanging the coordinates and renormalizing the two reflections, write \(D=E\cup\{z\}\). For any complex \(u\), invariance of the two indicator functions gives
\[
\mathbf1_E(u+1)-\mathbf1_E(u)
=\mathbf1_{\{-z\}}(u)-\mathbf1_{\{z-1\}}(u).
\]
The jumps are distinct, since otherwise the nonempty finite set \(E\) would be translation invariant. On each coset of \(\mathbb Z\) the left side sums to zero by finite support. The two jumps must therefore lie on the same coset. On every other coset the indicator is zero. On that one coset it rises once and falls once. Hence \(E\) is a full finite arithmetic progression with step one.

Translate the parameter so that \(E\) becomes a consecutive integer interval. The corresponding quadratic takes integer values on all of \(E\), and its entire inverse image of its designated output block equals \(E\). There are at least three distinct input points since the output block has at least three levels. Interpolating three of them shows that the translated quadratic has rational coefficients. This contradicts the lemma of Section 2. The same proof applies after the coordinate interchange because each output block has at least three levels.

This exhausts the possibilities for a fixed conic and proves the theorem. \(\square\)

## 5. A conditional reduction to higher-degree rational curves

Assume Vojta's conjecture with counting truncated at multiplicity one for rational points on \(X=\mathbb P^1\times\mathbb P^1\). Take the reduced divisor \(\mathcal D\) consisting of the vertical fibres at \(V\cup\{\infty\}\) and the horizontal fibres at \(H\cup\{\infty\}\). This divisor has simple normal crossings, and \(K_X+\mathcal D\) has bidegree \((k_1-1,k_2-1)\). Take \(S=\{\infty\}\) and the ample line bundle \(\mathcal O(1,1)\). For every \(\epsilon>0\) the conjecture then gives, outside a proper closed subset and finitely many further points,
\[
(k_1-1)\log x+(k_2-1)\log y
\le N^{(1)}_S(\mathcal D,(x,y))+\epsilon(\log x+\log y)+O(1)
\]
at positive integral \(x,y\). [Vojta, *Diophantine Approximation and Nevanlinna Theory*, Definition 22.4 and Conjecture 22.5(b), p. 189](https://math.berkeley.edu/~vojta/cime/cime.pdf#page=77)

For such points a finite prime contributes once exactly when it divides \(F(x)G(y)\), even when it divides both factors. Thus the counting function is \(\log\operatorname{rad}(F(x)G(y))+O(1)\). At an admissible point this equals \(\log\operatorname{rad} F(x)+O(1)\le k_1\log x+O(1)\), with constants allowed to depend on the fixed block sizes. Substituting gives
\[
(k_2-1-\epsilon)\log y\le(1+\epsilon)\log x+O(1).
\]
Since \(y\ge x\) and \(k_2\ge3\), any fixed \(0<\epsilon<1/2\) bounds \(y\) outside that proper closed subset.

Consequently the conjecture places all but finitely many admissible pairs on a finite union of curves. A curve carrying infinitely many such points must have genus zero by Siegel, and its poles and unmatched marked preimages must satisfy (1). Sections 2–4 exclude conics and polynomial graphs. Proving finiteness on the remaining higher-degree rational curves would complete this conditional route.
