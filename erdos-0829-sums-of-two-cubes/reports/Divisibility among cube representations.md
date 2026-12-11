# Divisibility among representations by two cubes

A representation \(a^3+b^3=n\) gives points on two elliptic curves. **If a sufficiently large squarefree \(n\) has more than \(C(2+\omega(n))\log(2n)\) unordered positive representations, the same signed sum is a nonzero quadruple on both curves.** It uses at least eight representations. More generally, for each fixed \(j\), more than \(C_j(\log(2n))^j\) representations force a simultaneous nonzero multiple of \(2^j\). Here \(\omega(n)\) counts the distinct prime factors. The underlying equality of halving relations holds for every positive integer, including representations with a common factor. An exact example shows that an individual quadrupling relation can fail to transfer. Erdős’s bound for the number of representations remains open. [Erdős problem 829](https://www.erdosproblems.com/829)

## The same binary relations hold on both curves

**Theorem 1.** Choose any finite list of representations of \(n\) by two nonnegative cubes. For each choose an orientation, write \(s=a+b,\ \delta=a-b\), and let \(L\) be any totally real multiquadratic field containing all \(\sqrt s\). The points
\[
 T_s=(12n/s,36n\delta/s)\in E^-(\mathbb Q),\qquad E^-:y^2=x^3-432n^2,
\]
\[
 P_s=(-3s,9\delta\sqrt s)\in E^+(L),\qquad E^+:y^2=x^3+108n
\]
satisfy, for every list of integer coefficients \(c_s\),
\[
 \sum_s c_sP_s\in2E^+(L)
 \quad\Longleftrightarrow\quad
 \sum_s c_sT_s\in2E^-(\mathbb Q).                                      \tag{1}
\]
Membership in \(2E(K)\) means having a half defined over \(K\). The formulas follow from \(3s\delta^2=4n-s^3\). Swapping the summands negates both points. The earlier companion-twist argument identified the individual binary descent classes. Putting all the points in one field gives (1), including when several sums have the same squareclass or several entries are the same point. [Earlier companion-twist comparison](../research_notes/Coupling%20constraints%20for%20Estimate%20A/The%20second%20elliptic%20quotient%20and%20its%20common%20binary%20class.md)

**Proof.** First suppose \(4n\) is not a cube. Put \(z=\sqrt[3]{4n}\), \(\omega=e^{2\pi i/3}\), and \(M=L(z,\omega)\). The splitting field of \(z\) has Galois group \(S_3\), whose only proper nontrivial Galois subfield is the imaginary quadratic \(\mathbb Q(\omega)\). Its intersection with \(L\) is therefore \(\mathbb Q\). The two cubic polynomials defining the two-torsion split over \(M\), with matching roots \(r_i^+=-3z\omega^i,\ r_i^-=3z^2\omega^{2i}\). For \(i=0,1,2\),
\[
 \frac{x(T_s)-r_i^-}{x(P_s)-r_i^+}
     =\left(\frac{z\omega^i}{\sqrt s}\right)^2.
\]
None of the denominators vanishes. Complete two-descent identifies \(E(M)/2E(M)\) with its image under the homomorphism giving the squareclasses of \(x-r_i\). The displayed identity makes the descent images of the two sums equal, even if a sum is the identity. [Silverman, Proposition X.1.4](https://www.math.ens.psl.eu/~obenoist/refs/Silverman.pdf#page=328)

If \(2Q=S\in E(L)\) over \(M\), sum the three conjugates of \(Q\) over \(L(\omega)\) and subtract \(S\). The result is a half of \(S\) over \(L(\omega)\). This field has no nonzero two-torsion on either curve, since the order-three Galois subgroup cycles the roots. The half is unique there, hence fixed by conjugation over \(L\). A rational \(S\) with a half in \(L\) likewise has a rational half by uniqueness. This proves (1).

The exceptional integers are \(n=2b^3\). The equation \(a^3+c^3=2b^3\) has only the positive diagonal, by the exponent-three case of the Darmon–Merel theorem after dividing the common gcd. The corresponding points are \((-6b,0)\) and \((12b^2,0)\). Neither has a half in a totally real field. For a half with abscissa \(u\) of \((r,0)\) on \(y^2=x^3-r^3\), the tangent equation gives \(u=r(1\pm\sqrt3)\) and slope squared \(r(3\pm2\sqrt3)\). Its two real conjugates have opposite signs. Thus on both curves precisely the even total coefficients give a double. [Darmon and Merel, Main Theorem, part 1](https://perso.imj-prg.fr/loic-merel/wp-content/uploads/merel-pub/winding.pdf#page=2)

## Each extra halving doubles the minimum odd support

**Theorem 2.** For all sufficiently large squarefree \(n\), index the distinct unordered positive representations by \(s\). If \(C=\sum_s c_sP_s\in2^jE^+(L)\), \(j\ge1\), then either all \(c_s\) are even or
\[
                 \#\{s:c_s\ {\rm odd}\}\ \ge\ 2^{j+1}.                  \tag{2}
\]
The squareclasses of these sums are distinct. Indeed \(s\mid n\), so \(s\) is squarefree, and \(s,\delta^2\) determine the unordered pair.

**Proof.** First let \(b_s\) be the class of \(T_s\) in \(E^-(\mathbb Q)/2E^-(\mathbb Q)\). Any one, two, or three distinct \(b_s\) have nonzero sum. To see this, use the Fermat cubic \(F_n:A^3+B^3=nW^3\) with identity \([1:-1:0]\). Its pointed isomorphism to \(E^-\) is given in affine coordinates by the formulas for \(T_s\). Transfer its canonical height \(\widehat h\) to the fixed Fermat cubic by \([A:B:W]\mapsto[A:B:W\sqrt[3]n]\). The projective height there equals \(3\widehat h+O(1)\), since a tangent cuts out three times the identity flex. In primitive integral coordinates of any rational affine point, squarefreeness gives \(\gcd(A,B)=1\). All finite contributions to the transferred projective height vanish, and the archimedean maximum is at least \(n^{1/3}\). For a positive integral representation it is exactly \(n^{1/3}\). Thus every nonidentity rational point satisfies \(9\widehat h\ge\log n-O(1)\), with equality to within \(O(1)\) at all the marked points. These constants are absolute. [Silverman, canonical heights, Chapter VIII.9](https://www.math.ens.psl.eu/~obenoist/refs/Silverman.pdf)

A relation among \(w\le3\) classes would make all \(2^w\) signed sums rational doubles. None vanishes. One or two terms are excluded by distinctness up to sign. With three, vanishing means collinearity on the plane cubic. Negation interchanges \(A,B\), so all three points remain on the strictly concave positive graph \(B=(n-A^3)^{1/3}\). A line meets that graph in at most two points. The average height of the signed halves is \(\tfrac14\sum_s\widehat h(T_s)\), by cancellation of the cross terms. This is at most \(\tfrac{3}{4}(\log n)/9+O(1)\), below the lower bound for every nonzero rational half when \(n\) is sufficiently large.

Now \(\sigma\in\mathrm{Gal}(L/\mathbb Q)\) acts on \(P_s\) by the sign character \(\chi_s(\sigma)\) of \(\sqrt{s}\). If \(2^jQ=C\), applying \(1+\epsilon\sigma\), \(\epsilon=\pm1\), and cancelling two shows that the sum restricted to \(\chi_s(\sigma)=\epsilon\) is \(2^{j-1}\)-divisible. Cancellation uses \(E^+(L)[2]=0\). Iterate with up to \(j-1\) sign tests. Every resulting sum is a double, so (1) makes its odd coefficients a binary relation among the \(b_s\). Every nonempty set of odd coefficients in such a slice has at least four members. Split each nonempty slice into two using a character test that distinguishes two of its members. After \(j-1\) splits along each branch, there are \(2^{j-1}\) nonempty slices of at least four members each. This gives (2).

## Dividing a combination costs canonical height

**Theorem 3.** For squarefree \(n\) sufficiently large, distinct positive sums \(s\), and \(I=\{s:c_s\ne0\}\ne\varnothing\), divisibility \(C\in2^jE^+(L)\) implies
\[
 4^j\max\left\{\tfrac13\log n,\ \log\frac{n}{\operatorname{lcm}_{s\in I}s}\right\}
 \le \sum_{s\in I}c_s^2\log(n/s)+O\left(4^j+\sum_{s\in I}c_s^2\right).   \tag{3}
\]
In particular \(\sum c_s^2\ge(\tfrac12-O(1/\log n))4^j\), since \(n\le s^3\le4n\).

**Proof.** Scale \(E^+\) to \(v^2=u^3+1\) with \(u=x/(108n)^{1/3}\). Now \(2\widehat h=h(u)+O(1)\) with an absolute error. At \(P_s\) we have \(u^3=-s^3/(4n)\), so \(6\widehat h(P_s)=\log(n/s)+O(1)\) by squarefreeness. In particular all these points have positive height for large \(n\). Their distinct sign characters make them orthogonal under the Galois-invariant height pairing. Thus \(2^j Q=C\) forces \(Q\) to be nontorsion and \(\widehat h(Q)=4^{-j}\sum c_s^2\widehat h(P_s)\). [Silverman, Chapters VIII.6 and VIII.9](https://www.math.ens.psl.eu/~obenoist/refs/Silverman.pdf)

For every \(p\ge5\) dividing \(n\), a multiquadratic extension has local ramification index at most two. Indeed tame inertia is cyclic and its exponent divides two. Normalizing \(v_p(p)=1\), the valuations of \(x(Q)\) lie in \(\tfrac12\mathbb Z\). Hence \(v_p(u)\) is either at most \(-1/3\) or at least \(1/6\). Let \(A\) be the sum of the \(\log p\) weighted by the local degrees of the negative-valuation places, normalized so the weights above each prime sum to one. The identities \(h(u)=h(1/u)\) give
\[
 h(u)\ge\max\{A/3,(\log n-\log6-A)/6\}\ge(\log n-\log6)/9 .
\]
Here \(x(Q)\ne0\), since the points with zero abscissa have order three. For the other bound in (3), uniqueness puts \(Q\) in \(L_0=\mathbb Q(\sqrt s:s\in I)\). If \(p\ge5\) divides \(n\) and none of the active \(s\), then \(L_0\) is unramified there. A positive integral valuation of \(x(Q)\) would give the odd valuation one to \(y(Q)^2=x(Q)^3+108n\). Thus \(v_p(u)\le-1/3\) at every place above this prime. Summing and using the height identity gives (3).

## Enough representations force repeated division

**Theorem 4.** Let \(m\) count the unordered positive representations of a sufficiently large squarefree \(n\). Take \(L=\mathbb Q(\sqrt p:p\mid n)\), \(G=\mathrm{Gal}(L/\mathbb Q)\), and \(h=\omega(n)\). In the free group \(E^+(L)/E^+(L)_{\rm tors}\), let \(\Lambda\) be the intersection with the rational span of all marked \(P_s\). Put
\[
 D=\dim_{\mathbb F_2}(\Lambda/2\Lambda)^G,\qquad
 B_j(h)=\sum_{t=0}^{\min(h,j-1)}(j-t)\binom ht.
\]
Then \(D\ll\log(2n)\). Whenever \(m>D B_j(h)\), some nonzero signed combination with coefficients in \(\{0,\pm1\}\) is divisible by \(2^j\) in \(E^+(L)\). In particular \(m\gg_j(\log(2n))^j\), with a sufficiently large constant, suffices. The conclusion concerns the signed sum as an actual elliptic point.

**Proof.** Saturation injects \(\Lambda/2\Lambda\) into \(E^+(L)/2E^+(L)\), since all torsion over \(L\) has odd order. Set \(V=E^+[2]\). By Kummer theory the latter group injects into \(H^1(L,V)\). Since \(V(L)=0\), inflation–restriction gives \(H^1(\mathbb Q,V)\cong H^1(L,V)^G\). At \(p\nmid6n\), reduction is good and \(L/\mathbb Q\) is unramified. The local Kummer class is unramified and the inertia group is unchanged on restriction. Thus the descended classes are unramified outside \(6n\). [Silverman, Chapters VIII.1 and X.4](https://www.math.ens.psl.eu/~obenoist/refs/Silverman.pdf#page=227)

Over \(K=\mathbb Q(\omega,\sqrt[3]{4n})\), the module \(V\) is constant of dimension two. Restriction is injective because \(H^1(S_3,V)=0\). The normal subgroup of order three has vanishing first cohomology and fixes no nonzero vector. The image lies in two copies of the group of squareclasses in \(K^\times\) with even valuation outside the primes above \(6n\). The \(S\)-unit theorem and the ideal class exact sequence bound each dimension by \(O(1+\omega(n))+\log_2|\mathrm{Cl}(K)|\). The basis products from \(\mathbb Z[\omega]\) and \(\mathbb Z[\sqrt[3]{4n}]\) give an order of absolute discriminant \(27^3(4n)^4\). Minkowski gives a representative of norm \(O(n^2)\) in every ideal class. There are at most \(\tau_6(v)\) ideals of norm \(v\), by factoring prime ideals, so the number of such representatives is polynomial in \(n\). This proves the bound for \(D\). [Milne, Theorem 4.3](https://www.jmilne.org/math/CourseNotes/ANT.pdf#page=72)

The dual lattice \(\Lambda^*\otimes\mathbb Z_2\) is generated by the \(G\)-translates of \(D\) rows \(b_r\). Indeed its mod-two coinvariants are dual to \((\Lambda/2\Lambda)^G\), and the maximal ideal of \(\mathbb Z_2[G]\) is generated by \(2\) and the \(g-1\). Nakayama’s lemma therefore applies to lifts of a basis of the coinvariants. For a marked character with binary coordinates \(x_{s\ell}\), a sign change on a set \(U\subseteq\{1,\ldots,h\}\) multiplies \(P_s\) by \(\prod_{\ell\in U}(1-2x_{s\ell})\). Expand this product in each row evaluation of \(\sum c_sP_s\) modulo \(2^j\). For each \(T\subseteq U\) with \(|T|<j\) one only needs
\[
  \sum_s c_s b_r(P_s)\prod_{\ell\in T}x_{s\ell}\pmod{2^{\,j-|T|}}.
\]
All larger terms vanish. These quantities together use at most \(B_j(h)\) bits per row, so the marked combinations have at most \(2^{D B_j(h)}\) different images in \(\Lambda/2^j\Lambda\). Two of the \(2^m\) subset sums coincide modulo \(2^j\) when \(m>D B_j(h)\). Their difference is nonzero by orthogonality and positive height. The resulting division lifts through the odd torsion, on which multiplication by \(2^j\) is bijective. In particular \(B_2(h)=h+2\). [Nakayama’s lemma](https://stacks.math.columbia.edu/tag/00DV)

The small subsets also give a packing bound. Two different subsets of size at most \(2^j-1\) would differ in fewer than \(2^{j+1}\) entries. By (2) their images are distinct, so
\[
 \sum_{t=0}^{\min(m,2^j-1)}\binom mt\le 2^{D B_j(h)}.
\]
By (3) the same holds up to any radius \(t_0\) with \(2t_0<(\tfrac12-O(1/\log n))4^j\), using the absolute error constant in the lower bound. Long signed sums remain compatible with both necessary bounds.

### A threshold computable from rational descent and prime residues

Two refinements let one use a smaller threshold on an individual input. Write \(d_2=\dim_{\mathbb F_2}\mathrm{Sel}_2(E^-/\mathbb Q)\) and \(t_p=\dim_{\mathbb F_2}E^-[2](\mathbb Q_p)\). The invariant dimension in Theorem 4 satisfies
\[
 D\ \le\ d_2+1+t_2+t_3\ \le\ d_2+3.
\]
To check this, identify \(V\) with \(E^-[2]\) through the root correspondence in (1). The descended classes satisfy the rational Selmer condition at every \(p\nmid6n\), where the local Kummer image equals the unramified subgroup. At \(p\ge5\) dividing squarefree \(n\), the cubic \(z^3=4n\) is irreducible locally. Thus \(V(\mathbb Q_p)=0\), and self-duality and the local Euler characteristic give \(H^1(\mathbb Q_p,V)=0\). The real cohomology is zero because complex conjugation swaps two of the three nonzero elements of \(V\). Only \(2\) and \(3\) remain. At \(p=2,3\), put \(e_p=\mathbf1_{p=2}\). The local Euler characteristic and the Weil pairing give \(\dim H^1(\mathbb Q_p,V)=2t_p+2e_p\). The local Kummer image has dimension \(t_p+e_p\), since \(E^-(\mathbb Q_p)\) contains an open subgroup isomorphic to \(\mathbb Z_p\). Relaxing these two conditions therefore costs at most \(t_2+t_3+1\) dimensions. Neither local field contains \(\omega\), so each \(t_p\le1\). [Milne, *Arithmetic Duality Theorems*, I.2](https://virtualmath1.stanford.edu/~conrad/BSDseminar/refs/MilneADT.pdf#page=39)

The parameter \(h\) in the counting argument can be replaced by the affine dimension \(u\) of the selected characters in the character group of \(G\). Divide every character by the first one. This multiplies a translated row by a common sign, which preserves its vanishing, and the remaining characters span a space of dimension \(u\). Their values therefore require just \(u\) binary sign coordinates.

For squarefree \(n\) coprime to six, this gives a bound computable before the representations are known. Let \(\ell_1,\ldots,\ell_b\) be the primes dividing \(n\) congruent to \(1\bmod3\). Form a binary matrix \(A\) with rows indexed by the other prime factors \(p\) of \(n\), setting \((-1)^{A_{pi}}=(\ell_i/p)\) by the Legendre symbol. Every such \(p\) divides \(s\), since cubing is bijective modulo \(p\). Squarefreeness gives \(p\nmid n/s\). Reducing \(3\delta^2=4n/s-s^2\) at \(p\) shows \((\frac{n/s}{p})=(\frac3p)\). The binary indicators \(x_i=\mathbf1_{\ell_i\mid s}\) therefore solve a common affine system \(A(\mathbf1-x)=\kappa\), with \((-1)^{\kappa_p}=(3/p)\). It follows that \(u\le b-\operatorname{rank} A\). This combines the existing quadratic-character constraints with division by \(2^j\). In particular more than
\[
       (d_2+1+t_2+t_3)\bigl(2+b-\operatorname{rank} A\bigr)
\]
unordered representations force a signed quadruple with at least eight summands for sufficiently large \(n\). [Earlier quadratic-character rank bound](https://aixiv.online/abs/2612.02028)

### Distinct squareclasses for arbitrary integers

For **every** positive integer \(n\), more than \(C_j(\log(2n))^j\) distinct squareclasses among the sums \(s=a+b\) force a nonzero signed sum divisible by \(2^j\). For sufficiently large cube-free \(n\), every such signed sum using one point per squareclass has at least \(2^{j+1}\) summands. A general \(n\) can have several sums in a single squareclass, so this counts a different quantity from the total representation count.

Choose one positive representation per squareclass. The diagonal case has just one representation by Theorem 1. For all other \(n\), the proof of \(D\ll\log(2n)\) and the finite-difference calculation in Theorem 4 apply verbatim. Each selected \(P_s\) has positive height. Indeed its quadratic twist is the rational point \((-3s^2,9s^2\delta)\) on \(y^2=x^3+B\), where \(B=108ns^3>0\). Rational torsion on this curve has order dividing six. At every good prime \(p\equiv2\bmod3\) the reduction has \(p+1\) points since cubing permutes the residues. Dirichlet’s theorem permits \(p\equiv1\bmod\ell\) for each prime \(\ell\ge5\), \(p\equiv5\bmod12\) to exclude order four, and \(p\equiv2\bmod9\) to exclude order nine. Reduction is injective on prime-to-\(p\) torsion. A rational point of order three has \(x=0\), by the division polynomial \(3x(x^3+4B)\) and \(B>0\). Order six requires \(B\) to be both a square and a cube, by the multiples of orders three and two. After scaling to \(y^2=x^3+1\), adding \((-1,0)\) to \((0,\pm1)\) gives abscissa \(2\) for the points of order six. This excludes torsion at negative abscissa and nonzero ordinate. Distinct characters now give orthogonality and guarantee that the signed sum produced by counting is nonzero.

Finally, cube-freeness suffices for the height argument on \(F_n\) in Theorem 2. If a prime divided both \(A,B\), the primitive coordinates would have \(p\nmid W\), whereas \(p^3\mid A^3+B^3=nW^3\). The same \((\log n)/9+O(1)\) bounds therefore hold. On a list with distinct squareclasses, the sign tests still separate the terms and give (2).

## Forcing simultaneous division on both curves

**Theorem 5.** For a sufficiently large squarefree \(n\), choose \(m\) distinct unordered positive representations. Use their saturated lattice to define \(D\) as in Theorem 4. Write \(r=\operatorname{rank} E^-(\mathbb Q)\), take \(u\) to be the affine dimension of these \(m\) characters, and set \(B_0(u)=0\). When
\[
       m>D B_j(u)+r B_{j-1}(u),
\]
there are coefficients \(c_s\in\{0,\pm1\}\), not all zero, for which both \(\sum c_sP_s\) and \(\sum c_sT_s\) are nontorsion multiples of \(2^j\) in their respective fields. In fact **every** sum \(\sum c_s\chi_s(g)T_s\) is divisible by \(2^j\) over \(\mathbb Q\), for \(g\in G\). At depth two the threshold is \(D(u+2)+r\). The same bound from unramified squareclasses used in Theorem 4 gives \(r\le d_2\ll\log(2n)\), which proves the thresholds in the introduction.

**Proof.** Count the joint images of integer coefficient lists modulo \(2^j\) in the companion group and in all the rational sums indexed by \(g\). The companion projection has at most \(2^{D B_j(u)}\) images. On its kernel, each rational test costs one fewer binary digit. To see this, choose the \(u\) coordinates \(x_{s\ell}\) after dividing by a common character as above and put
\[
 A_T=\sum_s c_s\Bigl(\prod_{\ell\in T}x_{s\ell}\Bigr)T_s.
\]
For \(|T|<j\), the corresponding companion sum is divisible by \(2^{j-|T|}\). Choose \(g_\ell\) dual to the \(\ell\)-th basis character of the space of character differences, and write \(\chi_0\) for the common character that was divided out. The operator \(1-\chi_0(g_\ell)g_\ell\) restricts to \(x_{s\ell}=1\) with a factor of two. Cancel two at each step as in Theorem 2. Thus \(A_T\) is a rational double by (1). Its residue modulo \(2^{j-|T|}\) has at most \(2^{r(j-|T|-1)}\) possibilities, since the rational torsion has odd order. Expanding the signs shows that these residues determine every rational sum modulo \(2^j\). Their product has at most \(2^{rB_{j-1}(u)}\) values. This bounds the kernel of the joint projection and proves the claimed threshold by comparing the \(2^m\) subset sums.

For the resulting difference of subsets the companion sum is nontorsion by orthogonality. At least one rational sign translate is nontorsion as well. Indeed, summing the translates against any one \(\chi_i\) gives \(|G|c_iT_i\) by character orthogonality. For an active \(i\) this has positive height by Theorem 2. Choose a translate with positive rational height and replace \(c_s\) by \(c_s\chi_s(g)\). The companion sum becomes its Galois conjugate and retains its positive height and divisibility. The family of rational sign translates is permuted, proving the assertion.

**A stronger support bound after selecting the squareclasses.** Suppose distinct unordered pairs of selected characters have distinct products. Put \(H=(\log n)/9\), and let \(w\) be the number of nonzero coefficients from Theorem 5. We have \(\widehat h(T_s)=H+O(1)\) and \(\widehat h(T_s\pm T_t)\ge H-O(1)\) for \(s\ne t\). Hence \(|\langle T_s,T_t\rangle|\le H/2+O(1)\). For a uniform \(g\in G\), let \(Z=\widehat h(\sum c_s\chi_s(g)T_s)\). Character orthogonality and the orthogonality of distinct pair products give
\[
 \mathbb E Z=w(H+O(1)),\qquad
 \mathbb E Z^2=(\mathbb EZ)^2+4\sum_{s<t}c_s^2c_t^2\langle T_s,T_t\rangle^2.
\]
The right side of the second identity is at most \((\mathbb EZ)^2(3/2-1/(2w)+O(1/H))\). Every positive \(Z\) is at least \(4^j(H-O(1))\) by rational divisibility, so \(\mathbb E Z^2\ge4^j(H-O(1))\,\mathbb EZ\). Combining the inequalities gives \(w\ge (2\cdot4^j+1)/3-O(4^j/\log n)\). For fixed \(j\) and sufficiently large \(n\), the error drops out by integrality since \(4^j\equiv1\bmod3\).

Such a selection is possible inside every sufficiently large list. A maximal sublist with distinct pair products has size \(k\gg m^{1/3}\), since a new character can be forbidden only by an equality with a selected character or with a product of three selected characters. Thus \(m>C'_j(\log(2n))^{3j}\) forces a simultaneous nontorsion division involving at least \((2\cdot4^j+1)/3\) terms whose character pairs have distinct products. At \(j=2\) this gives **at least eleven terms** and simultaneous rational quadrupling under every Galois sign change.

## A rational quadruple whose companion has no quarter

Take \(n=35\cdot18162^3=209680989963480\), with pairs \((36324,54486)\) and \((8693,59347)\) in that order. On scaling \(E^-_n\) to \(E^-_{35}\), their points are \(T=(84,-252)\) and \(3T=(1009/9,-25327/27)\), with \(2T=(1596,63756)\). Thus \(T_1+T_2\) is a rational quadruple. The good reduction of \(T\) modulo \(11\) has no half. The doubling formula would require a root of \(x^4+5x^3+8x+6\) in \(\mathbb F_{11}\), and there is none.

By (1), \(P_1+P_2\) has a half. One such half has coordinates
\[
 \left(\frac{14493276+108972\sqrt{21189}}5,\quad
 \frac{1867344192\sqrt{10090}+12864471516\sqrt{210}}{25}\right).
\]
The sums \(90810=9\cdot10090\) and \(68040=324\cdot210\) have different squareclasses. A sign test therefore separates the two points. If \(P_1+P_2=4Q\), that test would make \(P_1\) a double, forcing \(T\) to be a rational double by (1). **The companion sum admits a half and no quarter** in any totally real multiquadratic field containing both square roots. The accompanying script checks the two cube sums, multiples, reduction and displayed half by exact arithmetic. [Verification script](../code/verify-descent.mjs)

## What the lattice constraints leave open

An abstract lattice can satisfy the binary equivalence and a comparable height gap while carrying superpolynomially many marked vectors. Take a Barnes–Wall lattice \(D\) of rank \(r=2^m\) and squared minimum one. Its kissing number is \(\prod_{j=1}^m(2^j+2)\). Choose shortest vectors \(v_i\), one per sign pair. They are primitive, so averaging over linear functionals on \(D/2D\) gives a subset of size \(M=r^{\Omega(\log r)}\) on which one functional is identically one. Consequently no odd number of these marks sums to zero modulo two, and distinct marks have distinct binary classes since \(\|(v_i-v_j)/2\|<1\). [Nebe, Lemma 3.5](https://www.math.rwth-aachen.de/~Gabriele.Nebe/papers/BW.pdf#page=7)

Give the \(M\) coordinates different sign characters \(\chi_i\) labelled by \((x,x^3)\), with \(x\) distinct and nonzero in a sufficiently large binary field. Different unordered pairs of labels have different sums, because \(x+y\) and \(x^3+y^3\) recover \(xy\). On the elementary abelian group dual to these labels set
\[
 \Gamma=\{c\in\mathbb R^M:Y_g=\sum_i c_i\chi_i(g)v_i\in D\ \text{for every }g\}.
\]
It contains the orthonormal coordinate vectors \(e_i\), and character averaging gives \(|G|c_iv_i\in D\), so \(\Gamma\) is a lattice. For integer \(b\), membership \(b\in2\Gamma\) is equivalent to \(\sum b_i v_i\in2D\), since all signs coincide modulo two. Indeed at every depth \(b\in 2^j\Gamma\) is equivalent to \(\sum b_i\chi_i(g)v_i\in2^j D\) for every \(g\), directly by the definition of \(\Gamma\). Thus this model realizes even the simultaneous rational divisibilities in Theorem 5. The dual lattice is generated by sign translates of the rows \((\langle u,v_i\rangle)_i\) for \(u\) in a basis of \(D^*\). Passing to mod-two coinvariants identifies all translates. By duality its invariant binary space therefore has dimension at most \(r\).

Write \(S=\sum c_i^2\). Orthogonality gives \(\mathbb E_g\|Y_g\|^2=S\). The pair characters are also orthogonal, and \(|\langle v_i,v_j\rangle|\le1/2\) follows from the minima of \(v_i\pm v_j\). Thus
\[
 \mathbb E_g\|Y_g\|^4=S^2+4\sum_{i<j}c_i^2c_j^2\langle v_i,v_j\rangle^2
 \le \tfrac32 S^2 .
\]
Every nonzero \(Y_g\) has squared norm at least one, hence \(S\le\tfrac32S^2\). **The companion lattice has squared minimum at least \(2/3\)** and still carries \(r^{\Omega(\log r)}\) orthogonal marks with the prescribed halving relations.

One can even attain minimum one. Use \(O(\log M)\) maps to 13 colors such that each set of 13 indices has different colors under some map. Independent random maps work by a union bound, since each succeeds on a fixed set with probability \(13!/13^{13}\). Intersect \(\Gamma\) with the tests \(Z=2\sum_{i\in B}c_i\chi_i(g)\in\mathbb Z\) for every color class \(B\) and sign change \(g\). These tests accept every \(b/2\), preserving the halving equivalence. Put \(S_B=\sum_{i\in B}c_i^2\). The same pair-character calculation gives \(4S_B=\mathbb EZ^2\le\mathbb EZ^4\le3(4S_B)^2\). Thirteen occupied colors therefore cost at least \(13/12\). Smaller supports are separated by one map, so \(2c_i\) are integers. Squared length below one would require one to three entries of magnitude \(1/2\), contradicting the binary properties of the \(v_i\). The \(e_i\) attain one and the added rows increase the invariant dimension by only \(O(\log M)=O(r)\).

Failure of the logarithmic bound on squarefree inputs would therefore force actual signed divisions at every fixed depth along a subsequence. The height estimates force those sums to have long support. The remaining arithmetic question is whether so many characters from divisors \(s=a+b\) of one integer can occur together. The lattice demonstrates the room left by the binary and metric constraints, while the explicit example limits the information that can be transferred from rational quadruples.

For the unrestricted count \(R(n)\), the existing conditional conclusion still applies. Pasten’s weak logarithmic-error conjecture for the fixed Fermat elliptic curve in degree at most three would bound the ranks of the cubic twists uniformly. Canonical-height packing would then give \(R(n)\ll(1+\log n)^C\) for an absolute \(C\). The conjectural input in that proof remains open. [Earlier conditional proof](<Two cube representation bounds.md>) · [Pasten, Theorem 3.3](https://arxiv.org/html/1805.11205v2#S3)

