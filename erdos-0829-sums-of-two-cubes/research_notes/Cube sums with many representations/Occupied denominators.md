# Occupied denominators and rationally divisible representations

## How often can small positive points occur on the same twist?

### Takeaway

Let \(F_d\) be \(a^3+b^3=dq^3\), with \(d>0\) cube-free. A primitive positive representation has \(a,b>0\), \(\gcd(a,b)=1\), and we identify the two orders. Among the cube-free \(d\le X\) that are sums of two positive integer cubes, a relative proportion tending to one have exactly one unordered positive representation of \(dm^3\) simultaneously for **every** \(1\le m\le d^\alpha\), for each fixed \(0\le\alpha<1/6\). There are asymptotically \(c_{\rm cf} X^{2/3}\) such \(d\).

### Cited findings

Heath-Brown bounds the number of quadruples of height at most \(H\) on \(x^3+y^3=z^3+t^3\), off the three rational lines, by \(O_\epsilon(H^{4/3+\epsilon})\). The three lines pair equal summands on opposite sides, or cancel summands on each side. The bound applies to integral tuples as well as primitive projective representatives. [Heath-Brown, Theorem 1 and discussion of the Fermat cubic](https://matwbn.icm.edu.pl/ksiazki/aa/aa79/aa7913.pdf)

### Inferences

**Persistence.** Fix a pair \(0<a\le b\) with \(a^3+b^3=d\le X\) cube-free. It is automatically coprime. Any different primitive point \(0<A\le B,\ A^3+B^3=dq^3\) with \(q\le d^\alpha\) supplies a positive off-line tuple \((qa,qb,A,B)\) of height at most \(X^{1/3+\alpha}\). A matching pair of summands would force both pairs to coincide, and \(\gcd(A,B)=1\) would force \(q=1\). The tuple recovers \(q\) as the gcd of its first two entries and hence recovers the seed and witness. At most \(O_{\alpha,\epsilon}(X^{4/9+4\alpha/3+\epsilon})\) seeds have a competitor. For each remaining seed, every positive pair of sum \(dm^3\) reduces after removing its gcd to a primitive pair at \(dq^3\) with \(q\mid m\). It must be \((a,b)\), and the original pair is \((ma,mb)\). The only positive diagonal primitive seed is \(d=2\).

The seed constant is
\[
 c_{\rm cf}=\operatorname{area}\{0<x<y,\ x^3+y^3\le1\}
 \prod_p\left(1-\frac1{p^2}-\frac{(1-1/p)r_p}{p^3}\right),
 \qquad r_p=\#\{z\bmod p^3:z^3=-1\bmod p^3\}.
\]
Here \(r_p=3\) for \(p=3\) and \(p\equiv1\pmod3\), and \(r_p=1\) otherwise. At 3 the cube roots of unity modulo 27 are \(1,10,19\), and negation gives the other sign. For \(p\ne3\), the simple roots lift uniquely. The excluded pairs at \(p\) have both coordinates divisible by \(p\), or both coordinates units with their ratio one of these roots. The product converges to a positive number. For finitely many primes, counting lattice points in residue classes gives the stated density. Put \(T=X^{1/3}\). Pairs nonprimitive at a prime \(p>Y\) cost \(O(T^2/Y)\) by summing \(\lfloor T/p\rfloor^2\). For primitive pairs with \(p^3\mid a^3+b^3\), each allowed class of \(a/b\bmod p^3\) gives fractions in \((0,1]\) with gaps at least \(p^3/T^2\), by their nonzero determinants. Summing \(3(1+T^2/p^3)\) over \(Y<p\ll T\) costs \(O(T+T^2/Y^2)\). Letting \(Y\) tend to infinity proves the seed asymptotic. Repeated seed values have excess \(O_\epsilon(X^{4/9+\epsilon})\) by the off-line bound at \(q=1\). The exceptional exponent for persistence is below \(2/3\) when \(\alpha<1/6\).

**All represented cores under an input cap.** For primitive positive pairs in \(0<a<b,\ a^3+b^3\le X\), write \(a^3+b^3=d w^3\). If \(w>W\), the fraction \(a/b\) lies in at most \(3^{\omega(w)}\) root classes modulo \(w^3\). The unit group modulo a power of 3 has at most three cube roots of unity. The same holds at every other prime power by simple root lifting. The preceding spacing argument gives
\[
 \#\{(a,b):w>W\}\ll_\epsilon
 \sum_{W<w\ll T} w^\epsilon(1+T^2/w^3)
 \ll_\epsilon T^{1+\epsilon}+T^{2+\epsilon}W^{-2}.                 \tag{1}
\]
Two different pairs with the same \(d\) and \(w,w'\le W\) give \((w'a,w'b,wa',wb')\) off the rational lines on the Fermat surface. Its projective class recovers both primitive ratios. At most \(O_\epsilon((TW)^{4/3+\epsilon})\) such ordered collisions occur. Discard the parameters counted by (1), then retain one pair per core. Taking \(W=T^{1/5}\) bounds total excess by \(O_\epsilon(X^{8/15+\epsilon})\). The number of distinct cores having a positive primitive pair with \(dw^3\le X\) is consequently
\[
 \frac{\operatorname{area}\{0<x<y,\ x^3+y^3\le1\}}{\zeta(2)}X^{2/3}
                       +O_\epsilon(X^{8/15+\epsilon}).
\]
For the initial coprime pair count, Möbius inversion in a bounded region with piecewise smooth boundary gives error \(O(T\log(2T))\).

### Gaps

These estimates allow exceptional twists. The literature search found the surface estimate and related small-height work on twists. Priority for the stated applications has not been established. [Le Boudec on the related quadratic-twist question](https://doi.org/10.1112/blms/bdv068)

## How many different inputs admit a primitive rationally divisible representation?

### Takeaway

Let \(V(X)\) count the distinct integers \(N\le X\) admitting a positive coprime representation \(N=a^3+b^3=dq^3\) whose point on \(F_d(\mathbb Q)\) is an elliptic multiple \([k]R\) for some integer \(k\ge2\). Let \(V_{\rm core}(X)\) count the distinct cube-free cores of these inputs. Then
\[
 V(X)=c_2 X^{1/6}+O_\epsilon(X^{1/12+\epsilon}),\qquad
 V_{\rm core}(X)=c_2 X^{1/6}+O_\epsilon(X^{2/15+\epsilon}),        \tag{2}
\]
where
\[
 c_2=\frac{3+\sqrt3}{8\zeta(2)}
      \int_0^{2^{-1/3}}\frac{dt}{((1-t^3)(1+t^3)^3)^{1/6}}
     =0.27698823126\ldots .
\]

### Cited findings

The project records the signed halving formula and a pointwise estimate for a restricted denominator locus. The uniform estimate for a geometrically integral degree-\(e\) projective curve in \(\mathbb P^3\) is \(O_{e,\epsilon}(H^{2/e+\epsilon})\) at naive height \(H\). Stewart and Xiao's binary form value theorem assumes nonzero discriminant. The degree-twelve form below has a repeated factor. [Project halving formula, Theorem 2](../../notes/Direct%20projective%20Frey%20coset%20bounds,%20rational-double%20splitting,%20and%20Kummer%20independence.md) · [Uniform projective curve bound, Theorem 1.1](https://www.numdam.org/item/10.1016/j.ansens.2004.10.005.pdf#page=2) · [Walsh's sharp version](https://arxiv.org/abs/1308.0574) · [Stewart and Xiao](https://arxiv.org/abs/1605.03427)

### Inferences

**The parameters.** With the flex \([1:-1:0]\) as origin, negation swaps the first two coordinates. For \(P=[x:y:w]\), the third point on its tangent, with intersection multiplicities, is
\[
 -[2]P=[x(x^3+2y^3):-y(2x^3+y^3):w(x^3-y^3)].
\]
The displayed point lies on the tangent \(x^2X+y^2Y=dw^2Z\) and on the cubic. These identities give the third intersection on a dense open set, and the tangent law extends the formula for doubling as a morphism. Swapping its first two coordinates gives \([2]P\). A positive double cannot have a positive half because its numerator signs would be opposite or the double would lie at infinity. A half with a zero coordinate cannot double to a positive point. Up to the swap, a positive double therefore has a half \([u:-v:w]\) with coprime \(u,v>0,\ w>0\). Indeed for a primitive projective triple, any prime dividing both signed numerators would have exponent at least three in \(dw^3\), contradicting cube-freeness and primitivity. Positivity of the double is precisely \(u^3>2v^3\). Conversely every such coprime pair gives a unique \(A=u^3-v^3=d w^3>0\), \(d\) cube-free. Put \(B=u^3+v^3,\ g=\gcd(3,u+v)\).

The ordered reduced numerators of \([2][u:-v:w]\) are \(v(2u^3-v^3)/g,\ u(u^3-2v^3)/g\). Their unreduced gcd equals \(g\) since any common prime is a unit on \(uv\), and the two remaining factors have an integer linear combination \(3v^3\). Reduction by 3 occurs exactly for \(u+v=0\bmod3\). Since \(g\mid B\), the reduced denominator is \(q=wB/g\) and the primitive input is
\[
                              N=A(B/g)^3=dq^3.                      \tag{3}
\]
This is a surjection onto the set of double inputs and requires no assumption on torsion.

**Counting parameters.** Take \(T=X^{1/12}\) and
\[
 \mathcal R=\{0<v<2^{-1/3}u,\ (u^3-v^3)(u^3+v^3)^3\le1\}.
\]
It is bounded with piecewise smooth boundary. The condition \(N\le X\) in (3) gives \((u,v)\in g^{1/4}T\mathcal R\). Of the eight primitive classes modulo 3, two have \(g=3\) and six have \(g=1\). Each has global coprime density \(1/(8\zeta(2))\) by Möbius inversion at primes other than three, with error \(O(T\log(2T))\) in the lattice count. In coordinates \(v=tu\) the area of \(\mathcal R\) is one half the integral in \(c_2\). The scale \(g^{1/4}\) contributes \(g^{1/2}\) to area. The parameter count is therefore \(c_2 T^2+O(T\log(2T))\).

**Distinct integers.** The parameter coordinates are \(O(T)\), and \(w\ll T\). Equation (1) holds unchanged for \(w^3\mid u^3-v^3\), using \(z^3=1\bmod w^3\). Two parameter pairs with equal \(N\) have the same cube-free core, and (3) gives \(A'=\lambda A,\ B'=\mu B\), with \(\lambda=(w'/w)^3,\ \mu=(g'/g)(w/w')\). Equality \(\lambda=\mu\) implies \((w'/w)^4=g'/g\), forcing \(g'=g,\ w'=w\) and then \(u'=u,\ v'=v\). Otherwise put \(\alpha=(\lambda+\mu)/2,\ \beta=(\mu-\lambda)/2\), so \(\alpha\beta(\alpha^2-\beta^2)\ne0\). The parameters satisfy
\[
                     u'^3=\alpha u^3+\beta v^3,\qquad
                     v'^3=\beta u^3+\alpha v^3.                    \tag{4}
\]
For fixed \((w,w',g,g')\), (4) is a geometrically integral projective curve of degree nine. On \(v\ne0\) the two radicands in \(u/v\) have disjoint simple zero sets. Their classes in \(\mathbb C(u/v)^\times/\mathbb C(u/v)^{\times3}\) are independent, and the generic extension has degree nine by Kummer theory. The coordinate algebra on this patch is free over \(\mathbb C[u/v]\) on the nine monomials in the radicals with exponents at most two, and embeds into this field. The points at \(v=0\) are finite. The homogeneous equations have no common surface and define a complete intersection of degree nine by Bézout. The two gradients are independent at every geometric point, since simultaneous vanishing of \(u',v'\) is impossible and either individual vanishing implies \(uv\ne0\). The smooth complete intersection has genus ten by adjunction.

The projective vector in (4) is primitive and recovers all parameters, of height \(O(T)\). The uniform projective curve bound gives \(O_\epsilon(T^{2/9+\epsilon})\) points per choice of \((w,w',g,g')\). Discard parameters with \(w>W\) at the cost (1). The remaining excess is at most their number of ordered collisions, hence \(O_\epsilon(W^2T^{2/9+\epsilon})\). Taking \(W=T^{4/9}\) gives an initial excess bound \(O_\epsilon(T^{10/9+\epsilon})\).

**A uniform elliptic estimate reaches the error in (2).** For every fixed \(K\), nonzero rationals \(a,b\) of multiplicative projective height at most \(T^K\) satisfy
\[
 \#\{(x:y:z)\in\mathbb P^2(\mathbb Q):ax^3+by^3=z^3,\ H(x:y:z)\le T\}
                       \ll_{K,\epsilon} T^\epsilon.                 \tag{5}
\]
For \(z\ne0\), set \(\Delta=ab\). The map to \(E'_\Delta:Y^2-\Delta Y=X^3\) with
\[
 X=-ab\,xy/z^2,\qquad Y=\Delta a(x/z)^3
\]
is rational and injective on these rational points, since the two rational cubes \(a(x/z)^3\) and \(b(y/z)^3=1-a(x/z)^3\) recover both ratios. The projective points at \(z=0\) cost at most three. Write \(\Delta=d h^3\) with \(d>0\) cube-free and \(h\in\mathbb Q^\times\) signed. If \(\Delta=m/n\) in lowest terms with \(n>0\), then \(d\) is the cube-free part of \(|m|n^2\), so \(d\le T^{O_K(1)}\). The rational point scales to \(E'_d\) by dividing \(X,Y\) by \(h^2,h^3\), respectively. Over the real cube roots scale further to \(E'_1\), whose new ordinate is \(a(x/z)^3\), of logarithmic height \(O_K(\log(2T))\). The fixed equation implies \(3h(X_1)=h(Y_1(Y_1-1))\le2h(Y_1)+\log 2\), hence its canonical height and the corresponding height on \(E'_d\) are \(O_K(\log(2T))\).

The rank \(r_d\) of \(E'_d(\mathbb Q)\) is \(O(1+\omega(d))\). Indeed over the Eisenstein field the isogeny \(1-\omega\) has kernel \(\mu_3\). Kummer descent confines its image in the cube classes to the primes over \(3d\), since the isogeny is étale at all other primes of good reduction. The Eisenstein integers have class number one and six units, giving dimension at most \(2\omega(d)+2\). On the free group over that field, tensoring with \(\mathbb Q\) and multiplying by \(\sqrt{-3}\) exchanges the plus and minus eigenspaces of conjugation. Consequently its Eisenstein module rank is \(r_d\); the quotient modulo \(1-\omega\) has dimension at least \(r_d\). [Explicit descent and rank proof](../../notes/height-root-spherical-code.md#removing-the-rank-and-the-common-gcd) · [Cohen and Pazuki, elementary three-descent](https://arxiv.org/abs/0903.4963)

Every nontorsion point on \(E'_d(\mathbb Q)\) has canonical height \(\gg\log(2d)\). The rational isogeny \(F_d\to E'_d\) is \((s,t)\mapsto(-st,s^3)\) in affine coordinates, of degree three, with origin mapped to origin. The dual isogeny takes a nontorsion point \(Q\) to a rational nontorsion point \(P=[u:v:w]\) on \(F_d\) and \(\widehat h_{F_d}(P)=3\widehat h_{E'_d}(Q)\). Since \(u,v\) are coprime and \(2\max(|u|,|v|)^3\ge d w^3\ge d\), we have \(h([u:v])\ge \log(d/2)/3\). The fixed-curve slope height comparison proved below now gives the lower bound for sufficiently large \(d\). Finitely many smaller twists have positive minimum nontorsion height by the Mordell–Weil theorem and the positive-definite height pairing. Their constants can be absorbed absolutely. The torsion order is absolutely bounded by Mazur's theorem (one can also use the dual isogeny and the finite set of torsion slopes below).

Pack balls of radius half the minimum distance in the real Mordell–Weil lattice. With \(L=\log(2T)\) and \(t=\log(2d)\), the number of candidates, allowing an absolute torsion factor, is
\[
                  \ll (1+C_K\sqrt{L/t})^{\,r_d}.
\]
If \(t\le\sqrt L\), its logarithm is \(O_K(\sqrt L\log L)=o(L)\). For \(t>\sqrt L\), the elementary factorial bound on the product of distinct primes gives \(r_d\ll t/\log L\). Since \(t\ll_K L\), \(t\log(1+C_K\sqrt{L/t})\ll_K L\), and the logarithm is \(O_K(L/\log L)\). This proves (5) uniformly. Apply it to the first cubic in (4), taking \(z=u'\). Each projective triple determines the coprime \(u,v\), and the second equation gives at most one real \(v'\). When \(w,w'\le T\), the rational coefficients from \(\lambda,\mu\) have height \(T^{O(1)}\). Thus each parameter choice costs \(O_\epsilon(T^\epsilon)\). With \(W=T^{1/2}\), (1) and \(W^2T^\epsilon\) are both \(O_\epsilon(T^{1+\epsilon})\), proving (2)'s first error for doubles.

**Distinct cores.** For distinct parameters with the same \(d\) and \(w,w'\le W\), the projective point \((w'u,wv',wu',w'v)\) lies on \(x^3+y^3=z^3+t^3\). The matching \(x=z,\ y=t\) would give equal slopes \(u/v=u'/v'\), and \(x=t,\ y=z\) would force \(u=v\). All entries are positive. Thus the point lies off the lines, recovers both primitive ratios from \(x/t\) and \(z/y\), and has height \(O(TW)\). Combining Heath-Brown's surface estimate and (1) with \(W=T^{1/5}\) bounds the core excess by \(O_\epsilon(T^{8/5+\epsilon})\). This proves the second equality for doubles.

**Higher multiples.** On the fixed curve \(F_1\), the map \(\pi=[X:Y]\) has \(\pi^*\mathcal O(1)=\mathcal O_{F_1}(1)\simeq\mathcal O_{F_1}(3O)\), since the origin's tangent cuts out \(3O\). Hence \(|h(\pi(S))-3\widehat h(S)|\le C\) with an absolute constant at every algebraic point, by the height machine and the Néron–Tate height for \((O)\). The identification \(F_d\to F_1\) by \([a:b:q]\mapsto[a:b:\sqrt[3]d\,q]\) preserves multiplication and the ratio. This is also the height comparison for the fixed Lattès map on ratios. [Canonical height, multiplication, and projective heights](https://www.math.ens.psl.eu/~obenoist/refs/Silverman.pdf) · [Lattès height comparison, Theorem 2.1 and Lemma 2.2](https://journals.sns.it/index.php/annaliscienze/article/download/398/388#page=4)

If \(P=[k]R\) gives a positive primitive \(N\le X\), then \(h(\pi(P))\le(\log X)/3\). Since \(\widehat h(P)=k^2\widehat h(R)\), one has \(h(\pi(R))\le(\log X)/(3k^2)+2C\). The number of rational ratios up to this height is \(O(X^{2/(3k^2)})\) with an absolute implied constant. Each signed rational slope \([u:v]\ne[1:-1]\) uniquely fixes a reduced rational point across all cube-free twists by taking the primitive orientation with \(u^3+v^3>0\) and extracting the cube-free part. The exceptional slope gives the origin over the reals. Nontorsion points arising this way have height bounded below by a positive absolute constant. Indeed the rational ratios with canonical height at most one have bounded ordinary height and form a finite set. The torsion ratios and their primitive outputs also form a finite set. Thus \(k\ll\sqrt{\log(2X)}\) on the nontorsion locus. Taking \(k=3\) separately and \(k\ge4\) together bounds the added inputs, pairs or cores by \(O(X^{2/27}+\sqrt{\log(2X)}\,X^{1/24})=O(X^{2/27})\). This is smaller than either error in (2).

**Persistence of the entire divisible locus up to multipliers nearly \(d^{5/3}\).** Fix \(0<\alpha<1/6\). Seed the twist by a coprime pair \(u,v>0\) with \(u^3>2v^3\) and \(d=u^3-v^3\) cube-free, so \(w=1\). There are asymptotically
\[
 c_-Y^{2/3},\qquad
 c_-=\operatorname{area}\{0<2v^3<u^3,\ u^3-v^3\le1\}
       \prod_p\left(1-p^{-2}-(1-1/p)r_p/p^3\right)
\]
such distinct \(d\le Y\), where \(r_p\) is as above. The region is bounded and the cube sieve is unchanged by the sign. Repeated seed values give off-line Fermat points of height \(O(Y^{1/3})\), since \(u^3<2d\). The seed produces a positive double at \(q_0=(u^3+v^3)/g<3d\).

Every other positive double at \(q\le d^{1+4\alpha}/3\) has a signed half \((u',-v',w')\) with \(d w'^4<3q\), since \(w'(u'^3+v'^3)=g'q\) and \(u'^3-v'^3=dw'^3\). Thus \(w'<d^\alpha\) and \(u'<(2d)^{1/3}w'\). The two halves give a positive off-line point \((w'u,v',u',w'v)\) of height \(O(Y^{1/3+\alpha})\), as in the distinct-core proof. Hence at most \(O_{\alpha,\epsilon}(Y^{4/9+4\alpha/3+\epsilon})\) seed twists have a second double inside the window. Moreover every primitive input from a multiple of order \(k\ge3\) in the window is at most \(Y^{4+12\alpha}\), and the higher-multiple bound costs at most \(O(Y^{8/27+8\alpha/9})\) additional twists. Both bounds are \(o(Y^{2/3})\) for sufficiently small \(\epsilon>0\). Thus on a relative proportion tending to one of these seeded twists, for every \(m\le d^{1+4\alpha}/3\), the unordered positive count coming from rationally divisible primitive points is exactly \(\mathbf1_{q_0\mid m}\). For sufficiently large \(d\), the window includes \(q_0\). This proves simultaneous uniqueness throughout a polynomial interval on a nonempty part of the divisible locus.

### Gaps

Some cores occur at several double denominators. On \(F_{37}\), doubling \([4:-3:1]\) and \([10:-1:3]\) gives \([303:40:91]\) and \([1999:9980:3003]\), respectively. Since \(3003=33\cdot91\), the integer \(37\cdot3003^3\) has the unordered representations \((1320,9999)\) and \((1999,9980)\). Exact enumeration from (3), using \(u^{12}\le54X\) for termination, gave the following finite check.

| \(X\) | Parameters | Distinct \(N\) | Distinct \(d\) |
|---:|---:|---:|---:|
| \(10^{12}\) | 27 | 27 | 27 |
| \(10^{18}\) | 278 | 278 | 273 |
| \(10^{24}\) | 2766 | 2766 | 2739 |
| \(10^{30}\) | 27704 | 27704 | 27551 |

The proof controls the number of exceptional inputs and cores at a given height. Uniform control of their multiplicities remains open. [Erdős #829](https://www.erdosproblems.com/829)
