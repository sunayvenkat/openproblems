# Incidences of Eisenstein factor and denominator ratios

Choose one oriented primitive positive pair \(P_i=(a_i,b_i)\) for each of \(M\) distinct occupied divisors \(q_i\mid m\) of the same cube-free twist \(d\). Thus \(a_i^3+b_i^3=dq_i^3\). Put
\[
 F_i=\omega(a_i+\omega b_i),\qquad \Phi(z)=z^2\bar z,\qquad
 \mathcal F=\{F_i\},\qquad \mathcal Q=\{q_i\},\qquad \omega^2+\omega+1=0 .
\]
For finite sets of nonzero numbers \(A/B\) denotes the set of quotients. Uniformly in all the input data,
\[
       |\mathcal F/\mathcal F|\,|\mathcal Q/\mathcal Q|
                   \ \gg\ M^{5/2}.                                      \tag{1}
\]
In particular at least one of the two quotient sets has size \(\gg M^{5/4}\). If the two quotient sets have respective sizes at most \(K_F M\) and \(K_q M\), then \(M\ll K_F^2K_q^2\). This gives Estimate B when both expansion factors are bounded by powers of \(\log(2dm^3)\). The same statement applies separately on any subset of the occupied denominators.

## The lines and their incidences

Set \(Z_i=\Phi(F_i)\), \(b_i^*=q_i^3\), and \(W_i=Z_i/b_i^*\). The trace identity gives
\[
     2\operatorname{Re}Z_i
       = \mathrm{Nm}(F_i)\operatorname{Tr}(F_i)
       =-(a_i^2-a_i b_i+b_i^2)(a_i+b_i)=-d b_i^* .
\]
Thus the \(W_i\) lie on the line \(\ell=\{z:\operatorname{Re}z=-d/2\}\). Their directions are distinct even modulo \(\pi\). Indeed \(\Phi(F_i)\) is a positive real multiple of \(F_i\), and two real-proportional \(F_i\)'s would give proportional primitive positive pairs, hence identical pairs and denominators.

