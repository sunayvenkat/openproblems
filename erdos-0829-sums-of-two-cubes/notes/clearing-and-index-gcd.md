# Clearing multipliers and the rank-two endpoint

## Why the unused part of a clearing multiplier cannot define a fixed exceptional set

Fix any positive-rank cubic twist and scale its positive rational points to points on \(E:x^3+y^3=1\) over \(\overline{\mathbb Q}\). These form an infinite set \(T\). Indeed a nontorsion point generates a dense subgroup of the connected real elliptic curve, and positive summands form a nonempty open arc. Therefore \(T^k\) is Zariski dense in \(E^k\) for every fixed \(k\).

Take any tuple with reduced denominators \(q_1,\ldots,q_k\), and put \(m_0=\operatorname{lcm}(q_1,\ldots,q_k)\). Every \(m=m_0t\) clears the entire tuple. For any fixed \(0<\theta<1\), all sufficiently large \(t\) satisfy \(m/m_0\ge m^\theta\). The tuples together with their clearing parameters \((P_1,\ldots,P_k,m)\) satisfying this inequality are Zariski dense in \(E^k\times\mathbb G_m\). In fact their Zariski closure contains the whole \(\mathbb G_m\)-fiber over each point of \(T^k\), since it contains infinitely many values in that fiber. Thus an ordinary height exceptional locus on any birational compactification cannot capture all tuples with a large complementary factor \(m/\operatorname{lcm}(q_i)\). Minimality of \(m\) for the entire set of representations involves more information than any tuple of fixed size.

## A synchronous elliptic gcd condition that removes the rank-two logarithm

Fix a rank-two twist \(d\) and a basis \(P,Q\) of the rational subgroup \(\Lambda=\phi F_d(\mathbb Q)\) on \(Y^2-dY=X^3\). Let \(B(R)\) be the square root of the denominator of the reduced abscissa and set \(D_j=\gcd(B(jP),B(jQ))\). The sufficient fixed-twist condition
\[
 \sum_{1\le j\le u}\log D_j\ll_d \frac{u^2}{\log^2(2u)}\qquad(u\ge2) \tag{1}
\]
would imply \(R(dm^3)\ll_d\sqrt{1+\log m}\) for every multiplier. In particular a bound \(\log D_j\ll_d j^{1-\delta}\), with any fixed \(\delta>0\), suffices. The relation is uniform over all choices of prime divisors of the multiplier.

For the proof, give every level \(p^e\mid m_+\) weight \(\mu=(\log p)/\log(2d)\), where \(m_+\) is the full part of \(m\) supported on \(p\equiv1\bmod3\). Its intersection with the formal group is a finite-index subgroup \(\Gamma\) of \(\Lambda\). If \(i=[\Lambda:\Gamma]\), then both \(iP\) and \(iQ\) belong to \(\Gamma\). Therefore all levels of index \(i\) contribute total weight at most \(\log D_i/\log(2d)\). Write \(L=1+\log m_+/\log(2d)\). Under (1) the cumulative mass up to index \(u\) is bounded by both \(L\) and \(O_d(u^2/\log^2(2u))\). Partial summation split at \(u=\sqrt L\log(2L)\) gives
\[
 \sum_\Gamma \frac{\mu_\Gamma}{[\Lambda:\Gamma]}\ll_d
 \frac{\sqrt L}{\log(2L)} .
\]
For example the integral below the split is bounded by \(O_d(\int_2^u ds/\log^2(2s))=O_d(u/\log^2(2u))\), and the tail by \(L/u\). Substitution in the planar reciprocal-squared-length bound (6) of the complex multiplication note proves the claim. The ordinary Vojta consequence for independent nontorsion generators bounds \(\log D_j\) by \(o_d(j^2)\). This does not reach (1). The bounded-gcd theorems for points on constant-\(j\) elliptic curves over characteristic-zero function fields use the function-field hypothesis. [Silverman on elliptic gcd heights](https://arxiv.org/abs/math/0407415) · [Ghioca, Hsia and Tucker on the function-field analogue](https://msp.org/pjm/2018/295-1/pjm-v295-n1-p01-s.pdf)

## How far the index estimate follows from the abstract lattice hypotheses

There is an elementary model attaining the cumulative index exponent two in rank two, even with cyclic *quotients*. This distinguishes an arithmetic strengthening such as (1) from the available lattice estimates. Let \(\ell\) be a large prime. For each line \(u\subset\mathbb F_\ell^2\) use the inverse-image lattice \(\Gamma_u\subset\mathbb Z^2\) of index \(\ell\). Choose those for which \(\Gamma_u\) contains no nonzero vector of length at most \(c\sqrt\ell\), where \(c>0\) is a sufficiently small absolute constant. At least \(\ell/2\) of the \(\ell+1\) lines qualify. Every forbidden vector lies on only one residue line, and the square of side \(2c\sqrt\ell+1\) contains fewer than \(\ell/2\) such vectors for large \(\ell\).

Give each selected line weight \(c^2\ell/2\). The sum of all weights is \(L\asymp\ell^2\). For any nonzero lattice vector \(w\), its incidence mass \(F(w)=\sum_{\Gamma\ni w}\mu_\Gamma\) is at most \(\|w\|^2\). If \(w\not\equiv0\bmod\ell\), it belongs to at most one selected lattice and then has length larger than \(c\sqrt\ell\). If \(w\equiv0\bmod\ell\) its squared length is at least \(\ell^2\), which pays for every line. Yet
\[
 \sum_\Gamma \frac{\mu_\Gamma}{[\mathbb Z^2:\Gamma]}
  =\frac L\ell\asymp\sqrt L.
\]
In consequence, a logarithmic saving for this reciprocal-index sum cannot follow from the individual height upper bounds, subgroup property, and cyclicity of the rational images alone. The model concerns subgroups and weights. It does not give a counterexample to the desired square-root bound on representations.
