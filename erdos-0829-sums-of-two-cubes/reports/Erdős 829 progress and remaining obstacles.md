# Erdős 829 progress and remaining obstacles

**The full problem remains open.** For each positive integer \(n\), let \(R(n)\) count ordered nonnegative solutions of \(a^3+b^3=n\). The goal is \(R(n)\le K(\log(2n))^C\) for absolute \(K,C\) and every \(n\). The project has a bound for every input, sharp results on individual twists, and examples explaining why its strongest local tests can overcount by an exponential factor. Two uniform estimates remain open. [Proof checklist](Erd%C5%91s%20829%20proof%20checklist.md) · [Public problem statement](https://github.com/google-deepmind/formal-conjectures/blob/main/FormalConjectures/ErdosProblems/829.lean)

## The exact split

Write \(n=dm^3\) with \(d\) cube-free. Let \(P_d(q)\) count unordered positive coprime pairs at \(dq^3\), and let \(D_d(m)\) count divisors \(q\mid m\) with \(P_d(q)>0\). Dividing a positive pair by its gcd gives exactly one primitive pair, with denominator \(q=m/\gcd(a,b)\) on the rational curve \(x^3+y^3=d\). Hence the unordered positive count satisfies
\[
 U(dm^3)=\sum_{q\mid m}P_d(q),\qquad
 D_d(m)\le U(dm^3)\le D_d(m)\max_{q\mid m}P_d(q).
\]
Ordering, the diagonal and zero coordinates change the count by at most a factor of two and a bounded correction. **Estimate A** asks for a fixed logarithmic power for each \(P_d(q)\). **Estimate B** asks for one for \(D_d(m)\). Together they imply the conjecture, and each is necessary. The distinction is visible at \(1729=1^3+12^3=9^3+10^3\), where both pairs give \(q=1\). At \(4104=19\cdot6^3=2^3+16^3=9^3+15^3\), the gcds are 2 and 3, giving two occupied denominators, each with one primitive pair. [Reduction and counting conventions](Erd%C5%91s%20829%20proof%20checklist.md)

## Unconditional progress in the project

| Scope | Result in the files | How far it goes |
|---|---|---|
| Every \(n\) | \(\log\max(1,R(n))\le(0.312418+o(1))\log n/\log\log n\). | The later ternary projection argument covers the full count and improves the earlier overview. The target on the left is \(O(\log\log n)\). [Projection bound](../notes/ternary%20projections%20for%20primitive%20cube%20pairs.md) |
| Every \(d,m\) | For \(\log\max(1,D_d(m))\) the coefficient on the same scale is at most \(0.165\). | Height repulsion uses the prime powers that two denominators actually share. Counting denominators once earns a stronger bound. [Height and denominator estimates](../research_notes/Occupied%20denominators%20in%20Estimate%20B/Heights%20and%20denominator%20masks.md) |
| Restricted twists | Bounded rational rank gives a fixed logarithmic power. On a set of relative density at least \(99.999\%\) of cube-free \(d\), a single logarithm suffices for **every** multiplier \(m\). | The exceptional twists still enter the original quantifier. High rank alone would not establish large representation counts. [Rank and density arguments](Counting%20sums%20of%20two%20cubes.md) |
| Large examples | The notes construct \(\gg Y^{1/15}\) square-free \(d\le Y\) with rank at least four, and \(\gg(\log X)^3\) distinct \(n\le X\) with four primitive positive pairs. On one rank-eleven twist infinitely many \(n\) have \(\gg(\log n)^{11/13}\) distinct occupied denominators. | The last result forces \(C\ge11/13\) and the same lower bound for any exponent in B. It is consistent with a fixed logarithmic power. [Rank-four family](Four%20independent%20points%20on%20cubic%20twists.md) · [Four-pair construction](Four%20primitive%20sums%20of%20two%20positive%20cubes.md) · [Denominator lower bound](../research_notes/Occupied%20denominators%20in%20Estimate%20B/Denominator%20moments.md) |

## A. Which surviving prime assignments give integer pairs?

A possible coordinate sum \(s=a+b\) divides \(N=dq^3\) and lies in \(N<s^3\le4N\). The remaining exact condition is
\[
 \Delta_s=(4N/s-s^2)/3=(a-b)^2.
\]
An integer square of the right parity recovers the only possible unordered pair by taking half the sum and difference. Primitivity is then checked on that pair. In particular, the counting problem can distinguish indefinitely many locally plausible divisors from genuine representations. [Exact sum test and simultaneous descent](Coupling%20constraints%20for%20Estimate%20A.md)

The project already applies the Eisenstein quadratic graph, cubic residue equations and ninth-division ideal rows to the **same assignment of primes**. For example, an isolated triangular block of the parity graph forces its three labels to be all equal or all different. In \(\mathbb F_3\) this becomes a linear equation on those same labels. The surviving assignments can then be tested using the spherical height inequalities. On an infinite square-free family with \(h=\omega(N)\asymp\sqrt{\log N}\), even a cubic kernel of dimension \(h-O(1)\) is compatible with the proved bound \(2\le P_N(1)\le C_0\). A different family explicitly needs both graph bridges and genuine ninth-division rows to reach the height bound. [Family constructions and hypotheses](Coupling%20constraints%20for%20Estimate%20A.md)

**The obstruction is a demonstrated failure of the candidate count.** Some inputs have zero primitive pairs but \(\exp(\Omega(\log N/\log\log N))\) distinct candidate sums satisfying the graph, cubic and core ideal rows, order-eighteen factor tests, and both signed spherical determinant inequalities pairwise. Every candidate even has primitive local lifts with that exact sum in the same global Kummer class at every prime dividing \(6N\) and every prime through \(c\log N\). A uniform bound on the list surviving these tests is therefore false. One open case already occurs at \(q=1\) on square-free products of many balanced split primes. An approach that counts actual pairs proves a lower bound \(HT\gg M^{5/2}\), where \(M\) is the number of represented sums in a cell and \(H,T\) count their distinct binary differences and Eisenstein rotations. To extract a polylogarithmic bound within the cell from this inequality needs an upper bound on \(HT/M^2\). The incidence theorem supplies no such bound for general inputs. [Simultaneous obstruction](Coupling%20constraints%20for%20Estimate%20A.md) · [Incidence inequality and its scope](../research_notes/Coupling%20constraints%20for%20Estimate%20A/Binary%20chords%20and%20ratios%20of%20divisor%20sums.md)

## B. How cheaply can rational points share a common denominator?

Equivalently, take any \(k\) distinct reduced denominators \(q_i\) of positive rational points on one twist, and put \(m=\operatorname{lcm}(q_1,\ldots,q_k)\). Estimate B asks whether \(\log(2dm^3)\gg k^\delta\) for some absolute \(\delta>0\). One witness per denominator suffices. A prime shared by many witnesses adds to the lcm only once at its maximum depth. This is the source of the difficulty. [Denominator report](Occupied%20denominators%20in%20Estimate%20B.md)

Elliptic divisibility constrains the differences of points sharing prime powers. If \(r\) is the rank spanned by the witnesses and \(s=\omega(m)\), the project proves B throughout \(s[1+\log(1+r/s)]\le K\log(2+\log(2dm^3))\) for fixed \(K\) and \(r,s\ge1\). The remaining difficulty is uniform control when both the span and the prime support can grow beyond this range. A new prime on one rational line may already have occurred on another. Estimates for individual lines or primes give insufficient information about the total lcm of an arbitrary collection. [Rank and support theorem](../research_notes/Occupied%20denominators%20in%20Estimate%20B/Counting%20simultaneous%20denominator%20depths.md) · [Remaining non-local estimates](../notes/Non-local%20arithmetic%20control%20and%20full%20closure%20of%20Estimate%20B.md)

## Why averaging or a conditional theorem has not finished the proof

The notes obtain moment asymptotics up to \(b\log\log X\) for every fixed \(b<2.13389\) for the unordered representation count, and for every fixed \(b<4\) for occupied denominators. A single exceptional input can remain invisible in those averages. One sufficient target for the full count is \(\sum_{n\le X}U(n)^k\ll X^K\) with \(k\asymp\log X/\log\log X\). Taking a \(k\)-th root would give the required pointwise bound. There is also an exact test specific to B. The \(k\)-th root of the sum of \(d^{-2}\operatorname{lcm}(q_1,\ldots,q_k)^{-2}\) over cube-free \(d\) and ordered tuples of occupied denominators on that twist must grow at most polynomially in \(k\). Each fixed moment is finite. Its required growth as \(k\) increases remains unproved. [Representation moments](../notes/moments.md) · [All-order equivalence](../research_notes/Occupied%20denominators%20in%20Estimate%20B/Denominator%20moments.md) · [Denominator moment ranges](Occupied%20denominators%20in%20Estimate%20B.md)

A uniform bound on rational ranks of the cubic twists would settle the problem by height packing. Vojta's height conjecture would give a uniform constant in A, and the qualitative Lang–Vojta consequence in the checklist gives \(U(dm^3)=D_d(m)+O(1)\). That route still requires B. These are sufficient hypotheses or alternative proofs to pursue. The unconditional results do not require assuming them. [Conditional implications and alternative criteria](Erd%C5%91s%20829%20proof%20checklist.md)

## Coverage and verification

This review covers the 229 dedicated files present before this report, comprising 172 research notes and reports and 57 programs. The indexed results are claims and proofs in the project. I checked the definitions and main implications against their source notes and reran two programs. The positive-cube enumeration through \(10^8\) found 25,990 primitively represented inputs with a prime power at least \(\sqrt n\), each with one primitive pair. The denominator verifier checked all 21 pairs formed by its seven denominators on twist 1729, alongside its other finite checks. These runs validate specific examples. An independent line-by-line proof audit and a rerun of the entire software collection are outside this review. [Prime-power verifier](../code/check_829_large_prime_factors.mjs) · [Denominator verifier](../code/check_estimate_b_breakthrough.mjs)

## Source inventory

<details>
<summary>Two focused reports</summary>

- [Coupling constraints for Estimate A](Coupling%20constraints%20for%20Estimate%20A.md)
- [Occupied denominators in Estimate B](Occupied%20denominators%20in%20Estimate%20B.md)

</details>

<details>
<summary>Five project reports</summary>

- [Counting sums of two cubes](Counting%20sums%20of%20two%20cubes.md)
- [Erdős 829 proof checklist](Erd%C5%91s%20829%20proof%20checklist.md)
- [Four independent points on cubic twists](Four%20independent%20points%20on%20cubic%20twists.md)
- [Four primitive sums of two positive cubes](Four%20primitive%20sums%20of%20two%20positive%20cubes.md)
- [Primitive representations by two cubes](Primitive%20representations%20by%20two%20cubes.md)

</details>

<details>
<summary>128 project research notes</summary>

- [A sieve for products of represented divisors](../notes/A%20sieve%20for%20products%20of%20represented%20divisors.md)
- [A single moment problem for all high representations](../notes/A%20single%20moment%20problem%20for%20all%20high%20representations.md)
- [adaptive-clearing](../notes/adaptive-clearing.md)
- [additive-structure](../notes/additive-structure.md)
- [adelic-denominator-completion](../notes/adelic-denominator-completion.md)
- [Adversarial audit and counterattack mockup for Estimate B](../notes/Adversarial%20audit%20and%20counterattack%20mockup%20for%20Estimate%20B.md)
- [aggregate-secants](../notes/aggregate-secants.md)
- [Algebraic sets of primitive directions](../notes/Algebraic%20sets%20of%20primitive%20directions.md)
- [angles of primitive represented multiples](../notes/angles%20of%20primitive%20represented%20multiples.md)
- [arithmetic](../notes/arithmetic.md)
- [auxiliary-larger-sieve](../notes/auxiliary-larger-sieve.md)
- [Beyond the binary rank barrier and controlling smooth cube sums](../notes/Beyond%20the%20binary%20rank%20barrier%20and%20controlling%20smooth%20cube%20sums.md)
- [Bounds within one mod-four trace class](../notes/Bounds%20within%20one%20mod-four%20trace%20class.md)
- [Canonical height levels and primitive denominator primes](../notes/Canonical%20height%20levels%20and%20primitive%20denominator%20primes.md)
- [Cassels–Tate constraints on primitive cube pairs](../notes/Cassels%E2%80%93Tate%20constraints%20on%20primitive%20cube%20pairs.md)
- [catalogue](../notes/catalogue.md)
- [clearing-and-index-gcd](../notes/clearing-and-index-gcd.md)
- [cm-denominator-nets](../notes/cm-denominator-nets.md)
- [Common CM annihilators and distinct heights](../notes/Common%20CM%20annihilators%20and%20distinct%20heights.md)
- [completing dense split cores](../notes/completing%20dense%20split%20cores.md)
- [consecutive-cubes-positive-maximum](../notes/consecutive-cubes-positive-maximum.md)
- [Counting heights by coincidences of three reductions](../notes/Counting%20heights%20by%20coincidences%20of%20three%20reductions.md)
- [Counting heights by early occurrences of prime powers](../notes/Counting%20heights%20by%20early%20occurrences%20of%20prime%20powers.md)
- [counting the four-pair parameters](../notes/counting%20the%20four-pair%20parameters.md)
- [covered-determinants](../notes/covered-determinants.md)
- [critical cusp and clustered cubic roots](../notes/critical%20cusp%20and%20clustered%20cubic%20roots.md)
- [Cross-disciplinary bounds on occupied divisors](../notes/Cross-disciplinary%20bounds%20on%20occupied%20divisors.md)
- [Cross-disciplinary bounds on primitive representations](../notes/Cross-disciplinary%20bounds%20on%20primitive%20representations.md)
- [Cross-disciplinary lcm bounds and multi-direction prime reuse](../notes/Cross-disciplinary%20lcm%20bounds%20and%20multi-direction%20prime%20reuse.md)
- [crt-lifts](../notes/crt-lifts.md)
- [Cube classes of the coordinate sums](../notes/Cube%20classes%20of%20the%20coordinate%20sums.md)
- [cube-free parts of the four-pair family](../notes/cube-free%20parts%20of%20the%20four-pair%20family.md)
- [cubic-genus-obstruction](../notes/cubic-genus-obstruction.md)
- [cubic-residue-matrix](../notes/cubic-residue-matrix.md)
- [denominator-squareclasses](../notes/denominator-squareclasses.md)
- [dense-prime-residue-rank](../notes/dense-prime-residue-rank.md)
- [Diffuse core mechanisms and k0 separation for Estimate B](../notes/Diffuse%20core%20mechanisms%20and%20k0%20separation%20for%20Estimate%20B.md)
- [Direct lcm bounds and prime reuse across directions](../notes/Direct%20lcm%20bounds%20and%20prime%20reuse%20across%20directions.md)
- [divisor-products](../notes/divisor-products.md)
- [Eisenstein product ideals and common determinant factors](../notes/Eisenstein%20product%20ideals%20and%20common%20determinant%20factors.md)
- [Eisenstein quadratic graph of a fixed fiber](../notes/Eisenstein%20quadratic%20graph%20of%20a%20fixed%20fiber.md)
- [Estimate A barriers, exact chord heights, and the hard-core reduction](../notes/Estimate%20A%20barriers,%20exact%20chord%20heights,%20and%20the%20hard-core%20reduction.md)
- [Estimate B mixed-scale closure, prime-support decoupling, and lattice-subgroup barriers](../notes/Estimate%20B%20mixed-scale%20closure,%20prime-support%20decoupling,%20and%20lattice-subgroup%20barriers.md)
- [Farey fractions and denominator tests](../notes/Farey%20fractions%20and%20denominator%20tests.md)
- [fermat-twists-and-denominators](../notes/fermat-twists-and-denominators.md)
- [Fixed ratios of individual cube summands](../notes/Fixed%20ratios%20of%20individual%20cube%20summands.md)
- [Four primitive points and their signed halves](../notes/Four%20primitive%20points%20and%20their%20signed%20halves.md)
- [Fourth powers in the factors of primitive cube sums](../notes/Fourth%20powers%20in%20the%20factors%20of%20primitive%20cube%20sums.md)
- [Frey curves on one cubic twist](../notes/Frey%20curves%20on%20one%20cubic%20twist.md)
- [full-fiber-energy](../notes/full-fiber-energy.md)
- [geometry](../notes/geometry.md)
- [growing character orders on one primitive fiber](../notes/growing%20character%20orders%20on%20one%20primitive%20fiber.md)
- [Hecke traces of primitive cube pairs](../notes/Hecke%20traces%20of%20primitive%20cube%20pairs.md)
- [height-root-spherical-code](../notes/height-root-spherical-code.md)
- [Heights above the local order cutoffs](../notes/Heights%20above%20the%20local%20order%20cutoffs.md)
- [heights-and-units](../notes/heights-and-units.md)
- [high-rank](../notes/high-rank.md)
- [Higher division and occupied ramified ideal classes](../notes/Higher%20division%20and%20occupied%20ramified%20ideal%20classes.md)
- [Higher-rank primitive primes under specialization](../notes/Higher-rank%20primitive%20primes%20under%20specialization.md)
- [How many prime powers distinguish a higher-rank point](../notes/How%20many%20prime%20powers%20distinguish%20a%20higher-rank%20point.md)
- [Inert torsion and distinct heights at one multiplier](../notes/Inert%20torsion%20and%20distinct%20heights%20at%20one%20multiplier.md)
- [Inert-free split counting, extreme-arc Roth bounds, and external chord closure for Estimate B](../notes/Inert-free%20split%20counting,%20extreme-arc%20Roth%20bounds,%20and%20external%20chord%20closure%20for%20Estimate%20B.md)
- [Joint inert-split weights, extended Runge exclusion, and affine-hyperplane rank bounds](../notes/Joint%20inert-split%20weights,%20extended%20Runge%20exclusion,%20and%20affine-hyperplane%20rank%20bounds.md)
- [joint quadratic and cubic filters](../notes/joint%20quadratic%20and%20cubic%20filters.md)
- [Joint reduction indices in the diffuse denominator range](../notes/Joint%20reduction%20indices%20in%20the%20diffuse%20denominator%20range.md)
- [Large prime factors in primitive cube sums](../notes/Large%20prime%20factors%20in%20primitive%20cube%20sums.md)
- [large-common-prime](../notes/large-common-prime.md)
- [local-elliptic-obstruction](../notes/local-elliptic-obstruction.md)
- [Mason-Stothers Runge closure and multi-scale cluster exclusion](../notes/Mason-Stothers%20Runge%20closure%20and%20multi-scale%20cluster%20exclusion.md)
- [mixed-denominators](../notes/mixed-denominators.md)
- [mixed-multiplier-density](../notes/mixed-multiplier-density.md)
- [moments](../notes/moments.md)
- [moving-exceptional-sets](../notes/moving-exceptional-sets.md)
- [Multiplication tables and a single denominator test](../notes/Multiplication%20tables%20and%20a%20single%20denominator%20test.md)
- [Multiplicity of one primitive chord sum](../notes/Multiplicity%20of%20one%20primitive%20chord%20sum.md)
- [neutral-thue-mahler](../notes/neutral-thue-mahler.md)
- [Ninth-order ideal classes and primitive sums of two cubes](../notes/Ninth-order%20ideal%20classes%20and%20primitive%20sums%20of%20two%20cubes.md)
- [Non-local arithmetic control and full closure of Estimate B](../notes/Non-local%20arithmetic%20control%20and%20full%20closure%20of%20Estimate%20B.md)
- [Occupied denominators in growing rank](../notes/Occupied%20denominators%20in%20growing%20rank.md)
- [Occupied quadratic characters on square-free cube sums](../notes/Occupied%20quadratic%20characters%20on%20square-free%20cube%20sums.md)
- [pair-proximity-and-division](../notes/pair-proximity-and-division.md)
- [pairwise-denominator-threshold](../notes/pairwise-denominator-threshold.md)
- [parity cubes and primitive sums](../notes/parity%20cubes%20and%20primitive%20sums.md)
- [polynomial-denominators](../notes/polynomial-denominators.md)
- [Prescribed ratios of primitive coordinate sums](../notes/Prescribed%20ratios%20of%20primitive%20coordinate%20sums.md)
- [prime divisors and multiplicative rank of the summands](../notes/prime%20divisors%20and%20multiplicative%20rank%20of%20the%20summands.md)
- [Prime switches between two occupied divisor masks](../notes/Prime%20switches%20between%20two%20occupied%20divisor%20masks.md)
- [prime-factor-congruences](../notes/prime-factor-congruences.md)
- [Primes first occurring on several rational lines](../notes/Primes%20first%20occurring%20on%20several%20rational%20lines.md)
- [primitive moments and spherical projection](../notes/primitive%20moments%20and%20spherical%20projection.md)
- [primitive pairs and the height regulator](../notes/primitive%20pairs%20and%20the%20height%20regulator.md)
- [primitive square classes and sextic determinants](../notes/primitive%20square%20classes%20and%20sextic%20determinants.md)
- [primitive-meridians-and-units](../notes/primitive-meridians-and-units.md)
- [Products of denominators at one integer](../notes/Products%20of%20denominators%20at%20one%20integer.md)
- [Prym two-descent for the coordinate sums](../notes/Prym%20two-descent%20for%20the%20coordinate%20sums.md)
- [pure-cubic](../notes/pure-cubic.md)
- [Ramified primes in the pure cubic descent](../notes/Ramified%20primes%20in%20the%20pure%20cubic%20descent.md)
- [ramified-first-positive-multiplier](../notes/ramified-first-positive-multiplier.md)
- [rank and prime factors of large fibers](../notes/rank%20and%20prime%20factors%20of%20large%20fibers.md)
- [rank-one-constant-certificate](../notes/rank-one-constant-certificate.md)
- [rank-one-extremal-constant](../notes/rank-one-extremal-constant.md)
- [Rank-two projections and division indices of primitive pairs](../notes/Rank-two%20projections%20and%20division%20indices%20of%20primitive%20pairs.md)
- [Real periods and distinct heights](../notes/Real%20periods%20and%20distinct%20heights.md)
- [represented-large-selmer](../notes/represented-large-selmer.md)
- [Residual diffuse core refinements and obstruction analysis for Estimate B](../notes/Residual%20diffuse%20core%20refinements%20and%20obstruction%20analysis%20for%20Estimate%20B.md)
- [Resolution of the birational and Vojta boundary for Estimate B](../notes/Resolution%20of%20the%20birational%20and%20Vojta%20boundary%20for%20Estimate%20B.md)
- [Runge exclusion for clustered prime powers](../notes/Runge%20exclusion%20for%20clustered%20prime%20powers.md)
- [Saturation of the quartic elliptic points](../notes/Saturation%20of%20the%20quartic%20elliptic%20points.md)
- [secants](../notes/secants.md)
- [Separating primitive points by their multiple denominators](../notes/Separating%20primitive%20points%20by%20their%20multiple%20denominators.md)
- [Separation of the coordinate sums](../notes/Separation%20of%20the%20coordinate%20sums.md)
- [Sidon-quotient rank bounds and hyperelliptic Young-lattice Runge exclusion](../notes/Sidon-quotient%20rank%20bounds%20and%20hyperelliptic%20Young-lattice%20Runge%20exclusion.md)
- [sieving translates of divisor sums](../notes/sieving%20translates%20of%20divisor%20sums.md)
- [Simultaneous and private chord primes](../notes/Simultaneous%20and%20private%20chord%20primes.md)
- [specialized-section-saturation](../notes/specialized-section-saturation.md)
- [Split primes forced by a whole primitive fiber](../notes/Split%20primes%20forced%20by%20a%20whole%20primitive%20fiber.md)
- [Split primes of the multiplier and division by three](../notes/Split%20primes%20of%20the%20multiplier%20and%20division%20by%20three.md)
- [Square-free four-section specializations](../notes/Square-free%20four-section%20specializations.md)
- [squarefree-rank-three-specializations](../notes/squarefree-rank-three-specializations.md)
- [subgroup-incidence-endpoint](../notes/subgroup-incidence-endpoint.md)
- [Tame critical values and clustered cube multipliers](../notes/Tame%20critical%20values%20and%20clustered%20cube%20multipliers.md)
- [Tangent frames and congruence groups of primitive pairs](../notes/Tangent%20frames%20and%20congruence%20groups%20of%20primitive%20pairs.md)
- [ternary projections for primitive cube pairs](../notes/ternary%20projections%20for%20primitive%20cube%20pairs.md)
- [The size of primes new on a rational line](../notes/The%20size%20of%20primes%20new%20on%20a%20rational%20line.md)
- [Three split primes and the cyclic square system](../notes/Three%20split%20primes%20and%20the%20cyclic%20square%20system.md)
- [triples-and-divisor-products](../notes/triples-and-divisor-products.md)
- [weighted-ternary-code](../notes/weighted-ternary-code.md)
- [Which shorter points can cover a denominator](../notes/Which%20shorter%20points%20can%20cover%20a%20denominator.md)

</details>

<details>
<summary>15 notes on Estimate A</summary>

- [A genus-two rank condition on pairs of Eisenstein words](../research_notes/Coupling%20constraints%20for%20Estimate%20A/A%20genus-two%20rank%20condition%20on%20pairs%20of%20Eisenstein%20words.md)
- [Binary chords and ratios of divisor sums](../research_notes/Coupling%20constraints%20for%20Estimate%20A/Binary%20chords%20and%20ratios%20of%20divisor%20sums.md)
- [Binary differences and Eisenstein rotations](../research_notes/Coupling%20constraints%20for%20Estimate%20A/Binary%20differences%20and%20Eisenstein%20rotations.md)
- [Effective variation of the higher rows](../research_notes/Coupling%20constraints%20for%20Estimate%20A/Effective%20variation%20of%20the%20higher%20rows.md)
- [Four-cycles and the distribution of prime digits](../research_notes/Coupling%20constraints%20for%20Estimate%20A/Four-cycles%20and%20the%20distribution%20of%20prime%20digits.md)
- [geometry](../research_notes/Coupling%20constraints%20for%20Estimate%20A/geometry.md)
- [global](../research_notes/Coupling%20constraints%20for%20Estimate%20A/global.md)
- [Lifting the spherical Gram matrix at three](../research_notes/Coupling%20constraints%20for%20Estimate%20A/Lifting%20the%20spherical%20Gram%20matrix%20at%20three.md)
- [Ninth powers of the Eisenstein factors](../research_notes/Coupling%20constraints%20for%20Estimate%20A/Ninth%20powers%20of%20the%20Eisenstein%20factors.md)
- [Orthogonal sign vectors from prime digits](../research_notes/Coupling%20constraints%20for%20Estimate%20A/Orthogonal%20sign%20vectors%20from%20prime%20digits.md)
- [Parity at equal core digits](../research_notes/Coupling%20constraints%20for%20Estimate%20A/Parity%20at%20equal%20core%20digits.md)
- [Recovering both endpoints from factor ratios](../research_notes/Coupling%20constraints%20for%20Estimate%20A/Recovering%20both%20endpoints%20from%20factor%20ratios.md)
- [residues](../research_notes/Coupling%20constraints%20for%20Estimate%20A/residues.md)
- [Spherical collisions after rational division](../research_notes/Coupling%20constraints%20for%20Estimate%20A/Spherical%20collisions%20after%20rational%20division.md)
- [The second elliptic quotient and its common binary class](../research_notes/Coupling%20constraints%20for%20Estimate%20A/The%20second%20elliptic%20quotient%20and%20its%20common%20binary%20class.md)

</details>

<details>
<summary>22 notes on Estimate B</summary>

- [A positive point carrying a multiplier](../research_notes/Occupied%20denominators%20in%20Estimate%20B/A%20positive%20point%20carrying%20a%20multiplier.md)
- [A product measure test for prime roots and divisor masks](../research_notes/Occupied%20denominators%20in%20Estimate%20B/A%20product%20measure%20test%20for%20prime%20roots%20and%20divisor%20masks.md)
- [Common divisors and separated valuation patterns](../research_notes/Occupied%20denominators%20in%20Estimate%20B/Common%20divisors%20and%20separated%20valuation%20patterns.md)
- [Counting across quadratic fields with fixed cubic digits](../research_notes/Occupied%20denominators%20in%20Estimate%20B/Counting%20across%20quadratic%20fields%20with%20fixed%20cubic%20digits.md)
- [Counting simultaneous denominator depths](../research_notes/Occupied%20denominators%20in%20Estimate%20B/Counting%20simultaneous%20denominator%20depths.md)
- [Counting with shared reduction kernels](../research_notes/Occupied%20denominators%20in%20Estimate%20B/Counting%20with%20shared%20reduction%20kernels.md)
- [Cross ratios of occupied denominators](../research_notes/Occupied%20denominators%20in%20Estimate%20B/Cross%20ratios%20of%20occupied%20denominators.md)
- [Cubic lifts and concentrated denominator primes](../research_notes/Occupied%20denominators%20in%20Estimate%20B/Cubic%20lifts%20and%20concentrated%20denominator%20primes.md)
- [Denominator intersections](../research_notes/Occupied%20denominators%20in%20Estimate%20B/Denominator%20intersections.md)
- [Denominator moments](../research_notes/Occupied%20denominators%20in%20Estimate%20B/Denominator%20moments.md)
- [Distinct witnesses with independent cutoffs](../research_notes/Occupied%20denominators%20in%20Estimate%20B/Distinct%20witnesses%20with%20independent%20cutoffs.md)
- [Divisibility patterns and their cost](../research_notes/Occupied%20denominators%20in%20Estimate%20B/Divisibility%20patterns%20and%20their%20cost.md)
- [Dual distances and positive denominator lifts](../research_notes/Occupied%20denominators%20in%20Estimate%20B/Dual%20distances%20and%20positive%20denominator%20lifts.md)
- [Finite reduction profiles on rational lines](../research_notes/Occupied%20denominators%20in%20Estimate%20B/Finite%20reduction%20profiles%20on%20rational%20lines.md)
- [Four relative Eisenstein directions across all twists](../research_notes/Occupied%20denominators%20in%20Estimate%20B/Four%20relative%20Eisenstein%20directions%20across%20all%20twists.md)
- [Heights and denominator masks](../research_notes/Occupied%20denominators%20in%20Estimate%20B/Heights%20and%20denominator%20masks.md)
- [Incidences of Eisenstein factor and denominator ratios](../research_notes/Occupied%20denominators%20in%20Estimate%20B/Incidences%20of%20Eisenstein%20factor%20and%20denominator%20ratios.md)
- [Modular descent](../research_notes/Occupied%20denominators%20in%20Estimate%20B/Modular%20descent.md)
- [Real quadratic fields from the norm factor](../research_notes/Occupied%20denominators%20in%20Estimate%20B/Real%20quadratic%20fields%20from%20the%20norm%20factor.md)
- [Recovering exponents from split core primes of any letter](../research_notes/Occupied%20denominators%20in%20Estimate%20B/Recovering%20exponents%20from%20split%20core%20primes%20of%20any%20letter.md)
- [Recovering signed exponents at neutral primes](../research_notes/Occupied%20denominators%20in%20Estimate%20B/Recovering%20signed%20exponents%20at%20neutral%20primes.md)
- [Transporting shared prime powers through division](../research_notes/Occupied%20denominators%20in%20Estimate%20B/Transporting%20shared%20prime%20powers%20through%20division.md)

</details>

<details>
<summary>57 programs and verification scripts</summary>

- [check_829_cm_annihilator.py](../code/check_829_cm_annihilator.py)
- [check_829_code.mjs](../code/check_829_code.mjs)
- [check_829_colored_slice.py](../code/check_829_colored_slice.py)
- [check_829_concurrent_chords.mjs](../code/check_829_concurrent_chords.mjs)
- [check_829_cube_classes.gp](../code/check_829_cube_classes.gp)
- [check_829_cubic_genus_occupation.gp](../code/check_829_cubic_genus_occupation.gp)
- [check_829_cubic_residues.mjs](../code/check_829_cubic_residues.mjs)
- [check_829_degree_nine_genus.gp](../code/check_829_degree_nine_genus.gp)
- [check_829_denominator_subgroups.py](../code/check_829_denominator_subgroups.py)
- [check_829_determinant.mjs](../code/check_829_determinant.mjs)
- [check_829_divisor_distances.gp](../code/check_829_divisor_distances.gp)
- [check_829_extensions.mjs](../code/check_829_extensions.mjs)
- [check_829_four_section_lattice.gp](../code/check_829_four_section_lattice.gp)
- [check_829_four_sections.mjs](../code/check_829_four_sections.mjs)
- [check_829_height_levels.py](../code/check_829_height_levels.py)
- [check_829_higher_cubic_kummer.gp](../code/check_829_higher_cubic_kummer.gp)
- [check_829_individual_ratios.gp](../code/check_829_individual_ratios.gp)
- [check_829_joint_cap.py](../code/check_829_joint_cap.py)
- [check_829_large_prime_factors.mjs](../code/check_829_large_prime_factors.mjs)
- [check_829_multiple_denominator_separation.gp](../code/check_829_multiple_denominator_separation.gp)
- [check_829_polynomial_arc.mjs](../code/check_829_polynomial_arc.mjs)
- [check_829_prime_congruences.mjs](../code/check_829_prime_congruences.mjs)
- [check_829_prime_switches.mjs](../code/check_829_prime_switches.mjs)
- [check_829_primitive_heights.mjs](../code/check_829_primitive_heights.mjs)
- [check_829_private_chord_primes.gp](../code/check_829_private_chord_primes.gp)
- [check_829_product_ideals.mjs](../code/check_829_product_ideals.mjs)
- [check_829_prym_two_descent.gp](../code/check_829_prym_two_descent.gp)
- [check_829_quartic_saturation.gp](../code/check_829_quartic_saturation.gp)
- [check_829_quartic_twists.gp](../code/check_829_quartic_twists.gp)
- [check_829_rank_one_constant.mjs](../code/check_829_rank_one_constant.mjs)
- [check_829_rank_two_prime_minima.py](../code/check_829_rank_two_prime_minima.py)
- [check_829_smooth_neutral_patterns.gp](../code/check_829_smooth_neutral_patterns.gp)
- [check_829_split_chord_primes.gp](../code/check_829_split_chord_primes.gp)
- [check_829_split_multiplier.py](../code/check_829_split_multiplier.py)
- [check_829_split_support_lp.py](../code/check_829_split_support_lp.py)
- [check_829_square_root_gap.gp](../code/check_829_square_root_gap.gp)
- [check_829_sum_ratio_patterns.gp](../code/check_829_sum_ratio_patterns.gp)
- [check_829_tame_runge.py](../code/check_829_tame_runge.py)
- [check_829_tangent_frames.mjs](../code/check_829_tangent_frames.mjs)
- [check_829_three_split_primes.mjs](../code/check_829_three_split_primes.mjs)
- [check_829_translated_heights.py](../code/check_829_translated_heights.py)
- [check_829.mjs](../code/check_829.mjs)
- [check_binary_barrier_and_smooth_q1.mjs](../code/check_binary_barrier_and_smooth_q1.mjs)
- [check_birational_vojta_boundary.mjs](../code/check_birational_vojta_boundary.mjs)
- [check_breakthroughs.mjs](../code/check_breakthroughs.mjs)
- [check_diffuse_core_k0_separation.mjs](../code/check_diffuse_core_k0_separation.mjs)
- [check_diffuse_joint_indices.mjs](../code/check_diffuse_joint_indices.mjs)
- [check_direct_lcm_reuse.mjs](../code/check_direct_lcm_reuse.mjs)
- [check_estimate_a_barriers.mjs](../code/check_estimate_a_barriers.mjs)
- [check_estimate_b_breakthrough.mjs](../code/check_estimate_b_breakthrough.mjs)
- [check_estimate_b_closure_refinements.mjs](../code/check_estimate_b_closure_refinements.mjs)
- [check_final_estimate_b_breakthroughs.mjs](../code/check_final_estimate_b_breakthroughs.mjs)
- [check_multiscale_runge.mjs](../code/check_multiscale_runge.mjs)
- [check_nonlocal_estimate_b_closure.mjs](../code/check_nonlocal_estimate_b_closure.mjs)
- [check_occupied_divisors_breakthroughs.mjs](../code/check_occupied_divisors_breakthroughs.mjs)
- [check_prime_reuse_lcm_breakthroughs.mjs](../code/check_prime_reuse_lcm_breakthroughs.mjs)
- [check_primitive_representations_breakthroughs.mjs](../code/check_primitive_representations_breakthroughs.mjs)

</details>
