# Triangle shapes and local root choices for primitive cube sums

Let \(F(a,b)=a^3+b^3\). A positive primitive pair has \(0<a\le b\) and \(\gcd(a,b)=1\). Every representation of a squarefree positive integer is primitive. In each assertion the individual input \(n=F(a,b)\) is allowed to vary unless explicitly fixed.

## What do three ordinary chord directions determine?

### Takeaway

The three labeled chord directions of a triangle of positive primitive representations determine at most one such triangle across all integers. For every actual triangle the product of the three reduced chord denominators is at least \(2^{-4/3}n^{1/3}\). Both assertions hold for arbitrarily composite \(n\) when the three pairs are primitive.

### Cited Findings

- Earlier work bounds the multiplicity of a fixed triple of ratios of the coordinate sums \(a_i+b_i\). Those ratios can recur for infinitely many inputs. The ordinary chord directions here use coordinate differences. [Prescribed ratios of primitive coordinate sums](../Prescribed%20ratios%20of%20primitive%20coordinate%20sums.md)
- The earlier elliptic determinant formula treats a full degree basis. The triangle below admits an elementary tangent-congruence proof that introduces no exceptional factor at three. [A determinant identity for a whole fiber](../aggregate-secants.md)

### Inferences

Order three points by \(a_1<a_2<a_3\). The \(b_i\) decrease. Write
\[
 (a_j-a_i,b_j-b_i)=g_{ij}D_{ij},\qquad
 D_{ij}=(u_{ij},-v_{ij}),\quad (u_{ij},v_{ij})=1,\quad
 m_{ij}=v_{ij}/u_{ij}.
\]
The graph \(b=(n-a^3)^{1/3}\) is strictly concave on the positive sorted arc. Thus \(0<m_{12}<m_{13}<m_{23}<1\). The vector of positive side multipliers \((g_{12},g_{13},g_{23})\) is proportional to the three opposite absolute direction determinants by the linear dependence of the three sides. Put \(t=\gcd(g_{12},g_{13},g_{23})\) and let \(\delta\) be the gcd of the three direction determinants. Then \(g_{ij}/t\) is the opposite determinant divided by \(\delta\).

To see \(t\mid\delta\), fix \(p^e\mid t\), \(e\ge1\). If \((a',b')=(a+gu,b-gv)\) is any of the three edges, expanding equal cubes gives
\[
  u a^2-v b^2=-g(u^2a+v^2b)-\tfrac{g^2}{3}(u^3-v^3).
\]
The right side has valuation at least \(e\), including at \(p=3\) since \(2e-1\ge e\). All three vertices coincide modulo \(p^e\) and one of the coordinates at this common point is a unit. The three primitive directions therefore annihilate the same unimodular column \((a^2,b^2)\) modulo \(p^e\). Their pairwise determinants vanish modulo \(p^e\). In fact it suffices that the three coordinate gcds together have no common prime factor.

Let \(A_2=|\det(P_2-P_1,P_3-P_1)|\) be twice the area. We have proved
\[
 K=\frac{A_2}{g_{12}g_{13}g_{23}}
   =\frac{\delta}{t}
   =u_{12}u_{13}u_{23}\frac{m_{23}-m_{12}}{a_3-a_1}
   \in\mathbb Z_{\ge1}.                                      \tag{1}
\]
The last factor is the negative second divided difference of \(b(a)\) on the three abscissae. Since \(b''(x)=-2nx/(n-x^3)^{5/3}\), the mean-value theorem gives some \(a_1<\xi<a_3\) with
\[
 K=u_{12}u_{13}u_{23}\frac{n\xi}{(n-\xi^3)^{5/3}}.
\]
The factor depending on \(\xi\) increases and \(a_3\le(n/2)^{1/3}\). Hence
\[
 u_{12}u_{13}u_{23}\ \ge\
 K\,\frac{(n-a_3^3)^{5/3}}{n a_3}
 \ \ge\ 2^{-4/3}K n^{1/3}.                                  \tag{2}
\]
The first bound is stronger close to the coordinate axis. At least one direction denominator in every triangle exceeds or equals \(2^{-4/9} n^{1/9}\). The graph of chords below this threshold is triangle-free. Mantel's bound leaves at least \(\binom M2-\lfloor M^2/4\rfloor\) larger chords among \(M\) actual pairs on one input.

