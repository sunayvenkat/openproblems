# Signed divisibility with repeated squareclasses

Let \(a_i^3+b_i^3=n\) be \(M\) distinct unordered positive representations, oriented once each. Write \(s_i=a_i+b_i\), let \(L=\mathbb Q(\sqrt p:p\mid n)\), and let \(G=\operatorname{Gal}(L/\mathbb Q)\). Put
\[
 P_i=(-3s_i,9(a_i-b_i)\sqrt{s_i})\in E^+(L),\qquad
 T_i=(12n/s_i,36n(a_i-b_i)/s_i)\in E^-(\mathbb Q)
\]
on \(E^+:y^2=x^3+108n\) and \(E^-:y^2=x^3-432n^2\). Write \(\chi_i\) for the character through which \(G\) acts on \(P_i\). The \(\chi_i\) may repeat arbitrarily.

## How many simultaneous divisibility tests are independent?

### Takeaway

Choose any characters \(\eta_i\) of an auxiliary group \(H=(\mathbb F_2)^b\). For \(c\in\mathbb Z^M\) set
\[
 P(h,c)=\sum_i c_i\eta_i(h)P_i,\qquad
 T(g,h,c)=\sum_i c_i\chi_i(g)\eta_i(h)T_i .
\]
Fix \(j\ge1\). Reduce these vectors in their respective groups modulo \(2^j\) and retain every \(h\) and every \((g,h)\). The resulting homomorphism \(\Phi\) has
\[
 \log_2|\operatorname{im}\Phi|
 \ \le\ K:=D B_j(u)+r B_{j-1}(u),\quad
 B_j(u):=\sum_{t=0}^{\min(u,j-1)}(j-t){u\choose t},\quad B_0=0.
\]
Here \(u=\omega(n)+b\), \(r=\operatorname{rank}E^-(\mathbb Q)\), and \(D=\dim_{\mathbb F_2}(\Lambda/2\Lambda)^G\), for the saturated span \(\Lambda\) of the \(P_i\) in the free Mordell–Weil group over \(L\). Both \(r,D\ll\log(2n)\). The auxiliary signs enter \(u\) alone.

### Cited findings