For each \((i,j)\) draw the line \((b_j^*/Z_i)\ell\). These \(M^2\) lines are distinct. Their directions distinguish \(i\); at fixed \(i\) their distances to the origin distinguish \(j\), since \(\ell\) misses the origin. Each contains the \(M\) distinct points \((b_j^*/Z_i)W_k\). Write \(\mathcal V\) for their union. The planar point-line incidence bound implies
\[
 M^3\ll (|\mathcal V| M^2)^{2/3}+|\mathcal V|+M^2,
 \qquad |\mathcal V|\gg M^{5/2}.                                     \tag{2}
\]
If the linear point term dominates, it gives the stronger \( \gg M^3\); bounded \(M\) is absorbed into the constant. The map \(\Phi\) is an injective multiplicative map on \(\mathbb C^\times\) (in polar coordinates it cubes the radius and preserves the angle). Hence \(\mathcal V\subseteq \Phi(\mathcal F/\mathcal F)(\mathcal Q/\mathcal Q)^3\), where the final exponent means elementwise cubing. This proves (1). In fact (2) counts only mixed ratios with the shared index \(k\) in \(Z_k/q_k^3\). [Szemerédi and Trotter, *Extremal problems in discrete geometry*](https://trotter.math.gatech.edu/papers/38.pdf)

More generally choose any finite nonempty set \(T\subset\mathbb R_{>0}\). The lines \((t/Z_i)\ell\) give \(M^2|T|\) incidences on \(M|T|\) distinct lines. Writing \(\mathcal Q^{[3]}=\{q_i^3\}\), the same proof gives, for \(M\) above an absolute constant,
\[
 |\mathcal F/\mathcal F|\, |T/\mathcal Q^{[3]}|
      \ \gg\ \min\{M^2 |T|^{1/2},\,M^2 |T|\}
      = M^2 |T|^{1/2}.                                               \tag{3}
\]
Here one compares the point and nonlinear terms after absorbing the line term. The choice \(T=\mathcal Q^{[3]}\) is (1). Choosing other scales can take account of a prescribed denominator box.

## Testing an input before its occupied divisors are known

For a family of candidate factorizations containing the witnesses in a cell, form the finite set of possible factor ratios \(\mathcal R\). Include the Eisenstein unit (or fix it in the cell). Every denominator ratio lies in \(\{u/v:u,v\mid m\}\), of size \(\prod_{p^e\parallel m}(2e+1)=\tau(m^2)\). Thus the number of distinct occupied denominators in the cell satisfies
\[
               M\ll \bigl(|\mathcal R|\,\tau(m^2)\bigr)^{2/5}.         \tag{4}
\]
One may replace the product on the right by the cardinality of a directly enumerated superset of the mixed ratios in (2), before taking the power \(2/5\). In particular the global quadratic graph, cubic and ninth-division rows can be imposed on each candidate at its own denominator before any quotient is formed. Counts on overlapping cells can be added as upper bounds. The theorem does not require that candidate words give rational points.

An alternative bound uses the complete denominator box to choose the auxiliary scales in (3). At each \(p^e\parallel m\) allow exponents \(3i,\ 0\le i<e\), independently in \(T\). Then \(|T|=\prod e\) and \(|T/\mathcal Q^{[3]}|\le\prod 2e\). Therefore
\[
 M^2\ll |\mathcal R|\,\prod_{p^e\parallel m}2\sqrt e.                  \tag{5}
\]
The per-prime cost is minimal among intervals of integer exponents on this scale: an interval of length \(u\) contributes at most \((u+e)/\sqrt u\), minimized at \(u=e\). Constants cover bounded \(M\) and the empty product.

## Three specified factor ratios and denominator rank

Fix an ordered shape \(1,\rho,\sigma\) from three distinct witnesses, meaning that their raw factors are \(F,\rho F,\sigma F\). No two of \(1,\Phi(\rho),\Phi(\sigma)\) are real-proportional. There are unique nonzero rational \(A,B\) with \(A\Phi(\rho)+B\Phi(\sigma)=1\), by linear algebra in \(\mathbb Q(\omega)\). Taking the trace after multiplying by \(\Phi(F)\) shows that their denominators satisfy
\[
              A(q_1/q_0)^3+B(q_2/q_0)^3=1.                            \tag{6}
\]
Each solution in positive ratios gives at most one realization of the shape. Indeed the first ratio fixes \(\operatorname{Tr}(\Phi(\rho)\Phi(F))/\operatorname{Tr}(\Phi(F))\). Since \(\Phi(\rho)\) is nonreal, this fixes the direction of \(\Phi(F)\) modulo \(\pi\). That direction is the direction of \(F\), hence fixes its primitive positive pair. The two raw factor ratios then give the other pairs.

Let \(s\) be the multiplicative rank of the group of ordinary ratios from \(\mathcal Q/\mathcal Q\). The two terms in (6) lie jointly in a subgroup of \((\mathbb C^\times)^2\) of rank at most \(2s+1\), by adjoining the coefficient pair \((A,B)\) to the product of the two cubed ratio groups. The two-term unit-equation bound gives at most \(2^{16s+16}\) realizations of this shape. Counting all ordered triples of distinct witnesses therefore gives
\[
     M(M-1)(M-2)\ \le\ |\mathcal F/\mathcal F|^2\,2^{16s+16}.         \tag{7}
\]
In particular \(M\ll K_F^2\,2^{16s+16}\) regardless of the size of the ordinary quotient set. Here \(s\) may be bounded by \(\omega(m)\), or computed on the actual denominator subgroup. [Beukers and Schlickewei, Theorem 1.1](https://webspace.science.uu.nl/~beuke106/s-units.pdf)

## Exact check on one twist

On \(d=19\), start with \((3,5,2)\), corresponding to \(P=(57,-171)\) on \(Y^2=X^3-432d^2\). Take the multiples with indices \(1,6,8,10,15,17,19,24\). The inverse map is \((x,y)=((36d+Y)/(6X),(36d-Y)/(6X))\); clear denominators and order the positive numerators increasingly. Exact rational arithmetic gives eight distinct primitive positive witnesses at eight denominators, so their lcm is an admissible multiplier. Both quotient sets in (1) have size 57. The construction of (2) gives 64 distinct lines and 512 designated incidences on 505 distinct mixed ratios. For each designated incidence the identity \(2\operatorname{Re}(Z_i v)=-d q_j^3\) holds exactly. This checks the shared-index construction; (1) follows for arbitrary \(M\) from the incidence proof.

The mixed incidence count is compatible with either quotient set being very large. In the unrestricted case these results give no polylogarithmic upper bound for \(D_d(m)\).
