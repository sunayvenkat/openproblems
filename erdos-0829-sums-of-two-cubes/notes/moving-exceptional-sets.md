# How much uniformity in an exceptional set would answer Erdős 829?

Write \(n=dm^3\) with \(d>0\) cube-free and \(H_n=\log(2n)\). On \(F_d:x^3+y^3=d\) let \(q(P)\) denote the reduced common denominator of a positive rational point. Its scaled point belongs to \(E=F_1\) over \(\mathbb Q(\sqrt[3]{d})\). The fourfold from the previous proof associates a rational quotient point to a tuple of four such points. The conclusions below use the same product polarization after lifting closed sets to \(E^4\). [Fourfold construction](high-rank.md)

## A single exceptional set at each height would force bounded ranks

**Proposition.** Fix an arity \(k\ge2\) and constants \(A,C\ge0\). Suppose that for every large height cutoff \(B\) there is a proper algebraic locus of projective degree \(O(B^A)\) in \(E^k\) containing the scaled positive tuples that arise from a common integer \(n\) with \(H_n\le B\) and with \(\gcd(q(P_1),\ldots,q(P_k))>B^C\). Then
\[
 \operatorname{rank} F_d(\mathbb Q)\le 2(A+C)
\]
for every positive cube-free \(d\). The same argument permits the locus to depend on \(d\) and on a designated common divisor \(g\), as long as its degree is \(O_d(B^A)\) with absolute \(A\). A further polynomial factor \(g^b\) in that degree replaces \(C\) by \((b+1)C\). The conclusion also holds for one locus per dyadic height shell.