For any integers \(q_i\), the earlier descent proves
\[
 \sum q_iP_i\in2E^+(L)\quad\Longleftrightarrow\quad
 \sum q_iT_i\in2E^-(\mathbb Q).
 \tag{1}
\]
Indeed if \(z=\sqrt[3]{4n}\), the ratios of the corresponding three complete two-descent coordinates on the two marked points equal \((z\omega^k/\sqrt{s_i})^2\), \(k=0,1,2\). The classes agree over the common splitting field. The odd degree trace and uniqueness of a half bring divisibility back to the indicated fields. [Earlier report, Theorems 1, 4 and 5](<../../reports/Divisibility among cube representations.md>) · [Silverman, Proposition X.1.4](https://www.math.ens.psl.eu/~obenoist/refs/Silverman.pdf#page=328)

We can assume \(n\) is neither a cube nor twice a cube. A cube has no positive representation by Fermat's theorem for exponent three, and twice a cube has only its diagonal. For the remaining inputs the cubic \(z^3=4n\) is irreducible, so \(L\) has no nonzero two-torsion on either curve. Every \(P_i\) is nontorsion by the rational quadratic twist with positive constant coefficient and negative marked abscissa, as in the earlier report. Every \(T_i\) is nontorsion as well. Rational torsion on \(y^2=x^3+B\) has exponent dividing six by reductions at good \(p\equiv2\bmod3\). For \(B=-432n^2\), rational two-torsion would make \(4n\) a cube. Rational three-torsion would require \(x=0\), which is impossible over the reals here, or \(x^3=1728n^2\), which makes \(n\) a cube. Passing from the free groups back to the actual curves preserves every \(2^j\)-divisibility condition because odd torsion is uniquely \(2^j\)-divisible. [Darmon and Merel, main theorem](https://perso.imj-prg.fr/loic-merel/wp-content/uploads/merel-pub/winding.pdf#page=2) · [Earlier report, distinct squareclasses for arbitrary integers](<../../reports/Divisibility among cube representations.md>)

For the rank bounds, saturation injects \(\Lambda/2\Lambda\) into the ambient mod-two quotient. Its invariant Kummer classes descend to \(\mathbb Q\) by inflation–restriction since \(E^+[2](L)=0\), and are unramified away from \(6n\). Restricting to the degree-six splitting field gives two groups of squareclasses of even valuation outside \(6n\). The order-three subgroup has zero invariants and zero positive cohomology on two-torsion, so this restriction has trivial kernel. The \(S\)-unit rank is \(O(1+\omega(n))\), and the logarithm of the class number is \(O(\log(2n))\) by Minkowski, since the field discriminant is polynomially bounded in \(n\). Rational Kummer classes for \(E^-\) have the same bound. This argument applies to arbitrary prime valuations in \(n\). [Earlier report, Theorem 4](<../../reports/Divisibility among cube representations.md>) · [Milne, Minkowski’s theorem and the class group](https://www.jmilne.org/math/CourseNotes/ANT.pdf#page=72)

The rational rank admits the stronger bound \(r\ll1+\omega(d_0)\), where \(n=d_0m^3\) with \(d_0\) cube-free. The rational Fermat cubic has the same rank as its model with parameter \(d_0\). In the paired degree-three descents on the rational curve and its isogenous partner the Kummer fields are \(\mathbb Q(\sqrt{-3})\) and \(\mathbb Q\). The images have valuations divisible by three away from \(6d_0\), by good reduction and the étale degree-three isogeny at such primes. These fields have class number one and bounded unit rank. The sum of the two Kummer dimensions, which bounds \(r\), is thus \(O(1+\omega(d_0))\). The direct Eisenstein descent sharpens this to \(r\le2h+i+2\), with \(h,i\) the numbers of split and inert primes of \(d_0\). The field in the bound for \(D\) also depends only on \(d_0\), so \(D\ll1+\omega(n)+\log(2d_0)\). [Cohen and Pazuki, Proposition 2.2 and Corollary 4.3](https://arxiv.org/pdf/0903.4963#page=5) · [Earlier direct Eisenstein descent](../height-root-spherical-code.md)

### Inferences

The dual lattice \(\Lambda^\vee\otimes\mathbb Z_2\) is generated by \(G\)-translates of \(D\) rows. Indeed its mod-two coinvariants are dual to \((\Lambda/2\Lambda)^G\), and Nakayama applies over the local ring \(\mathbb Z_2[G]\). Let \(z_i\in\mathbb F_2^u\) encode the product character \((\chi_i,\eta_i)\). For a row \(b_\nu\), all translates and artificial sign choices come from expanding
\[
 \sum_i c_i b_\nu(P_i)\prod_{\ell\in U}(1-2z_{i\ell})
\]
over \(U\subseteq[u]\). A degree-\(t\) monomial needs at most \(j-t\) bits when \(t<j\), and vanishes when \(t\ge j\). Thus the companion outputs have at most \(2^{D B_j(u)}\) possible values. [Nakayama’s lemma](https://stacks.math.columbia.edu/tag/00DV)

Now take \(c\) in the kernel of all companion outputs. All genuine translates \(gP(h,c)\) are also \(2^j\)-divisible. For \(S\subseteq [u]\), apply the alternating sum over translates changing precisely the coordinates in a subset of \(S\). Up to overall sign, this yields
\[
  2^{|S|}\sum_i c_i z_{i,S}P_i\in2^j E^+(L),
  \qquad z_{i,S}=\prod_{\ell\in S} z_{i\ell}.
\]
For \(|S|<j\), cancellation gives a double. By (1), \(\sum_i c_i z_{i,S}T_i\) is a rational double. Its image modulo \(2^{j-|S|}\) has at most \(2^{r(j-|S|-1)}\) choices. These residues determine all rational outputs by the same expansion. Multiplying the number of companion outputs by the rational image size on their exact kernel proves the estimate. It uses just one application of (1) at each monomial.

One can save another bit on many companion rows. Put \(k=\dim_{\mathbb F_2}\operatorname{span}\{[T_i]\}\), where the classes are reduced modulo two, and \(A_m(u)=\sum_{t=0}^{\min(m,u)}\binom ut\). By (1) and saturation \(k\) is also the dimension of the space of marked companion classes in \(\Lambda/2\Lambda\). Marked classes are invariant since negation is trivial modulo two. Thus \(k\le\min(D,r)\). For each monomial of degree \(t<j\), the \(D\) row values modulo \(2^{j-t}\) have at most \(2^k\) possible vectors of least significant bits, with at most \(D(j-t-1)\) additional bits. Combined with the rational kernel estimate this gives
\[
 \log_2|\operatorname{im}\Phi|\ \le\
 K'=(D+r)B_{j-1}(u)+k A_{j-1}(u)
     = K-(D-k)A_{j-1}(u).
\]
This improvement also follows directly in the base case \(j=1\), when every sign disappears and the joint image has dimension exactly \(k\).

### Gaps

Changing a coordinate of \(H\) changes the coefficients. It need not define an endomorphism of \(\Lambda\). The alternating sum is valid because all those separate coefficient choices were imposed. The argument gives one saved bit per rational coordinate and monomial. A second saving would require an additional arithmetic input.

## Can the same signs make both divided points nontorsion?

### Takeaway

Yes. With just \(b=2d\) artificial bits, \(d=\lceil\log_2(M+1)\rceil\), support of size at least three guarantees a good \(h\) for every prescribed \(g\). More artificial bits make a proportion tending to one of the \(h\)'s good for each \(g\).

### Cited findings

Under fully independent signs, a linear form with \(v\) nonzero real coefficients has zero probability at most \(2^{-v}\binom v{\lfloor v/2\rfloor}=O(v^{-1/2})\). Indeed, after flipping signs to make coefficients positive, subsets yielding the same value form an antichain. Counting maximal chains proves Sperner's inequality. This argument is the standard Littlewood–Offord estimate. Limited independence can also be treated by a halfspace approximation theorem. The block construction below gives the needed quantitative bound directly. [Erdős, *On a lemma of Littlewood and Offord*](https://www.renyi.hu/~p_erdos/1945-04.pdf) · [Diakonikolas and coauthors, Theorem 1.2](https://www.ccs.neu.edu/home/viola/papers/bifh-final.pdf#page=2)

### Inferences

Choose distinct nonzero \(x_i\in\mathbb F_{2^d}\) and label each \(\eta_i\) by \((x_i,x_i^3)\), with the character defined through the nondegenerate absolute-trace pairing. Distinct unordered pairs of indices produce distinct pair characters. The pair sum gives \(s=x+y\ne0\) and \(x^3+y^3=s^3+xys\), recovering \(xy\) and thus \(\{x,y\}\). No pair character is trivial.

Take a signed \(c\in\ker\Phi\) of support \(w\ge3\). On each free rational vector space choose a real linear functional nonzero on every active mark, by avoiding finitely many hyperplanes. For fixed \(g\), evaluations become \(A(h)=\sum\alpha_i\eta_i(h)\) and \(B(h)=\sum\beta_i\eta_i(h)\), with every active \(\alpha_i,\beta_i\ne0\). If their product vanished identically, character independence would give \(\alpha_i\beta_k+\alpha_k\beta_i=0\) for all distinct active indices. Every pair of ratios \(\beta_i/\alpha_i\) would then be opposite, impossible for three indices. An \(h\) with \(A(h)B(h)\ne0\) makes both points nontorsion. Multiplying the coefficients by \(\eta_i(h_0)\chi_i(g_0)\) translates the output families and applies \(g_0\) to the companion curve, preserving all divisibilities.

For the density version take \(1\le q\le M\) balanced blocks of indices of sizes \(\lfloor M/q\rfloor\) or \(\lceil M/q\rceil\). Use \(q\) independent outer block signs \(\delta_B\) and one globally eight-wise independent family of inner signs \(\xi_i\), independent of the outer signs. Put \(\eta_i=\delta_{B(i)}\xi_i\). All are characters of a space of dimension \(b=q+8d\). Indeed the inner signs are
\[
 \xi_i=(-1)^{\operatorname{Tr}(\sum_{\nu=0}^{7}h_\nu x_i^\nu)}
 \quad(h_0,\ldots,h_7\in\mathbb F_{2^d}),
\]
and Vandermonde interpolation proves independence at up to eight indices.

Fix either scalar projection, with nonzero active coefficients \(\alpha_i\), and let \(v\) be the number of blocks meeting the support. For each such block put
\[
 V_B=\sum_{i\in B}\alpha_i^2,\qquad
 U_B=\frac{(\sum_{i\in B}\alpha_i\xi_i)^2}{V_B},
\]
where inactive coefficients are zero. The exact moment equalities up to order eight give \(\mathbb EU_B=1\), \(\mathbb EU_B^2\le3\), \(\mathbb EU_B^4\le105\). The bounds follow by pairing indices in every nonvanishing even-moment monomial and summing over the three or 105 pairings. For two different blocks the \(U_B\)'s are uncorrelated, and their squares are also uncorrelated. Indeed the cross products have degrees at most four and eight, and the two sets of indices are disjoint. Chebyshev gives \(\sum U_B\ge v/2\) and \(\sum U_B^2\le4v\) except on a set of probability \(O(v^{-1})\). Cauchy–Schwarz now shows that at least \(v/16\) block subtotals are nonzero. Conditional on the inner signs, the independent outer signs bound the probability that their signed sum is zero by \(O(v^{-1/2})\). The same bound holds unconditionally.

Apply this to each scalar projection. For every fixed genuine \(g\), at least \(1-O(v^{-1/2})\) of all \(h\) make both points nontorsion. If \(w\ge M/10\), then \(v\ge w/\lceil M/q\rceil\ge q/20\). Averaging gives an \(h_0\) for which \(P(h_0,c)\) is nontorsion and \(1-O(q^{-1/2})\) of the rational \(g\)-translates are nontorsion, once \(q\) is large enough. Twist by \(\eta_i(h_0)\chi_i(g_0)\) for a good \(g_0\) to make the identity translate good.

### Gaps

The quantifiers here put \(g\) before the set of good \(h\)'s. Averaging gives a common \(h_0\) for a large proportion of \(g\)'s. It does not produce simultaneous nonvanishing at every \(g\).

## Which uniform counting and height consequences follow?

### Takeaway

For each fixed \(j\ge1\), put \(L_0=\log(2n)\) and \(L_1=1+\log\log(3n)\). There exists \(C_j\) such that
\[
             M\ \ge\ C_j\,(L_0/L_1)^j
\]
forces a signed combination of at least \(M/10\) distinct marks that is a nontorsion \(2^j\)-multiple on both original elliptic curves. All artificially and genuinely translated outputs above remain divisible. As \(n\to\infty\) at this threshold, the coefficients may be chosen so that a \(1-o(1)\) fraction of the genuine \(g\)-translates are simultaneously nontorsion. The statement is uniform over choices of imprimitive and primitive representations and includes repeated squareclasses.

### Cited findings

The elementary divisor bounds \(\omega(n)\ll L_0/L_1\) and \(\log\tau(n)\ll L_0/L_1\) suffice. For the latter, with \(n=\prod p^{e_p}\) split at \(p=\sqrt{\log n}\). The smaller primes cost \(O(\sqrt{\log n}\log\log n)\) in \(\sum\log(1+e_p)\), and the remaining primes cost \(O(\log n/\log\log n)\), since \(\log(1+e)\le e\log2\). The former follows from \(2^{\omega(n)}\le\tau(n)\). Each \(s_i\) divides \(n\) and determines \((a_i-b_i)^2\), so \(M\le\tau(n)\).

### Inferences

Use either image bound, denoted by \(K_*\). A largest fiber of \(\Phi\) in \(\{0,1\}^M\) has size at least \(2^{M-K_*}\). If this exceeds \(\sum_{q<w}{M\choose q}\), it contains two subsets whose difference \(c\) has at least \(w\) nonzero coefficients. In particular \(M\ge2K_*+O(1)\) gives support at least \(M/10\), since the binary entropy at \(0.1\) is below \(1/2\). For a minimal support-four version, one may instead append \(d+1\) binary checksum bits using distinct columns \((1,v_i)\); this excludes support sizes one through three in any collision, so \(M>K_*+d+1\) suffices.

Take \(q=\max(1,\lfloor L_0/L_1\rfloor)\). The hypothesis, with \(C_j\) large, ensures \(q\le M\). The divisor bound gives \(u=\omega(n)+8d+q\ll L_0/L_1\) for the entire range of \(M\). For \(j=1\) use \(K'=k\ll L_0/L_1\). For \(j\ge2\), use \(A_{j-1}(u)\ll_j(1+u)^{j-1}\), \(B_{j-1}(u)\ll_j(1+u)^{j-2}\), \(D\ll L_0\) and \(r,k\ll L_0/L_1\). This gives \(K'\ll_j(L_0/L_1)^j\), since \(L_0\ll(L_0/L_1)^2\). A sufficiently large \(C_j\) ensures \(M\ge2K'+O(1)\). The previous section now gives a good-translate proportion of at least \(1-O(\sqrt{L_1/L_0})\).

There is an input-sensitive improvement because the outer block coordinates are mutually exclusive on each mark. Put \(u_0=\omega(n)+8d\) and let \(K'_j(u_0)\) denote the improved index bound in the first section, with \(K'_0=0\). Monomials with no outer coordinate contribute \(K'_j(u_0)\). Those containing one specified outer coordinate contribute at most \(K'_{j-1}(u_0)\), since their available precision drops by one. Products containing two outer coordinates vanish. Consequently the bound for \(q\) blocks is
\[
 K'_j(u_0)+q K'_{j-1}(u_0).
\]
If \(M\ge4K'_j(u_0)+O(1)\), take \(q=\max(1,\lfloor M/(8(1+K'_{j-1}(u_0)))\rfloor)\). This yields a good-translate proportion \(1-O(\sqrt{(1+K'_{j-1}(u_0))/M})\). If the exceptional bound times the number of distinct genuine sign patterns is strictly below one, averaging or the union bound yields one auxiliary sign choice good at every genuine pattern. Flipping an individual outer block sign shows that all its separate block sums are simultaneously \(2^{j-1}\)-divisible for every genuine and inner translate. This follows by subtraction and cancellation of two on each curve.

A height restriction follows for the rational division. Write \(n=d_0m^3\) with \(d_0\) cube-free, and \(g_i=\gcd(a_i,b_i)\). Let \(\mu(d_0)\) denote the least positive canonical height on the rational Fermat cubic with parameter \(d_0\). Then
\[
 \sum_{c_i\ne0}\widehat h(T_i)\ge
       4^j\mu(d_0)\bigl(1-O(q^{-1/2})\bigr),\qquad
 9\widehat h(T_i)=\log(n/g_i^3)+O(1),\qquad
 9\mu(d_0)\ge\log d_0-O(1).
\]
The first follows by averaging \(\widehat h(T(1,h,c))\) over the pairwise independent signs, cancelling each off-diagonal pairing, and bounding nontorsion divided points below by \(\mu(d_0)\). For the height identities, transfer the primitive homogeneous triple \([a_i/g_i:b_i/g_i:m/g_i]\) of the rational Fermat cubic to the fixed Fermat cubic by multiplying the third coordinate by \(\sqrt[3]{d_0}\). As \(\gcd(a_i/g_i,b_i/g_i)=1\), every finite contribution to projective height is zero and the archimedean maximum is \(n^{1/3}/g_i\). The hyperplane divisor is three times the origin flex, giving projective height \(3\widehat h+O(1)\) with an absolute error. For arbitrary rational points on the cube-free cubic, the first two coordinates are again relatively prime in a primitive homogeneous triple, and the maximum is at least \(d_0^{1/3}\). [Earlier report, Theorem 2](<../../reports/Divisibility among cube representations.md>) · [Silverman, Chapter VIII.9](https://www.math.ens.psl.eu/~obenoist/refs/Silverman.pdf)

### Gaps

The large support in this result can itself pay for the \(4^j\) height cost. Even with many nontorsion translated divisions, an additional pointwise height, support, or arithmetic restriction is needed to bound \(M\) as asked in Erdős 829.
