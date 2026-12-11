# Short rational points in simultaneous denominator subgroups

## Do uniform integral-point or elliptic-divisibility results resolve the full problem?

### Takeaway

The strongest directly applicable general result I found for arbitrary nonminimal models with rational torsion is a bound by every fixed positive power of the model discriminant. The prime-support and Mordell–Weil estimates retain exponential dependence on parameters that can grow faster than \(\log\log n\).

### Cited findings

- At \(x^3+y^3=n\), the pair \(X=-4xy,\ Y=4(x^3-y^3)\) satisfies the integral equation \(Y^2=X^3+(4n)^2\). Its discriminant is \(-432(4n)^4\) and \((0,4n)\) has order three, as its horizontal tangent intersects the curve three times there. Camille Amoyal's 2026 preprint, Corollary 3, applies to every integral Weierstrass model with nontrivial rational torsion and gives \(C_\epsilon|\Delta|^\epsilon\) for fixed \(\epsilon>0\) over \(\mathbb Q\) and the fixed archimedean \(S\). The implied constant depends on \(\epsilon\). [Amoyal, Corollary 3](https://arxiv.org/pdf/2612.06352#page=3)
- Alpöge and Ho's Theorem 1.1 gives a bound on arbitrary integral short Weierstrass models of the form \(2^{\operatorname{rank}}O(1)^s\), with \(s\) the number of primes whose square divides the discriminant. Their moment theorems are family averages of fixed orders. For the displayed model \(s=\omega(n)+O(1)\). Gross and Silverman's \(S\)-integral bound on quasi-minimal models of integral \(j\) also has exponential dependence on \(s+\operatorname{rank}\) for fixed base field. [Alpöge and Ho, Theorem 1.1](https://arxiv.org/abs/1807.03761) · [Gross and Silverman, theorem on the first page](https://citeseerx.ist.psu.edu/document?doi=00a4b3fa391d3eb631f6b4a803853e27fd9ab2a2&repid=rep1&type=pdf)
- Stange's elliptic nets encode several marked points in nonlinear recurrences and satisfy Laurentness and integrality results. Everest–Ingram–Stevens prove the existence of a primitive prime divisor at each index greater than one along a single nontorsion line on a Fermat cubic twist. Neither cited result bounds reuse of this prime across independent lines. Silverman's elliptic gcd bounds for independent directions over number fields assume Vojta's conjecture for blowups. [Stange](https://doi.org/10.2140/ant.2011.5.197) · [Everest–Ingram–Stevens](https://arxiv.org/abs/math/0703553) · [Silverman](https://arxiv.org/abs/math/0407415)
- Abramovich derives uniform boundedness of stably integral points from Lang–Vojta. The stable integral condition is essential. On a fixed positive-rank twist, all denominators of any finite collection can be cleared by scaling the model. Therefore uniform finiteness on fixed integral minimal models cannot be transferred to the entire sequence of models so obtained. [Abramovich, uniformity of stably integral points](https://arxiv.org/abs/alg-geom/9505038)

### Inferences

The map to the square Mordell equation is injective on ordered pairs since \(x^3=(n+Y/4)/2\), \(y^3=(n-Y/4)/2\). Consequently the Amoyal preprint gives a genuine unrestricted \(R(n)\ll_\epsilon n^\epsilon\); this magnitude also follows from the elementary divisor bound. Choosing \(\epsilon\) depending on \(n\) would require new control of \(C_\epsilon\). Large primorials show that \(C^{\omega(n)}\) can exceed every fixed power of \(\log n\).

### Gaps

I found no published unconditional theorem giving a polynomial dependence on \(\log n\) simultaneously over every support, twist and rank. The prior conditional analysis isolates a diffuse arithmetic core even after fixed-order applications of Vojta. [Exact gaps in the prior reduction](../Non-local%20arithmetic%20control%20and%20full%20closure%20of%20Estimate%20B.md)

## What single-point rank condition implies the unrestricted bound?

### Takeaway

A bounded number of local tests need only put all earlier competitors within bounded rational rank. They can leave arbitrarily many earlier points and arbitrarily many different heights. This gives a sufficient hypothesis for both primitive multiplicity and distinct denominators, simultaneously, without any further conjecture.

### Cited findings

- The project's earlier conditional criterion asks high positive points to attain the **minimum height** in a simultaneous denominator subgroup; the project separately controls its exceptional short points and the multiplicity at one exact height. The criterion below replaces the minimum requirement by rank of the initial segment and gives a direct packing argument. [Earlier criterion](../Canonical%20height%20levels%20and%20primitive%20denominator%20primes.md)
- For the fixed Fermat cubic, the canonical height differs from half the logarithmic height of its Weierstrass \(x\)-coordinate by a bounded amount. Points of bounded degree and bounded height form a finite set. The canonical height is a positive quadratic form modulo torsion. [Silverman, Chapters VIII.6 and VIII.9](https://www.math.ens.psl.eu/~obenoist/refs/Silverman.pdf) · [Northcott for elliptic curves](https://swc-math.github.io/aws/2023/PAWSSrinivasan/2022PAWSSrinivasanNotes5.pdf)

### Inferences

For each positive cube-free \(d\), let \(F_d:u^3+v^3=d\), with its rational flex at infinity as origin. A finite rational point has reduced form \(P=(a/q,b/q)\), \(q>0\). Identify \(P\) and its group negative, which interchanges the coordinates. Order all nontorsion sign-pairs of \(F_d(\mathbb Q)\) by canonical height \(\widehat h\); break ties by one fixed ordering of reduced rational coordinates. Every bounded-height initial segment on a fixed twist is finite.

For \(a_0\mid q(P)\) define
\[
   \rho_d(a_0,P)=\dim_{\mathbb Q}
       \operatorname{span}\{W\otimes1: a_0\mid q(W),\ W\preceq P\}
       \subset F_d(\mathbb Q)\otimes\mathbb Q .
\]
Either signed representative defines the same span. Every rational point on the twist can enter this span, including mixed-sign coordinates and points with denominator not dividing the multiplier being investigated.

**Proposed sufficient conjecture.** There exist absolute integers \(R,k\ge 0\) such that for every positive nontorsion \(P\) on every \(F_d\), some \(a_0\mid q(P)\) with at most \(k\) distinct prime factors has \(\rho_d(a_0,P)\le R\). We allow \(a_0=1\). This is a proposed conjecture, not a theorem attributed to the cited papers. It contains no unknown representation counts, common multiplier or cardinality bounds on the rational competitors.

**Unconditional implication.** Write \(n=dm^3\) and \(H=1+\log(2n)\). For every pair of fixed integers \(R,k\), the number of unordered positive representations arising from points meeting this criterion at \(R,k\) is
\[
                   O_{R,k}(H^{\,k+R/2}).
\]
In particular, if the conjecture holds at any absolute \(R,k\), this solves Erdős 829 with \(C=k+R/2\). A uniform bound \(r_d\le R\) on the twist ranks implies the conjecture with \(k=0\). Its content on higher-rank twists is the existence of local witnesses. The comparison is an actual implication. A converse for actual cubic curves is unknown.

**Proof.** Scale \(F_d\) to the fixed \(F_1\) by dividing both coordinates by the real cube root of \(d\). The images have degree at most three and the isomorphism preserves the canonical height. Northcott therefore gives one absolute constant \(c>0\) such that every nontorsion rational point on every twist has canonical height at least \(c\). It also bounds the total number of torsion points on each twist by an absolute constant. On the Weierstrass model of \(F_1\), the scaled point has \(x\)-coordinate \(12q\sqrt[3]{d}/(a+b)\). If \(P\) is positive, \(a+b\le(4d)^{1/3}q\), so \(\widehat h(P)\le \log q+\frac13\log d+O(1)\ll H\) for \(q\mid m\).

Fix \(a_0\mid m\). As \(P\) runs through the ordered points with \(a_0\mid q(P)\), the spaces in \(\rho_d\) form an increasing chain. Their union up through rank \(R\) lies in a single vector subspace of dimension at most \(R\). Its intersection with the free Mordell–Weil lattice is separated by at least \(\sqrt c\) in the canonical norm. Packing disjoint radius-\(\sqrt c/2\) balls within a radius-\(O(\sqrt H)\) ball bounds the number of relevant positive points by \(O_R(H^{R/2})\), allowing the bounded torsion multiplicity.

There are \(\Omega(m)=\sum_p v_p(m)\le \log m/\log2\) prime-power labels \(p^j\mid m\) with \(j\ge1\). Every \(a_0\mid m\) with at most \(k\) prime factors arises as a product of at most \(k\) of these labels, hence there are \(O_k(H^k)\) choices. Summing proves the claim. The usual boundary corrections for nonnegative ordered representations add only an absolute constant.

The hypothesis can be weakened further. Permit \(a_0=b\prod_{i\le k} p_i^{e_i}\) with \(b\le(2+\log(2d)+\widehat h(P))^\gamma\) for some absolute \(\gamma\ge0\), without restricting the number of primes of \(b\). The proof then gives exponent \(k+\gamma+R/2\) using \(O_\gamma(H^\gamma)\) choices of \(b\). This formulation admits arbitrarily many small prime factors in a witness.

**Growing local ranks.** A weaker condition even allows the rank after applying the tests to grow. Write \(\mu_d(a_0)\) for the least positive canonical height in the denominator subgroup \(K_{a_0}=\{W:a_0\mid q(W)\}\cup\{O\}\). Suppose there are fixed \(B,\gamma,k\) such that, for each positive nontorsion point, there exists a witness as in the preceding paragraph with
\[
  \rho_d(a_0,P)\log\!\left(1+2\sqrt{\widehat h(P)/\mu_d(a_0)}\right)
       \le B\log\big(2+\log(2d)+\widehat h(P)\big). \tag{1}
\]
Then \(R(n)\ll_{B,\gamma,k}(1+\log(2n))^{k+\gamma+B}\). In fact, for each available label choose the latest qualifying represented \(P\) at \(n\). The free images of the no-later members of \(K_{a_0}\) span a space of dimension \(\rho_d(a_0,P)\). Distinct images are separated by \(\sqrt{\mu_d(a_0)}\) since their difference is in the same subgroup. Packing bounds their number in the ball of radius \(\sqrt{\widehat h(P)}\) by the exponential of the left side of (1); torsion gives only a bounded factor. Uniform bounded ambient rank implies (1) at \(a_0=1\) by the absolute minimum above. Condition (1) permits order \(\log(2+\widehat h(P)+\log d)\) independent local competitors when \(P\) has height comparable to the subgroup minimum. It involves no representation count at any integer.

### Gaps

It remains to find these bounded-rank initial segments at every rational positive point using a bounded number of prime powers or the stated small factor. The elliptic group law guarantees the subgroup property of each divisibility test. It supplies no general control of its first \(R+1\) independent vectors. The project already proves that a fixed list of shorter competitors can be avoided at suitable high points under Vojta, and that early prime-power witnesses occur often on each fixed twist. The choice of the prime varies with the prescribed list. Interchanging those quantifiers would assume the missing conclusion. [Shorter competitors on several lines](../Which%20shorter%20points%20can%20cover%20a%20denominator.md) · [Density result on each fixed twist](../Counting%20heights%20by%20early%20occurrences%20of%20prime%20powers.md)

## How is local rank distinguished from bounded ambient rank?

### Takeaway

The local rank condition permits arbitrarily large ambient rank in finite-index cyclic reduction models. Its strength on actual elliptic curves concerns the arithmetic size and reuse of the denominator primes.

### Cited findings

- Rational denominator levels on a cubic twist pull back formal subgroups. Prior notes also exhibit concrete points where individually earlier primes discover a point when taken jointly. [Formal denominator subgroups and example on \(d=114589\)](../Which%20shorter%20points%20can%20cover%20a%20denominator.md)
- Pasten's published-conjecture route in the existing project invokes approximation on a fixed elliptic curve in cubic fields to deduce bounded ranks themselves. It uses stronger information than a bound on initial local spans. [Pasten, Theorem 3.3](https://arxiv.org/html/1805.11205v2#S3)

### Inferences

Here is an abstract construction, independent of the unresolved question about arithmetic ranks. Fix any \(r\) and use the ordinary integer lattice \(\mathbb Z^r\) with squared Euclidean norm as height. For each unsigned nonzero \(P=tU\), \(t>0\), \(U\) primitive, construct a finite-index subgroup \(K_P\) whose intersection with the closed ball of radius \(\|P\|\) is exactly \(\{0,\pm P\}\).

Choose an integral linear form \(z\) with \(z(U)=1\). For each of the finitely many earlier-or-tied vectors \(W\) independent from \(U\), its image in the quotient \(\mathbb Z^r/\mathbb ZU\) is nonzero. Choose an integer-valued linear form \(f\) on that quotient nonzero on each of those images, by avoidance of a finite union of hyperplanes. Then take a prime \(w\nmid t\) not dividing any of those finitely many nonzero values. Use
\[
       K_P=\ker\bigl((z\bmod t,\ f\bmod w):\mathbb Z^r\longrightarrow
                       \mathbb Z/t\mathbb Z\times\mathbb Z/w\mathbb Z\bigr).
\]
The image is cyclic by coprimality. Independent short vectors fail the second test, while on \(\mathbb ZU\) exactly the multiples of \(tU\) pass. Give each \(P\) a different prime label \(\ell_P\) and define \(q(W)\) as the product of the labels whose kernel contains \(W\). This is finite for \(W\ne0\), since only the labels \(P\) of length at most \(\|W\|\) can occur. Every \(W\) is the first unsigned point in its own kernel. Thus \(R=k=1\) works for these models for every \(r\).

This verifies a structural separation of the two hypotheses using finite cyclic quotient tests. The constructed labels have no prescribed size relative to the heights and are not asserted to arise from a cubic curve. They do not prove a separation on actual twists.

### Gaps

Whether the local rank conjecture holds arithmetically, and whether any named published conjecture known to be logically implied by bounded ranks also suffices by this mechanism, remain unresolved. The proposed condition and the implication above are separate from the published uniformity theorems.
