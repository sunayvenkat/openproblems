# Integral curves on the surface of two four-term square products

## The question and its geometric reduction

### Takeaway

Put \(B(x)=x(x+1)(x+2)(x+3)\). On the surface
\[
 \mathcal S:\quad z^2=B(n)B(m)
\]
every fixed algebraic curve contains only finitely many integral triples with \(1\le n<m\). In particular, if infinitely many pairs with \(n+4\le m\) exist, they are Zariski dense in \(\mathcal S\).

### Cited findings

- Luca and Walsh explicitly investigate two blocks of length four. Their theorem gives at most two positive block indices for all sufficiently large squarefree kernels, and at most three for the remaining kernels. Their conjecture singles out \(d=39270\) as the only kernel with indices 1 and 2 both represented. They identify the outstanding possibility that infinitely many kernels admit both an even and an odd index. [Luca and Walsh, 2007, pp. 281–283](https://web.math.pmf.unizg.hr/glasnik/42.2/42%282%29-03.pdf#page=2)
- Bennett and Van Luijk also identify this precise two-block case as one in which finiteness appears likely. Their construction with more blocks illustrates why nondensity alone cannot establish finiteness without examining the curves. [Bennett and Van Luijk, pp. 1 and 5](https://personal.math.ubc.ca/~bennett/BeVL-Oct18-2011b.pdf)
- For an affine curve over \(\mathbb Q\) with infinitely many integral points, the smooth projective normalization has genus zero. Its points at infinity consist of one rational point or two real quadratic conjugates. Here integrality means ordinary rational integers. [Alvanos, Bilu, and Poulakis, Theorem 1.1](https://arxiv.org/pdf/0907.2097#page=2)

### Inferences

If a curve contains infinitely many rational integral points, a geometrically irreducible component containing infinitely many of them is defined over \(\mathbb Q\), since two different conjugate components have finite intersection. Constant \(n\) or \(m\) contributes at most finitely many positive triples by Siegel applied to the corresponding quartic elliptic twist. Thus one can take both coordinates nonconstant. The points at infinity of the resulting normalized curve form a single absolute Galois orbit.

### Gaps

The curve theorem below does not prove that the integral points on the entire surface are nondense. It cannot by itself bound the number of pairs or identify every pair.

## Classification of all curves that could support infinitely many integral pairs

### Takeaway

The two block products give two functions of norm one on the same double cover. Their divisors at infinity generate a group of rank one. A ramification count reduces the two coordinates to equal or doubled Pell traces. Equal traces give the diagonal and the doubling equation has genus one.

### Cited findings

- The identity \(B(n)=(n^2+3n+1)^2-1\) is the shifted form of the quartic used by Luca and Walsh. The genus-zero restriction and the arithmetic condition on the points at infinity apply to the normalization even if the given affine model is singular. [Luca and Walsh, p. 282](https://web.math.pmf.unizg.hr/glasnik/42.2/42%282%29-03.pdf#page=2) · [Alvanos, Bilu, and Poulakis, §1](https://arxiv.org/pdf/0907.2097#page=2)

### Inferences

**Proof.** Suppose \(C\) is the smooth projective normalization of an irreducible curve on \(\mathcal S\) containing infinitely many such integral triples. Write \(S\) for its points at infinity and \(s=|S|\), so \(s=1\) or \(2\) and \(S\) is one Galois orbit. Set \(K=\mathbb Q(C)\),
\[
 X=n^2+3n+1,\qquad Y=m^2+3m+1,\qquad L=K(U),\qquad U^2=X^2-1.
\]
The double cover with function field \(L\) is geometrically integral. Indeed, if \(B(n)\) were a square over \(\overline{\mathbb Q}(C)\), the resulting pair \((n,\sqrt{B(n)})\) would give a nonconstant map from a genus-zero curve to the smooth projective genus-one curve \(u^2=B(x)\). Riemann–Hurwitz rules this out.

In \(L\) let \(V=z/U\). Then \(V^2=Y^2-1\), and the nontrivial involution over \(K\) negates both \(U\) and \(V\). The functions \(e=X+U\) and \(f=Y+V\) have norm one. Both are units outside the inverse image of \(S\), because \(X,U,Y,V\) have no poles there and the inverses are \(X-U\) and \(Y-V\). For \(V\) this regularity follows directly from \(V^2=Y^2-1\), including at zeros of \(U\).

There are at most two Galois orbits over \(S\): every point above any base point is Galois-conjugate to a point of a chosen fiber, and that fiber has at most two geometric points. Consequently the group of rational degree-zero divisors supported there has rank at most one. The divisors of \(e,f\) generate a rank-one group, since \(X,Y\) are nonconstant. Choose a product \(g=e^u f^v\) whose divisor generates that group. A norm-one function that has trivial divisor is \(1\) or \(-1\), because \(L\) is geometrically integral, its constant field is \(\mathbb Q\), and the involution fixes its constants. It follows that \(e=\pm g^{j}\), \(f=\pm g^{h}\) for nonzero integers \(j,h\).

Write \(w=(g+g^{-1})/2\in K\). It is nonconstant and its poles lie in \(S\). Passing to traces gives
\[
 X=\epsilon T_a(w),\qquad Y=\eta T_b(w),
 \qquad a=|j|,\quad b=|h|,\quad\epsilon,\eta\in\{1,-1\},
\]
where \(T_r\) is the Chebyshev polynomial. The identities
\[
 (2n+3)^2=4X+5,\qquad (2m+3)^2=4Y+5
\]
now constrain \(a,b\). The polynomial \(4\epsilon T_a(t)+5\) has \(a\) simple roots, since all finite critical values of \(T_a\) lie in \(\{1,-1\}\). For each of these values all fiber multiplicities of \(w\) are even. Each such fiber accounts for at least \(d/2\) ramification, where \(d=\deg w\). The fiber over infinity contributes at least \(d-s\). Since \(C\) has genus zero, Riemann–Hurwitz gives
\[
 \frac{ad}{2}+d-s\le 2d-2.
\]
Hence \(a\le2\), with \(a=1\) if \(s=1\). The same holds for \(b\).

If \(a=b\), then \(X=\pm Y\). At positive points \(X,Y\) are positive, and equality gives \(n=m\) because \(x^2+3x+1\) is strictly increasing for \(x\ge1\). Otherwise interchange coordinates so that \(a=1,b=2\). Infinitely many positive points require \(Y=2X^2-1\). Write \(A=2n+3\) and \(B'=2m+3\). Then
\[
 2(B')^2=A^4-10A^2+27 .
\]
The quartic on the right has no repeated root: a common root with its derivative would satisfy \(A=0\) or \(A^2=5\), giving respectively \(27\) and \(2\) for the right-hand side. Hence its smooth projective model has genus one. The nonconstant functions \(A,B'\) on \(C\) would define a map from a genus-zero curve to this genus-one curve, again impossible. This finishes the proof.

The argument also rules out every positive nondiagonal polynomial parametrization. In the one-pole polynomial case the divisor argument works over \(\mathbb C\) directly and gives \(a=b=1\). Over \(\mathbb C[t]\) the opposite signs would make two nonconstant polynomial squares sum to 10, which is impossible by factorization. Thus polynomial solutions have \(m=n\) or \(m=-n-3\).

### Gaps

The restriction to a single Galois orbit at infinity is required by the arithmetic proof. Two split rational poles on a curve over \(\mathbb Q\) already give finiteness of ordinary integral points by the cited theorem. Over other rings of \(S\)-integers the two-pole condition needs separate treatment.

## Conditional finiteness and relation to prior work

### Takeaway

The Lang–Vojta conjecture would imply that there are only finitely many positive disjoint pairs. The unconditional curve theorem removes the possible exceptional curves from that implication. The conditional conclusion gives no effective search bound.

### Cited findings

- The product of two elliptic curves modulo simultaneous negation has a Kummer K3 surface as its resolution. The model obtained from two degree-two elliptic covers has the familiar grid of singular points. [Kuwata and Shioda, §1](https://arxiv.org/pdf/math/0609473#page=2)
- For a smooth projective pair of log general type, Lang–Vojta predicts that the integral points of the open complement lie in a proper closed set. [Ascher and Turchet, Conjecture 5.2](https://web.math.princeton.edu/~kascher/Montreal_notes.pdf)

### Inferences

Compactify \(\mathcal S\) as the double cover of \(\mathbb P^1\times\mathbb P^1\) branched over the four vertical and four horizontal lines indexed by \(0,-1,-2,-3\). Its sixteen singularities are ordinary double points at the finite intersections of these lines. The double-cover canonical formula gives trivial canonical class since \(K_{\mathbb P^1\times\mathbb P^1}\) has class \((-2,-2)\) and half the branch divisor has class \((2,2)\). Resolving the ordinary double points is crepant. Equivalently this is the Kummer resolution of \(E\times E\) for \(E:u^2=B(x)\), with any branch point used as origin.

The divisor at infinity \(D\) is the pullback of the union of the two coordinate lines at infinity. It has simple normal crossings because the two infinity lines meet at an unbranched point and are individually transverse to the finite branch lines. Its class on the resolution is the pullback of \((1,1)\). It is nef with self-intersection \(4\) and hence big. The smooth resolved pair is therefore of log general type. After excluding finitely many primes of bad reduction, the resolution is proper above the integral affine model. Its rational integral points away from the nodes lift to integral points of the resolved open complement by the valuative criterion. Lang–Vojta puts these in a proper closed subset. Its finitely many curve components contribute only finitely many positive nondiagonal triples by the theorem above. The singularities themselves give no such triples.

Bennett and Van Luijk discuss **projective** general type for equal lengths at least five. At width four the resolved projective surface is K3, while the inclusion of the divisor at infinity makes the pair of log general type. Searches of the primary two-block results and the literature on integral points on Kummer surfaces did not locate the individual-curve theorem or an unconditional nondensity theorem applying here. Corvaja and Zannier prove nondensity for particular smooth cubic surfaces with specified boundary sections, a different surface class. [Bennett and Van Luijk, p. 5](https://personal.math.ubc.ca/~bennett/BeVL-Oct18-2011b.pdf#page=5) · [Corvaja and Zannier, Theorem 1](https://arxiv.org/pdf/0907.1517#page=2)

### Gaps

Neither the Zariski-density alternative nor Lang–Vojta determines the exact number of pairs; further arithmetic input is needed to exclude additional isolated solutions. The identified literature search is not a priority proof.
