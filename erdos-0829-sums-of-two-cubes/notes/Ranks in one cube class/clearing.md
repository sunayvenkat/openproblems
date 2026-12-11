# Prime support and the cost of a common denominator

## When is a set of permitted primes equivalent to an exact clearing multiplier?

### Takeaway

There is an elementary necessary and sufficient height hypothesis for a common multiplier of polynomial logarithmic cost. Rational \(abc\), or any finite Szpiro exponent just for the Kraus–Frey curves of primitive positive cube pairs, implies this hypothesis. Under either assumption, a uniform polynomial bound for the number of positive rational points with the prescribed denominator prime support is equivalent to Erdős 829. The exponent in this equivalence can change.

### Cited Findings

- The standard Kraus–Frey curve for a coprime pair has equation \(Y^2=X^3+3abX+a^3-b^3\), invariants \(c_4=-144ab\) and \(\Delta=-432(a^3+b^3)^2\). The project obtained exact common minimal discriminants and conductors after choosing the orientations. [Kraus](https://doi.org/10.1080/10586458.1998.10504355) · [Frey curves on one cubic twist](../Frey%20curves%20on%20one%20cubic%20twist.md)
- Kühn and Müller derive a denominator-radical estimate for the points of each fixed Weierstrass curve from uniform number-field \(abc\). Their constant is quantified after fixing the curve. The direct argument below gives a single constant across the Fermat twists. [Kühn and Müller, Conjecture 1.1 and Theorem 1.3](https://arxiv.org/pdf/1210.6543#page=2)
- Von Känel gives the unconditional estimate \(\log|\Delta_{\min}|\le3N_E(\log N_E)^2+124\) for an elliptic curve over \(\mathbb Q\), where \(N_E\) is its conductor. [Von Känel, Corollary 6.2](https://londmathsoc.onlinelibrary.wiley.com/doi/full/10.1112/tlms/tlu003)

### Inferences

Write \(d>0\) cube-free, \(S\) a finite set of rational primes, \(R=\prod_{p\in S}p\), \(h=|S|\), \(H=\log(2dR)\). Let \(\mathcal P_d(S)\) consist of the unordered primitive pairs \(a,b>0\) satisfying \(a^3+b^3=dq^3\) with \(q>0\) supported on \(S\). Primitivity means \(\gcd(a,b)=1\). The fraction pair \((a/q,b/q)\) then has reduced denominator \(q\) because no prime dividing \(q\) can divide \(a\) or \(b\). Let \(L\) be the least common multiple of the \(q\)'s, with value 1 on an empty set.

The complete positive rational set is finite. For example, the unconditional von Känel bound and the conductor calculation below bound every \(q\) on a fixed \(d,S\). All points of \(\mathcal P_d(S)\) correspond **bijectively** to the unordered positive integral pairs at \(dL^3\), by multiplying the rational coordinates by \(L\). Conversely reducing an integral pair at \(dL^3\) gives a denominator dividing \(L\), supported in \(S\). This holds also for empty support. The zero-coordinate cases of the original problem contribute at most two ordered pairs.

The following two assertions are equivalent as existence statements about absolute exponents:

1. \(\log L\ll H^{B}\) uniformly in \(d,S\).
2. For each positive primitive point, \(\log q\ll[\log(2d\,\mathrm{rad}(q))]^A\) uniformly in \(d,q\).

Take \(S=\mathrm{supp}(q)\) for the necessity. For sufficiency, for each \(p\in S\) choose a denominator realizing the largest exponent there. Then
\[
             \log L\le h\max_{P\in\mathcal P_d(S)}\log q(P)
             \ll h H^A\ll \frac{H^{A+1}}{\log(2+H)} .                  \tag{1}
\]
The last bound follows from \(R\ge(h+1)!\), after adjustment at bounded \(H\). Equivalently one can state assertion 2 as \(\log(a^3+b^3)\ll[\log(2\,\mathrm{rad}(a^3+b^3))]^A\) for all positive coprime integer pairs, allowing \(A\ge1\). Indeed \(d\le\mathrm{rad}(a^3+b^3)^2\) and \(\mathrm{rad}(q)\mid\mathrm{rad}(a^3+b^3)\). This is a condition on individual binary cubic values independent of all representation multiplicities. It permits any fixed power of the logarithm of the radical.

For the direct \(abc\) implication, put \(N=a^3+b^3=dq^3\). The three integers \(a^3,b^3,N\) are pairwise coprime. The arithmetic-geometric mean gives \(ab\le(N/2)^{2/3}\). Thus rational \(abc\), at any \(0<\epsilon<1/2\), gives \(N^{(1-2\epsilon)/3}\ll_\epsilon\mathrm{rad}(N)^{1+\epsilon}\). On changing the arbitrary \(\epsilon\), this is
\[
      \log(d^{1/3}q)\le (1+\delta)\log\mathrm{rad}(dq)+O_\delta(1)
      \quad(\delta>0).                                                  \tag{2}
\]
This also follows from \(abc\) over the fixed field \(\mathbb Q(\omega)\) applied to \(z+\bar z=1\) for \(z=-\omega(a+\omega b)/(a+b)\). The radical is supported above \(N\), and this linear fractional expression gives \(h(z)=h(a:b)+O(1)\). This latter argument even permits an arbitrary fixed multiplier in the weak logarithmic height-radical bound over this **one quadratic field**.

Alternatively take the Kraus–Frey curve in the citations. At \(p\ge5\) dividing \(N\), \(p\nmid ab\) makes the displayed model minimal multiplicative. At \(2,3\) a change to a minimal model scales the displayed discriminant by at most an absolute factor: if \(p\mid N\) use the bounded valuation of \(c_4=-144ab\), and otherwise use the bounded valuation of \(-432N^2\). The conductor exponents at \(2,3\) are absolutely bounded. Hence \(|\Delta_{\min}|\asymp N^2\) and \(\mathcal N_E\asymp\mathrm{rad}(N)\). Any finite fixed exponent \(\sigma\) such that \(|\Delta_{\min}|\ll\mathcal N_E^\sigma\) just on this family implies \(\log(d^{1/3}q)\le(\sigma/6)\log\mathrm{rad}(N)+O_\sigma(1)\). Ordinary Szpiro with every exponent \(6+\epsilon\) recovers (2). Von Känel unconditionally yields only \(\log q\ll \mathrm{rad}(N)(\log(2\,\mathrm{rad}(N)))^2\) by this argument.

The support-count statement \(|\mathcal P_d(S)|\ll H^C\) always implies Erdős 829 by taking \(S=\mathrm{supp}(m)\) at \(n=dm^3\). Assuming assertion 2, the opposite implication follows from the bijection and (1); if the Erdős exponent is \(C\), the exponent \((A+1)C\) suffices. In particular under (2) one can take \(2C\). An individual height bound or the clearing identity by itself does not bound the number of actual points in a fiber.

The possible sum over \(h\) separate maximizers in (1) matters. As a model of what individual inequalities prove, take \(h\) primes of comparable size, let \(T=\log R\), and let \(Q_p=R\,p^{\lfloor T/(\log(3+T)\log p)\rfloor}\) for each selected prime. Every \(\log Q_p\le(1+o(1))T\); their lcm has logarithm \(\gg hT/\log T\) if the primes lie between \(h\log h\) and \(3h\log h\), so \(T\asymp h\log h\). This model is compatible with the entire family of pointwise bounds (2) for fixed \(d\), and its common clearing logarithm exceeds \(T^{2-\epsilon}\) eventually for each fixed \(\epsilon>0\). It gives a limitation of this individual-height argument; it supplies no integral points.

### Gaps

I found no published unconditional polynomial-log radical bound in assertion 2 for all primitive positive pairs. A large denominator of an isolated rational point would not itself contradict the representation-count conjecture, so assertion 2 should be described as necessary for this particular clearing-cost transfer.

## Which unrestricted depths admit rank-independent conclusions unconditionally?

### Takeaway

Arbitrary depths at primes in one of the two factors \(a+b\) and \(a^2-ab+b^2\) have polynomial clearing cost once the denominator part on the other side is bounded. In a separate direction, the count of **distinct** occupied denominators over a fixed number of permitted primes admits a fixed power of \(H\), uniformly in the cube-free integer \(d\) and in the Mordell–Weil rank.

### Cited Findings

- The factorization of the cubic shows that all inert denominator primes contribute to \(a+b\), and that \(3\) incurs only one exceptional valuation. The project previously deduced a lower bound for the total split denominator height. [Large common denominator primes](../large-common-prime.md)
- The simultaneous-depth theorem controls the number of distinct divisors of a fixed clearing multiplier that occur as denominators; the multiplier enters the upper bound only through \(1+\log(2+\log L)\). [Counting simultaneous denominator depths, equation (1)](../../research_notes/Occupied%20denominators%20in%20Estimate%20B/Counting%20simultaneous%20denominator%20depths.md)

### Inferences

Put \(s=a+b\), \(Q=a^2-ab+b^2\). Split \(q=q_0q_1\) according as \(p\mid q\) divides \(s\) or not. For a coprime pair \(\gcd(s,Q)\mid3\), and \(v_3(Q)=1\) if \(3\mid s\), so \(q_0^3\mid 3s\) and \(q_1^3\mid Q\). Positivity gives \(N^{1/3}\le s\le(4N)^{1/3}\). It follows that
\[
 q_0^2\le3(4d)^{1/3}q_1,\qquad q_1\le d^{2/3}q_0^2,\qquad
 q\le\min\bigl(d^{2/3}q_0^3,\ \sqrt3(4d)^{1/6}q_1^{3/2}\bigr).       \tag{3}
\]
Suppose each admitted point satisfies \(q_0\mid M\) or \(q_1\mid M\) for a prescribed exact \(M\); the choice may differ by point. Then \(\log q\ll\log(2dM)\), while the other prime depths can be unrestricted. If all allowed denominator primes lie in \(\mathrm{supp}(M)\cup T\), then \(\log L\ll\log M+(\omega(M)+|T|)\log(2dM)\), hence polynomial cost in \(\log(2dM\prod_{p\in T}p)\). Examples include exact control of the split denominator part with any given set of unrestricted inert primes; or allowing at most one new unrestricted prime per point outside \(M\) when its remaining prime-power factors divide \(M\). If \(M=1\) and the only permitted prime is inert, \(q\ll d^{1/6}\).

The exponent \(1/6\) here is attained at a single fixed inert prime as \(d\) varies. More generally fix \(p\ge5\). For every sufficiently large \(e\), put \(T=p^{3e}\) and look for \(a\) coprime to \(T\) with \(T/4<a<T/2\), \(b=T-a\), and
\[
                    d=3a^2-3Ta+T^2
\]
cube-free. The primes \(2,3,p\) do not divide \(d\) when \(p\nmid a\). At any other prime \(\ell\), the discriminant \(-3T^2\) and leading coefficient are units, giving at most two roots modulo \(\ell^3\). Since \(d\le T^2\), only \(\ell\le T^{2/3}\) matter. For interval length \(I=T/4\), a union bound for the exceptional \(a\) gives at most \(I/p+2I\sum_{k\ge5}k^{-3}+O(T^{2/3})\), which is less than \(I\) for large \(e\). Thus a primitive pair with \(a^3+b^3=d(p^e)^3\), \(p\nmid d\), and \(T^2/4\le d\le T^2\) exists. In particular \(\log q=(\log d)/6+O(1)\) with the permitted set held equal to \(\{p\}\) for all \(e\). For an explicit inert example, \(32^3+93^3=6697\cdot5^3\), with \(6697=37\cdot181\).

For a different conclusion let \(D_d(S)\) count distinct denominators of points in \(\mathcal P_d(S)\) and put \(r_0=2\omega(d)+2\), the cubic-twist descent upper bound on the rational rank. The project’s simultaneous-depth bound at \(L\), combined with von Känel’s estimate above, gives for \(h\ge1\)
\[
 D_d(S)\ll 1+hH\exp\{C h[1+\log(1+r_0/h)]\}.                          \tag{4}
\]
Indeed \(\log q\le\exp(O(H))\), so (1)'s elementary first inequality gives \(\log(2+\log L)\ll H\). The exponential factor increases with the support size, so the possibly smaller \(\omega(L)\) can be replaced by \(h\). The cases \(q=1\) or rank zero are covered by the constant. Since \(r_0\ll H\), \(D_d(S)\ll_h H^{O_h(1)}\) for every fixed \(h\), uniformly in \(d\) and in the prime sizes. One may let \(h\) grow as long as \(h[1+\log(1+r_0/h)]\ll\log(2+H)\). In contrast to (1), this distinct-denominator consequence only uses a logarithm of the logarithm of the clearing multiplier.

### Gaps

Equation (4) counts an occupied denominator once. The fiber \(q=1\) contains the primitive multiplicity problem already. In (3) both denominator factors may have many primes to uncontrolled depths, with \(q_1\) comparable on the logarithmic scale to \(q_0^2\).

## What changes if only the split prime support is specified?

### Takeaway

Even allowing every inert prime, all the points together have a rank-independent unconditional bound, exponential in the number of permitted split primes including the split primes of \(d\). Their least common denominator has \(\log L\le\exp(C H_+)\), where \(H_+\) is logarithmic in the split radical and \(d\). Under rational \(abc\) the analogous individual height is \(O(H_+)\), while clearing the union can still charge different inert primes at different points.

### Cited Findings

- The existing project proves a rank-independent exponential bound using only split prime factors by lifting a norm-one unit modulo cubes and applying Evertse's two-term unit-equation theorem. [Split-prime proof](../catalogue.md) · [Evertse](https://doi.org/10.1007/BF01388644)
- Győry and Yu bound the logarithmic heights in an \(S\)-unit equation using the degree, number of places, largest prime norm, \(S\)-regulator and coefficient heights. Bounds for the regulator and the class number express these quantities in terms of the ordinary discriminant and finite-prime norms. [Győry and Yu, Theorem 1](https://doi.org/10.4064/aa123-1-2) · [Győry, Theorem A](https://publi.math.unideb.hu/paper/2308/download/10_5486_PMD_2019_8557.pdf#page=3) · [Regulator identities and bounds](https://publi.math.unideb.hu/paper/1797/download/10_5486_PMD_2013_5748.pdf#page=9)

### Inferences

Let \(R_+\) be the squarefree product of the permitted split primes and all split primes of \(d\), let \(h_+=\omega(R_+)\), and put \(H_+=\log(2dR_+)\). Permit inert prime denominators and \(3\) without any support or depth condition. Then the number of unordered positive points is at most \(3^{h_++2}7^{12h_++12}\). One direct proof is to apply the cited fixed-integer theorem to the lcm of every finite selection on \(F_d\): no new split primes enter \(dL^3\). The uniform bound on finite subsets proves the assertion for their whole union.

For the height estimate it helps to track the fields of the same unit-equation proof. Put \(K=\mathbb Q(\omega)\), \(x=a/q,y=b/q,\alpha=x+\omega y,\beta=x+\omega^2y,\ z=\alpha/\beta\). The norm-one \(z\) has prime support only above \(R_+\). In the cube class of \(z\) in this norm-one unit group choose a representative \(z_0\) having at each split pair exponents \(e,-e\), with \(0\le e\le2\). Such representatives exist because the Eisenstein integers are principal, by using generators \(\pi_p/\bar\pi_p\) and one Eisenstein unit. They have absolute logarithmic height \(O(H_+)\).

Write \(z=z_0u^3\), \(A=-\omega,B=-\omega^2,c^3=d/(Bz_0)\), and \(L_0=K(c)\). The identity \(d=\beta^3 z(Az+B)\) gives \(W=c/(\beta u)\) with \(W^3=1+(A/B)z\). Thus \(W-1,W-\omega,W-\omega^2\) are units outside the places above \(R_+\): their product is a unit there and \(W\) is integral there. The first two satisfy a two-term unit equation with coefficients of bounded height. The constants can be controlled as follows:

- The degree of \(L_0\) is at most six and \(\log|\Delta_{L_0}|\ll H_+\). For \(t=d/(Bz_0)\), take an integer \(D\le\exp(O(H_+))\) with \(Dt\) integral, possible from the denominator height in the fixed quadratic field. Over \(K\), \(Dc\) satisfies \(X^3-D^3t\). In the cubic-extension case its polynomial discriminant gives the relative discriminant bound, and in the remaining case \(L_0=K\).
- Include the infinite places of \(L_0\) and all finite places over \(R_+\) in \(S_0\). With \(s_0=|S_0|\), we have \(s_0\log(2+s_0)\ll H_+\) and \(\log P_{S_0}\ll H_+\) for the largest finite norm. The regulator identity \(R_{S_0}\le h_{L_0}R_{L_0}\prod_{\mathfrak p\in S_{0,f}}\log N\mathfrak p\), together with the bounded-degree class-number–regulator estimate, gives \(\log^+R_{S_0}\ll H_+\).
- In Győry–Yu the degree and coefficient heights are bounded, and the combinatorial coefficient is at most \((16[L_0:\mathbb Q]s_0)^{2(s_0+3)}\). The remaining factors are \(P_{S_0} R_{S_0}(1+\log^*R_{S_0}/\log^*P_{S_0})\). Consequently \(h(W)\le\exp(O(H_+))\), with absolute constants, also when there are no finite primes after the standard convention \(P_{S_0}=1\).

The equation determines \(z=(B/A)(W^3-1)\). Inverting the fixed Möbius transformation from \((a:b)\) to \(z\) bounds \(\log\max(a,b)=h(a:b)\le\exp(O(H_+))\). Hence \(\log q\le\exp(O(H_+))\). The count bound above allows a genuine common clearing across all inert primes via \(\log L\le\sum_P\log q(P)\le\exp(C H_+)\).

Under rational \(abc\), let \(q_+\) be the full split part of \(q\) and \(X=\log(d^{1/3}q)\). By (3), \((q/q_+)^3\le3s\), so \(\log(q/q_+)\le X/3+O(1)\). Using this in (2) and absorbing its \(X/3\) term gives
\[
          X\le(3/2+\epsilon)\log(\mathrm{rad}(d) R_+)+O_\epsilon(1).
\]
Therefore \(\log L\ll H_+\exp(C h_+)\), a polynomial in \(H_+\) when \(h_+=O(\log(2+H_+))\). For arbitrary \(h_+\), the linear bound for each individual point does not give (1) with \(h_+\) as the multiplier: the support contains additional inert primes depending on the point.

### Gaps

The exponential bound for the full support-only count allows superpolynomial growth in \(H_+\) when \(h_+\) and the ranks both grow. None of the height or denominator counts above gives a uniform polynomial bound on all representations in this range.
