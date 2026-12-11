# Erdős problem 829 and the number of representations by two cubes

Erdős asked whether \(R(n)\), the number of ordered nonnegative pairs with \(a^3+b^3=n\), is \(O((\log n)^C)\) for some absolute \(C\). The argument below proves this for every \(n\) under a uniform Mordell–Weil rank hypothesis. The unrestricted question remains open. [Catalog statement](https://conjectures.io/problems/erdos829-erdos-829) · [Open status](https://erdosproblems.ai/wiki/problems/diophantine_problems/E0829)

**At least \(cY^{1/15}\) distinct square-free integers \(d\le Y\) give curves \(x^3+y^3=d\) of rational rank at least four.** The construction gives a rational family of exact generic rank four. Four explicit points on a single specialization, \(d=14\,641\,937\,310\), are already independent, and a descent gives rank exactly four there. Stewart and Top proved an unconditional lower bound for rank three and a rank-four count conditional on Mordell–Weil parity. The proof here uses explicit rational points and a square-free binary form. [Four independent points on cubic twists](Four%20independent%20points%20on%20cubic%20twists.md) · [Exact arithmetic verifier](../code/check_829_four_sections.mjs) · [Stewart and Top, §§9 and 12](https://uwaterloo.ca/pure-mathematics/sites/default/files/uploads/documents/s0894-0347-1995-1290234-5_0.pdf)

The rank result yields a bound for **positive integer** cubes. For every \(k\ge1\) and \(\log X\ge Ck^{3/2}\), at least \(c\exp(c\log X/k^{3/2})\) distinct square-free \(d\) have a multiple \(n=dm^3\le X\) with \(k\) distinct representations \(0<a<b\). Four independent directions give order \(J^4\) positive pairs after a common translation on the real elliptic curve. Clearing their denominators costs \(O(J^6\log d)\) in \(\log n\). A subfamily of size \(\gg Y^{1/15}/(\log Y)^{10}\) also has bounded rank, so Erdős's upper bound holds there for every multiplier. At large rank-four specializations with square-free \(d\) in the chosen real interval, the largest count for \(m\le d^L\) has order \(L^{2/3}\) throughout the range \(L_0\le L\le(\log d)^\epsilon\). [Counting and positivity](Four%20independent%20points%20on%20cubic%20twists.md#positive-integer-representations) · [Upper bound, square-free sieve and saturation](../notes/Square-free%20four-section%20specializations.md)

**At least \(cX^{2/303}\) distinct integers \(n\le X\), with distinct square-free parts, have four independent positive representations.** On a fixed interval of the family, the least multipliers \(m\) needed for one, two, three and four positive representations from its rational sections have orders \(d^{2/3},d^{4/3},d^{11/5},d^{91/30}\), respectively. The same orders hold for the entire fiber at large square-free specializations of rank four. The pairs can have a common divisor after clearing denominators. [Exact multiplier calculation](../notes/Square-free%20four-section%20specializations.md#the-least-multiplier-for-each-of-the-first-four-pairs) · [Reproducible certificate](../code/check_829_four_section_lattice.gp)

**For every sufficiently large $X$, at least $c(\log X)^3$ distinct integers $n\le X$ have four unordered representations by coprime positive cubes.** In at least $c'(\log X)^{3/2}$ cases a fifth representation uses coprime integers of opposite signs. The four positive points can be ordered so that $P_1+P_2=P_3+P_4\ne O$, and they generate a subgroup of rank three on $x^3+y^3=n$. Even the subfamily with the fifth signed pair has at least $c''\sqrt{\log X}/(\log\log X)^{5/6}$ distinct cube-free parts. The construction starts with a square-free integer in Uwe Hollerbach's taxicab table for which Christian Boyer identified a fifth signed pair. [Hollerbach's table and Boyer's observation](https://oeis.org/A003825/a003825.html) · [Quantitative proof](Four%20primitive%20sums%20of%20two%20positive%20cubes.md)

In 2004, Bloms and collaborators modeled primitive positive representations as independent as the right-hand side varies. Their calculation predicted only finitely many integers with four such representations. They questioned the independence assumption in their concluding discussion. The lower bound above disproves this finiteness prediction. [Bloms et al., §2, pp. 516–517 and §4](https://www.pme-math.org/journal/issues/PMEJ.Vol.11.No10.pdf)

Two different pairings of the same four points give elliptic parameter curves with at least three and six independent rational directions. A common prime power in two integer values forces their parameters to approach a fixed difference of branch points at that prime. This separates distinct parameter values in the height lattice and gives the two counting exponents. A second explicit example has 182 digits. [Gcd estimate and rank certificates](../notes/counting%20the%20four-pair%20parameters.md)

**A fixed pattern of three divisor sums occurs infinitely often.** The number of distinct integers \(n\le X\) with three positive representations whose sums \(a+b\) form a geometric progression of ratio \(169/196\) and whose respective gcds are \(1,182,196\) is \(\asymp\log X\). The represented integers have infinitely many cube-free parts, and their three points are independent on the cubic for every sufficiently large member. The proof includes a 121-digit example. Fixing any four distinct ratios for \(a+b\) leaves only finitely many integers after common scaling is removed. [Construction, genus-five finiteness proof and exact generic rank](../notes/triples-and-divisor-products.md)

There are also **infinitely many square-free \(n\) with exactly one unordered representation** for which the dimension over \(\mathbb F_3\) of a rational \(3\)-isogeny Selmer group is at least \(c\sqrt{\log n}\). Thus a classical descent can admit exponentially many classes even when the integer pair is unique. [Proof and quantitative count](../notes/represented-large-selmer.md)

For every fixed nonconstant cube-free polynomial \(d(t)\) of positive rational-function rank \(r\), the maximum number of ordered polynomial representations of \(d(t)m(t)^3\) with \(\deg m\le X\) is asymptotic to an explicit constant times \(X^{r/(r+2)}\). Polynomial coefficients are rational and either sign is allowed. On Ramanujan's 1729 family, the analogous **positive integer** maximum contributed by its rational sections is asymptotic to \(C^+\sqrt X\), with \(1.5479<C^+<1.5778\), after specializing at a large integer \(T\) and allowing \(\log m\le X\log T\) in the window specified below. [Proofs and constants](../notes/polynomial-denominators.md)

Write $n=dm^3$ with $d$ cube-free. Its representations form the set $A_n$ of points $(a/m,b/m)$ on the elliptic curve $F_d:u^3+v^3=d$, with origin $O=[1:-1:0]$. For any nonempty $A\subseteq A_n$, put $M=|A|$ and let $E(A)$ count ordered quadruples with $P_1+P_2=P_3+P_4$ in the elliptic group. Define $J=M^3/E(A)$, let $m_+$ be the part of $m$ supported on primes $1\bmod3$, and put $L_+=1+\log(m_+)/\log(2d)$.

**Unconditional energy bound, in every rank.** There is an absolute constant $C$ such that

$$
M\le L_+\exp\!\big(C\log^2(2J)\big). \tag{E}
$$

Frequent coincidences among elliptic sums therefore force a small representation count. For the full set $A_n$, any fixed bound $\log(2J)\le B\sqrt{\log\log n}$ gives $R(n)\ll(\log n)^{1+CB^2}$ for $n\ge3$, uniformly over all ranks. A sequence exceeding every such power would require both unbounded ranks and increasingly sparse additive coincidences.

There is also a bound independent of energy, valid for every positive integer as $n\to\infty$,

$$
R(n)\le \exp\!\left((\kappa+o(1))\frac{\log n}{\log\log n}\right),
\qquad \kappa=0.31345334711247\ldots .
$$

The proof combines local cubic roots with the elliptic height of the difference between two representations. The elementary divisor estimate gives the constant $\log 2=0.693147\ldots$ on the same scale. Ordinary Vojta on one fixed fourfold would reduce the constant to zero. A uniform bound on the rational ranks of the curves $F_d$ would imply Erdős's logarithmic power for every $n$. At rank one, the ordered maximum has an explicit leading constant and the frequency of at least $k$ unordered pairs decays exponentially in $k^3$. A single logarithm suffices on a set of cube-free parts of relative density above $99.999\%$, at every multiplier. [Proof of the global constant](../notes/height-root-spherical-code.md)

## Problem 829 and the repository audit

Let $R(n)=\#\{(a,b)\in\mathbb Z_{\ge0}^2:a^3+b^3=n\}$. The pairs are ordered. Including zero adds two pairs precisely when $n$ is a positive cube. Both requested catalogs listed problem 829 as open on November 28, 2026. The contribution linked by Conjectures.io derives necessary divisor and discriminant conditions. A search of filenames and contents in all four commits reachable from the public repository found mentions in catalog exports only. The audited commits were 0190ac8, ee59405, c1d1827 and 4199978. The search included the problem number, taxicab and cabtaxi numbers, sums of two cubes, cubic twists, and Mordell curves. ([Conjectures.io](https://conjectures.io/problems/erdos829-erdos-829), [Erdős Problems AI](https://erdosproblems.ai/wiki/problems/diophantine_problems/E0829), [contribution source](https://github.com/conjectures-io/conjectures-contribution/blob/main/contributions/erdos-829/9ee7db6b1010dc7616d1c18fb00a0a420f1e3f422eb3a2c566adda89f156fe7a/script.lean), [repository at the audited revision](https://github.com/sunayvenkat/openproblems/tree/0190ac86db932b3b5d891698cf54ef724c16cb78))

## A short conditional proof of the full logarithmic bound

Assume that the ranks of $x^3+y^3=d$ over $\mathbb Q$ are uniformly bounded by $r_0$ as $d$ varies over the positive cube-free integers. Each representation $a^3+b^3=n$ gives a point $P=[a:b:\sqrt[3]n]$ on the **fixed** curve $F_1:X^3+Y^3=Z^3$, defined over the single field $K=\mathbb Q(\sqrt[3]n)$ of degree at most three. The map from $F_n(\mathbb Q)$ to $F_1(K)$ is an isomorphism onto its image as an elliptic group. Its image has rank $r_d$, where $d$ is the cube-free part of $n$.

The projective logarithmic height of $P$ is at most $(\log n)/3$. Its coordinates are algebraic integers, and at every archimedean embedding their maximum absolute value is $n^{1/3}$. The hyperplane divisor on $F_1$ is linearly equivalent to $3(O)$. Consequently $3\widehat h(P)=h(P)+O(1)$ with a constant for this one fixed curve. Northcott finiteness on $F_1$ in degree at most three supplies an absolute lower bound $b>0$ for the positive canonical heights and an absolute bound $t$ on the number of torsion points of that degree. Each difference of two of our points still belongs to $F_1(K)$, so distinct points modulo torsion have distance at least $\sqrt b$ in the canonical-height norm.

In dimension $r_d$, pack disjoint balls of radius $\sqrt b/2$ about the represented classes. All fit inside a ball of radius $C\sqrt{\log(2n)}+\sqrt b/2$, with $C$ absolute. Comparing volumes and reinstating torsion proves

$$
R(n)\le t\big(1+C'\sqrt{\log(2n)}\big)^{r_d}
   \ll_{r_0}(\log(2n))^{r_0/2}.
$$

This proves the catalog assertion under the stated uniform rank hypothesis. Unconditionally, a counterexample sequence exceeding every fixed logarithmic power would produce elliptic curves over $\mathbb Q$ of arbitrarily large rank in this single cubic-twist family. The later fixed-rank estimates in this report improve the exponent. [Silverman, *The Arithmetic of Elliptic Curves*, Ch. VIII](https://www.math.ens.psl.eu/~obenoist/refs/Silverman.pdf)

## Two positive primitive chords with the same sum

Take the square-free integer $N=2\,724\,248\,230\,569\,896\,697\,541$. Its prime factors are $7,19,61,73,109,139,409,547,661,2053$, each with exponent one. The four points below are ordered pairs of coprime positive integers on $x^3+y^3=N$. Each row gives a chord.

| First endpoint | Second endpoint | Line |
| --- | --- | --- |
| $(10\,230\,894,11\,824\,693)$ | $(8\,518\,752,12\,818\,077)$ | $756x+1303y=23\,142\,130\,843$ |
| $(3\,515\,718,13\,891\,669)$ | $(13\,039\,368,7\,975\,069)$ | $228x+367y=5\,899\,826\,227$ |

Both lines pass through $(-41\,039\,550,41\,571\,781)$, which satisfies the same cubic. The elliptic chord law makes both endpoint sums the negative of this common third point. The products of $a+b$ at the two endpoints are different, respectively $470\,596\,288\,313\,623$ and $365\,806\,437\,446\,119$. Exhausting all $1\,024$ divisors of $N$ gives eight ordered positive representations, 27 distinct elliptic pair sums and energy 216. [Original numerical representations](https://oeis.org/A003825/a003825.html) · [Exact integer verifier](../code/check_829.mjs)

**Why the example gives an infinite family.** For a direction $(s,-t)$, $s,t>0$ coprime and $s\ne t$, write the common third point up to scale as $(X,Y)$. A residual chord point $(X+sz,Y-tz)$ is determined by

$$
(s^3-t^3)z^2+3(Xs^2+Yt^2)z+3(X^2s-Y^2t)=0.
$$

Requiring the discriminant to be square gives a double cover of the $[X:Y]$-line. For distinct positive rational slope magnitudes $t/s\ne1$, the pairs of branch points are disjoint. With $h$ directions the connected joint cover has genus $1+2^{h-1}(h-2)$. For the two directions above it is a genus-one curve. The two independent choices of signs of the discriminant roots at the displayed third point give four rational points. Its smooth reductions have six points over $\mathbb F_5$ and 16 over $\mathbb F_{23}$. The rational torsion has order at most $\gcd(6,16)=2$, so the curve has positive rank. [Cover equations, branch points and reduction counts](../notes/secants.md)

For these fixed directions, integrality and primitivity of the residual points require conditions at only finitely many primes, all dividing one of the two integers $s^3-t^3$. Those conditions persist in suitable prime-adic neighborhoods of the example. A real neighborhood preserves the four distinct positive unordered representations. Multiples of a nontorsion point of the genus-one curve can be restricted to the prescribed local neighborhoods and remain dense in the required real component. This gives infinitely many rational configurations. Fixing a cube-free part $d$ imposes the additional cubic cover $dZ^3=X^3+Y^3$. Its joint cover for these two directions has genus 13, so Faltings's theorem gives finitely many configurations for each fixed $d$. Infinitely many distinct $d$ therefore occur among the integers $n=dm^3$ obtained. The four points generate rank at most three by their displayed relation, and at least three because their four projective ternary character values are distinct with no three collinear, as proved below. [Primitivity and infinitude proof](../notes/secants.md) · [Faltings, Theorem 7](https://pazuki.perso.math.cnrs.fr/index_fichiers/Faltings83b.pdf)

For the first pencil normalize the mixed common point to coprime coordinates $X_0,Y_0$ and put $M=|X_0^3+Y_0^3|$. On the admissible real arc, $\log M=12\widehat h(U)+O(\sqrt{\widehat h(U)}+1)$ in the parameter $U$. Away from a fixed finite set of differences, $\log\gcd(M(U),M(U'))\ll1+\widehat h(U'-U)$. Thus distinct parameters in a sufficiently small coefficient box of side $\eta R$ at distance $R$ give distinct integers. Three certified directions supply $\gg R^3$ positive examples of size $\exp(O(R^2))$ with an integral mixed fifth pair. Pairing the four seed points instead as $(P_1,-P_3)$ and $(P_4,-P_2)$ gives six independent directions on another elliptic parameter curve. Here the common point has denominator $1608$ and the four residual pairs are again primitive after this fixed scaling. The second box supplies $\gg R^6$ different integers. [Both pencils and the gcd-height argument](../notes/counting%20the%20four-pair%20parameters.md) · [Counting their different cube-free parts](../notes/cube-free%20parts%20of%20the%20four-pair%20family.md)

For three prescribed directions the joint cover already has genus five with the cube-free part free to vary. Thus their simultaneous occurrence for one nonzero primitive elliptic sum is confined to finitely many integers, with a finite set depending on the directions. Fixing a cube-free part gives genus four even for one prescribed direction. A separate example starting from $1\,299\,047\,398\,831$ has one positive and one mixed-sign chord. An angular invariant obstructs deforming those particular directions to two positive chords. [Fixed directions and the signed example](../notes/secants.md)

## Why additive energy controls the denominator

Ordinary addition and multiplication of the integer sums \(a+b\) give another restriction that holds in every rank. Let \(A\) be any set of \(M\) such sums from the same \(n\), and put \(H=\log(3n)\). Each of \(A+A,A-A,AA,A/A\) has size \(\gg M^{3/2}/H\). If any one of the four sets has at most \(KM\) elements, there are \(O(K^2H^2)\) unordered representations in \(A\), since a sum \(a+b\) determines its unordered pair. The argument uses two-prime character sums for the square \(3s(4n-s^3)\) at \(s=a+b\). [Energy estimates for divisor sums](../notes/sieving%20translates%20of%20divisor%20sums.md)

Put $K=|A+A|/M$, and let $s$ be the dimension spanned over $\mathbb R$ by the differences of points of $A$ in the free Mordell–Weil lattice. For some integer $0\le D\le\min(s,C\log(2K))$ one has the more precise estimate

$$
 M\le(2K)^{C(1+D)}L_+^{D/(D+2)}. \tag{D}
$$

Here all constants are absolute. To see the role of dimension, keep the most frequent torsion component. Its cost is bounded by the absolute torsion bound proved below. The weak polynomial Freiman–Ruzsa theorem supplies $\ge(2K)^{-C}M$ remaining points in an affine flat of dimension $D$. One can retain this fraction, with a larger $C$, in a shell $T\le\|P\|\le6T$ for the normalized canonical height norm. Indeed, if $\rho>0$ is a median norm, translates of the negative lower half by upper-half points more than $2\rho$ apart are disjoint in $A-A$. Since $|A-A|\le K^2M$, a polynomial number of $2\rho$-balls cover the upper half. The most populous ball cuts out the required shell. A zero median leaves at most two points in the flat subset. [Gowers, Green, Manners and Tao, Theorem 1.3](https://arxiv.org/pdf/2311.05762#page=2) · [Petridis on Plünnecke–Ruzsa inequalities](https://arxiv.org/abs/1101.3507)

Let $B$ be the retained shell. For $0<\delta<1$ take a maximal $2\delta T$-separated subset $Z$ of $B$. Its translates of the differences of norm at most $\delta T$ in $B-B$ are disjoint in $2A-A$, which has at most $K^3M$ elements. Subdivide the most populous covering ball of radius $2\delta T$ into at most $9^D$ balls of radius $\delta T/2$. One contains a set $V$ with $|V|\ge |B|/(9^D|Z|)$ and $|V-V|\le(2K)^C|V|$. Packing also gives $|Z|\le(C/\delta)^D$.

For large $T$, each $P\in V$ contributes $\gg T^2\log(2d)$ in split-prime denominator levels. Each nonzero difference contributes at most $C\delta^2T^2\log(2d)$ by the height bound and uniform lattice spacing. Take $\delta=(2K)^{-C_0}$ for a large absolute $C_0$. The difference sum in the denominator inequality (2) then costs at most half the contribution of $V$. This yields $MT^2\le(2K)^{C(1+D)}L_+$. Lattice packing gives $M\le(2K)^C(CT)^D$ for large $T$ and handles bounded $T$ directly. Eliminating $T$ proves (D). The quantitative Balog–Szemerédi–Gowers theorem extracts a subset of size $\ge M/(2\sqrt J)$ whose difference set has size at most $CJ^4$ times its own size. Plünnecke–Ruzsa converts this into a sumset bound polynomial in $2J$. Applying (D) to this subset proves (E). [Reiher and Schoen](https://arxiv.org/abs/2308.10245) · [Full proof and sharp bounded-doubling examples](../notes/additive-structure.md)

One can also bound a low-energy set if its affine dimension $s\ge1$ is known. Applying Cauchy–Schwarz to sums of the lower half by norm and the shell estimate (5) below to the upper half gives

$$
M\ll_s L_+^{\,s(s+2)/(4(s+1))}J^{-(s+2)/(2(s+1))}.
$$

In particular, for $s=2$ and $E(A)\le bM^2$, one has $M\ll_b L_+^{2/5}$ even when the ambient curve has higher rank. [Median and shell calculation](../notes/additive-structure.md)

**Primitive representations have fewer additive coincidences.** For every nonempty subset $A$ of the primitive representations of one integer $N$, let $\theta=\log_3(2.756)$. Uniformly over all ranks,

$$
|A+A|\gg M^{1+\eta},\qquad E(A)\ll M^{3-\delta},\qquad
\eta=\frac{1-\theta}{3\theta}=0.02789\ldots,\qquad
\delta=\left(\tfrac12+\frac{12\theta}{1-\theta}\right)^{-1}=0.006949\ldots .
$$

On positive primitive pairs the character $(a,b)\mapsto-a/b\bmod N$ is injective. Hölder's inequality implies that a zero-sum triple in its ternary image $C$ has three equal entries. On a full primitive fiber with $N>2$, swapping the two coordinates negates the character. Hence distinct unordered representations give distinct projective ternary points with no three collinear. Write $3C=C+C+C$. A random linear map to $\mathbb F_3^D$ with $|3C|<3^D\le3|3C|$ has probability at most $(|3C|-1)3^{-D}<1$ of killing a nonzero member of $3C$. Choose a map whose kernel misses those elements. It preserves the triple restriction and is injective on $C$, since $C-C\subseteq3C$. The Ellenberg–Gijswijt cap-set bound then gives $M\ll|3C|^\theta$. Plünnecke–Ruzsa gives $|A+A+A|\le K^3M$ and $|B+B+B|\ll J^{12}|B|$ for the Balog–Szemerédi–Gowers subset $B$ used above. Applying the cap bound to their respective images proves both powers. The two axial primitive pairs at $N=1$ fit the absolute constants. [Ellenberg and Gijswijt, Corollary 5](https://annals.math.princeton.edu/wp-content/uploads/annals-v185-n1-p08-p.pdf#page=4) · [Character, cap and energy proof](../notes/crt-lifts.md)

If $A\subseteq A_n$ uses $T$ distinct reduced denominators $q$, each class gives primitive integer pairs for $dq^3$ on the same curve $F_d$. Minkowski's inequality for the Fourier $L^4$ norm $E(A)^{1/4}$, followed by Hölder over the classes, yields $E(A)\ll T^{1+\delta}M^{3-\delta}$. Thus $E(A)\gg M^3$ requires at least $\gg M^{\delta/(1+\delta)}$ distinct denominators. The estimate allows a single denominator class to have many points of low energy.

There is an elementary restriction on each repeated nonzero sum. Work on $x^3+y^3=N$. If two primitive points $(a,b),(c,e)$ have elliptic sum with negative $(u/D,v/D)$ in lowest terms, their chord gives $uac+vbe=ND$. Different unordered decompositions give different product vectors $(ac,be)$ on this integral line. Consecutive determinants along the line are nonzero multiples of $ND$, while the determinant of the two extreme vectors has magnitude less than $N^{4/3}$. Consequently the sum has fewer than $1+N^{1/3}/D$ unordered decompositions. In particular $D\ge N^{1/3}$ forces uniqueness. [Chord identity, local Sidon intervals and exact examples](../notes/secants.md)

**Elliptic sums and the divisors $a+b$.** For $A\subseteq A_n$ let $D=\{a+b:(a/m,b/m)\in A\}$. Every member divides $n$, and any given $a+b$ determines at most two ordered pairs, so $M/2\le |D|\le M$. Put $V=\min(|D D|,|D/D|)$ and $K_D=V/|D|$. Uniformly in $n$ and the rank,

$$
 E(A)\ll V M^{3/2},\qquad M\ll(K_D J)^2,\qquad
 V^6 |A-A|^5\gg\frac{M^{14}}{\log^2(2M)}.
$$

On the real cubic $a^3+b^3=n$, the nonnegative arc joins the two finite real flexes of order three. It occupies $1/3$ of the real elliptic circle, so its pair sums and differences lift without ambiguity to real numbers. In a group parameter $t$ of period one, differentiation gives $a'=c b^2$, $b'=-c a^2$ and $(\log(a+b))''=-c^2(a^2+b^2)<0$ for a nonzero constant $c$. For a fixed elliptic sum, strict concavity makes $(a+b)_P(a+b)_Q$ determine the unordered pair. For a fixed nonzero difference, the ratio $(a+b)_P/(a+b)_Q$ determines the ordered pair. Apply Li and Roche-Newton's incidence estimates to the lifted parameters, the strictly concave function $f(t)=\log(a+b)$ and the auxiliary set $\log D$ or $-\log D$. The function extends from the arc to the real line by tangent-matching quadratic tails. Their energy bound and difference-set estimate give the displayed inequalities. In a complete fiber swapping the summands negates the point, so $|A-A|=|A+A|$. [Li and Roche-Newton, Theorem 1.1 and Corollary 3.3](https://www.impan.pl/shop/en/publication/transaction/download/product/83486) · [Elliptic parameter and incidence proof](../notes/divisor-products.md)

For primitive pairs this uniqueness gives a local count. If a nonzero elliptic sum has $k$ nonidentity split-prime coordinates under the character $\chi_n$, it has at most $3^k$ ordered decompositions. Outside those $k$ primes the ratio $(a+b)_P/(a+b)_Q$ has valuation zero. At each remaining prime its valuation is $0$ or $\pm v_p(n)$. On any fixed rational cyclic subgroup one also gets almost maximal multiplicative growth. After removing at most 14 distinct values from $D$, a product of any fixed number of the remaining values determines its multiset of factors. The proof uses a new numerator prime at each sufficiently large multiple on the Mordell curve. [Prime valuations and cyclic-subgroup proof](../notes/divisor-products.md)

For triples set \(z(P)=(1+i\sqrt3(b-a)/(a+b))/2\). The elliptic sum \(\sum_{j=1}^3P_j\) and product \(\prod_{j=1}^3 z(P_j)\) determine three positive points up to permutation on the entire real cubic. Their group parameters, \(\log(a+b)\) and \(\arg z\) have derivatives spanning \(1,a,b\). Strict concavity of the arc then distinguishes any two triples. The geometric progression above gives two distinct quadruples of positive integer points with the same sum and product data, with repetitions allowed. Its family has Mordell–Weil rank exactly three over its rational function field, as certified by reduction modulo 19. [Triple uniqueness, integer collisions and rank certificate](../notes/triples-and-divisor-products.md)

There is also a restriction on varying ratios. For two distinct unordered representations \(P_i,P_j\), let \(N_i=n/\gcd(a_i,b_i)^3\), \(s_i=a_i+b_i\), and map the points to \(F_1\) by dividing by \(\sqrt[3]n\). Their canonical heights satisfy \(\widehat h(P_i)=\frac19\log N_i+O(1)\) and \(|\langle P_i,P_j\rangle|\ll 1+h(s_i/s_j)\), where \(h\) is rational logarithmic height. In rank \(r\ge1\), at most \(2r\) unordered pairs with \(N_i\ge V\) can have all \(1+h(s_i/s_j)\le c\log V/\sqrt r\) for sufficiently large \(V\) and a sufficiently small absolute \(c\). [Conic parametrization and height estimate](../notes/triples-and-divisor-products.md)

**A fixed product on the entire rational curve.** For every fixed integer $k\ge1$ and every $w>0$, the number of ordered rational tuples on $F_d$ with $\prod_{i=1}^k(u_i+v_i)=w$ is at most $C_k^{1+r_d}$. The bound is uniform in the heights of the tuples. Since each integer $a+b$ divides $n$, the estimate gives

$$
R(n)^k\le C_k^{1+r_d}\tau(n^k),
$$

where $\tau$ is the divisor-counting function. For the proof, the map $\sigma=u+v$ has degree two. On the short Mordell model $Y^2=X^3-432d^2$ it is $12d/X$. On the real circle it is bounded and nonnegative, with its unique zero at the origin. The closure of a fixed nonzero product is a divisor in $F_d^k$ of total degree $2^k k!$ for the product polarization induced by $\sigma$. Uniform Mordell–Lang covers its intersection with $F_d(\mathbb Q)^k$ by $C_k^{1+r_d}$ cosets contained in the divisor, after accounting for its bounded number of components. If two rational tuples in one coset have a difference $P$ of infinite order, every translate by $jP$ stays in that coset. At least one coordinate approaches the origin along a subsequence by density on the real circle. The other $\sigma$-values stay bounded, contradicting the prescribed positive product. Thus each covering coset contributes at most the uniformly bounded number of rational torsion tuples. [Gao, Ge and Kühne, Theorem 1.1](https://pmihes.centre-mersenne.org/item/10.5802/pmihes.26.pdf#page=2) · [Product-divisor proof](../notes/divisor-products.md)

For a full fiber the exponent $1+r_d$ here can be replaced by $1+s$, where $s$ is its affine dimension. Indeed $A_n=-A_n$, so every $2P=P-(-P)$ lies in the span of the differences. If $s=o(\log n/\log\log n)$, one obtains $\log\max(1,R(n))=o(\log n/\log\log n)$ by using the maximal-order divisor bound $\log\tau(n^k)\le(\log(k+1)+o_k(1))\log n/\log\log n$ and then letting $k$ grow. Uniform height packing below gives the same conclusion from $s\le r_d\ll1+\omega(3d)$.

**Product multiplicities from elliptic doubling.** Let $K=|A+A|/M$ and $D^{(k)}=\{d_1\cdots d_k:d_i\in D\}$. For every fixed $k\ge2$ there is a constant $a_k$ for which each individual product of $k$ values $a+b$ has at most $(2K)^{a_k}$ ordered decompositions from $A$. The weak polynomial Freiman–Ruzsa theorem and the covering argument by disjoint translates put all of $A$ in $(2K)^{O(1)}$ translates of a single subgroup of rank $O(\log(2K))$. Fixing one translate for each input gives a subgroup of rank at most $O(\log(2K))+k$, to which the preceding fixed-product theorem applies.

Applying this bound to the Balog–Szemerédi–Gowers subset gives, after increasing $a_k$,

$$
\frac{M^k}{(2J)^{a_k}}\le |D^{(k)}|\le\tau(n^k).
$$

Consequently $\log M=o(\log n/\log\log n)$ whenever $\log(2J)=o(\log n/\log\log n)$, with no rank condition. For each fixed $k$ the divisor bound contributes at most $\log(k+1)/k$ to the leading constant, and $k$ can be arbitrarily large. The expansion in the number of product values at bounded rank also follows from Harrison, Mudgal and Schmidt's theorem on correspondences between one-dimensional algebraic groups. The estimate for an individual prescribed product uses the real-circle argument above. [Harrison, Mudgal and Schmidt, Theorem 2.1](https://arxiv.org/html/2603.06483v1#S2.SS1) · [Covering, multiplicity and energy proofs](../notes/divisor-products.md)

## A weighted ternary code bounds every primitive fiber

Let $P(N)$ count the ordered pairs contributing to $R(N)$ with $\gcd(x,y)=1$, and let $h=h(N)$ count the prime divisors of $N$ congruent to one modulo three. Write $H(u)=-u\log u-(1-u)\log(1-u)$. The local roots alone give

$$
P(N)\ll_\epsilon e^{(\kappa_{\rm H}+\epsilon)h(N)},\qquad
\kappa_{\rm H}=H(1/9)+\tfrac19\log2=0.4258484492\ldots .
$$

**Prime factors give a distance inequality.** At a split prime $p^e\Vert N$, a primitive solution has $y$ a $p$-adic unit. The ratio $x/y$ gives one of three roots of $T^3+1$ modulo $p^e$, by Hensel lifting. Label the roots by $0,1,2$ in any fixed order and assign weight $w_p=e\log p$. An inert prime has just the root $-1$. If $3^e\Vert N$ with $e>0$, primitivity gives $e\ge2$ and $v_3(x+y)=e-1$ from $N=(x+y)((x+y)^2-3xy)$. Axial pairs arise primitively only at $N=1$.

For two distinct primitive pairs the integer $xy'-x'y$ is nonzero, because a ray in the nonnegative quadrant meets $x^3+y^3=N$ in at most one point. Its absolute value is at most $N^{2/3}$. Every prime power on which the split labels agree divides that integer, as do all inert prime powers and the factor $3^{e-1}$ if $3\mid N$. Thus the words have weighted Hamming distance

$$
d_w(c,c')=\sum_{p:\,c_p\ne c'_p}w_p
\ \ge\ \tfrac13\log N-\log3
\ \ge\ \tfrac13 W-\log3,\qquad W=\sum_{p\ \mathrm{split}}w_p.
$$

For $N>27$ this also proves that the words distinguish the primitive pairs. For bounded $h$ we may use $P(N)\le3^h$ there, and the finitely many $N\le27$ can be included in the implicit constant.

**Fourier proof of the cardinality bound.** On the group $G=(\mathbb Z/3\mathbb Z)^h$, with coordinate vectors $e_i$ and coordinate weights $w_i$, define

$$
(A_w f)(v)=\sum_i w_i\bigl(f(v+e_i)+f(v-e_i)\bigr).
$$

A character with frequency $\xi$ has eigenvalue $\Lambda(\xi)=2W-3d_w(\xi,0)$. Differences of distinct codewords therefore have eigenvalue at most $\mu=W+3\log3$. The following adapts the first linear-programming bound for codes to the unequal arithmetic weights. ([Navon and Samorodnitsky on the Fourier method](https://arxiv.org/abs/math/0702425), [Chailloux and Debris-Alazard, Theorem 4 for equal weights](https://arxiv.org/html/2405.07666v2#S4.SS1))

Fix $1/9<\beta<2/3$ and let $\mathcal B$ be the **ordinary** Hamming ball of radius $\lfloor\beta h\rfloor$. Its restricted weighted adjacency operator has largest eigenvalue $\lambda$. For any radial test vector the weighted Rayleigh quotient equals $W/h$ times its unweighted quotient, since permutations of the coordinates leave the vector fixed. In the unweighted operator the normalized indicator of layer $j$ has diagonal entry $j$ and entry $\sqrt{2(h-j)(j+1)}$ to the next layer. These follow by counting, respectively, changes between the two nonzero symbols and changes from zero to a nonzero symbol. Use equal coefficients on the normalized indicators of the outermost $\lfloor\sqrt h\rfloor$ layers and zero elsewhere. Both endpoints cost $o(h)$ in its Rayleigh quotient. Consequently

$$
\lambda\ \ge\ W\left(\beta+2\sqrt{2\beta(1-\beta)}-o(1)\right).
$$

The expression in parentheses before the error is one at $\beta=1/9$ and is strictly larger for $1/9<\beta<2/3$. Since $W\ge h\log7$, it follows that $\lambda-\mu\ge c_\beta W$ for large $h$, uniformly in all the weights.

Take a nonnegative top eigenfunction $f$ of the restricted operator and extend it by zero outside $\mathcal B$. Then $g=(A_w-\mu)f$ is pointwise nonnegative, by the eigenvalue inequality inside the ball and nonnegative adjacency outside. Use the unnormalized finite Fourier transform and put $K(\xi)=(\Lambda(\xi)-\mu)|\widehat f(\xi)|^2$. Its inverse Fourier coefficients are nonnegative, since they form the convolution of $g$ with $v\mapsto f(-v)$. Its constant coefficient is $\overline K=|G|^{-1}\sum_\xi K(\xi)=(\lambda-\mu)\sum_v f(v)^2$ by Parseval. If $\mathcal C$ is the code, summing characters gives

$$
|\mathcal C|^2\overline K
\ \le\ \sum_{c,c'\in\mathcal C}K(c-c')
\ \le\ |\mathcal C|K(0).
$$

The second inequality uses $K(c-c')\le0$ off the diagonal. Since $K(0)=(2W-\mu)(\sum f)^2$, Cauchy–Schwarz on the support of $f$ gives $|\mathcal C|\le(2W-\mu)|\mathcal B|/(\lambda-\mu)\ll_\beta|\mathcal B|$. The ball size is $\sum_{j\le\beta h}\binom hj2^j=\exp((H(\beta)+\beta\log2+o(1))h)$. Taking $\beta$ sufficiently close to $1/9$ proves the asserted estimate for $P(N)$, with $e^{\kappa_{\rm H}}=1.53088875\ldots$. [Weighted Fourier argument](../notes/weighted-ternary-code.md)

**Example.** The cube-free integer $N=1{,}801{,}049{,}058{,}342{,}701{,}083$ is the product $7\cdot31\cdot37\cdot43\cdot163\cdot193\cdot9151\cdot18121$. Four primitive unordered representations have smaller summands $92{,}227$, $136{,}635$, $341{,}995$, and $600{,}259$. Taking both orders gives eight distinct words. Over their 28 pairs, the smallest product of primes on which the labels differ is $66{,}632{,}671$. The minimum relative weighted distance is therefore $0.42856543\ldots$, above $1/3$ in this example. [Integer pairs and independent elliptic secant calculations](../notes/secants.md)

**Fourier normalization check.** With weights $(1,2,4)$ and required distance $3$, use $\mu=5$ and support $f$ on the radius-one ball in $(\mathbb Z/3)^3$, with $f(0)=21$ and $f(\pm e_i)$ equal to $3,7,21$ respectively. Direct evaluation gives $A_w f-\mu f\ge0$. All 27 inverse Fourier coefficients of $K$ are positive integers, with minimum $529$, mean value of $K$ equal to $5{,}031$, and $K(0)=62{,}001$. Thus the finite certificate gives $|\mathcal C|\le62{,}001/5{,}031<13$. [Runnable arithmetic and Fourier checks](../code/check_829_code.mjs)

## Combining the local roots with the elliptic height

Write $N=dm^3$ with $d$ cube-free, put $L_0=\log N$, and map a primitive positive pair to $P=[a:b:\sqrt[3]N]$ on the fixed curve $F_1$. Choose one orientation per unordered pair. Its canonical height for the identity divisor satisfies $\widehat h(P)=L_0/9+O(1)$ because its projective height is $L_0/3$. If $a_{PQ}$ is the fraction of $L_0$ from prime powers $p^e\Vert N$ at which $a/b$ has the same residue for two such pairs, then

$$
\widehat h(P-Q)\ge \tfrac13L_0 a_{PQ}-O(1).
$$

Indeed, on $Y^2=X^3-432$ one has $X=12\sqrt[3]N/(a+b)$ and $Y=36(a-b)/(a+b)$. At the common root $-1$ the two points approach the identity with depth $e/3$, up to an absolute correction at two and three. The formal group gives the same lower bound for their difference. At any other common root the two $X$-coordinates have valuation $e/3$ and $Y(P)+Y(Q)$ is a unit. The chord for $P-Q$ gives $v_p(X(P-Q))\le-2e/3$. Summing these contributions to the $X$-height proves the inequality.

Let $\theta$ be the fraction of $L_0$ from split primes. Let $V$ be the mean of $\cos(2\pi(c_p-c'_p)/3)$ over these primes, with weights $e\log p$ normalized to sum to one. For $\theta=0$ set $\theta V=0$. Polarizing the height inequality shows that the unit height vectors satisfy $u_P\cdot u_Q+\theta V\le\theta-1/2+O(1/L_0)$. A positive-definite kernel on the product of the sphere and the ternary words bounds the size of a set satisfying this inequality. Put $\beta=1/26$, $t=1/2-\beta/2-\sqrt{2\beta(1-\beta)}$ and $\tau=((1-t^2)^{-1/2}-1)/2$. With $A_s=(1+\tau)\log(1+\tau)-\tau\log\tau$ and $A_c=H(\beta)+\beta\log2$, the resulting bound is

$$
 P(N)\ll_\epsilon
 \exp\big((A_s+\epsilon)r_d+(A_c+\epsilon)h(N)\big),\qquad
 \kappa=2A_s+A_c=0.31345334711247\ldots .
$$

On the sphere, the Gegenbauer polynomials up to degree $\tau r_d$ contribute the entropy $A_s$. On the ternary side, the Hamming ball of radius $\beta h(N)$ contributes $A_c$. Taking the sphere degree slightly larger gives a strict spectral inequality, after which the degree parameter tends back to $\tau$. Degree-three descent over the Eisenstein field gives $r_d\le2\omega(d)+2$, where $\omega$ counts distinct prime factors. Thus $P(N)\ll_\epsilon\exp((\kappa+\epsilon)\omega(N))$. The proof includes the integral chord calculation and a finite audit over 263 primitive fibers. [Product kernel, descent and exact constants](../notes/height-root-spherical-code.md) · [Cohn and Zhao on spherical linear programming](https://arxiv.org/pdf/1212.5966#page=6)

## Removing common factors gives the global constant

Take $e^\kappa<B<2$. Extracting the common gcd gives $R(n)=\sum_{g^3\mid n}P(n/g^3)$. Majorize $P(N)$ by $C_B B^{\omega(N)}$. At $p^e\Vert n$ the sum over the gcd gives $1+uB$ if $e=3u$, and $(u+1)B$ if $e=3u+1$ or $3u+2$. Both are at most $e+1$. They are also at most $B^e$ because $B^3>1+B>2$, $1+uB\le(1+B)^u$, and $u+1\le2^u$. Consequently

$$
R(n)\ll_B F_B(n),\qquad
F_B(n)=\prod_{p^e\Vert n}\min(B^e,e+1),
$$

where the implied constant may depend on $B$. The function $x\mapsto\min(x\log B,\log(1+x))$ is concave and zero at $x=0$, hence subadditive. It follows that $F_B$ is submultiplicative, including at common prime factors. For the independent Hamming bound one can take $B_{\rm H}>e^{\kappa_{\rm H}}>3/2$ and retain its linear local majorant $1+(B_{\rm H}-1)e$. [Common-factor bound from the ternary words alone](../notes/weighted-ternary-code.md)

Put $L_0=\log n$, $\ell=\log L_0$, and $Y=L_0/\ell^3$. There are at most $Y$ primes at most $Y$, each contributing $O_B(\ell)$ to $\log F_B(n)$ since $e\le L_0/\log2$. Above $Y$, the bound $F_B(p^e)\le B^e$ gives a contribution at most $(\log B)L_0/\log Y$. As $\log Y=\ell-3\log\ell$, let $n\to\infty$ and then $B\downarrow e^\kappa$ to obtain

$$
\limsup_{n\to\infty}
\frac{\log\max(1,R(n))\,\log\log n}{\log n}\le\kappa .
$$

For the elementary comparison, $s=x+y$ divides $n$, and $s,n$ determine $\{x,y\}$ by a quadratic equation. Hence $R(n)\le2\tau(n)$, where $\tau(n)=F_2(n)$, and the same prime split gives the constant $\log2$. The global result still permits growth faster than any fixed power of $\log n$.

**Consequence for growing moments.** Write $U(n)$ for the unordered nonnegative count and $a=\Gamma(4/3)^2/(2\Gamma(5/3))$. For each $0<b<2/(3\kappa)=2.126844944\ldots$ there is $\delta_b>0$ such that both $\sum_{n\le X}U(n)^k$ and $\sum_{n\le X}(R(n)/2)^k$ equal

$$
aX^{2/3}+O_b(X^{2/3-\delta_b})
\qquad(1\le k\le b\log\log X,\ k\ \text{integral}).
$$

The constant is the area of half the positive-quadrant region $x^3+y^3\le1$. For a primitive pair of size at most $H$ with $N=x^3+y^3\le H^3$, some divisor $q\le H^2$ carries at least two thirds of $\log F_B(N)$ up to $\log B$. Select successive prime powers in decreasing order of their contribution per unit of $\log q$. At most $3^{\omega(q)}$ congruence lattices contain the eligible pairs, and their primitive rays have angular separation at least $q/(2H^2)$. This bounds the raw moment by $X^{2/3+o(1)}$ throughout the stated range, including the sum over common coordinate divisors. Heath-Brown's bound $\sum_{U(n)\ge2,\,n\le X}U(n)^2\ll_\eta X^{4/9+\eta}$ then gives the power saving by interpolation. For each fixed $0<v\le\kappa$, at most $X^{\min(4/9,\,(2/3)(1-v/\kappa))+o(1)}$ integers up to $X$ have $\log U(n)\ge v\log X/\log\log X$. In particular integers approaching the upper constant $\kappa$ occur only $X^{o(1)}$ times. The analogous exponent for $F_B$ itself is sharp even on represented integers, by taking cube multiples of primorials. A polynomial bound for one moment of order $\asymp\log X/\log\log X$ would settle the full question. [Heath-Brown, Theorem 1](https://doi.org/10.4064/aa-79-1-17-30) · [Moment proof, sharp distribution of the majorant and limits of amplification](../notes/moments.md)

Rational maps also limit amplification by changing the right-hand side. For **any** nonzero integers \(n,n'\), a rational map \(F_n^k\dashrightarrow F_{n'}\) over \(\mathbb Q\) that varies with its inputs exists exactly when \(n'/n\) is a rational cube. After scaling, it is an elliptic-group linear combination of its inputs plus a rational translation. For maps \(F_t^k\dashrightarrow F_t\) over \(\mathbb Q(t)\), a single polynomial denominator of separate degrees \(\delta_i\) can simultaneously clear at most \(k+\lfloor\sum_i\delta_i/2\rfloor\) distinct nonconstant maps up to sign, and this bound is attained. Thus a rational procedure on the whole product cannot move an exceptional fiber to another cube-free part. [Classification, degree bound and explicit equality examples](../notes/moments.md#which-rational-maps-can-amplify-a-representation-count)

## The cube-free part determines the elliptic curve

Write each $n\ge1$ uniquely as $dm^3$ with $d$ cube-free. Let $F_d$ be the elliptic curve $U^3+V^3=dW^3$ with origin $O=[1:-1:0]$. Write $r_d=\operatorname{rank}F_d(\mathbb Q)$, $t=\log(2d)$, and $L=1+\log(m)/t$. All logarithms are natural. The symbol $\ll_r$ allows a multiplicative constant depending only on the indicated rank.

**Theorem 1.** For every $d,m$ as above, with $r=r_d$, the following bounds hold.

| Rank | Upper bound for $R(dm^3)$ |
| --- | --- |
| $0$ | $O(1)$ |
| $1$ | $O(L^{1/3})$ |
| $2$ | $O(L^{1/2}\log(2L))$ |
| $r\ge3$ | $O_r(L^{r/4})$ |

For every fixed $d$ of positive rank, the corresponding lower bound is

$$
M_d(X):=\max_{1\le m\le X}R(dm^3)\ \gg_d\ (\log X)^{r/(r+2)}
\qquad (X\ \text{sufficiently large}).
$$

At rank one $M_d(X)\asymp_d(\log X)^{1/3}$, with the leading constant computed below. At rank two,

$$
(\log X)^{1/2}\ll_d M_d(X)\ll_d(\log X)^{1/2}\log\log X .
$$

The upper exponents at ranks three and four are $3/4$ and $1$. The fixed-twist lower constants may depend on $d$. The upper bounds in the table are uniform over all cube-free parts of the indicated rank and can use only the prime factors $p\equiv1\bmod3$ of the multiplier in $L$. Silverman proved an exponential-in-rank bound for primitive integral solutions for every right-hand side. Every solution at a cube-free right-hand side is primitive. Everest, Ingram and Stevens proved that at rank one a cube-free right-hand side has at most two ordered integral solutions. Theorem 1 also counts the imprimitive pairs at every multiplier. The rank-dependent lower construction has antecedents in Silverman and Stewart. [Silverman and Tate, Theorem 5.4](https://link.springer.com/book/10.1007/978-3-319-18588-0) · [Silverman, pp. 337–338](https://sites.math.rutgers.edu/~tunnell/courses/574/574-S19/taxi.pdf) · [Everest, Ingram and Stevens, Corollary 1.3](https://arxiv.org/html/math/0703553) · [Stewart](https://doi.org/10.1093/imrn/rnn040)

A complex-multiplication argument removes the rank-two factor $\log(2L_+)$ for many individual multipliers. On $E_d:Y^2-dY=X^3$, put $m_b=\prod p^{v_p(m_+)}$ over split $p\nmid d$ with noncyclic $E_d(\mathbb F_p)$. The square-root bound $R(dm^3)\ll_C\sqrt{L_+}$ holds whenever $\log(m_b)/\log(2d)\le C L_+/\log^2(2L_+)$. This includes every multiplier for which the relevant good-reduction groups are cyclic. Split primes dividing $d$ are allowed with arbitrary multiplicity. [Rank-two proof by complex multiplication](../notes/cm-denominator-nets.md)

An independent rank-two criterion uses the indices of the denominator subgroups $\Gamma_{p,e}=\{O\}\cup\{P:p^e\mid W(P)\}$ in the rational Mordell–Weil group. If the indices for the split levels $p^e\mid m_+$ take at most $k$ different values and each value has at most $j$ distinct prime divisors, then $R(dm^3)\ll_{k,j}\sqrt{L_+}$. One common prime-power index suffices with an absolute constant, even for noncyclic quotients. [Subgroup-index proof](../notes/cm-denominator-nets.md)

More precisely, let \(\omega_b\) count the distinct primes dividing \(m_b\) as defined above. Uniformly in rank two, \(R(dm^3)\ll\sqrt{L_+}+\omega_b\log(2L_+)\). In particular the optimal square-root estimate holds when \(\omega_b\ll\sqrt{L_+}/\log(2L_+)\), regardless of the powers of those primes. At each good split prime the formal logarithm makes the local index grow by a factor \(p\) at every level after an initial interval of equal kernels. All growing levels together contribute \(O(\sqrt{L_+})\). The count of distinct kernels in the remaining ordinary reductions gives the second term. [Rank-two proof and criteria on the ordinary reductions](../notes/subgroup-incidence-endpoint.md)

**How often does the rank-one upper bound apply?** The estimate $R(dm^3)\ll L^{1/3}$ holds simultaneously for every $m$ on a set of positive cube-free $d$ of relative density

$$
\delta=\frac54\prod_{k=0}^{\infty}(1-3^{-2k-1})\approx0.79876 .
$$

Indeed, Koymans and Smith compute the distribution of a $3$-Selmer upper bound $r_3$ for the rank of $y^2=x^3-432d^2$, a Weierstrass model of $F_d$. The two root numbers each have density $1/2$. With $\alpha=\prod_{k\ge0}(1-3^{-2k-1})$, the conditional probabilities for $r_3=0$ given root number $+1$ and for $r_3=1$ given root number $-1$ are $\alpha$ and $3\alpha/2$. Thus the set with $r_3\in\{0,1\}$ has density $\delta$ among all positive integer parameters. These parameters are unchanged as to $r_3$ when multiplied by a cube, since the curves and their isogenous partners in the definition are then rationally isomorphic. If $A(Y)$ counts these parameters up to $Y$, Möbius inversion counts the cube-free ones by $\sum_{k\le D^{1/3}}\mu(k) A(D/k^3)$. Dividing by $D$ and using $A(D/k^3)/D\le k^{-3}$ gives the limit $\delta/\zeta(3)$, hence relative density $\delta$ among cube-free integers. Some additional curves can have rank at most one even when $r_3$ is larger. ([Koymans and Smith, Definition 1.4, Theorem 1.5 and equation (1.1)](https://arxiv.org/html/2405.09311v1#S1))

The same distribution gives a stronger coverage statement for the exponent one. The subset with $r_3\le4$ has relative density

$$
\delta_4=\frac{\alpha}{2}\sum_{j=0}^4
3^{-j(j-1)/2}\prod_{k=1}^j(1-3^{-k})^{-1}
\approx 0.9999903201 .
$$

The empty product is one. Every rank from zero to four satisfies $R(dm^3)\ll L$ with a common absolute constant, by Theorem 1. Consequently this **linear logarithmic upper bound holds for every multiplier $m$ on a set of relative density at least $99.999\%$ among positive cube-free parts**. The numerical density $\delta_4$ is exact in its product-and-sum expression for the Selmer subset. Additional cube-free parts may also satisfy the bound. ([Koymans and Smith, Definition 1.4, Theorem 1.5 and equation (1.1)](https://arxiv.org/html/2405.09311v1#S1))

## A common denominator gives a uniform height estimate

Every affine rational point $P$ of $F_d$ has a unique primitive presentation $(u,v)=(U/W,V/W)$ with $W>0$. A prime dividing $W$ and either numerator would also divide the other numerator, by the cubic equation. Consequently $W$ is the reduced denominator of each coordinate, including the two boundary points with $d=W=1$. Multiplication by $m$ gives a bijection between representations counted by $R(dm^3)$ and points with $u,v\ge0$ and $W\mid m$. For example $d=19$ has the points $(1/3,8/3)$ and $(3/2,5/2)$. Their denominators divide $m=6$, giving $2^3+16^3=9^3+15^3=4104=19\cdot6^3$.

Use the integral model $E_d$ given by $Y^2-dY=X^3$ and the map

$$
\phi(P)=(-uv,u^3).
$$

The identity $u^3(u^3-d)=-u^3v^3$ puts the image on $E_d$. On projective coordinates the map is $[U:V:W]\mapsto[-UVW:U^3:W^3]$. These coordinates never vanish simultaneously on $F_d$, and all points at infinity map to the identity of $E_d$. A morphism between elliptic curves sending the origin to the origin is a homomorphism. The generic fiber has three points, from $u^3=Y$ and $v=-X/u$, so this is a degree-three isogeny. Its rational kernel is trivial because $O$ is the only rational point of $F_d$ with $W=0$. In particular it preserves the rank and distinguishes all the rational points being counted. The reduced denominator of $X(\phi P)=-UV/W^2$ is **exactly $W^2$**.

Put $H(P)=\widehat h_{E_d}(\phi P)$, with canonical height normalized to differ from half the logarithmic $X$-height by a bounded amount on a fixed curve. Scaling $(X,Y)$ to $(X/d^{2/3},Y/d)$ identifies $E_d$ with $E_1$ and preserves canonical height. Thus the bounded error in

$$
2H(P)=h\bigl(X(\phi P)/d^{2/3}\bigr)+O(1)
$$

is absolute. Here $h$ is the absolute logarithmic height, so $h(z^3)=3h(z)$ and $h(A/B)=\log\max(|A|,B)$ for a reduced rational fraction with $B>0$. ([Silverman, canonical heights, Chapter VIII §9](https://www.math.ens.psl.eu/~obenoist/refs/Silverman.pdf))

If $p\mid d$ and $uv\ne0$, unequal valuations of $u,v$ would make $v_p(d)$ a multiple of three. If both valuations were positive, then $p^3\mid d$. Thus they coincide and are at most zero. In particular $\gcd(UV,dW)=1$. The cube of the scaled $X$-coordinate now gives the exact identity

$$
3h\bigl(X(\phi P)/d^{2/3}\bigr)=\log\max\{|UV|^3,d^2W^6\}.
$$

It holds at $uv=0$ as well, since $d=W=1$ there. For $u,v\ge0$, we have $(uv)^3\le d^2/4$. It follows that for an absolute constant $C_0$,

$$
\begin{aligned}
H(P)&\ge \log W+\tfrac13\log d-C_0 &&\text{for every affine rational point},\\
\big|H(P)-\log W-\tfrac13\log d\big|&\le C_0 &&\text{when }u,v\ge0 .
\end{aligned} \tag{1}
$$

For large $d$, (1) gives $H(P)\gg t$ at every affine point and excludes rational torsion there. For the finitely many smaller $d$, the Mordell–Weil theorem and positive definiteness of the canonical height on the free part give a positive minimum on each nonzero lattice. Enlarging constants, **every nontorsion point satisfies $H(P)\ge c\,t$**, and the torsion subgroups all have order bounded by a single constant. The norm $\|P\|=\sqrt{H(P)/t}$ on the free lattice therefore has an absolute minimum spacing. Equation (1) places all represented points in a ball of radius $C\sqrt L$.

This already proves the conditional answer to the original question. Balls of half the minimum spacing around distinct lattice vectors are disjoint. Comparing their volumes bounds the number of represented points by $C_1(1+C_2\sqrt L)^{r_d}$, with absolute $C_1,C_2$ including the torsion factor. If $\sup_d r_d\le b$, then $L\ll\log(2n)$ yields

$$
R(n)\ll_b(\log(2n))^{b/2}\qquad(n\ge1).
$$

The upper bounds in Theorem 1 sharpen the exponent to $b/4$ whenever $b\ge3$, since the rank-two logarithmic factor fits inside any power larger than $1/2$. Rounding the resulting exponent up gives an integer as requested. The rank hypothesis concerns only this cubic-twist family. Park, Poonen, Voight and Wood give a heuristic for bounded ranks over $\mathbb Q$ in the wider family of elliptic curves. ([Park, Poonen, Voight and Wood](https://math.mit.edu/~poonen/papers/bounded-ranks.pdf))

## Prime-power divisibility controls points in small balls

For $P\ne O$ write $W(P)$ for its reduced common denominator. For each prime $p$ and $e\ge1$ the set

$$
G_{p,e}=\{O\}\cup\{P\in F_d(\mathbb Q):p^e\mid W(P)\}
$$

is a subgroup. Indeed, $p^e\mid W(P)$ means $v_p(X(\phi P))\le-2e$. On the integral Weierstrass model the points satisfying this inequality, with the identity adjoined, form the $e$th formal subgroup. Its parameter $z=-X/Y$ satisfies $v_p(X)=-2v_p(z)$ at points reducing to the identity, and the formal addition law preserves $p^e\mathbb Z_p$. This local argument applies at bad primes as well, since the identity is smooth and the coefficients of the formal group law are integral. Pulling back by $\phi$ gives $G_{p,e}$. ([Streng, Chapter III §§2.2–2.3 and Chapter IV §3](https://pub.math.leidenuniv.nl/~strengtc/mthesis.pdf))

Let $S$ be any nonempty finite set of represented points. For each prime power dividing $m$, choose one point of $S\cap G_{p,e}$ if the intersection is nonempty. If the intersection has $k$ elements, subtracting the chosen point from the others gives $k-1$ distinct nonzero members of $(S-S)\cap G_{p,e}$. Each occurrence of that prime-power level contributes $\log p$ to the logarithm of a denominator. Summing over all levels gives

$$
\sum_{P\in S}\log W(P)\ \le\ \log m+
\sum_{Q\in(S-S)\setminus\{O\}}\log W(Q). \tag{2}
$$

The last sum counts each distinct difference just once. This is where using a single integer $m$ for all points improves the packing bound.

Suppose $r\ge1$ and put $s=L^{1/(r+2)}\ge1$. Minimum spacing gives $O_r(s^r)$ points in a ball of radius $A s$ for any fixed $A$, allowing the bounded torsion multiplicity. Consider a shell $T\le\|P\|<2T$ with $T\ge A s$, choosing $A$ large enough that (1) implies $\log W(P)\ge tT^2/2$ for represented points in the shell. Cover it by $O_r((T/s)^r)$ balls of radius $s$ in the real span of the lattice. In one such ball, apply (2) to the represented points from the shell. All differences lie above the ball of radius $2s$ centered at zero in the free lattice. There are $O_r(s^r)$ of them, each with $\log W(Q)\ll t(s^2+1)$ by (1). The number of represented points in a covering ball is therefore

$$
\ll_r (L+s^{r+2})/T^2\ll_r L/T^2.
$$

Since $s=L^{1/(r+2)}$, this gives the shell bound

$$
B_1(T)\ll_r L^{2/(r+2)}T^{r-2}
\qquad (T\ge A L^{1/(r+2)}). \tag{3}
$$

Sum over dyadic $T$ from $As$ up to $C\sqrt L$. In rank one the series is dominated by its first term and gives $O(L/s^2)=O(L^{1/3})$. In rank two each shell contributes $O(L/s^2)$ and there are $O(\log(2L))$ shells. The inner ball contributes $O_r(s^r)$. Rank zero follows from the torsion bound.

**A second moment treats the outer shells.** Fix an outer shell and a covering ball of radius $\rho$ containing $k$ represented points from that shell. For each $p^e\mid m$ write $\lambda_{p,e}=\log(p)/t$ and let $N_{p,e}$ count the $k$ points in $G_{p,e}$. The total weight satisfies $\sum\lambda_{p,e}=\log(m)/t\le L$. For $T$ above a fixed absolute threshold, (1) gives

$$
\sum_{p^e\mid m}\lambda_{p,e} N_{p,e}
=\frac1t\sum_{P}\log W(P)\asymp kT^2 .
$$

Two different points $P,Q$ belonging to the same $G_{p,e}$ have $P-Q\in G_{p,e}$. The total weight of their shared levels is therefore at most $\log W(P-Q)/t\ll 1+\rho^2$ by (1), because $\|P-Q\|\le2\rho$. Expanding $\sum\lambda_{p,e}N_{p,e}^2$ and applying weighted Cauchy–Schwarz now yields

$$
k^2T^4\ll L\left(kT^2+k^2(1+\rho^2)\right). \tag{4}
$$

If $T\ge A_1 L^{1/4}$, take $\rho=cT^2/\sqrt L$. Choose the absolute constant $A_1$ large and $c>0$ small so the quadratic term on the right of (4) is at most half the left side, after accounting for the implied constant. This gives $k\ll L/T^2$. Since $T\le C\sqrt L$, we may also choose $c$ so that $\rho\le T$. Covering the shell by $O_r((T/\rho)^r)$ balls gives a second bound

$$
B_2(T)\ll_r L^{1+r/2}T^{-r-2}
\qquad (T\ge A_1 L^{1/4}). \tag{5}
$$

For $r>2$, the bounds (3) and (5) meet at $T_* = L^{(r+4)/(4(r+2))}$, where each equals $O_r(L^{r/4})$. Use (3) below $T_*$ and (5) above it. In the first range the dyadic sum increases geometrically, and in the second it decreases geometrically. Thus both sums are $O_r(L^{r/4})$. For each fixed $r>2$ the crossover eventually exceeds both lower thresholds since $(r+4)/(4(r+2))$ exceeds both $1/(r+2)$ and $1/4$. The remaining bounded range of $L$ is covered by ordinary lattice packing. The inner ball contributes $O_r(L^{r/(r+2)})$, which lies within $O_r(L^{r/4})$. This proves every upper estimate in Theorem 1.

**Higher moments improve the bound at ranks five and above.** For $1\le j<r/2$ an integer, put $f(P)=\log\gcd(W(P),m)/t$ and $f(O)=\log(m)/t$. Expand $f(P)^j$ as a sum of products of $j$ prime-power indicators with weights $\lambda_{p,e}$. Each product is the indicator of an intersection of subgroups $G_{p,e}$, itself a subgroup, and the total weight is at most $L^j$. The subtraction argument for (2) therefore gives $\sum_{P\in S}f(P)^j\le L^j+\sum_{Q\in(S-S)\setminus\{O\}} f(Q)^j$. For represented points in a shell, $f(P)\asymp T^2$. Differences within a ball of radius $s\ge1$ satisfy $f(Q)\ll s^2$ and number $O_r(s^r)$. Choosing $s=L^{j/(r+2j)}$ gives a shell bound $O_r(L^{2j^2/(r+2j)}T^{r-2j})$ for $T\ge As$. Balance this increasing dyadic estimate with the decreasing estimate (5). At their crossing, the exponent of $L$ in $T$ is $((r+2)(r+2j)-4j^2)/(4(r+2j)(r+1-j))$, larger than both $j/(r+2j)$ and $1/4$ for $r>2j$. The geometric sums and the inner ball then give

$$
R(dm^3)\ll_r L^{\,r^2(r+2)/(4(r+2j)(r+1-j))}.
$$

The strongest choice in this estimate is an integer $j$ nearest $(r+2)/4$. For instance $r=5,j=2$ gives exponent $175/144$, improving on $5/4$. [Detailed higher-moment argument](../notes/geometry.md)

**Only the split-prime part of the multiplier is needed.** Let $m_+=\prod_{p\equiv1\ (3)}p^{v_p(m)}$, and write each reduced denominator $q=W$ as $q_+q_0$ by the same rule. If $p\mid q_0$, the numerators $U,V$ are units at $p$. For $p\equiv2\bmod3$, the factor $U^2-UV+V^2$ is a unit and $v_p(U+V)=3v_p(q)+v_p(d)$. At $3\mid q$ one has $3\mid U+V$, and $(U+V)^2-3UV$ has valuation one, giving $v_3(U+V)=3v_3(q)+v_3(d)-1$. Thus $q_0^3\mid 3(U+V)$. The identity $4dq^3=(U+V)((U+V)^2+3(U-V)^2)$ gives $0<U+V\le(4d)^{1/3}q$ even when one summand is negative. In particular

$$
q_0^2\le3(4d)^{1/3}q_+,\qquad
\log q\le\tfrac32\log q_++\tfrac16\log d+O(1).
$$

For a represented point of norm between $T$ and $2T$ with $T$ sufficiently large, (1) now gives $\log q_+\gg tT^2$. Every represented point has $\|P\|\ll\sqrt{L_+}$ for $L_+=1+\log(m_+)/t$, since $q_+\mid m_+$. For a difference in a ball of radius $s$, $\log q_+\le\log q\ll t(1+s^2)$. The proofs of (2)–(5) and the higher-moment estimate therefore apply using only levels $p^e\mid m_+$. **Every rank-dependent upper bound in Theorem 1 and its higher-moment refinement holds with $L_+$ in place of $L$.**

**Exact arithmetic check.** On $d=9$, the multiples $j(1,2)$ with $1\le |j|\le24$ satisfied all 576 tested identities $\gcd(W(iP),W(jP))=W(\gcd(i,j)P)$ for positive $i,j$. On $d=1729$, the two points $(1,12)$ and $(9,10)$ generated a test grid using coefficients from $-3$ through $3$. It contained 48 distinct affine points and 168 distinct nonzero differences. Its 16 positive points alone produced 70 distinct nonzero differences and a 64-digit common denominator. On each of $d=9$ and $d=1729$, the elliptic sum together with the product of $a+b$ distinguished all 136 unordered pairs of the positive test points. There were respectively 32 and 40 nonzero elliptic sums with multiple decompositions. The verifier checks the integer product divisibility underlying (2) and the cleared cube identities exactly. From the workspace root, run `node "erdos-0829-sums-of-two-cubes/code/check_829.mjs"`. A separate rank-one derivation weights each prime-power level by its first index of occurrence. [Independent rank-one derivation](../notes/arithmetic.md) · [Runnable BigInt verifier](../code/check_829.mjs)

## Clearing denominators gives the matching lower bound

Fix $d$ with rank $r>0$. Choose independent rational points $P_1,\ldots,P_r$. The $J^r$ points $P=\sum_i j_iP_i$ with $1\le j_i\le J$ are distinct and have $H(P)\ll_d J^2$ by quadraticity. Here the basis is fixed once for this $d$. By (1) their denominators have logarithm $O_d(J^2)$. Their least common multiple $m_J$ consequently satisfies $\log m_J\le A_d J^{r+2}$ for a constant $A_d>0$.

The real group $F_d(\mathbb R)$ is a circle, as its Weierstrass equation $y^2=x^3-432d^2$ has a cubic with one real root. The points in the coefficient box equidistribute on the circle. For each nontrivial character, the box average factors into $r$ geometric averages, of which the first tends to zero since $P_1$ has infinite order. Weyl’s criterion gives the assertion. The region $u,v>0$ contains an open arc of positive measure, so $\gg_d J^r$ box points have positive coordinates. Clearing their denominators with $m_J$ gives distinct positive ordered representations of $dm_J^3$. Taking $J=\lfloor(\log X/A_d)^{1/(r+2)}\rfloor$ gives $m_J\le X$ and proves the claimed lower bound for every sufficiently large $X$. In particular, the rank-eleven construction of Elkies and Rogers yields the exponent $11/13$ for positive pairs by using eleven independent points. ([Stewart’s rank-dependent construction](https://doi.org/10.1093/imrn/rnn040), [Elkies and Rogers](https://arxiv.org/abs/math/0403116))

**Exact rank-one maximum and density.** Fix a generator $P$ and put $H=\widehat h_{E_d}(\phi P)$. Write $m_k$ for the least multiplier giving at least $k$ unordered pairs, and $\delta_k$ for the natural density of such multipliers. The ordered maximum and the unordered threshold share one absolute constant $b$.

$$
 M_d(X)\sim 6(b/2)^{2/3}\left(\frac{\log X}{H}\right)^{1/3},
 \qquad -\log\delta_k=\log m_k+O_d(k\log(2k)),
 \qquad \log m_k\sim\frac{4H}{27b^2}k^3 .
$$

The least multiplier has exactly $k$ unordered pairs. The consecutive thresholds satisfy $\log(m_{k+1}/m_k)\sim\log(\delta_k/\delta_{k+1})\sim 4Hk^2/(9b^2)$. To obtain $b$, write $W_j$ for the reduced denominator of $jP$. The prime powers first appearing at index $j$ have total logarithmic weight $Hj^2\prod_{p\mid j}(1-p^{-2})+o_d(j^2)$. The cost of clearing chosen indices is the sum of the weights over their divisors. Optimizing this cost counts visits of $jP$ to the positive real arc of circle length $1/3$. [Variational proof, density and threshold gaps](../notes/rank-one-extremal-constant.md) · [Kim, Lemma 12](https://arxiv.org/pdf/1708.08357#page=5)

Exact integer and rational interval arithmetic gives $0.228190589688712\le b\le0.228384533659428$. Thus $1.41144<6(b/2)^{2/3}<1.41225$ for the ordered maximum and $2.84029<4/(27b^2)<2.84513$ for the logarithmic density tail normalized by $Hk^3$. For $d=7$ and $P=(2,-1)$, nine exact doublings give $0.4471270321<H<0.4471382967$ and $M_7(X)\sim c_7(\log X)^{1/3}$ with $1.8457906<c_7<1.8468520$. [Rank-one generator for twist 7](https://www.lmfdb.org/EllipticCurve/Q/441/d/1) · [Numerical certificate](../notes/rank-one-constant-certificate.md) · [Reproducible calculation](../code/check_829_rank_one_constant.mjs)

## Sharp energy laws and exact fibers at rank one

At positive rank the rational torsion is trivial. In rank one write each point of $A$ as $jP$ for a generator $P$, and write $S$ for its set of indices. Elliptic addition in $A$ is now ordinary integer addition in $S$. With $M,E=E(A),K$ as above, uniformly over all rank-one curves,

$$
M^9\ll L_+E^2,\qquad M^3+M^2K^3\ll L_+. \tag{R1}
$$

To prove the arithmetic input $\sum_{j\in S}j^2\ll L_+$, assign each split prime-power denominator level to its first positive index of occurrence. Its remaining indices are the multiples of that index, by the subgroup property in (2). Put $t=\log(2d)$ and $H=H(P)\gg t$. At a represented index $g=|j|$, the split part of the denominator has logarithm at least $\tfrac23 g^2H-O(t)$, while every denominator at index $k$ has logarithm at most $k^2H+O(t)$. Subtracting the weights at $g/\ell$ for every prime $\ell\mid g$ leaves a first-occurrence weight of at least $(\tfrac23-\sum_{\ell\mid g,\,\ell\ {\rm prime}}\ell^{-2})g^2H-O((1+\omega(g))t)$. The reciprocal-square sum over all primes is at most $1/4+\sum_{h\ge3,\,h\ {\rm odd}}h^{-2}<1/2$. Each sufficiently large represented $g$ therefore consumes $\gg g^2t$ in disjoint levels of $m_+$. Each $g$ occurs with at most two signs. This proves the input, including the bounded indices.

At least half of $S$ lies in an interval of length $O(\sqrt{L_+/M})$. Cauchy–Schwarz on their sums gives $E\gg M^4/(1+\sqrt{L_+/M})$, which gives the first bound in (R1) since $L_+\gg M$. The $M$ distinct indices have sum of squares $\gg M^3$. Likewise, for $M\ge2$ their $MK$ distinct sums have sum of squares $\gg(MK)^3$ and $\le\sum_{a,b\in S}(a+b)^2\le4M\sum_{j\in S}j^2$. This proves the second bound. [Rank-one proof and constructions](../notes/full-fiber-energy.md)

**The extremal sets can be complete fibers.** On $F_7$ take the generator $P=(2,-1)$, and write $W_j$ for the denominator of $jP$. For a finite nonempty set $I$ of positive indices choose $m=\operatorname{lcm}_{i\in I}W_i$. Every $W_j$ for $j>1$ has a prime that first occurs at $j$. Thus the complete fiber consists of the positive points for which $|j|$ divides some $i\in I$, with $\pm1$ excluded by their mixed signs. For each $2\le\gamma\le3$ there are such fibers with $E\asymp M^\gamma$ and $\log n\asymp M^{9-2\gamma}$. At $\gamma=2$ this gives $M\asymp(\log n)^{1/5}$, $E\asymp M^2$ and $K\asymp M$. For $\gamma<3$ the construction selects at least two eligible prime indices. Their $W_i>1$ are pairwise coprime and hence proper divisors of $m$. **Every integer representation in these families is imprimitive.** Dense initial intervals give the $\gamma=3$ endpoint. Adding separated large primes to an interval gives complete fibers realizing $\log n\asymp M^3+M^2K^3$ throughout $1\ll K\ll M$, also with $E\asymp M^3$. [Everest, Ingram and Stevens, published Theorem 1.2](https://www.cambridge.org/core/services/aop-cambridge-core/content/view/CC8969923369008EE487155720A6C2C7/S1461157000000024a.pdf/primitive-divisors-on-twists-of-fermats-cubic.pdf) · [Exact-fiber constructions](../notes/full-fiber-energy.md)

The complete fibers below compare a rank-one imprimitive set with three primitive sets. The sumset and energy in each row use the elliptic group law.

| Right-hand side | Complete ordered fiber | Primitivity | Distinct pair sums | Energy |
| --- | --- | --- | ---: | ---: |
| $7m^3$, $m=479627587180316746380980957151329$ | Four points indexed by $\pm7,\pm11$ on $F_7$ | All imprimitive | 9 | 36 |
| $15\,170\,835\,645$ | $(517,2468),(709,2456),(1733,2152)$ and their reversals | All primitive | 19 | 90 |
| $2\,724\,248\,230\,569\,896\,697\,541$ | The four chord endpoints above and their reversals | All primitive | 27 | 216 |
| The 182-digit $N$ in the [standalone proof](Four%20primitive%20sums%20of%20two%20positive%20cubes.md), with square-free part $N/343$ | Four unordered positive pairs and their reversals | All primitive | 27 | 216 |

The verifier certified each supplied prime factorization and exhausted the divisors $s$ with $n\le s^3\le4n$, testing $3(a-b)^2=4n/s-s^2$ and parity. The numbers of candidates in the four rows are $981,5,16,202\,700$. In the last row the complete divisor set has $134\,217\,728$ members. The verifier then recomputed every elliptic sum. For primitive pairs, the residues $-a/b\bmod n$ define a group character on the subgroup with denominators divisible by $m$. In the second row its coordinates at $7,37,199$ have determinant $2\bmod3$, proving that the three displayed points are independent. [Exact integer verifier](../code/check_829.mjs) · [Congruence classes, primitive lifts and independence](../notes/crt-lifts.md)

## Split primes give a second unconditional bound

Let $h=\#\{p\mid n:p\equiv1\bmod 3\}$. An independent estimate, uniform in the exponents and the other prime factors of $n$, is

$$
R(n)\le 3^{h+2}7^{12h+12}. \tag{6}
$$

In particular the original polylogarithmic estimate holds on every family with $h\le A\log\log n$ for a fixed $A$. This argument uses a quantitative unit-equation theorem of Evertse. It bounds the number of solutions of $aX+bY=1$ in units outside a finite set of places by $3\cdot7^{D+2s}$ when the number field has degree $D$, the set has size $s$ including all archimedean places, and $a,b$ are arbitrary nonzero coefficients. ([Evertse’s theorem](https://doi.org/10.1007/BF01388644), [Evertse, Győry, Stewart and Tijdeman, Theorem 2](https://uwaterloo.ca/pure-mathematics/sites/default/files/uploads/documents/new-adv-trans-th-1988-2.pdf))

In the Eisenstein field $K=\mathbb Q(\omega)$ with $\omega^2+\omega+1=0$, write $\alpha=a+\omega b$, $\beta=a+\omega^2b$ for an ordered representation, and $z=\alpha/\beta$. Because $(a+b)\alpha\beta=n$, the only finite primes at which $z$ can fail to be a unit are the conjugate pairs above the $h$ split primes dividing $n$. At every inert or ramified prime the conjugation-invariant valuation of $\alpha$ equals that of $\beta$. The group $G$ of norm-one elements supported on these conjugate pairs has rank at most $h$. Its valuations at one chosen prime from each pair give a subgroup of $\mathbb Z^h$ with kernel the six Eisenstein units. Hence $|G/G^3|\le 3^{h+1}$.

In one cube class write $z=z_0 u^3$ with $u\in G$. Put $A=-\omega$, $B=-\omega^2$, so $a+b=A\alpha+B\beta$ and $n=\beta^3 z(Az+B)$. Fix $c$ with $c^3=n/(Bz_0)$ and use the same field $K(c)$ for the entire class. Then $w=c/(\beta u)$ satisfies $w^3=1+(A/B)z$. The degree of $K(c)$ is at most six, it is totally imaginary, and the places above the $h$ rational split primes together with the infinite places number at most $6h+3$. Outside these places $w$ is integral. The product $(w-1)(w-\omega)(w-\omega^2)=(A/B)z$ is a unit there, so each factor is also a unit there. The pair $X=w-1$, $Y=w-\omega$ solves $(X-Y)/(\omega-1)=1$. Evertse’s theorem gives at most $3\cdot 7^{12h+12}$ such pairs. Each $w$ fixes $z$, which determines $(a:b)$ by an invertible linear fractional map. The equation and $n>0$ determine the nonnegative scale. Multiplying by the number of cube classes proves (6).

## Cubic residues of the prime factors bound actual representations

For a cube-free \(d\), let \(i(d)\) count its prime divisors congruent to \(2\bmod3\), and let \(\nu(d)\) be the nullity of the matrix defined below on its prime divisors congruent to \(1\bmod3\). Descent in the Eisenstein integers gives \(r_d\le2\nu(d)+i(d)+\mathbf1_{3\mid d}\). Thus a bound on this computable quantity proves the logarithmic upper bound for **every** \(dm^3\) with that core. There are examples with arbitrarily many split prime divisors and \(\nu(d)=1\). For cube-free \(d\) supported on \(h\sim\log d/\log\log d\) split primes, a cubic large sieve saves \(h^{3/8-\eta}\) in the exponent \(\kappa h\) for each \(0<\eta<3/8\). [Rank bound and secondary term](../notes/dense-prime-residue-rank.md)

For each split prime \(p_i^{e_i}\parallel N\), choose a primary Eisenstein prime \(\pi_i\) over \(p_i\). Write \((z/\pi_i)_3=\omega^{c_i(z)}\) for its cubic character, with \(c_i(z)\in\mathbb F_3\). Form the matrix

$$
 M_{ij}=e_j c_j(p_i)\quad(i\ne j),\qquad M_{ii}=-c_i(N/p_i^{e_i}).
$$

If its nullity is \(\nu(N)\), the number of ordered **positive primitive** representations satisfies

$$
 R_{\rm prim}(N)\ll 2.756^{\nu(N)} .
$$

This covers the full positive count when \(N\) is cube-free and gives the requested logarithmic power whenever \(\nu(N)=O(\log\log N)\) on those inputs. To see the arithmetic content, factor \(N=(a+b)(a+\omega b)(a+\bar\omega b)\). At each \(\pi_i\) exactly one factor vanishes. Cubic reciprocity puts the resulting words in at most three translates of \(\ker M\). On fixing the root at the ramified prime as well, three distinct words with sum zero would imply \(N\mid a_1a_2a_3+b_1b_2b_3\). Strict Hölder places this integer between zero and \(N\). Thus each translate contains a cap set of actual words, giving the displayed bound. For general \(n=dm^3\) the equations on the primes of \(d\) persist across every reduced denominator dividing \(m\). A prime forced into the factor \(a+b\) has no effect on \((a+\omega b)/(a+\bar\omega b)\), even when its exponent varies. Counting these ratios gives the full-fiber estimate (3) in the proof. For square-free \(n\) supported on split primes and admitting a representation, \(\nu(n)\) is exactly the dimension of one rational \(3\)-isogeny Selmer group. [Arithmetic proof and mixed-gcd bound](../notes/cubic-residue-matrix.md) · [Ellenberg and Gijswijt on cap sets](https://annals.math.princeton.edu/2017/185-1/p08)

The ideal class group of $K=\mathbb Q(\sqrt[3]d)$ gives a bound for primitive pairs at **every** multiplier $m$. Let $\rho$ be its $3$-rank, $\rho_9$ the number of cyclic factors of its $3$-primary part with order divisible by nine, and $h_1$ the number of prime divisors of $d$ congruent to one modulo nine. For cube-free $d>1$,

$$
 \operatorname{rank}F_d(\mathbb Q)\le2+\rho-\max(0,h_1-\rho_9),
 \qquad R_{\rm prim}(dm^3)\ll 2^{\,\rho-\max(0,h_1-\rho_9)} .
$$

For a reduced point $(U/W,V/W)$, the ratio $(\sqrt[3]d\,W-U)/(\sqrt[3]d\,W-V)$ detects divisibility by three in the rational elliptic group. Its ideal valuations away from three are multiples of three. Cubic genus characters restrict the classes that several representations can occupy simultaneously. The rank bound is attained at $d=19$. At $1729$, the pairs $(1,12)$ and $(10,9)$ force a direct cyclic summand of exact order three in the class group. [Descent proof, prime-power refinement and both certificates](../notes/cubic-genus-obstruction.md)

There is also a cubic residue condition on the primes of $a+b$. Fix a cube-free $d>1$ and a class $h=(w,k)$, where $w$ records the branches at split core primes $q\mid d$ and $k$ the Eisenstein unit. For $p\ne3$, write $L_p(h)=\sum_{q\ne p}v_q(d)w_qc_q(p)-k\gamma_9(p)$, summing over split $q\mid d$. Here $\gamma_9(p)=(p-1)/3$ for split $p$ and $(-p-1)/3$ for inert $p$, read modulo three. Every $p\ne3$ dividing $a+b$ satisfies $L_p(h)=0$, so each inert prime dividing $d$ imposes a row on every class. If a fixed finite set $S_0$ contains all permitted prime factors of $a+b$ on this class, the class contains at most $C^{1+|S_0|}$ ordered primitive pairs across all reduced denominators. Indeed Eisenstein factorization expresses $a+b$ by one of at most twelve nonsingular integral binary cubic forms at coprime arguments, to which the uniform Thue–Mahler bound applies. [Residue equations and binary cubic proof](../notes/neutral-thue-mahler.md) · [Evertse’s decomposable-form bound](https://gdz.sub.uni-goettingen.de/download/pdf/PPN356556735_0122/LOG_0037.pdf)

Higher powers of three can distinguish words inside the same kernel. Let \(n=Pp_1\cdots p_h\) be square-free with all factors split and \(3^{h+1}\mid P-1\). Modulo one prime over \(P\), take discrete logarithms \(X_j,Y_j\) of the conjugate factors of \(p_j\). Suppose \(3^{j-1}\mid X_j,Y_j\) and \(3^j\nmid X_j-Y_j\) for all \(j\) in some ordering. **There is at most one unordered representation.** Modulo \(3^j\) the three choices at position \(j\) yield three different next digits, so each is forced once the preceding letters and the letter at \(P\) are fixed. The two conjugate choices at \(P\) give the same sum \(a+b\). The remaining choice forces \(a+b=n\). For example, this certifies \(49\,840\,689\,463=167^3+3680^3\) as the unique unordered representation. [Proof, prime constructions and exact checks](../notes/prime-factor-congruences.md)

The separation between the two tests can be arbitrarily large. For infinitely many square-free \(t\) with \(h+1\) prime factors, one can arrange \(\nu(t)=h\gg\sqrt{\log t/\log\log t}\) and \(R(t)=R(t^2)=0\). For \(n=t^2\), at least \(\exp(c\sqrt{\log n/\log\log n})\) candidate divisors in the real window pass the discriminant square tests at every prime of \(n\), pass those tests at every prime up to \(c'\sqrt{\log n/\log\log n}\), and admit words satisfying the cubic-residue matrix. One prime factor still excludes all the representations. The construction chooses prime generators in specified ray classes and uses cubic large sieves to impose mutual cubic residuacity. [Construction and proof](../notes/prime-factor-congruences.md#when-the-first-cubic-descent-admits-exponentially-many-classes)

**Exactly one representation with large Selmer dimension.** For either fixed class \(n\equiv1,7\bmod9\), all sufficiently large \(X\), and every integer \(1\le r\le c\sqrt{\log X}\), there are at least

$$
 \frac{X^{2/3}}{(\log X)^2}\exp\!\big(-C(r+1)^2\big)
$$

distinct square-free \(n\le X\) in that class with exactly one unordered positive pair and \(\nu(n)\ge r\). Here \(c,C>0\) are absolute, and every prime divisor of these \(n\) is \(1\bmod3\). Start with a Ramsey selection of primes whose mutual cubic characters give a large matrix kernel. Set \(s=P\ell\), where \(P\) is their product and the auxiliary prime \(\ell\) is \(1\bmod 9P\). Vary \(x=3+Pz\) and \(y=s-x\). The other factor \(q=x^2-xy+y^2\) is \(27\bmod P\), preserving the core kernel up to the number of new primes. A lower-bound sieve and a Pell-equation estimate give enough square-free \(q\) with boundedly many prime factors. There are then more candidates than Heath-Brown's global upper bound for nontrivial equal sums of two cubes in the same height box. Removing every repeated representation gives the assertion. In particular, for every \(\epsilon>0\) there are \(\gg_\epsilon X^{2/3-\epsilon}\) such integers with \(\nu(n)\ge c_\epsilon\sqrt{\log X}\). The Selmer group here is for \(\psi:E_{-432n^2}\to E_{16n^2}\), with \(E_b:Y^2=X^3+b\). [Complete proof](../notes/represented-large-selmer.md) · [Heath-Brown on cubic surfaces](https://matwbn.icm.edu.pl/ksiazki/aa/aa79/aa7913.pdf)

**Multipliers that preserve every representation.** Fix any \(N=d m_0^3\), with \(d>1\) cube-free. There is an explicit set of primes of natural density \(1/2+3^{-s-1}\), where \(s=\dim\{(w,k):M(d)w=k\gamma\}\), such that

$$
 R(Nm^3)=R(N)
$$

for **every** \(m\) formed from those primes, with arbitrary exponents. All the pairs at \(Nm^3\) come from scaling the pairs at \(N\). The set contains all sufficiently large inert primes and a positive-density collection of split primes. On primitive points their local equations force the entire new denominator \(u\) into the factor \(a+b\), and \(u^6\le4N\). Excluding the primes at most \((4N)^{1/6}\) therefore forces \(u=1\). Chebotarev gives the indicated density. For example \(1729\cdot139^{3i}223^{3j}\) has precisely the two scaled unordered pairs for every \(i,j\ge0\). [Proof, prime test and the exact small-prime formula](../notes/cubic-residue-matrix.md#cube-multipliers-that-preserve-every-representation) · [Finite checks](../code/check_829_prime_congruences.mjs)

For **any single prime** $p\nmid3N$ with $p>N^{2/3}$ and $N\ge2$, every power preserves the count. If $u=p^j$ enters a reduced denominator and $N'=dv_0^3$ with $v_0\mid m_0$, the coprime factors $a+b$ and $a^2-ab+b^2$ away from three give $u^6\le4N'$ or $u^3N'\le(a+b)^3\le(N')^3$, respectively. Either forces $j=0$. For products there are additional explicit prime sets. Let $V$ be the space of core and unit classes after imposing the split and compulsory inert rows, with $t=\dim V\ge1$. Fix a nonzero functional $\ell$ on $V$ up to sign and take the primes $p\nmid3N$ above this cutoff for which $L_p|_V=\pm\ell$, requiring also that $d$ be a noncube modulo each split prime. This set has relative prime density $5/3^{t+1}$. All products and powers within the chosen class preserve $R(N)$, since for each representation all contributing new primes must divide the same one of the two factors. For example, $1729\cdot179^{3i}181^{3j}241^{3k}$ has exactly two unordered pairs for every $i,j,k\ge0$. [Projective classes and the Chebotarev calculation](../notes/neutral-thue-mahler.md#exact-stability-on-each-nonzero-projective-class-of-primes)

On a rank-one twist, every fixed $N$ admits a set $S$ of relative prime density one such that **all products and powers** of its primes preserve the entire signed fiber after scaling. For each $\eta>0$ the excluded primes up to $x$ number $O_{d,m_0,\eta}(x/(\log x)^{2-\eta})$. The proof combines primitive prime divisors of $W_j$ with a sieve for the orders of the reduced elliptic curves. [Rank-one prime sets and proof](../notes/mixed-denominators.md) · [Everest, Ingram and Stevens, Theorem 1.1](https://arxiv.org/abs/math/0703553)

In every rank $r>0$, for each fixed $\beta<2/r$, there is a set $S_{N,\beta}$ of relative prime density one with $\sum_{p\notin S_{N,\beta}}1/p<\infty$. Every supported multiplier preserves $R(N)$ if $v_p(m)\le p^\beta$ at split primes. The set contains all but finitely many inert primes. Every allowed prime $p\not\equiv1\pmod3$ admits arbitrary exponents. The proof bounds the number of reduced denominators up to a given logarithmic height and selects one prime divisor from each denominator that could introduce a new pair. It also gives an explicit bound approaching $p^{2/r}$ up to logarithmic factors. At rank zero a cofinite set works without exponent bounds. Over **all positive integer multipliers**, the event $R(Nm^3)=R(N)$ has natural density $\gg_d 1/\log(2+\log(2m_0))$, so every count attained on a fixed twist has positive limiting frequency. At ranks two and three the threshold and its density also satisfy $-\log\delta_k\sim\log m_k$ for unordered pairs. [Mixed multipliers and the survival density](../notes/mixed-multiplier-density.md)

## Even denominator exponents at split primes give a finite set

Fix a positive cube-free $d\ne2$ and a finite set $S$ of primes $p\equiv1\bmod3$. Count all affine rational points $(a/w,b/w)$ on $F_d$ with $w>0$ in lowest terms such that $v_p(w)$ is even at each prime $p\equiv1\bmod3$ outside $S$. Call the set $\mathcal P(d,S)$. The coordinates can have either sign, and the exponents at $3$ and at primes $2\bmod3$ are unrestricted. Put $K_d=\mathbb Q(\sqrt[3]{d/2})$, $H_d=|\mathrm{Cl}(K_d)[2]|$, and let $k_d(p)$ count the prime ideals above $p$ in $K_d$. If $h_+(d)$ counts the primes $1\bmod3$ dividing $d$, then, with absolute constants,

$$
|\mathcal P(d,S)|\ll 2^{h_+(d)}H_d^{C_1}
 \prod_{\substack{p\in S\\p\nmid d}}\big(1+C_2^{\,k_d(p)-1}\big).
$$

In particular the union over **all** these reduced denominators has $O_d(C^{|S|})$ points. To prove this, put $x=a/w$, $y=b/w$ and write $x+y=\delta U^2$ with $\delta$ a positive square-free integer and $U>0$. The factors $a+b$ and $a^2-ab+b^2$ of $dw^3$ are coprime away from three. At an inert prime $v_p(x+y)\equiv v_p(d)\bmod2$. At a split prime outside $S$ and $d$ it is even. Each allowed $\delta$ gives the genus-two curve $3V^2=4d/\delta-\delta^2U^6$, with $V=U(x-y)$. The pair $(U,V)$ recovers $(x,y)$. The curve's Jacobian is isogenous to the product of $Y^2=X^3-432d^2$ and $Y^2=X^3+108d\delta^3$. Both elliptic quotients have the same cubic field $K_d$ in their $2$-descent. Away from $2,3$, total ramification at $p\mid d$ forces even descent valuations there. Each $p\mid\delta$ outside $6d$ adds at most $k_d(p)-1$ independent valuation parities, and classes with every valuation even number $4H_d$. Applying the genus-two uniform Mordell–Lang theorem to the sum of the two ranks and summing over $\delta$ gives the bound. [Elliptic quotients, descent and the example $d=397$, $w=49$](../notes/denominator-squareclasses.md) · [Dimitrov, Gao and Habegger, Theorem 1.1](https://annals.math.princeton.edu/2021/194-1/p04)

## Combining real and prime-adic determinants

**Theorem 2.** Select any set $J$ of prime divisors of $n$ excluding $3$. For $e_p=v_p(n)$ let

$$
D=\prod_{p\in J}p^{e_p-2\lfloor e_p/3\rfloor},\qquad
k=\#\{p\in J:p\equiv1\bmod3\}.
$$

There is an absolute implied constant in

$$
R(n)\ll 3^k\log(2n)\left[1+\left(\frac{\sqrt n}{D}\right)^{2/9}\right]. \tag{7}
$$

For primitive pairs $(x,y)$, meaning $\gcd(x,y)=1$, the same estimate uses the full modulus $D=\prod_{p\in J}p^{e_p}$. Thus if the effective $D$ is at least $\sqrt n/(\log n)^A$ for a selection with $k\le B\log\log n$, one obtains exponent $1+2A/9+B\log 3$ in the original question, uniformly for fixed $A,B\ge0$. Stewart's selected-divisor theorem applies to primitive solutions of binary forms and gives a sufficient divisor size on the scale $n^{2/3+\epsilon}$ in degree three. Here the positive real arc and local divisibility give the square-root threshold, and the adjusted exponents cover imprimitive pairs as well. ([Stewart, Theorem 1](https://uwaterloo.ca/pure-mathematics/sites/default/files/uploads/documents/s0894-0347-1991-1119199-x_0.pdf), [Bombieri and Pila on real interpolation determinants](https://people.maths.ox.ac.uk/pila/Ovals.pdf))

**Local divisibility.** Fix $p\in J$, set $a=v_p(\gcd(x,y))$, and remove $p^a$ from both coordinates. If $e_p-3a>0$, the reduced $y$ is a unit and the reduced ratio $x/y$ is a root of $T^3+1$ modulo $p^{e_p-3a}$. Hensel's lemma lifts it to a root $\xi\in\mathbb Z_p$, with $v_p(x-\xi y)\ge e_p-2a$ in the original coordinates. When $e_p=3a$ both original coordinates are divisible by $p^a$, as required. There is one possible $\xi$ for inert primes and three for split primes. Grouping points by choices of local roots therefore costs at most $3^k$ classes. For primitive pairs $a=0$, which explains the larger modulus.

Fix a class, an integer degree $b\ge2$, and $r=3b$ points. In the quotient by $F=x^3+y^3-n$, the degree-at-most-$b$ polynomials have basis $x^iy^j$ with $i\le2$, $i+j\le b$. There are $r$ monomials of total degree sum $3b(b+1)/2-1$. Let $\mathcal D$ be their integer evaluation determinant. At each selected $p$ write $g=x-\xi y$. The equation becomes $g^3+3\xi g^2y+3\xi^2gy^2-n=0$. The leading monomial for lexicographic order with $y$ first is $gy^2$, with unit coefficient. Division preserves total degree, so another basis over $\mathbb Z_p$ consists of $y^j$ for $0\le j\le b$, $g^i$ for $1\le i\le b$, and $yg^i$ for $1\le i<b$. Its change of basis has unit determinant. The exponents of $g$ sum to $b^2$, proving **$D^{b^2}\mid\mathcal D$**.

**Real size and Bézout.** After possibly interchanging coordinates, each half of the positive arc has shape $n^{1/3}(z,\psi(z))$ with $0\le z\le2^{-1/3}$ and $\psi(z)=(1-z^3)^{1/3}$. Use the original monomial basis on both halves. A column of degree $j$ has a factor $n^{j/3}$, followed by a product of powers of $z,\psi(z)$. On a fixed complex neighborhood of the real parameter interval the branch is analytic and bounded. Cauchy's estimate therefore bounds every derivative of order $v$, divided by $v!$, by $C^b\rho^{-v}$ for absolute $C,\rho>0$. Taking divided differences of the evaluation rows factors out the Vandermonde product. If the nodes lie in an interval of length $\ell$ and $M=r(r-1)/2$, the preceding estimates give

$$
|\mathcal D|\le r!C^{br}(\ell/\rho)^M n^{b(b+1)/2-1/3}.
$$

Take $b=\max(2,\lceil\log(2n)\rceil)$ and $\ell=c\min(1,(D/\sqrt n)^{2/9})$. Since $2M/9=b^2-b/3$, the $n,D$ factors in $|\mathcal D|/D^{b^2}$ are at most $n^{2b/3}$ if $D\le\sqrt n$ and at most $n^{b/2}$ otherwise. The remaining bound is $c^M\exp(O(b^2))$. As $M\ge3b^2$, an absolute $c>0$ makes it strictly less than one. Local divisibility forces every such determinant to vanish. An interval with at least $r$ points then admits a nonzero degree-at-most-$b$ polynomial in the basis span vanishing at all its points, by the vanishing of the maximal minors. Its residue modulo $F$ is nonzero. The projective cubic is smooth and geometrically irreducible, so Bézout bounds its intersection with this polynomial by $3b$. The same count is immediate for an interval with fewer than $r$ points. Cover the two real arcs by $O(1+\ell^{-1})$ intervals and sum over the classes to obtain (7). [Full determinant derivation](../notes/heights-and-units.md)

**A large prime factor suffices.** If $p\ne3$ occurs to exponent one in $n$ and $p\ge\sqrt n$, take $J=\{p\}$ in (7) to get $R(n)\ll\log(2n)$ with an absolute constant. If $p\ge n^{1/2+\epsilon}$ for fixed $\epsilon>0$, then $R(n)=O_\epsilon(1)$. Indeed use the same determinant on each whole half-arc, of length at most one, and fix $b>1/(2\epsilon)+2$. The factor $p^{b^2}$ then exceeds the real bound $O_b(n^{b(b+1)/2-1/3})$ for all sufficiently large $n$. Bézout bounds each of at most three classes on each half-arc by $3b$.

**Exact determinant check.** All 23 local matrices in the single-branch tests satisfied the predicted divisibility. Seven additional split-prime occupancy tests and three ramified-prime tests also passed. Seven primitive examples at $p=13,17,31$ attained exponent $e_p b^2$ exactly. For six distinct integer points on $x^3+y^3=26{,}059{,}452{,}841{,}000$, using degree $b=2$ and $J=\{2,5\}$ gives $D=10$. The determinant had $v_2=16$ and $v_5=7$, verifying $10^4\mid\mathcal D$ in a sample containing imprimitive points. Run `node "erdos-0829-sums-of-two-cubes/code/check_829_determinant.mjs"` from the workspace root. [Exact determinant verifier](../code/check_829_determinant.mjs)

## Coinciding local roots give a logarithmic bound at the critical density

For $3b$ distinct positive points $P_i=(a_i,b_i)$ over a single integer $n$, put $c_i=\gcd(a_i,b_i)$, $n_i=n/c_i^3$ and $d_{ij}=\gcd(a_i-a_j,b_i-b_j)$. The determinant $\mathcal D$ of the degree-$b$ monomial basis used above vanishes precisely when the elliptic sum $\sum_iP_i$ is $O$. Otherwise write this sum as $(U:V:W)$ in primitive integral coordinates with $W>0$, and put $c_*=\gcd(U,V)$. Let $z_{3'}$ denote the prime-to-three part of a positive integer. Then

$$
\begin{aligned}
B_{ij}&=\frac{\gcd\!\big((a_i b_j-a_j b_i)^3,\,n d_{ij}^3\big)}
                  {(c_i c_j)^3},\qquad C_b=1+\frac{3b(b-1)}2,\\
\big(|\mathcal D|^3n^{C_b}\big)_{3'}
 &=\left(\frac{U+V}{c_*}\prod_i c_i^{3b}\prod_{i<j}B_{ij}\right)_{3'} .
\end{aligned}
$$

Indeed $(a_i/c_i:b_i/c_i:\sqrt[3]n/c_i)$ are integral projective coordinates with a unit at every finite place on the fixed Fermat cubic. At $p\ne3$ the valuation of the pairwise diagonal equals $v_p(B_{ij})/3$, by taking the minimum of the valuations of the three minors. The zero divisor of the homogeneous evaluation determinant is the sum of these diagonals and the locus $\sum P_i=O$, by the degree-zero divisor criterion on the elliptic curve. The tangent $X+Y=0$ cuts out $3(O)$, giving the displayed contribution of the sum. Homogenizing the monomials supplies $n^{C_b}$ after cubing. [Integral identity, proof at three and finite checks](../notes/aggregate-secants.md)

For any set $T$ of $M$ positive representations, let $\overline H=M^{-1}\sum_i\log n_i$. At each level $p^j\mid n$, record the reduced ratio $(a_i/c_i)/(b_i/c_i)\bmod p$ whenever $p^j\mid n_i$. Write $f_{p,j,l}$ for the fraction of **all** $M$ points recorded with label $l$. Set $I=\sum_{p^j\mid n,\,j\ge1}(\log p)\sum_l f_{p,j,l}^2$. **If $I\ge 2\overline H/3$, then $M\ll\log(3n)$ across all coordinate gcds. If all pairs are primitive, $M\ll\log(3n)/\log\log(9n)$.** Both constants are absolute.

To see the endpoint, let $A_{ij}$ be the product of $p$ over all agreeing levels for $i\ne j$. It divides $3(a_i b_j-a_j b_i)/(c_i c_j)$ by lifting the roots, and the determinant without the factor three has absolute value at most $(n_i n_j)^{1/3}$. The off-diagonal mean of $\log A_{ij}$ is $(MI-\overline H)/(M-1)$. Coincidences of the original coordinate pairs modulo primes $p\le M$ outside $3n$ contribute at least $\log M-\log\log(3n)-O(1)$ more to the mean log determinant, by the Hasse bound and Cauchy–Schwarz. For primitive pairs $A_{ij}d_{ij}\mid3(a_i b_j-a_j b_i)$, so one counts coincidences at every prime and gains at least $(\log M)/3-O(1)$. The two estimates follow on substitution. The primitive estimate reaches balls of weighted ternary radius exactly $\frac23(1-1/\sqrt2)$ by convexity of the agreement probability. In the eight-point square-free example above $I/\log n=0.385360\ldots$, below the hypothesis. [Level averaging and the exact-radius calculation](../notes/aggregate-secants.md)

## Vojta’s conjecture gives a uniform bound for primitive pairs

**Conditional theorem.** Assume Vojta's height conjecture with empty boundary for rational points on the single smooth projective fourfold below. For each fixed $\eta>0$ there is a constant $C_\eta$ independent of the rank and the cube-free part $d$ with the following property. Suppose a finite set $S$ of positive points on $u^3+v^3=d$ has reduced denominators $q\le Q$, all divisible by $g$, and

$$
\log d+3\log g\ \ge\ \eta(\log d+3\log Q).
$$

Then $|S|\le C_\eta$. Taking $g=Q=m$ gives a uniform constant for the number of primitive ordered positive representations of *every* $n=dm^3$, since primitivity forces the reduced denominator of $(x/m,y/m)$ to be $m$. Taking $g=1$ gives a uniform $C_B$ for all rational positive points across the entire window $q\le d^B$, for each fixed $B\ge0$. In particular that controls all representations when $m\le d^B$, up to the at most two zero-coordinate pairs. The split-prime estimate gives $q\ll d^{1/6}m_+^{3/2}$. Thus the same conjecture bounds **all** of $R(dm^3)$ by a constant depending only on $B$ whenever $m_+\le d^B$, even with arbitrarily large powers of inert primes in $m$. For $d\ge2$ absorb the absolute constant into the exponent of $d$ in the window theorem. For $d=1$ the resulting bounded denominators and bounded positive coordinates give only finitely many possibilities. These uniform conclusions depend on the stated conjecture. ([Silverman on Vojta’s conjecture and gcd heights](https://arxiv.org/abs/math/0407415))

Let $E$ be the fixed Fermat cubic $U^3+V^3=W^3$ and $H$ its three points at infinity. Blow up $H^4$ in $Y=E^4$ to obtain $\rho:\widetilde Y\to Y$, with total exceptional divisor $D_E$. The group $\mu_3$ acts by simultaneously multiplying both affine coordinates on all four factors by a cube root of unity. Its fixed points are $H^4$. At such a point the four parameters $W_i/U_i$ transform by the same scalar. On each blowup chart the three parameter ratios are invariant and the remaining coordinate transforms by this scalar. Thus $\widetilde X=\widetilde Y/\mu_3$ is smooth, and the quotient map $\pi$ has ramification index three along $D_E$ and is unramified elsewhere. The blowup formula gives $K_{\widetilde Y}\sim3D_E$ since $K_Y\sim0$. Riemann–Hurwitz then gives **$\pi^*K_{\widetilde X}\sim D_E$**, a positive coefficient that will measure common denominators. ([Druel on scalar quotient singularities](https://druel.perso.math.cnrs.fr/textes/proj_flat.pdf))

Put $\alpha=\sqrt[3]d$ and scale four representation points to $P_i=[U_i:V_i:q_i\alpha]\in E$. Every Galois conjugate changes $\alpha$ by the same cube root of unity on the four factors. Their tuple therefore descends to a rational point $R\in\widetilde X(\mathbb Q)$. At every finite place over $p$, the local Weil function of $H$ at $P_i$ equals $(v_p(q_i)+v_p(d)/3)\log p$ for the sup-norm metric, using $\gcd(U_iV_i,dq_i)=1$ as in (1). Positivity makes its archimedean contribution zero. The ideal of $H^4$ is the sum of the four pulled-back ideals, so its local height takes their minimum, up to bounded model errors. Pullback to the blowup and summation give

$$
h_{K_{\widetilde X}}(R)=\tfrac13\log d+\log\gcd(q_1,q_2,q_3,q_4)+O(1).
$$

There is a fixed ample divisor $A$ on $\widetilde X$ with $h_A(R)\ll 1+\sum_i(\tfrac13\log d+\log q_i)$. Indeed a large multiple of an ample divisor from $Y/\mu_3$, pulled back to $\widetilde X$ and diminished by its exceptional divisor, is ample. The resulting upper bound follows by pullback to the product polarization on $E^4$. Vojta predicts $h_K(R)\le\epsilon h_A(R)+O_\epsilon(1)$ outside a fixed proper closed set $Z$. With $\epsilon$ small enough in terms of $\eta$, the two height inequalities force *every* tuple from $S^4$ into $Z$ once $\log d+3\log Q$ is sufficiently large. The bounded remaining parameters allow only finitely many points, uniformly.

Pulling $Z$ back to $\widetilde Y$ and taking the proper image under $\rho$ gives a fixed proper closed set $Z'\subset E^4$ containing $T^4$, where $T$ is the set of scaled points. Choose a high-degree line bundle $\mathcal L$ on $E$ such that some nonzero section of $\mathcal L^{\boxtimes4}$ vanishes on $Z'$. If $|T|>\deg\mathcal L$, evaluation on $T$ is injective for sections of $\mathcal L$ since a nonzero section has at most $\deg\mathcal L$ zeros. Its fourth tensor power is the evaluation on $T^4$ and is still injective, a contradiction. This proves the constant bound, including the points in the conjectural exceptional set.

For primitive pairs alone the qualitative Lang–Vojta conjecture suffices. With the strict boundary $\Delta$ induced by the four copies of $H$, one has $\pi^*(K_{\widetilde X}+\Delta)\sim\rho^*V-3D_E$, where $V=\sum_i \operatorname{pr}_i^*H$ is ample. This is the sum of $\tfrac14\rho^*V$, which is big, and $\tfrac34(\rho^*V-4D_E)$, which is effective. All four denominators of a primitive tuple equal $m$, so at each good prime dividing $dm$ their local parameters approach infinity to the same order. Their ratios are units on the blowup, and the points avoid the strict boundary. Away from $dm$ they were already integral. The tuples are therefore integral outside a single fixed finite set of places on the same log-general-type open variety. Qualitative Lang–Vojta predicts their containment in a proper closed subset, and the preceding product argument again bounds the number of primitive pairs. ([Complete conditional argument and integrality details](../notes/high-rank.md), [related work of Abramovich](https://arxiv.org/abs/alg-geom/9505038))

**Ordinary Vojta also improves the global rate.** Write $b=\tfrac13\log d$ and $H_0=b+\log m$. Suppose a nonempty set $T$ of positive representation points has average $b+\log q$ at least $\theta H_0$, where $q\mid m$ and $0<\theta\le1$ is fixed. For four independent uniform points of $T$, set $G=b+\log\gcd(q_1,q_2,q_3,q_4)$. Give the levels $p^j\mid m$ weights $\log p$ and frequencies $\Pr(p^j\mid q)$, and add the weight $b$ at frequency one. Jensen’s inequality for the fourth power gives $\mathbb E[G/H_0]\ge\theta^4$ when $H_0>0$. Thus a positive fraction depending only on $\theta$ of all four-tuples have $G\ge\theta^4 H_0/2$. Vojta sends them into one fixed proper closed set at sufficiently large height. A nonzero section of $\mathcal L^{\boxtimes4}$ vanishing there has at most $4(\deg\mathcal L)|T|^3$ zeros on $T^4$, by induction on the number of factors and the one-variable degree bound. Hence $|T|=O_\theta(1)$, also for the finitely many bounded-height parameters.

In particular the points with $q\ge m^\theta$ contribute $O_\theta(1)$, and each fixed smaller $q$ contributes $O(1)$ by the primitive theorem. For $0<\theta<1/2$, the number of divisors $q\mid m$ with $q<m^\theta$ is at most $\exp((H(\theta)+o_\theta(1))\log m/\log\log m)$. To see this, primes below $(\log m)^{1-\eta}$ contribute $\exp(o(\log m/\log\log m))$ possibilities. Above that threshold there are at most $K=\log m/((1-\eta)\log\log m)$ prime occurrences counting multiplicities, of which at most $\theta K$ can occur in $q$. Counting subsets and then letting $\eta\downarrow0$ gives the entropy bound. Taking $\theta\downarrow0$ proves, under the fourfold conjecture and independently of the ranks,

$$
\log\max(1,R(n))=o\!\left(\frac{\log n}{\log\log n}\right).
$$

The degree of the exceptional set depends on $\theta$ without a known rate in this argument. [Averaging and small-divisor proofs](../notes/high-rank.md)

Even the least possible clearing multiplier can leave the average denominator below every fixed Vojta threshold along a growing family. In a rank-one fiber let $T$ be any nonempty subfamily and $m_T$ the least common multiple of its denominators. With $b=\tfrac13\log d$ and $b+\log m_T>0$, the ratio $(b+|T|^{-1}\sum_{P\in T}\log q_P)/(b+\log m_T)$ lies between $1/|T|$ and $C/|T|$ with $C$ absolute. This holds for **every** subfamily even along full fibers of size $\asymp_d(\log m)^{1/3}$. The first-occurrence prime-power weights in the rank-one proof pay for each $b+\log q_P$ at most a bounded number of times. On fixed higher-rank twists the same obstruction occurs for positive subsets of translated coefficient boxes of side $I$, where the ratio is $O(|T|^{-1}+(\log I)^{-2})$ for every subfamily. [Genuine fibers and adaptive clearing](../notes/adaptive-clearing.md)

## What independent points can share in their denominators

On Stewart and Top's rank-three family \((t^6-1)(9-t^6)\), square-free specializations in a fixed real interval give another comparison between sections and whole fibers. Each translate of the section group contributes \(O(L^{3/5})\) unordered positive pairs at \(m\le d^L\) for \(L_0\le L\le(\log d)^\epsilon\). The section group attains that order for a suitable multiplier, and it is saturated for all sufficiently large square-free specializations. This gives the full maximum at rank three. The rank-four construction above obtains exponent \(2/3\) by the same count with a fourth independent direction. [Rank-three proof and its square-free counts](../notes/squarefree-rank-three-specializations.md)

For a fixed nonconstant \(d(t)\), pass to the curve \(z^3=d(t)\), on which each rational section defines a map to the single elliptic curve \(E:x^3+y^3=1\). Viada's theorem implies that only finitely many geometric parameters permit two independent combinations of the sections to take torsion values simultaneously. Quotienting \(E\) by its three points at infinity identifies the zeros of each denominator. On a primitive direction \(b\), the zeros appearing for the first time at index \(j\) have total degree proportional to \(Q(b)J_2(j)\), where \(Q(b)\) is the degree of the section map and \(J_2(j)=j^2\prod_{p\mid j}(1-p^{-2})\). Outside those finitely many parameters different directions use disjoint zeros. Riemann–Hurwitz bounds the multiplicities at the exceptions. Ordering these costs gives the exact asymptotic in every positive rank. On the 1729 surface the two sections give the complete degree lattice \(2(x^2-xy+y^2)\). The constant for ordered polynomial pairs of either sign there is \(2.8260731\ldots\). [Viada, Theorem 2](https://www.numdam.org/item/ASNSP_2003_5_2_1_47_0/) · [Ono and Trebat-Leder, Theorem 1.1](https://arxiv.org/pdf/1510.00735) · [Counting proof](../notes/polynomial-denominators.md)

At a large integer parameter \(T\), resultants bound the extra gcd created by evaluating coprime polynomial denominators. For some fixed \(\epsilon_d>0\), uniformly for \(X\to\infty,\ X\le(\log T)^{\epsilon_d}\), the maximum number of **positive ordered pairs from sections** on the 1729 family over the integer multipliers \(1\le m\le T^X\) is \((C^++o(1))\sqrt X\). Here \(C^+\) is given by an integral over the real elliptic circle. The calculation accounts for both the divisor cost of each multiple and whether its angle gives positive summands. [Positive-arc calculation and certificate](../notes/polynomial-denominators.md#exact-positive-maximum-for-the-specialized-1729-family)

Write \(c\) for the cube-free part of this sextic's value \(d(T)\). For each fixed \(\delta>0\), at all sufficiently large \(T\) with \(c\ge T^\delta\), the section group equals its saturation in the specialized Mordell–Weil group. At every such rank-two specialization the asymptotic above counts the **entire positive fiber**. At rank three the full count is \(O_\delta((1+X)^{3/5}\log(2+X))\) throughout a window of the same form, even for points outside the section subgroup. The size condition on \(c\) holds at density one for each \(\delta<6\). The distribution of the ranks within that set is a separate question. [Saturation and the rank-three bound](../notes/specialized-section-saturation.md)

The behavior can change when the parameter approaches a branch point. For \(D_T=3T^2-3T+1\) the point \((T,1-T)\) specializes near the elliptic identity. If \(m_1(T)\) is the least integer multiplier clearing a positive point in the subgroup it generates, then \(\log m_1(T)\sim c T^{2/3}\log T\) with \(1.50042629<c<1.50042630\). The constant is \(\mathrm B(1/3,1/3)^2/(9\,3^{2/3})\). The first positive multiple can be much higher than the original section even when that section itself has integer coordinates. [Proof, generalization and exact examples](../notes/ramified-first-positive-multiplier.md)

For \(D_T=T^3+(T+1)^3\), let \(M(T,X)\) be the maximum over \(m\le T^X\) of the number of ordered positive representations supplied by elliptic multiples of \((T,T+1)\). For every joint limit \(T,X\to\infty\) with \(X^{1/3}/T\to\lambda\in[0,\infty]\), the ratio \(M(T,X)/X^{1/3}\) tends to a constant \(c(\lambda)\) given by a variational formula. The endpoint constants satisfy \(1.8495356672<c(0)<1.8495356675\) and \(1.41144<c(\infty)<1.41225\). The point approaches the midpoint of the positive arc at speed proportional to \(1/T\). Small indices consequently alternate in sign pattern by parity, while the relevant large indices become equidistributed on the real circle. The formula counts the whole positive fiber at rank-one specializations with cube-free part at least \(T^\delta\) for fixed \(\delta>3/4\) and large \(T\). [Proof, transition formula and arithmetic checks](../notes/consecutive-cubes-positive-maximum.md)

For the original integers a direct separation statement holds at every rank. Let \(H=\log(2n)\). If every two distinct unordered positive points of a collection satisfy \(d^{1/3}\gcd(q_i,q_j)\le H^{1/2}\), where \(q_i\mid m\) are the reduced denominators, then the collection has \(O(H/\log H)\) points. More generally any fixed power on the right gives an explicit fixed power in the count. Significant common factors really can occur. On every fixed twist of rank \(r>0\) there are \(n_y=dm_y^3\) with at least \((\log n_y)^{r/(r+2)-o(1)}\) unordered positive representations whose reduced denominators are **all divisible by** \(\operatorname{lcm}(1,\ldots,y)\), with this lcm larger than every fixed power of \(\log n_y\). The construction combines bounds on elliptic group orders modulo primes with a common multiple of the Mordell–Weil lattice and real positivity. [Separation theorem and large common factors](../notes/pairwise-denominator-threshold.md) · [Poonen and Shlapentokh, Lemma 3.11](https://arxiv.org/pdf/math/0408271#page=12)

Marginal residue counts at individual primes also have a quantitative limitation on actual represented integers. For all-split cube-free \(n\), the best projective larger-sieve expression based on the complete sets of locally soluble slopes is \(n^{1/6+o(1)}\). An explicit family of \(\gg Y^{1/6}\) square-free integers up to \(Y\), each with two positive unordered representations, shows a power loss persists for this method after imposing isogeny cosets of fixed product degree. A separate model satisfies local elliptic group laws and passes square tests up to \((\log n)^{1-\epsilon}\) at superpolynomially many candidate denominators. Its missing condition is a single global square root for each candidate. [Optimized larger sieve and actual examples](../notes/auxiliary-larger-sieve.md) · [Local construction and mixed-denominator upper bound](../notes/local-elliptic-obstruction.md)

## What remains for the unrestricted question

The rank-four construction supplies many distinct \(n\) with large fibers. The outstanding upper bound concerns a single arbitrary \(n\). Any counterexample sequence exceeding every logarithmic power requires unbounded rational ranks, unbounded \(2\nu(d)+i(d)\), and growth faster than every fixed logarithmic power in each of the four ordinary expansion ratios \(|A+A|/|A|,|A-A|/|A|,|AA|/|A|,|A/A|/|A|\) for its complete set \(A\) of divisor sums. Even simultaneous tests in every completion need a global step. There are local group homomorphisms into one fixed rational cubic at every place, obeying the elliptic group laws and a two-sided quadratic height estimate, with superpolynomially many marked vectors and positive real coordinates. An actual rational pair must realize the same coordinates at all places. [Local height construction](../notes/adelic-denominator-completion.md) · [Product tests at every place](../notes/sieving%20translates%20of%20divisor%20sums.md)

There is an exact reduction to a single specified prime on each non-cube-free fiber. If \(p^e\parallel m\) is the largest exact prime-power factor, the increase from \(U_d(m/p)\) to \(U_d(m)\), for the unordered positive count, is exactly the number of pairs on \(dm^3\) for which \(p\nmid\gcd(a,b)\). Repeating at most \(\log_2 m\) times reaches the cube-free core. A uniform polylogarithmic bound for that one stratum and for the cube-free count would therefore settle the problem. On a fixed twist of rank at least eleven, \(\gg H^{9/13}\) unordered positive pairs can share the full denominator depth at one prime \(p>H=\log(2n)\), and varying the twist gives \(\gg_A(H/\log H)^{3/5}\) such pairs at any sufficiently large prescribed prime \(p>H^A\) for each fixed \(A>0\), allowing larger prime-power factors of \(m\). [Reduction and proof](../notes/pairwise-denominator-threshold.md#reduction-to-primitivity-at-one-specified-prime) · [Large common denominator primes](../notes/large-common-prime.md)

Suppose $n_j=d_jm_j^3\to\infty$ and $R(n_j)>(\log n_j)^j$. The affine dimensions of $A_{n_j}$ must tend to infinity by the fixed-dimension estimate following (D), since $J\ge1$ and $L_+\ll\log(2n_j)$. In particular the rational ranks $r_{d_j}$ tend to infinity. For $J_j=R(n_j)^3/E(A_{n_j})$, (E) forces

$$
\frac{\log J_j}{\sqrt{\log\log n_j}}\longrightarrow\infty .
$$

This follows from $\log R(n_j)\le\log\log(2n_j)+O(1)+C\log^2(2J_j)$. There must also be many equal sums at a higher order. Let $s$ be the affine dimension of the full fiber and let $E_s$ count equal pairs of ordered $s$-term sums. For $s\ge2$, with $M=R(n)$, one has $M\ll\sqrt{\log(2n)}\,(E_s/M^s)^{1/s}$ with an absolute constant. At least half of the $s$-tuples have sums in one ball about their mean. Lattice packing and the uniform rank estimate $r_d\ll\log(2d)$ bound the number of distinct sums there. On a violating sequence, $(E_s/M^s)^{1/s}$ must grow faster than every fixed power of $\log n$. [Higher-order energy estimate](../notes/additive-structure.md)

The **remaining case** consists of full fibers whose affine dimensions grow unboundedly and whose normalized energies $E(A_{n_j})/R(n_j)^3$ fall below $\exp(-b\sqrt{\log\log n_j})$ for every fixed $b>0$. The rank-one constructions show that low energy can occur even in a full fiber, with size a fixed power of $\log n$. The incidence bound further requires $J_j\min(|D D|,|D/D|)/|D|$ to grow faster than every fixed power of $\log n_j$. Moreover $h(n_j)/\log\log n_j$ must tend to infinity by (6). By (7) the sequence must evade every fixed pair of conditions $D\ge\sqrt{n_j}/(\log n_j)^A$ and $k\le B\log\log n_j$. The conditional little-$o$ estimate controls the combined contribution of all denominator strata. To reach a fixed logarithmic power by this route would require quantitative control as the denominator threshold $\theta$ tends to zero, or another argument for points with many small, weakly overlapping denominators.

Infinitely many square-free $N$ with $R(N)=0$ admit at least $\exp(((\log2)/3-o(1))\log N/\log\log N)$ **abstract sign pairs of words** meeting the weighted distance and divisor-window requirements. Negating the word exchanges summands, and each prescribed set of zero coordinates determines a distinct candidate $s=x+y$ in $[N^{1/3},(4N)^{1/3}]$. For this family $N\equiv4\bmod9$ rules out any actual representation. This gives a lower bound on what the code constraints alone can admit. [Sharp-scale abstract code construction](../notes/weighted-ternary-code.md)

There is an explicit obstruction to replacing the remaining cubic condition by local square tests. A representation with $s=x+y$ requires $s\mid n$ and $\Delta_s=(4n/s-s^2)/3=(x-y)^2$. Infinitely many square-free $n$ supported on primes $1\bmod24$ have $R(n)=0$ yet have at least $\exp(c_1(\log\log n)^2)$ divisors $s$ in $[n^{1/3},1.1n^{1/3}]$ for which $\Delta_s$ is a positive integer and a unit square in $\mathbb Z_p$ for every $p\mid n$ and every $p\le c_2\log n/(\log\log n)^2$. The construction uses Ramsey's theorem to select primes with pairwise Legendre symbols all equal. Grouping them in triples supplies the candidate divisors, and counting the sparse set of values $x^3+y^3$ allows a choice of $n$ with no representation. A further choice of sign pairs preserves the weighted distance, with local coordinates realizing each prescribed word at every tested prime. In a variant, at least $\exp(c\sqrt{\log n})$ sign pairs pass tests at all support primes and all primes up to $c'\sqrt{\log n}$, again with $R(n)=0$. Controlling actual representations still requires the global square condition or equivalent arithmetic information. [Construction and proof](../notes/pure-cubic.md)