**Proof.** Fix \(d\) of positive rank \(r\), fix a basis of its free Mordell–Weil group, and let
\[
 \Gamma_g=\{O\}\cup\{P:g\mid q(P)\}.
\]
It is the intersection of the formal-group congruence subgroups used in the main manuscript. On the integral model \(Y^2-dY=X^3\), good primes \(p\) give the local index
\[
 [E_d(\mathbb Q_p):E_{d,e}(\mathbb Q_p)]
  =\#E_d(\mathbb F_p)\,p^{e-1}
  \le p^e(1+p^{-1/2})^2.
\]
This uses the successive formal quotients from level one onward and the Hasse bound. Each of the finitely many bad primes contributes \(O_d(p^e)\) by the same successive quotients and the finite index of level one. Restriction of the product local quotient map to \(F_d(\mathbb Q)\) through its degree-three isogeny gives
\[
 [F_d(\mathbb Q):\Gamma_g]\le g^{1+o_d(1)}\quad(g\to\infty).
\]
Indeed, for every \(\epsilon>0\) the factors \((1+p^{-1/2})^2\) are at most \(p^\epsilon\) outside a finite set, and the remaining product is bounded. [Local formal-group filtrations](https://pub.math.leidenuniv.nl/~strengtc/mthesis.pdf)

Choose a compact arc \(I\) strictly inside \(x,y>0\) on the real elliptic curve. Multiples \(P_0\) of any nontorsion rational point fall in \(I\) infinitely often by equidistribution on the connected real group. Their denominators \(g=q(P_0)\) tend to infinity along a subsequence. For fixed \(\delta>0\) set \(H=g^{1/(C+\delta)}\). Positivity and the height identity imply that the canonical height of \(P_0\) is \(O_d(1+\log g)\), negligible compared with \(H\).

The coefficient box of side length \(\lfloor\sqrt H\rfloor\) contains \(\gg_d H^{r/2}\) distinct points of canonical height \(O_d(H)\). Partition it by cosets of \(\Gamma_g\), and again by a fixed finite set of small real arcs, each of diameter less than the distance from \(I\) to the boundary of \(x,y>0\). Subtract one anchor in a most populous cell and add \(P_0\). This produces a set \(T\) of distinct positive points in \(\Gamma_g\), all of height \(O_d(H)\), with
\[
 |T|\gg_d H^{r/2}g^{-1-o_d(1)}
       =H^{r/2-C-\delta-o_d(1)}.
\]
The real-arc partition and the translate by \(P_0\) are what make *every member* positive.

For every \(k\)-tuple from \(T\), clear its denominators by taking their least common multiple \(m_{\rm tuple}\). Its logarithm is \(O_{d,k}(H)\) because each positive point has \(\log q=O_d(H)\). Therefore \(d m_{\rm tuple}^3\) has logarithmic height at most \(B=K_{d,k}H\). The common divisor \(g=H^{C+\delta}\) eventually exceeds \(B^C\). The single exceptional locus at \(B\) must contain the entire scaled Cartesian power \(T^k\), even though distinct tuples may have different clearing multipliers.

For a fixed embedding of \(E^k\), every proper locus of total degree \(D\) is contained in a hypersurface of degree \(O_k(D)\) that does not contain \(E^k\). One obtains such a hypersurface by a generic linear projection of each component to dimension one greater than that component, taking the equation of its image and multiplying over the components. The projection can be chosen to keep one fixed point of \(E^k\) outside the resulting hypersurface. Under a Segre product embedding, the pullback is a nonzero section of \(\mathcal L^{\boxtimes k}\) with \(\deg\mathcal L=O_k(D)\). As in the fourfold proof, evaluation on \(T^k\) is injective if \(|T|>\deg\mathcal L\). Thus \(|T|=O_k(B^A)\). Comparison of exponents followed by \(\delta\downarrow0\) proves the proposition. A union across dyadic shells up to \(B\) has total degree \(B^{A+o(1)}\) and gives the same conclusion.

This obstruction applies to the suggested logarithmic error \(h_K\ll\log h_A\) with polynomially complex exceptional sets even if the assertion is restricted to positive tuples. A related published precedent is Pasten's Theorem 3.2, which shows that Lang's error-term conjecture for curves implies Honda's rank conjecture. The latter bounds ranks of these twists because all their rational points embed into \(E(\mathbb Q(\sqrt[3]{d}))\), and these extensions have degree at most three. Theorem 3.3 gives an even closer precedent. Its weaker error-term Conjecture 2.3 for the single elliptic curve \(E\) and degree parameter three already implies a uniform bound on its rank over all extensions of degree at most three. [Pasten](https://arxiv.org/html/1805.11205v2#S3)

## A separately chosen locus for every integer repackages the question

Suppose instead each \(n\) has its own degree-\(O(H_n^A)\) exceptional set containing every positive tuple with
\[
 d^{1/3}\gcd(q(P_1),\ldots,q(P_k))>H_n^C.
\]
This property is equivalent to the existence of some fixed polylogarithmic bound for \(R(n)\). The choice of degree and constants can be different in the two formulations.

For the forward implication set \(B=H_n^C\). If \(d^{1/3}>B\) the entire grid is in the locus and the section argument applies directly. Otherwise \(d^{1/3}\le B\), and the total number of positive points with \(q\le B\) is \(O((1+B)^3)\), by summing the possible numerators \(U\le d^{1/3}q\). For the remaining \(q>B\), assign a divisor as follows. If a full prime power in \(q\) exceeds \(B\), assign the smallest power of that prime exceeding \(B\). This gives at most \(\omega(m)\) choices. Otherwise multiply the full prime-power factors of \(q\), in a fixed order, until crossing \(B\); the assigned product lies in \((B,B^2]\). This gives at most \(B^2\) further choices. Every class has common divisor greater than \(B\), so its size is \(O(H_n^A)\) by Cartesian evaluation. Since \(\omega(m)\ll H_n\), the result is polynomial in \(H_n\). The exceptional cases \(B=1\) or empty classes are covered by the same bound with \(1+B\).

Conversely, a polylogarithmic bound for \(R(n)\) lets one take the union of the loci \(\{P\}\times E^{k-1}\) over all scaled representation points, adding all conjugates if necessary. The degree is \(O_k(R(n))\), and this set contains every tuple. Thus full freedom to choose \(Z_n\) leaves the original difficulty in the asserted degree. If the threshold omits \(d^{1/3}\), the same forward implication holds on adding a uniform bound for primitive representations to treat the small \(q\)'s; that bound already follows from qualitative Lang–Vojta as explained previously.

## What a polynomial estimate in the whole set of primes would imply

Let \(\mathcal U\) be a fixed integral model of the log-general-type fourfold obtained by removing the strict infinity boundary in the earlier proof. Enlarge a fixed finite set \(S_0\) so all its constructions work over \(\mathbb Z[S_0^{-1}]\). For any tuple of positive points on a twist, its membership in \(\mathcal U(\mathbb Z[S^{-1}])\), for \(S\supset S_0\), holds exactly when all four denominators have the same valuation at every \(p\notin S\). To see this, if some factors meet infinity and others do not, the tuple meets the strict boundary away from the center of the blowup. If all four meet infinity, the blowup direction lies off the strict boundary precisely when their four valuations of the four infinity parameters coincide. Their valuations are \(v_p(d)/3+v_p(q_i)\), so the condition is equality of \(v_p(q_i)\).

For this particular \(\mathcal U\), let \(\kappa_{\mathcal U}(S)\) be the least degree of a hypersurface on \(E^4\), nonzero on \(E^4\), containing lifted tuples from all of \(\mathcal U(\mathbb Z[S^{-1}])\). One may include finitely many fixed exceptional components without affecting orders of growth. A bound
\[
 \kappa_{\mathcal U}(S)\ll \left(1+\sum_{p\in S}\log p\right)^A
\]
would imply the full Erdős conjecture, as \(S=S_0\cup\{p:p\mid m\}\) captures every tuple of its representations and \(\sum_{p\mid m}\log p\le\log m\). It would also bound the number of positive points whose common denominator outside \(S\) equals any single value, independently of valuations inside \(S\), of their common outside denominator, of \(d\), and of the rank. Qualitative Lang–Vojta asserts finiteness of \(\kappa_{\mathcal U}(S)\) for each fixed \(S\). It provides no such dependence on \(S\). The rank obstruction above uses a locus uniform over *all* denominators with a given divisor \(g\), whereas this formulation can depend on the full union of prime supports outside the common part. The obstruction does not by itself disprove the displayed estimate.

In rank one this uniformity in the whole support is already elementary for the represented fibers. Let \(P\) generate the rational point group of a positive-rank cube-free twist. For every index \(j\ge2\), Everest, Ingram and Stevens show that \(q(jP)\) has a prime absent from all earlier denominators. Among indices sharing the same denominator outside \(S\), the primitive prime of every member after the first must belong to \(S\), since otherwise it already divides the first member. The corresponding primes are distinct. Including both signs gives at most \(2(|S|+1)\) points, with an absolute constant and no restriction on the common denominator outside \(S\). [Everest, Ingram and Stevens, Theorem 1.1](https://arxiv.org/abs/math/0703553)

On the other hand the exponent \(A\) in the specialized \(S\)-estimate would have to be at least \(r/(r+2)\) for each rank \(r\) occurring. Indeed, a coefficient box of side \(J\) on any fixed rank-\(r\) twist contains \(\gg_d J^r\) positive points, each with \(\log q\ll_d J^2\). Let \(S_J\) be the union of their denominator primes and \(S_0\). Then \(\sum_{p\in S_J}\log p\ll_d J^{r+2}\), while Cartesian evaluation forces \(\kappa_{\mathcal U}(S_J)\gg_d J^r\). These costs tend to infinity by the finiteness of \(S\)-integral points on any one fixed affine elliptic curve. Thus when the ranks are unbounded this argument excludes every \(A<1\), though it supplies no contradiction to \(A\ge1\).

A general polynomial estimate of this kind for every log-general-type variety is false. On \(\mathbb P^1\setminus\{0,1,\infty\}\) a proper exceptional locus is finite. The elementary smooth-number and Roth–Varnavides construction in the linked notes gives, for arbitrary fixed \(u\), sets \(S=\{p\le y\}\) with \(\gg_u y^u\) positive rational \(S\)-unit solutions of \(x+(1-x)=1\), whereas \(\sum_{p\in S}\log p\asymp y\). Thus ordinary Lang–Vojta and a generic polynomial quantification cannot supply the fourfold estimate. The literature reviewed here does not establish that specialized bound or identify it as a standard conjecture. Classical quantitative estimates for elliptic \(S\)-integral points retain exponential dependence on the rank or the number of allowed primes. [Smooth-unit construction and primary sources](heights-and-units.md) [Gross and Silverman on \(S\)-integral estimates](https://msp.org/pjm/1995/167-2/pjm-v167-n2-p05-s.pdf) [Alpöge and Ho](https://arxiv.org/abs/1807.03761) [Qualitative uniformity for fixed \(S\)](https://academic.oup.com/imrn/article/2022/4/2532/5879259)