For uniqueness, three ordered directions fix the triangle up to translation and positive homothety, since they fix all \(g_{ij}/t\). Choose any one such normalized triangle. A candidate primitive realization puts its three vertices on a translated positive homothet of the graph \(y=f(x)=(1-x^3)^{1/3}\). Two such graphs have the form \(B_i+R_i f((x-A_i)/R_i)\) on their positive domains. The intersection of these domains is an interval. At any horizontal coordinate where the derivatives agree, strict monotonicity of \(f'\) gives \((x-A_1)/R_1=(x-A_2)/R_2\). Three common vertices give two different such coordinates by Rolle's theorem. This forces the same \(A_i,R_i\), and a common vertex then gives the same \(B_i\). Consequently two realizations differ by a single scalar about the coordinate origin. A common rational scalar carrying one primitive integral pair to another positive primitive pair equals one.

For a checked squarefree example, order the three pairs
\[
 (3515718,13891669),\quad (8518752,12818077),\quad
 (10230894,11824693).
\]
Their common value is \(2724248230569896697541\). The three triples \((u,v,g)\), in the order \(12,13,23\), are \((833839,178932,6)\), \((279799,86124,24)\), and \((1303,756,1314)\), giving \(K=16551412\) in (1). The original corpus supplies the prime factorization and credits the numerical source. [Four primitive representations, table of endpoints](../../reports/Four%20primitive%20sums%20of%20two%20positive%20cubes.md)

### Gaps

Large direction denominators are available up to \(n^{1/3}\). Equations (1) and (2) force many large coefficients among any populous fiber, but do not bound how many different large direction triples can be realized on that individual input.

## How often can several directions meet at a prescribed endpoint?

### Takeaway

Fix three distinct positive sorted-arc directions with reduced integer coordinates at most \(U\). Across all inputs, at most \(\exp(O(\log(2U)/\log\log(3U)))\) primitive positive endpoints admit a further rational intersection in all three directions. The quantified bound extends the existing qualitative fixed-direction finiteness theorem.

### Cited Findings

- The previous project derived the residual quadratic below, the genus-five joint cover for three directions and Faltings finiteness. It also constructed infinitely many genuine four-pair inputs from two fixed directions through a common signed point. [Fixed directions and their branch loci](../secants.md) · [Two-direction construction](../../reports/Four%20primitive%20sums%20of%20two%20positive%20cubes.md)
- A smooth projective curve of genus \(g\ge2\) over \(\mathbb Q\) has at most \(C_g^{1+\mathrm{rank}\,J(\mathbb Q)}\) rational points. [Dimitrov, Gao and Habegger, Theorem 1.1](https://arxiv.org/pdf/2001.10276#page=2)

### Inferences

With \(D=(u,-v)\), \(0<v<u\), traversing a line from \((a,b)\) in this direction and dividing the cubic difference by the already known intersection gives a quadratic. A rational further intersection therefore requires a square value at \(x=a/b\) of
\[
 q_D(x)=9(u^2x+v^2)^2-12(u^3-v^3)(u x^2-v).
\]
The discriminant in \(x\) is \(144uv(u^3-v^3)^2\). Its two roots can be written \(R(\pm\sqrt{v/u})\), where \(R(t)=-t(t^3+2)/(1+2t^3)\). Indeed the line tangent to the Fermat cubic at coordinate ratio \(t\) has slope \(-t^2\), and its third intersection has ratio \(R(t)\). For \(0<t<1\), \(R(t)\) is strictly decreasing in \((-1,0)\). The function \(R(-t)\) runs increasingly first in \((0,\infty)\) and then in \((-\infty,-1)\). This follows from \(R'(t)=-2(t^3-1)^2/(2t^3+1)^2\). Distinct admissible directions thus have disjoint branch pairs. Their leading coefficients are nonzero since \(u^3=4v^3\) has no nonzero rational solution.

For the three fixed directions form the genus-two quotient \(C:y^2=f(x)=\prod_{i=1}^3 q_{D_i}(x)\). A primitive positive anchor is uniquely recovered from the reduced ratio \(x=a/b\). For good reduction exclude a set \(S\) of primes dividing \(2\,\mathrm{lc}(f)\operatorname{disc}(f)\). This nonzero integer is bounded by \((2U)^{O(1)}\). The six roots of \(f\) lie in the multiquadratic field generated by the three \(\sqrt{u_iv_i}\), so \(J[2]\) has Galois image a 2-group: its elements are represented by even subsets of the six branch points modulo complements.

The Kummer cocycle of a rational Jacobian point is unramified outside \(S\), as multiplication by two is finite étale on the good abelian scheme away from two. The cocycle and 2-torsion action together have image in a finite 2-group, the semidirect product of the translations with the multiquadratic action. They factor through the maximal pro-2 Galois group unramified outside \(S\) and infinity. Its minimal number of generators is at most \(|S|+1\) by the pro-2 basis theorem, since every quadratic extension unramified there is determined by its sign and a subset of \(S\). A cocycle with values in the four-dimensional space \(J[2]\) is determined by its values on these generators. The Mordell–Weil rank is therefore at most \(4(|S|+1)\). The primorial estimate and the cited uniform theorem give the claimed bound, uniformly in the three directions.

For a library \(\mathcal D\) of \(L\) directions of height at most \(U\), let \(\deg_{\mathcal D}(P)\) count the directions from the anchor \(P\) to other sorted primitive positive points on its input. Summation over the three-element sublibraries gives
\[
 \sum_{P\ {\rm across\ all\ inputs}}\binom{\deg_{\mathcal D}(P)}3
 \le \binom L3\exp\!\left(O\!\left(\frac{\log(2U)}{\log\log(3U)}\right)\right).
                                                                    \tag{3}
\]
This is independent of the original Fermat Mordell–Weil rank. It gives a fixed logarithmic-power bound on all degree-at-least-three anchors whenever \(L\) is polylogarithmic in the input cutoff and \(\log U=O(\log\log n\,\log\log\log n)\).

### Gaps

The triple of directions in (3) must be specified. Its number of bad primes depends on the directions themselves, and (2) rules out covering all three edges of an actual large-input triangle with a polylogarithmic direction-height cutoff. The previous two-direction family has a signed anchor, so it does not in itself settle sharpness for exclusively sorted positive anchors in (3).

## Can a Thue bound remove the prime-branch count on actual squarefree inputs?

### Takeaway

Bennett's uniform theorem directly includes the reducible form \(X^3+Y^3\), but gives \(10\cdot3^{\omega(n)}\). On genuinely represented squarefree inputs of nearly maximal prime count, even fixing a summand equal to one permits all \(3^h\) label words across the inputs at the same \(h\) prescribed split primes. One may also fix any prescribed number of \(p\)-adic digits of the input at those primes.

### Cited Findings

- Corollary 1.5 applies to every nonzero-discriminant integral binary cubic and every nonzero integer right side, counting coprime pairs. Thus reducibility alone is no objection to applying the corollary. Its factor \(3^{\omega(n)}\) remains. [Bennett, *On the representation of unity by binary cubic forms*, Corollary 1.5](https://personal.math.ubc.ca/~bennett/B-Cubic.pdf#page=4)
- Quantitative uniqueness on average concerns integers up to a size cutoff. The bounds for the sums of two powers in this reference count exceptional inputs, a different quantifier from the maximum on each input. [Bennett, Dummigan and Wooley, Theorems 1 and 2](https://www.math.ubc.ca/~bennett/paper12.pdf#page=3)

### Inferences

Let \(P\) be the product of the first \(h\) primes \(p>10\), \(p\equiv1\bmod3\). For each of the \(3^h\) possible choices \(r_p^3=-1\bmod p\), there exists a positive integer \(b\) with all \(b\equiv r_p\bmod p\), such that \(n=b^3+1\) is squarefree and
\[
 \log n\le(9+o(1))\log P .                                      \tag{4}
\]
The \(o(1)\) is uniform in the choices. In particular \(h\gg \log n/\log\log n\), by the prime number theorem in the fixed progression. The labels are exactly those of the primitive representation \((1,b)\), with at most a common inversion depending on the convention for the local root.

Impose \(b\equiv0\) modulo the fixed product \(L\) of primes at most 10 and impose the selected residue \(b\bmod P\). At each \(p\mid P\), precisely one of the \(p\) lifts modulo \(p^2\) makes \(p^2\mid b^3+1\). Let \(\rho=\prod_{p\mid P}(1-1/p)\). Inclusion–exclusion gives \(B\rho/(LP)+O(2^h)\) remaining integers \(B\le b<2B\). For each other prime \(10<q\le B^{2/3}\), the cubic has at most three roots modulo \(q^2\). Applying the same inclusion–exclusion inside each residue shows a loss of at most \(3B\rho/(LPq^2)+O(2^h)\). Their summed main terms cost at most \(3\sum_{m>10}m^{-2}<0.3\) times the original main term.

For \(q>B^{2/3}\), a bad square must divide \(b^2-b+1\), since the other factor \(b+1<2B+1\) is too small and the two factors have gcd dividing three. Write \(b^2-b+1=mq^2\), so \(m=O(B^{2/3})\) and
\[
               (2b-1)^2-m(2q)^2=-3.
\]
For nonsquare \(m=m_0r^2\), the element \(2b-1+2qr\sqrt{m_0}\) in the real quadratic integer ring has norm \(-3\) and its positive real size is \(O(B)\) and at least one. There are at most two ideals of norm three. Within an ideal, possible generators are separated by powers of quadratic units, each nontrivial absolute unit greater than one being at least the golden ratio. Hence only \(O(\log B)\) solutions occur per \(m\), uniformly. Square \(m\) gives the elementary factorization of a difference of integer squares equal to \(-3\). All large-prime losses total \(O(B^{2/3}\log B)\).

For instance take \(B=P^3 2^{9h}(\log(2P))^6\). Since \(\rho\ge2^{-h}\) and \(\log P\asymp h\log(2h)\), the combined remainder \(O(2^h B^{2/3}\log B)\) is negligible. The surviving positive proportion of the main term proves (4).

More generally fix \(j\ge2\) and one class \(n_\ast\bmod P^j\) with \(v_p(n_\ast)=1\) for every \(p\mid P\). All \(3^h\) local words are realized by squarefree \(n=b^3+1\equiv n_\ast\bmod P^j\) with \(\log n\le(9j+o(1))\log P\). Indeed each prescribed root lifts uniquely to \(b^3+1=n_\ast\bmod p^j\) by Hensel's lemma. The same sieve in that one progression modulo \(LP^j\) has main term \(B/(LP^j)\) and error \(O(B^{2/3}\log B)\), so \(B=P^{3j}(\log(2P))^6\) suffices. The fixed modulus at the forced primes excludes their squares automatically.

### Gaps

These words occur on different integers. The construction shows that local input data at the prescribed primes, even with several digits, cannot on its own discard any of the words. A pointwise proof could still couple the remaining prime divisors, Archimedean restrictions or global arithmetic of one integer. Neither the shape estimates nor the Thue bound controls that coupling for arbitrary \(n\).
