# Number-theory archive audit

Audit date: 14–15 November 2026. This is an internal research record, not a claim to have solved a conjecture.

## Scope and conclusion

The read-only archive export contains 999 works. There are 245 works whose primary subject is `math.NT`, and 305 if cross-listings in `math.NT` are included. I screened the complete title list, searched the full abstracts for the live catalogue's number-theory themes, and closely examined the promising abstract matches below. I did **not** independently check all 305 proofs. The current 330-entry catalogue, rather than the older 307-entry snapshot, supplied the target list and statuses.

No new complete proof or counterexample of a still-open listed number-theory problem was obtained. The most striking apparent transfers depend on an extraordinary claimed universal zero-free half-plane. I opened a full proof reproduction and located its real analytic bottleneck; I have not verified it. The distinction between an abstract's assertion and a usable established input matters throughout this audit.

Local inputs: `hexagon-all-works.json`, `live-catalog.json`. An exhaustive index of the 305 number-theory titles is appended below.

## Closest exact matches and the missing implication

| Live target | Hexagon framework | What it would provide, and why it does not close the target here |
|---|---|---|
| [Artin primitive roots, part i](https://conjectures.io/problems/artinprimitiverootsconjecture-artin-primitive-roots-parts-i) | [2610.00228](https://hexagonmath.org/abs/2610.00228v1), [2611.00341](https://hexagonmath.org/abs/2611.00341v1) | The abstracts claim positive **lower** relative density. The pinned target asks existence of a positive asymptotic relative density. A positive liminf does not imply a limit. These are also prior claimed results, not a new proof by us. |
| [985, a prime primitive root below each odd prime](https://conjectures.io/problems/erdos985-erdos-985) | [2611.00421](https://hexagonmath.org/abs/2611.00421v1), [2610.00256v3](https://hexagonmath.org/abs/2610.00256v3) | A valid universal fixed zero-free half-plane would yield an eventual result through prime-character sums. The core zero-free input remains unaudited; the argument also has to cover every prime below an effective threshold. No threshold and complete finite verification were supplied. The actual pinned type explicitly excludes p=2, so that is not a counterexample. |
| [Idoneal completeness](https://conjectures.io/problems/idoneal-idoneal-numbers-completeness) | [2610.00178](https://hexagonmath.org/abs/2610.00178v1), Theorem 19.5 | The paper already claims the full conclusion using its QRH input and imported finite classification. Even if correct, repeating this would be an existing claimed resolution, not the requested new breakthrough. The analytic foundation has not been independently verified here. |
| [975, divisor averages on irreducible polynomials](https://conjectures.io/problems/erdos975-erdos-975) | [2610.00351](https://hexagonmath.org/abs/2610.00351v1), [2610.00352](https://hexagonmath.org/abs/2610.00352v1) | Those works construct or perturb freely chosen multiplicative functions while preserving polynomial traces. The target is about the fixed divisor function, so this freedom does not transfer. The pinned type requires nonzero degree, ruling out the tempting constant-polynomial loophole. No all-degree divisor-asymptotic framework was found. |
| [68, sum 1/(n!−1)](https://conjectures.io/problems/erdos68-erdos-68), [264(ii), factorial irrationality sequence](https://conjectures.io/problems/erdos264-erdos-264-parts-ii) | [2611.00428](https://hexagonmath.org/abs/2611.00428v1), [2611.00432](https://hexagonmath.org/abs/2611.00432v1), [2610.00187](https://hexagonmath.org/abs/2610.00187v1) | The weighted reciprocal criterion requires doubly exponential growth on its input sequence, whereas log(n!) grows only as n log n. The chi/Ti and Catalan constructions concern different denominators and do not imply factorial-series irrationality. |
| [1049, rational-parameter Lambert series](https://conjectures.io/problems/erdos1049-erdos-1049) | Same irrationality cluster; [2610.00401](https://hexagonmath.org/abs/2610.00401v1) | Dilogarithm/trigamma arithmetic linear forms do not automatically give linear forms for this divisor-coefficient Lambert series. No exact matching approximation construction was found. |
| [124, completeness of unions of powers](https://conjectures.io/problems/erdos124-erdos124-ne-zero) | [2610.00664](https://hexagonmath.org/abs/2610.00664v1), digital-net and related additive mechanisms | Quasi-uniform distribution is weaker than exact eventual subset-sum completeness. The best directly relevant published results located in the earlier targeted round require a partition into several sufficiently dense groups. The one-group/equality case remains. See the detailed separate notes. |
| [295, unbounded Egyptian-fraction excess](https://conjectures.io/problems/erdos295-erdos-295) | [2610.00407](https://hexagonmath.org/abs/2610.00407v1), Bloom–van Doorn rational decomposition | Gives an upper estimate near the harmonic interval; the problem asks a diverging lower-order **lower** bound. Prime-denominator cancellation forces huge outliers under bounded excess, but there is no valid uniform upper bound on their heights. See `erdos295_attack.md`. |
| [366, 2-full n and 3-full n+1](https://conjectures.io/problems/erdos366-erdos-366) | [2610.00652](https://hexagonmath.org/abs/2610.00652v1), [2610.00569](https://hexagonmath.org/abs/2610.00569v1), Diophantine parametrization | The actual Pell search found no witness. Polynomial identities with the requisite root multiplicities face Mason–Stothers; that is not an obstruction to individual integers. See the checked factors and search bounds in `erdos366_attack.md`. |
| [376, central binomial coefficient coprime to 105](https://conjectures.io/problems/erdos376-erdos-376), [1072](https://conjectures.io/problems/erdos1072-erdos-1072-parts-i) | [2611.00310](https://hexagonmath.org/abs/2611.00310v1), factorial joint distributions | Uniformity concerns a **fixed finite collection** of primes, fixed valuation congruences, and fixed prime powers. It does not imply simultaneous zero carries at every digit, or factorial residues at a prime modulus that itself tends to infinity. |
| [400(i), mean of maximal factorial slack](https://conjectures.io/problems/erdos400-erdos-400-parts-i) | Same factorial distribution work | The target maximizes over partitions and imposes exact divisibility at all relevant primes. Fixed-prime residue equidistribution does not identify its extremal average constant or an asymptotic. |
| [467, two disjoint prime covers](https://conjectures.io/problems/erdos467-erdos-467), [7, odd distinct covering systems](https://conjectures.io/problems/erdos7-erdos-7) | [2610.00660](https://hexagonmath.org/abs/2610.00660v1), [2610.00349](https://hexagonmath.org/abs/2610.00349v1), [2610.00358](https://hexagonmath.org/abs/2610.00358v1) | Exact finite Jacobsthal computations and cover-graph spectral estimates are useful search tools but neither construct an odd distinct covering system nor establish the two-colour prime-cover theorem for all sufficiently large x. |
| [32, prime additive complement o(log² N)](https://conjectures.io/problems/erdos32-erdos-32) | QRH and prime-distribution cluster | A fixed power saving for one-variable prime sums does not supply the shifted-prime overlap/covering estimate needed to save a factor tending to infinity over the classical logarithmic-square construction. I found no rigorous bridge; a short-interval prime theorem alone gives much larger complements. |

## QRH: actual proof dependency, rather than an abstract-level assumption

The strongest metadata assertion is [2611.00421](https://hexagonmath.org/abs/2611.00421v1): a universal zero-free half-plane with boundary about 0.8733458561 for unitary Hecke L-functions. Its predecessors include [2611.00082](https://hexagonmath.org/abs/2611.00082v1), [2611.00334](https://hexagonmath.org/abs/2611.00334v1), and [2610.00216](https://hexagonmath.org/abs/2610.00216v1). Treating any of these as an established theorem would silently assume the principal new analytic achievement being advertised.

I read the relevant proof structure in the accessible [51-page reproduction, 2610.00256v3](https://hexagonmath.org/pdf/2610.00256v3). Appendix B claims the weaker boundary 11/12 over the Eisenstein field. Its core is Proposition B.2, a twisted Möbius mean-square estimate. The proof uses Proposition B.9, bounding a cube-completed cubic-Gauss-sum family, and Proposition B.11, a two-Poisson transfer. Cube inversion and a scale contraction give the finite induction in B.8. The difficult asserted conversion from sextic twists to a quadratic large sieve is in B.10–B.12; the transfer is expanded in B.13–B.14. These are substantive analytic claims, not consequences of conventional zero-free regions.

Audit outcome: the reduction from the mean square to a zero-free half-plane has been inspected, but those central transformation and uniform-transfer estimates have **not** been independently verified. No definite mathematical contradiction in them was established during this limited pass. This is an unverified dependency, not a refutation. In particular, it is inappropriate to state that #985 or another catalogue problem has been solved by substituting the abstract's exponent.

The displayed mean-square constants permit dependence on the fixed Hecke character and its bad-prime set. This does not by itself disprove the qualitative all-character zero-free statement: applying the fixed-character argument separately would suffice if valid. It also does not directly furnish a numerical threshold for #985. A proved universal zero-free region can, in principle, be combined with standard explicit-formula estimates to recover conductor-uniform prime-character bounds; those estimates and their constants would have to be supplied before claiming an effective all-prime result.

For #985, the primitive-root character expansion introduces a factor of roughly 2 raised to the number of distinct prime factors of p−1. Even a bound of shape x^θ times powers of log(xp) gives an eventual result only after this error is dominated. An assertion of eventual truth must not be substituted for the pinned quantifier “every odd prime.” Existing finite computations can help only after their range actually overlaps a rigorously proved analytic threshold.

## Other screened clusters and rejected overextensions

- **Mersenne and sparse divisors:** [2611.00366](https://hexagonmath.org/abs/2611.00366v1) supplies a doubling reduction but explicitly leaves the relevant ratio tending to infinity unsettled. It does not prove infinitely many Mersenne primes or the Catalan–Mersenne conjecture.
- **Prime gaps and representations:** [2611.00415](https://hexagonmath.org/abs/2611.00415v1) concerns a prime plus an almost-prime; [2611.00072](https://hexagonmath.org/abs/2611.00072v1) improves an exponent in distribution/bounded-gap machinery; [2610.00018](https://hexagonmath.org/abs/2610.00018v1) concerns Linnik's constant. None gives Goldbach, Lemoine, or prescribed exact recurring gaps.
- **Lehmer and odd perfect numbers:** [2610.00454](https://hexagonmath.org/abs/2610.00454v1) and [2611.00332](https://hexagonmath.org/abs/2611.00332v1) provide exclusions/bounds, not complete nonexistence.
- **abc cluster:** [2611.00330](https://hexagonmath.org/abs/2611.00330v1), [2610.00630](https://hexagonmath.org/abs/2610.00630v1), [2610.00651](https://hexagonmath.org/abs/2610.00651v1), and [2610.00646](https://hexagonmath.org/abs/2610.00646v1) contain explicit conditional inputs, weaker exponents, or obstruction/gap analyses. Their own limitations prevent using them as full abc.
- **Digit dynamics:** [2610.00414](https://hexagonmath.org/abs/2610.00414v1), [2611.00108](https://hexagonmath.org/abs/2611.00108v1), [2610.00217](https://hexagonmath.org/abs/2610.00217v1), and [2610.00664](https://hexagonmath.org/abs/2610.00664v1) address specific complexity, conjugacy, or distribution questions. They do not prove arbitrary simultaneous base-digit restrictions or exact subset-sum completeness.
- **Fixed computational ranges:** [2610.00360](https://hexagonmath.org/abs/2610.00360v1) and [2610.00361](https://hexagonmath.org/abs/2610.00361v1) classify power-residue runs in a finite range and study their arithmetic; universal extensions require extra work. [2610.00531](https://hexagonmath.org/abs/2610.00531v1) resolves a finite list of unrelated small Diophantine equations.
- **Other famous assertions:** [2610.00137](https://hexagonmath.org/abs/2610.00137v1) advertises nonexistence of perfect cuboids, but no matching cuboid challenge occurs in the live catalogue. [2610.00281](https://hexagonmath.org/abs/2610.00281v1) is only an almost-all Markoff uniqueness assertion. [2610.00186](https://hexagonmath.org/abs/2610.00186v1) concerns a real-quadratic Stark setting, much narrower than the full rank-one abelian Stark target.
- **Bounds that do not imply exact classifications:** [2611.00106](https://hexagonmath.org/abs/2611.00106v1) bounds Singmaster-type representation counts, not the requested exact multiplicity statements. [2610.00588](https://hexagonmath.org/abs/2610.00588v1) improves a Pierce-length power bound, not a polylogarithmic bound.

## Related completed attacks

The earlier catalogue record is `../Hexagon conjecture solution search/conjecture_candidates.md`. It contains the direct #124 literature check and a rigorous counterexample to the proposed general shortcut “bounded subset-sum gaps + tail gcd one + diverging Brown slack imply completeness.” That shortcut is false even though it does not refute #124 itself.

The actual #366 Pell enumeration, residual factor verification, and Mason–Stothers obstruction are in `erdos366_attack.md`. The #295 harmonic-interval stability calculation and its height obstruction are in `erdos295_attack.md`. All three remain unsuccessful attacks on the full target, rather than partial results presented as solutions.

## Complete screened title index

The index below identifies the full 305-work search domain. Inclusion records screening, not independent validation of the paper's assertions.

- [2611.00432](https://hexagonmath.org/abs/2611.00432v1) — Irrationality of $\chi_2(1/q)$, $\mathrm{Ti}_2(1/q)$ and $\chi_2(2/q)$
- [2611.00431](https://hexagonmath.org/abs/2611.00431v1) — Regularity criteria and an effective bound for irregular extensions of Euler triples
- [2611.00293](https://hexagonmath.org/abs/2611.00293v1) — An Upper Bound Exponent of 0.9999873 for Square-Difference-Free Sets
- [2611.00262](https://hexagonmath.org/abs/2611.00262v1) — The central charge of an arithmetic system: a seven-world framework
- [2611.00428](https://hexagonmath.org/abs/2611.00428v1) — A √3 growth criterion for weighted reciprocal series
- [2611.00423](https://hexagonmath.org/abs/2611.00423v1) — Landau's problems through ratios of $L$-functions
- [2611.00421](https://hexagonmath.org/abs/2611.00421v1) — Joint marked moments and optimized zero-free half-planes for unitary Hecke L-functions
- [2611.00419](https://hexagonmath.org/abs/2611.00419v1) — Bounded Presentations and Normalization in Arithmetic Reconstruction
- [2611.00415](https://hexagonmath.org/abs/2611.00415v1) — Every even integer greater than 2 is a prime plus a product of at most 18 primes
- [2611.00410](https://hexagonmath.org/abs/2611.00410v1) — Verification of the Markov Uniqueness Conjecture for the First One Trillion Markov Values: Meridians on the Markov Surface and Farey Addresses
- [2611.00349](https://hexagonmath.org/abs/2611.00349v1) — Cross-Energy of Dirichlet Partial Sums. Part 33: Optimised mollifiers and the bound $\Lambda\le0.174$ for the de Bruijn--Newman constant
- [2611.00402](https://hexagonmath.org/abs/2611.00402v1) — Automorphic realization of Langlands parameters for split groups over global function fields, III. Classical groups
- [2611.00399](https://hexagonmath.org/abs/2611.00399v1) — Automorphic realization of Langlands parameters for split groups over global function fields, II. The geometric construction
- [2611.00398](https://hexagonmath.org/abs/2611.00398v1) — Automorphic realization of Langlands parameters for split groups over global function fields, I. Arithmetic foundations and the main theorems
- [2611.00395](https://hexagonmath.org/abs/2611.00395v1) — Certified lower bounds for the first and the signed third autocorrelation constants
- [2611.00390](https://hexagonmath.org/abs/2611.00390v1) — The 24-cell conjecture in the all-contact case and near D4
- [2611.00370](https://hexagonmath.org/abs/2611.00370v1) — Euler's 1747 conjecture on sums of integers with restricted prime factors
- [2611.00366](https://hexagonmath.org/abs/2611.00366v1) — Divisors of Mersenne numbers under doubling
- [2611.00330](https://hexagonmath.org/abs/2611.00330v1) — Explicit Weak abc Inequalities and the Discrete Obstruction to Full abc in the DIC Framework
- [2611.00361](https://hexagonmath.org/abs/2611.00361v1) — A unimodular continued fraction for cubic irrationals
- [2611.00360](https://hexagonmath.org/abs/2611.00360v1) — A congruence obstruction to Ibn al-Khawwām’s eleventh problem
- [2611.00357](https://hexagonmath.org/abs/2611.00357v1) — A Fibonacci Analogue of the Fifteen Theorem
- [2611.00351](https://hexagonmath.org/abs/2611.00351v1) — Cross-Energy of Dirichlet Partial Sums. Part 38: The energy of the Chebyshev race: an explicit unconditional floor for the prime race between the lanes $6k\pm1$
- [2611.00350](https://hexagonmath.org/abs/2611.00350v1) — Cross-Energy of Dirichlet Partial Sums. Part 37: The $6k\pm1$ race: sieve structure, Chebyshev's bias and a GRH-equivalent inequality
- [2611.00348](https://hexagonmath.org/abs/2611.00348v1) — Cross-Energy of Dirichlet Partial Sums. Part 16: How many positive directions does the Archimedean place have? A counting law with a boundary phase
- [2611.00347](https://hexagonmath.org/abs/2611.00347v1) — Cross-Energy of Dirichlet Partial Sums. Part 10: The Caceres Prime Function. A square-root damped prime weight, its exact Prime Zeta structure, and a dual spectrum of the Riemann zeros
- [2611.00346](https://hexagonmath.org/abs/2611.00346v1) — At least one of β(4), β(6), …, β(32) is irrational
- [2611.00345](https://hexagonmath.org/abs/2611.00345v1) — Some positivity properties of Riemann $\Xi$ under smoothing
- [2611.00341](https://hexagonmath.org/abs/2611.00341v1) — An Unconditional  Artin-Matthews Theorem For Simultaneous Primitive Roots
- [2611.00339](https://hexagonmath.org/abs/2611.00339v1) — An effective André–Oort theorem for Shimura varieties
- [2611.00337](https://hexagonmath.org/abs/2611.00337v1) — The classic enumeration of genera of even definite lattices
- [2611.00336](https://hexagonmath.org/abs/2611.00336v1) — Irrational even beta values from powered hypergeometric kernels
- [2611.00334](https://hexagonmath.org/abs/2611.00334v1) — Unitary character moments and a zero-free half-plane for unitary Weil L-functions
- [2611.00332](https://hexagonmath.org/abs/2611.00332v1) — Explicit bounds for odd perfect and quasiperfect numbers
- [2611.00331](https://hexagonmath.org/abs/2611.00331v3) — A proof that $\mathbb{Z}$ is Diophantine in $\mathbb{Q}$ through congruent-number twists
- [2611.00318](https://hexagonmath.org/abs/2611.00318v1) — An Explicit Lower Bound for the Proportion of Isolated Zeros of the Riemann Zeta Function
- [2611.00315](https://hexagonmath.org/abs/2611.00315v1) — A boundary limit for Suzuki's arithmetic canonical system
- [2611.00310](https://hexagonmath.org/abs/2611.00310v1) — Joint distribution of factorial units and valuations in translated intervals
- [2611.00285](https://hexagonmath.org/abs/2611.00285v1) — Watkins's Conjecture for Elliptic Curves with Rational Two-Torsion
- [2611.00182](https://hexagonmath.org/abs/2611.00182v1) — The Exact Second Order Term In Ramanujan's Bound For $\sigma(n)/n$
- [2611.00275](https://hexagonmath.org/abs/2611.00275v1) — The Schur-Siegel-Smyth trace problem: the lower bound 1.8022246
- [2611.00265](https://hexagonmath.org/abs/2611.00265v1) — Irrationality of χ₂ and Ti₂ at units of real quadratic fields
- [2611.00257](https://hexagonmath.org/abs/2611.00257v1) — Spectral synthesis for the Báez–Duarte step space
- [2611.00256](https://hexagonmath.org/abs/2611.00256v1) — Period relations as period terms: linear independence at CM and Beta periods
- [2611.00255](https://hexagonmath.org/abs/2611.00255v1) — The rational points of the non-split Cartan modular curve of level 121
- [2611.00250](https://hexagonmath.org/abs/2611.00250v1) — No arrivals: complete periodicity and degenerate orbits in rational right triangles
- [2611.00246](https://hexagonmath.org/abs/2611.00246v1) — Second moments of pattern counts in dual Melas codewords
- [2611.00237](https://hexagonmath.org/abs/2611.00237v1) — The Grothendieckian Programme: An Overview — Seven Open Works on Mathematics and Machine Reasoning
- [2611.00234](https://hexagonmath.org/abs/2611.00234v1) — Torsion of elliptic curves over number fields of degree $10$
- [2611.00231](https://hexagonmath.org/abs/2611.00231v1) — Rational points on the non-split Cartan modular curve of level $121$
- [2611.00220](https://hexagonmath.org/abs/2611.00220v1) — The Mesirov-Sweet property over F_2 up to degree 33, with two quotients of degree two up to degree 28
- [2611.00216](https://hexagonmath.org/abs/2611.00216v1) — Almost all $k$-Markov numbers are unique
- [2611.00215](https://hexagonmath.org/abs/2611.00215v1) — Monotonicity of Erdős sums
- [2611.00212](https://hexagonmath.org/abs/2611.00212v1) — Consecutive Divisors of Sums of Fibonacci Polynomials: a Luca–Marques Analogue in Finite-Field Polynomial Rings
- [2611.00211](https://hexagonmath.org/abs/2611.00211v1) — Making the coprimality convention explicit in a mean value theorem of Halupczok for the ternary Goldbach problem
- [2611.00208](https://hexagonmath.org/abs/2611.00208v1) — The 57 Grothendieckian Problems: Open Problems for Mathematics and Machine Reasoning from the Grothendieckian Programme
- [2611.00203](https://hexagonmath.org/abs/2611.00203v1) — Odd/Odd Records for a Relative Approximation Error: Three Quadratic Classifications and an Exact Certificate
- [2611.00202](https://hexagonmath.org/abs/2611.00202v1) — Subrings of $\mathbb{Z}^n$ of prime-power index and modular forms
- [2611.00191](https://hexagonmath.org/abs/2611.00191v1) — The orphan theorem: degenerate perpendicular orbits in rational right triangles
- [2611.00171](https://hexagonmath.org/abs/2611.00171v4) — Four exponentials at CM and Beta periods
- [2611.00170](https://hexagonmath.org/abs/2611.00170v4) — A Lean formalization of Waldschmidt's subgroup theorem with period term for groups with elliptic factors
- [2611.00160](https://hexagonmath.org/abs/2611.00160v2) — Irrational even beta values in shifted intervals
- [2611.00159](https://hexagonmath.org/abs/2611.00159v1) — Saouter's primality criterion in Lean, a ladder constant, and a 25 rung route to odd Goldbach up to $10^{20}$
- [2611.00157](https://hexagonmath.org/abs/2611.00157v1) — An explicit prime gap under the Riemann hypothesis, formalized in Lean with its prime power input made elementary
- [2611.00145](https://hexagonmath.org/abs/2611.00145v1) — Degeneracy and the level-one Maass spectrum: a measured verdict on arithmetic quantum chaos
- [2611.00142](https://hexagonmath.org/abs/2611.00142v1) — Origin-Centered Mobius Circles, Bernoulli Lemniscates, and Beta–Gamma Dyadic Pairings of the Riemann Zeta Function on the Critical Line
- [2611.00139](https://hexagonmath.org/abs/2611.00139v1) — Explicit lower bounds for the number of irrational even beta values
- [2611.00135](https://hexagonmath.org/abs/2611.00135v2) — Deterministic Polynomial-Time Factorization over Finite Fields
- [2611.00130](https://hexagonmath.org/abs/2611.00130v2) — Cumulative Prime Sums and Riemann Zeros: A fine grid, its ripple, and a family of prime races
- [2611.00126](https://hexagonmath.org/abs/2611.00126v1) — Exact Intervals and Arithmetic Structure in Fuchs' Extremal Problem
- [2611.00120](https://hexagonmath.org/abs/2611.00120v1) — Points of prime order on elliptic curves over number fields of degree $9$ to $22$
- [2611.00116](https://hexagonmath.org/abs/2611.00116v1) — The parity of the prime-counting function in time $x^{o(1)}$
- [2611.00115](https://hexagonmath.org/abs/2611.00115v2) — Class numbers, square roots and quadratic non-residues in time $2^{O(n/\sqrt{\log n})}$, assuming the new #SAT algorithms
- [2611.00108](https://hexagonmath.org/abs/2611.00108v2) — TRANSCENDENCE OF THE 3x+ 1 CONJUGACY MAP ON STURMIAN WORDS
- [2611.00106](https://hexagonmath.org/abs/2611.00106v1) — An improved upper bound on the number of representations of an integer as a binomial coefficient
- [2611.00102](https://hexagonmath.org/abs/2611.00102v1) — Hadamard difference sets in groups with a cyclic odd quotient
- [2611.00101](https://hexagonmath.org/abs/2611.00101v1) — The Hankel determinants of the Baum-Sweet sequence are 2-automatic
- [2610.00681](https://hexagonmath.org/abs/2610.00681v1) — Three Axes of Collatz Dynamics: 2-adic Measures, the Dimension Spectrum of Inverse Trees, and Critical Exponents of Density Propagation
- [2611.00085](https://hexagonmath.org/abs/2611.00085v1) — The Discriminant Structure of Frey Curve Isogeny Classes: Crater–Peak Duality, the Volcano Law, and a Mass Criterion
- [2611.00059](https://hexagonmath.org/abs/2611.00059v2) — Derivatives of Hardy's function at close pairs of zeros and an exact unitary constant $\pi^2/15$
- [2611.00097](https://hexagonmath.org/abs/2611.00097v1) — Nonconstant Congruence Speeds of Integer Tetration in Non-Squarefree Radices
- [2611.00096](https://hexagonmath.org/abs/2611.00096v2) — Fully ordinary subfamilies and the Fontaine--Mazur conjecture in the residually reducible mixed case
- [2611.00092](https://hexagonmath.org/abs/2611.00092v1) — REAL ZEROS OF L-FUNCTION DERIVATIVES: DENSITY-ONE ASYMPTOTICS IN ARITHMETIC FAMILIES
- [2611.00087](https://hexagonmath.org/abs/2611.00087v1) — Uniform irreducibility and Galois groups of generalized Laguerre polynomials
- [2611.00086](https://hexagonmath.org/abs/2611.00086v2) — Class Numbers of Imaginary Quadratic Orders in the Polynomial Hierarchy
- [2611.00082](https://hexagonmath.org/abs/2611.00082v1) — Selected character moments, zero-free half-planes for Hecke L-functions over number fields, and Quasi-Riemann Hypothesis
- [2611.00080](https://hexagonmath.org/abs/2611.00080v2) — Landau--Siegel zeros over varying number fields
- [2611.00078](https://hexagonmath.org/abs/2611.00078v1) — GRAM OBSERVATIONS AND THETA-SERIES RECONSTRUCTION OF EUCLIDEAN LATTICES
- [2611.00077](https://hexagonmath.org/abs/2611.00077v1) — A congruence modulo p^2 for the p-th coefficient of e(1-z)^((1-z)/z)
- [2611.00076](https://hexagonmath.org/abs/2611.00076v1) — The exact multiplicity of the Wilson supercongruence in F_q[t]
- [2611.00074](https://hexagonmath.org/abs/2611.00074v1) — The p-adic valuations of the coefficients in Yang's expansion of (1+1/x)^x
- [2611.00073](https://hexagonmath.org/abs/2611.00073v2) — Torsion of elliptic curves over number fields of degree $6$, $7$, $8$ and $9$
- [2611.00072](https://hexagonmath.org/abs/2611.00072v1) — A sharper Type I/II estimate for primes in arithmetic progressions to smooth moduli, and H_m << e^{3.8043 m}
- [2611.00071](https://hexagonmath.org/abs/2611.00071v2) — Serre modularity over real quadratic fields
- [2611.00069](https://hexagonmath.org/abs/2611.00069v1) — Turán's pure power sum problem: certified bounds for finite $n$ and $\limsup R_n\le 0.68637$
- [2611.00068](https://hexagonmath.org/abs/2611.00068v2) — Arcs of Π(1+z^p): prime races, the Gaussian core, Dirichlet L-functions and a certified solver for Subset Sum
- [2611.00067](https://hexagonmath.org/abs/2611.00067v1) — On the Fontaine--Mazur conjecture for $2$-adic representations
- [2611.00063](https://hexagonmath.org/abs/2611.00063v1) — A certified lower bound for the essential minimum of the Zhang-Zagier height
- [2611.00058](https://hexagonmath.org/abs/2611.00058v1) — Two improved lower bounds for the 2-adic valuation of the constant of the Prouhet-Tarry-Escott problem
- [2611.00057](https://hexagonmath.org/abs/2611.00057v1) — The 2-adic valuation of the constant for symmetric ideal Prouhet-Tarry-Escott solutions
- [2611.00049](https://hexagonmath.org/abs/2611.00049v1) — Nested Squares and Distinct-Prime Goldbach Partitions
- [2611.00046](https://hexagonmath.org/abs/2611.00046v1) — Non-Archimedean Riesz-Frechet Representation
- [2611.00044](https://hexagonmath.org/abs/2611.00044v2) — Linear independence of even Dirichlet beta values
- [2611.00040](https://hexagonmath.org/abs/2611.00040v1) — Recycled roots under reduction and descent in the Casas-Alvero problem
- [2611.00035](https://hexagonmath.org/abs/2611.00035v1) — Hecke eigenvalues in level 1 modulo powers of 2 and 3: Hatada's question (1981) and the Coleman-Stein conjecture
- [2611.00033](https://hexagonmath.org/abs/2611.00033v1) — On Bounds for Reciprocal Sums and Residues in Collatz Orbits, and Their Consequences
- [2611.00032](https://hexagonmath.org/abs/2611.00032v1) — The Hankel determinants of an automatic sequence need not be automatic
- [2611.00031](https://hexagonmath.org/abs/2611.00031v2) — The binary Collatz dynamics of the trinomials x^n+x+1: an independent proof of two conjectures of Gallardo and Rahavandrainy
- [2611.00030](https://hexagonmath.org/abs/2611.00030v1) — On the largest irreducible factor of an odd perfect polynomial over $\mathbb{F}_2$
- [2611.00027](https://hexagonmath.org/abs/2611.00027v2) — Powers of a Prime in the Image of Summatory Valuation Functions
- [2611.00025](https://hexagonmath.org/abs/2611.00025v1) — The invariant $c_M$ of Gallardo and Rahavandrainy at Mersenne prime exponents, and the case $p=7$
- [2611.00023](https://hexagonmath.org/abs/2611.00023v1) — PARAMETER MONOTONICITY FOR GENERALIZED k-MARKOV NUMBERS
- [2610.00712](https://hexagonmath.org/abs/2610.00712v2) — Asymptotic closed forms for the Faltings height of Fermat Jacobians and the spectrum of logarithmic derivatives of L-functions
- [2610.00691](https://hexagonmath.org/abs/2610.00691v1) — Arithmetic Dynamics as the Seventh World: The Law of Forgetting for z^2+c
- [2610.00687](https://hexagonmath.org/abs/2610.00687v1) — The Law of Forgetting in Moments of Sato-Tate Measures: Invariant Tensors, Maximal Tori, and the Rank Law
- [2611.00019](https://hexagonmath.org/abs/2611.00019v1) — Minimal recurrences for binomial power sums
- [2611.00009](https://hexagonmath.org/abs/2611.00009v1) — On Problem 5 of Vitorino and Vukusic: $\sup_{k\ge 0} B(2^k\alpha)\ge 12$
- [2611.00005](https://hexagonmath.org/abs/2611.00005v1) — Coincidences of $q$-analogues of Markoff numbers outside the known families: an answer to a question of Labbé, Lapointe and Steiner
- [2611.00002](https://hexagonmath.org/abs/2611.00002v1) — Rational limits in Markov–Euclid asymptotics
- [2610.00735](https://hexagonmath.org/abs/2610.00735v1) — On a Family of Counterexamples to Richard Guy's Mex Sequence Problem
- [2610.00721](https://hexagonmath.org/abs/2610.00721v1) — Sharp order-four sign regularity of a Jacobi theta kernel
- [2610.00716](https://hexagonmath.org/abs/2610.00716v1) — A 7/8 zero-free half-plane for angular Hecke L-functions over the Eisenstein field
- [2610.00714](https://hexagonmath.org/abs/2610.00714v1) — Every real primitive Dirichlet L-function has de Bruijn–Newman constant at most 9/32: a kernel-checked proof in Lean 4
- [2610.00711](https://hexagonmath.org/abs/2610.00711v1) — An Improved Subexponential Bound for Deterministic Integer Factorization
- [2610.00708](https://hexagonmath.org/abs/2610.00708v2) — A closed-form bound for linear forms in three $p$-adic logarithms of rational numbers
- [2610.00707](https://hexagonmath.org/abs/2610.00707v1) — The exponent of $p$ in $x^{p-1}-1$: Yamada's constant 283 lowered to 69
- [2610.00706](https://hexagonmath.org/abs/2610.00706v2) — A kit for linear forms in three $p$-adic logarithms
- [2610.00704](https://hexagonmath.org/abs/2610.00704v2) — An optimal multiplicity estimate for interpolation determinants in three logarithms
- [2610.00702](https://hexagonmath.org/abs/2610.00702v2) — Robin's Inequality at Colossally Abundant Numbers and Nicolas' Inequality at Their Largest Prime Factor
- [2610.00699](https://hexagonmath.org/abs/2610.00699v1) — Cyclic reductions of elliptic curves at a positive proportion of primes
- [2610.00697](https://hexagonmath.org/abs/2610.00697v1) — Deterministic Polynomial-Time Primality Testing with a Single Binomial Congruence
- [2610.00695](https://hexagonmath.org/abs/2610.00695v3) — A trace upper-bound certificate with classical auxiliaries on an adaptive density
- [2610.00688](https://hexagonmath.org/abs/2610.00688v3) — The Riemann hypothesis as a margin: a two-sided criterion verified to 2*10^29, the fourth-moment anatomy of Mobius cancellation, and one constant seen from every side
- [2610.00686](https://hexagonmath.org/abs/2610.00686v2) — Uniformizability of elementary Anderson $t$-motives of dimension $2$
- [2610.00685](https://hexagonmath.org/abs/2610.00685v1) — Ultrametric Bourgain-Figiel-Milman, Enflo Type and Mendel-Naor Cotype Problems
- [2610.00673](https://hexagonmath.org/abs/2610.00673v1) — Small-index subsequences in finite cyclic groups
- [2610.00664](https://hexagonmath.org/abs/2610.00664v1) — Low-discrepancy quasi-uniform digital sequences in every dimension
- [2610.00661](https://hexagonmath.org/abs/2610.00661v2) — Cross-Energy of Dirichlet Partial Sums. Part 11: A two-sided criterion for the Riemann hypothesis from weighted prime sums, verified up to $2\cdot10^{29}$
- [2610.00660](https://hexagonmath.org/abs/2610.00660v1) — Computing Jacobsthal’s Function on Primorials: Exact Values and Constructive Bounds
- [2610.00662](https://hexagonmath.org/abs/2610.00662v1) — Integral crystalline Tate classes of codimension two at supersingular points of Mumford's fourfolds
- [2610.00651](https://hexagonmath.org/abs/2610.00651v1) — Power-Kernel Fluctuations, the Lambert W Subpolynomial Source, and a Local CRT Conditional Law
- [2610.00655](https://hexagonmath.org/abs/2610.00655v3) — An improved zero-free half-plane for Hecke L-functions over number fields and Quasi-Riemann Hypothesis
- [2610.00630](https://hexagonmath.org/abs/2610.00630v1) — A lattice-theoretic approach to the abc conjecture: Weighted arithmetic derivatives, a master inequality, and the structure of the residual family
- [2610.00646](https://hexagonmath.org/abs/2610.00646v2) — An Integral-Structure Inflation in the Hull Operation of IUT Corollary 3.12
- [2610.00653](https://hexagonmath.org/abs/2610.00653v1) — Non-Archimedean John, Non-Archimedean Dvoretzky-Milman, Non-Archimedean Type-Cotype and Non-Archimedean Kwapien Problems
- [2610.00652](https://hexagonmath.org/abs/2610.00652v1) — Polynomial parametrization of quadratic Diophantine equations: decision and construction
- [2610.00649](https://hexagonmath.org/abs/2610.00649v1) — A bridge between analysis on local fields and quantum groups: the noncompact case
- [2610.00648](https://hexagonmath.org/abs/2610.00648v1) — A bridge between analysis on local fields and quantum groups: the compact case
- [2610.00644](https://hexagonmath.org/abs/2610.00644v1) — Three cubic trinomial series for $1/\pi$
- [2610.00643](https://hexagonmath.org/abs/2610.00643v1) — Davenport constants with growing binary rank
- [2610.00634](https://hexagonmath.org/abs/2610.00634v1) — A lower bound for the sixth moment of the Riemann zeta function
- [2610.00606](https://hexagonmath.org/abs/2610.00606v1) — FINITE LENGTH DATA DO NOT UNIVERSALLY DETERMINE FLAT THREE-TORI EXPLICIT CONSTRUCTIONS, PROOFS, AND A CAUTION FOR COSMIC TOPOLOGY
- [2610.00604](https://hexagonmath.org/abs/2610.00604v1) — The Euclidean algorithm is not optimal among uniform processes
- [2610.00600](https://hexagonmath.org/abs/2610.00600v1) — Deterministic Factoring in Time $N^{o(1)}$
- [2610.00599](https://hexagonmath.org/abs/2610.00599v1) — A logarithmic error term for subset sums of zero-sum-free sets
- [2610.00591](https://hexagonmath.org/abs/2610.00591v1) — Integrality of iterated averages and pointwise prime powers
- [2610.00589](https://hexagonmath.org/abs/2610.00589v1) — Nonconstant congruence speeds of integer tetration: period spectra, prime bases, explicit bounds, and densities
- [2610.00588](https://hexagonmath.org/abs/2610.00588v1) — Hankel determinants and the length of finite Pierce expansions
- [2610.00584](https://hexagonmath.org/abs/2610.00584v1) — On some positivity properties of the Riemann $\Xi$ function
- [2610.00586](https://hexagonmath.org/abs/2610.00586v1) — Infinitely many elliptic curves with torsion $\mathbb{Z}/2\mathbb{Z}\times\mathbb{Z}/4\mathbb{Z}$ and rank at least six
- [2610.00571](https://hexagonmath.org/abs/2610.00571v1) — Thakur's Conjectures in Function Field Arithmetic: A Report On Queries to Frontier Agents
- [2610.00578](https://hexagonmath.org/abs/2610.00578v1) — Sun's supercongruence for an Apéry-like sequence
- [2610.00569](https://hexagonmath.org/abs/2610.00569v1) — Polynomial parametrizations for two classes of Diophantine equations
- [2610.00568](https://hexagonmath.org/abs/2610.00568v1) — A proof Gauss might have found
- [2610.00564](https://hexagonmath.org/abs/2610.00564v2) — Proving Conjectures of Ashoke Sen: F-Theory Limits, Small Black Holes and Dyon Indices
- [2610.00560](https://hexagonmath.org/abs/2610.00560v4) — A lower explicit threshold for Chen's theorem under GRH
- [2610.00544](https://hexagonmath.org/abs/2610.00544v2) — The Height-Conductor Ratio on Curve Towers: Closed Forms for the Fermat Tower, the One-Third Barrier, and the Attainable Set
- [2610.00558](https://hexagonmath.org/abs/2610.00558v1) — Uniform sheafy Tate rings that are not stably uniform
- [2610.00545](https://hexagonmath.org/abs/2610.00545v1) — The missing Lin(ni)k
- [2610.00542](https://hexagonmath.org/abs/2610.00542v3) — Goldbach numbers in intervals of length $4.45 \log^2 x$ under the Riemann Hypothesis
- [2610.00535](https://hexagonmath.org/abs/2610.00535v1) — Coefficient Dynamics and Consecutive Toeplitz Minors for the de Bruijn–Newman Famil
- [2610.00532](https://hexagonmath.org/abs/2610.00532v2) — Forced $3$-adic anomalies of $S_3$ cubic fields
- [2610.00531](https://hexagonmath.org/abs/2610.00531v1) — Long solutions to small equations
- [2610.00528](https://hexagonmath.org/abs/2610.00528v1) — $10/24/26$: Factoring a Pythagorean Date
- [2610.00527](https://hexagonmath.org/abs/2610.00527v3) — Galois groups of Taylor polynomials: prescriptions and arithmetic families
- [2610.00525](https://hexagonmath.org/abs/2610.00525v1) — A modular obstruction to the $P$-adic Leopoldt conjecture for the Carlitz module
- [2610.00523](https://hexagonmath.org/abs/2610.00523v1) — Positive density of Collatz convergence at every rate above 3/log(4/3)
- [2610.00521](https://hexagonmath.org/abs/2610.00521v1) — Coefficient Dynamics and Consecutive Toeplitz Minors for the de Bruijn–Newman Family
- [2610.00519](https://hexagonmath.org/abs/2610.00519v1) — Robin's Inequality and Superabundant Counterexamples
- [2610.00516](https://hexagonmath.org/abs/2610.00516v2) — One of $\zeta(7),\zeta(9),\dots,\zeta(21)$ is irrational
- [2610.00504](https://hexagonmath.org/abs/2610.00504v1) — Minimum Prime Bound in Square Intervals
- [2610.00502](https://hexagonmath.org/abs/2610.00502v1) — Galois embedding problems and number field counting
- [2610.00485](https://hexagonmath.org/abs/2610.00485v1) — A 256-step certificate for Turán's pure power-sum constant
- [2610.00480](https://hexagonmath.org/abs/2610.00480v1) — Nilpotent-free spaces of 3 x 3 matrices over the field with three elements
- [2610.00479](https://hexagonmath.org/abs/2610.00479v1) — Densest packings of two translates of a lattice in five dimensions
- [2610.00478](https://hexagonmath.org/abs/2610.00478v1) — The Number of Terms in Greedy Fibonacci--Lucas Representations
- [2610.00477](https://hexagonmath.org/abs/2610.00477v1) — Weil classes on abelian sixfolds of Weil type for $\mathbb{Q}(i)$ with discriminant $-3$
- [2610.00472](https://hexagonmath.org/abs/2610.00472v2) — The Welch function is not third-order sum-free
- [2610.00469](https://hexagonmath.org/abs/2610.00469v1) — A truncated theta-type series with triangular weights
- [2610.00466](https://hexagonmath.org/abs/2610.00466v2) — Exceptional zeros of Hecke $L$-functions
- [2610.00463](https://hexagonmath.org/abs/2610.00463v1) — Non-Archimedean Smale Mean Value and Dubinin–Sugawa Dual Mean Value Problems
- [2610.00461](https://hexagonmath.org/abs/2610.00461v1) — An explicit elementary proof of no Landau--Siegel zeros
- [2610.00458](https://hexagonmath.org/abs/2610.00458v1) — A 15/16 zero-free half-plane for angular Hecke L-functions over the Eisenstein field
- [2610.00454](https://hexagonmath.org/abs/2610.00454v2) — A sixteen-prime-factor bound for Lehmer's totient problem and exact prime-completion criteria
- [2610.00452](https://hexagonmath.org/abs/2610.00452v2) — Cross-Energy of Dirichlet Partial Sums. Part 9: Zeros of the prime zeta function in its half-plane of absolute convergence
- [2610.00451](https://hexagonmath.org/abs/2610.00451v1) — Small algebraic integers and Frobenius prime sums
- [2610.00449](https://hexagonmath.org/abs/2610.00449v1) — A quantitative refinement of Lu's elementary prime number theorem
- [2610.00428](https://hexagonmath.org/abs/2610.00428v2) — Every algebraic number is a critical value of an integer polynomial
- [2610.00426](https://hexagonmath.org/abs/2610.00426v1) — An explicit upper-bound certificate for the essential minimum of the Zhang–Zagier height
- [2610.00425](https://hexagonmath.org/abs/2610.00425v1) — An explicit upper-bound certificate for the Schur–Siegel–Smyth trace constant
- [2610.00423](https://hexagonmath.org/abs/2610.00423v1) — Waring--Goldbach Problem: One square, four fifth powers and twenty-two seventh powers
- [2610.00422](https://hexagonmath.org/abs/2610.00422v1) — Waring--Goldbach Problem: One square, four fifth powers and fifteen sixth powers
- [2610.00420](https://hexagonmath.org/abs/2610.00420v4) — The Riemann Hypothesis on Young's Lattice
- [2610.00419](https://hexagonmath.org/abs/2610.00419v2) — Finite prime gaps from weighted Selberg sieves and pair penalties
- [2610.00414](https://hexagonmath.org/abs/2610.00414v1) — Superlinear complexity of the $(3/2)^n$ steering word
- [2610.00413](https://hexagonmath.org/abs/2610.00413v2) — Testing the non-vanishing of the Ceresa cycle of $X_0(N)$
- [2610.00409](https://hexagonmath.org/abs/2610.00409v2) — A Frobenius determinant proof of the non-existence of Landau–Siegel zeros
- [2610.00408](https://hexagonmath.org/abs/2610.00408v2) — On the irrationality of the $3$-adic zeta value $\zeta_3(5)$
- [2610.00407](https://hexagonmath.org/abs/2610.00407v1) — Optimal bounds for the length and number of unit fraction representations
- [2610.00401](https://hexagonmath.org/abs/2610.00401v2) — Irrationality measures for $G\pm5\pi^2/48$ and $L(2,\chi_{-3})$
- [2610.00398](https://hexagonmath.org/abs/2610.00398v2) — $\log_p 2 \cdot \log_p(3+\sqrt2)$ is not a $p$-adic linear form in logarithms
- [2610.00393](https://hexagonmath.org/abs/2610.00393v3) — Algebraicity of the $\mathrm{G}_2$-invariant tensors on Yun's exceptional motives
- [2610.00387](https://hexagonmath.org/abs/2610.00387v2) — Weil classes on every abelian sixfold of Weil type for $\mathbb{Q}(\sqrt{-3})$
- [2610.00386](https://hexagonmath.org/abs/2610.00386v1) — A transfer theorem for Weil classes on Prym--Tyurin factors of Galois covers
- [2610.00385](https://hexagonmath.org/abs/2610.00385v1) — Convolution Smoothing in the Turán Hierarchy: The Blind Zone Extends from Order 43 to Order 61, and Empirically to Order 68
- [2610.00380](https://hexagonmath.org/abs/2610.00380v1) — Note on variable role-reversals
- [2610.00375](https://hexagonmath.org/abs/2610.00375v1) — Ramanujan's prime counting inequality holds for all x ≥ 38,358,837,683: ranges from the zeros, a spectral barrier, and trade-offs
- [2610.00372](https://hexagonmath.org/abs/2610.00372v2) — χ₂(1/3) and χ₂(1/5) are irrational
- [2610.00371](https://hexagonmath.org/abs/2610.00371v2) — Algebraicity of Weil classes on non-split abelian sixfolds of Weil type over $\mathbb{Q}(\sqrt{-3})$ with Hermitian determinant $-2$
- [2610.00364](https://hexagonmath.org/abs/2610.00364v1) — Partitioning $\{1,\dots,n\}$ into parts of size at most three whose sums are powers of three
- [2610.00360](https://hexagonmath.org/abs/2610.00360v1) — Certified rational-anchor filtering for exact GPU scans of power-residue runs
- [2610.00359](https://hexagonmath.org/abs/2610.00359v1) — Succinct Rabung certificates and recurrence-closed lower bounds for van der Waerden numbers
- [2610.00358](https://hexagonmath.org/abs/2610.00358v1) — Prescribed Eigenvalues in Power Bands of Finite Prime-Cover Graphs
- [2610.00357](https://hexagonmath.org/abs/2610.00357v1) — Arithmetic coding against unknown small-prime signs
- [2610.00356](https://hexagonmath.org/abs/2610.00356v1) — Correlation laws and identifiability of multiplicative functions on quadratic traces
- [2610.00355](https://hexagonmath.org/abs/2610.00355v1) — Local freedom and capacity barriers in quadratic trace reconstruction
- [2610.00354](https://hexagonmath.org/abs/2610.00354v1) — Selective normality and algebraic rigidity of multiplicative traces
- [2610.00353](https://hexagonmath.org/abs/2610.00353v1) — Arithmetic reconstruction and error recovery from three quadratic traces
- [2610.00352](https://hexagonmath.org/abs/2610.00352v1) — Prime perturbations of polynomial observations: instability and incidence criteria
- [2610.00351](https://hexagonmath.org/abs/2610.00351v1) — Prime noise, polynomial observations and trace-preserving completion of multiplicative functions
- [2610.00350](https://hexagonmath.org/abs/2610.00350v1) — Reflected sign patterns of the Liouville function at every large total
- [2610.00349](https://hexagonmath.org/abs/2610.00349v1) — Prime-Star Localization and Second-Order Spectra of Finite Divisibility Cover Graphs
- [2610.00348](https://hexagonmath.org/abs/2610.00348v1) — Classical correspondences between per-prime Tate curves: a matching obstruction
- [2610.00346](https://hexagonmath.org/abs/2610.00346v1) — Optimal windowed test functions for bounding analytic ranks of elliptic curves
- [2610.00361](https://hexagonmath.org/abs/2610.00361v1) — Arithmetic structure in a complete atlas of power-residue runs below $2^{32}$: Rabung profiles, Kummer densities, norm dependencies, and local codes
- [2610.00362](https://hexagonmath.org/abs/2610.00362v1) — Cubic-residue quadruplets: elliptic formulas and arithmetic fluctuations
- [2610.00365](https://hexagonmath.org/abs/2610.00365v1) — Adelic Galois representations are maximal for almost all Drinfeld modules
- [2610.00332](https://hexagonmath.org/abs/2610.00332v1) — Rare events in multiplicative sequences: Poisson laws, clusters, and observation
- [2610.00336](https://hexagonmath.org/abs/2610.00336v1) — Sparse prime surgery in completely multiplicative sequences: Normality, rare-event realization and optimal repair
- [2610.00338](https://hexagonmath.org/abs/2610.00338v2) — A Lean formalization of Roy's strong six exponentials theorem
- [2610.00343](https://hexagonmath.org/abs/2610.00343v2) — Cross-Energy of Dirichlet Partial Sums. Part 18: The Euler-Caceres bound
- [2610.00333](https://hexagonmath.org/abs/2610.00333v1) — Records, scale flows, and Gaussian limits from lattice Poisson fields
- [2610.00334](https://hexagonmath.org/abs/2610.00334v1) — Poisson laws and arithmetic clusters for rare multiplicative patterns
- [2610.00335](https://hexagonmath.org/abs/2610.00335v1) — Moving prime environments and arithmetic cluster limits
- [2610.00330](https://hexagonmath.org/abs/2610.00330v1) — A  construction of the sphere-packing magic functions in dimensions 8 and 24
- [2610.00322](https://hexagonmath.org/abs/2610.00322v1) — The Willow Transform and the Blind Zone Theorem: A Sharp Obstruction in the Turán Hierarchy for the Riemann ξ-Function
- [2610.00298](https://hexagonmath.org/abs/2610.00298v1) — Almost all simple lengths are unique up to isometry
- [2610.00317](https://hexagonmath.org/abs/2610.00317v1) — No lattice tiling of $\mathbb{Z}^{35}$ or $\mathbb{Z}^{805}$ by Lee balls of radius three
- [2610.00315](https://hexagonmath.org/abs/2610.00315v2) — Dense Algebraic Loci of Hodge Classes
- [2610.00311](https://hexagonmath.org/abs/2610.00311v2) — On Landau--Siegel zeros
- [2610.00299](https://hexagonmath.org/abs/2610.00299v1) — Polylogarithmic Descent for Almost All Collatz Orbits in Natural Density
- [2610.00294](https://hexagonmath.org/abs/2610.00294v1) — Rational points on elliptic curves that are primitive modulo a positive proportion of primes
- [2610.00281](https://hexagonmath.org/abs/2610.00281v2) — Almost all Markoff numbers are unique.
- [2610.00285](https://hexagonmath.org/abs/2610.00285v2) — One of  β(4), β(6),..., β(36) is irrational
- [2610.00290](https://hexagonmath.org/abs/2610.00290v1) — Finite Valuation Words and Terminal Obstructions for the Accelerated Syracuse Map
- [2610.00280](https://hexagonmath.org/abs/2610.00280v1) — An elliptic curve of rank $\geq 34$ and root number $-1$ over a quadratic field
- [2610.00265](https://hexagonmath.org/abs/2610.00265v1) — Rational Fourth Powers Summing to 82
- [2610.00256](https://hexagonmath.org/abs/2610.00256v3) — The Pólya–Vinogradov inequality with log log q for every character
- [2610.00275](https://hexagonmath.org/abs/2610.00275v1) — The Willow Transform and the Blind Zone Theorem: A Sharp Information-Theoretic Obstruction in the Turán Hierarchy for the Riemann xi-Function
- [2610.00274](https://hexagonmath.org/abs/2610.00274v1) — Finite Projective Source Geometry for GL2: Abel Resolvents and Central-Jet Degree Laws
- [2610.00259](https://hexagonmath.org/abs/2610.00259v2) — The Hodge Conjecture for CM abelian varieties
- [2610.00252](https://hexagonmath.org/abs/2610.00252v2) — Cubic augmentation of a two-moment model: an exact finite absorption theorem and its limits
- [2610.00249](https://hexagonmath.org/abs/2610.00249v2) — Explicit positive lower density for the Collatz Conjecture
- [2610.00245](https://hexagonmath.org/abs/2610.00245v1) — Finite Analytic Characters and Tannakian Source Reconstruction: A Finite Tensor–Quiver Framework for Beyond Endoscopy
- [2610.00243](https://hexagonmath.org/abs/2610.00243v1) — Steinhaus Piercing with Slack: The Exact Asymptotic Constant
- [2610.00239](https://hexagonmath.org/abs/2610.00239v1) — Small witnesses for eventual Erdős--Straus binomial divisibility
- [2610.00236](https://hexagonmath.org/abs/2610.00236v1) — A counterexample to Haglund's monotonic-zeros conjecture for the Riemann $\Xi$ approximants
- [2610.00234](https://hexagonmath.org/abs/2610.00234v1) — An unavoidable set of divisors for the nearest integers to ξ(3/2)^n
- [2610.00229](https://hexagonmath.org/abs/2610.00229v1) — Non-Archimedean Massera-Schaffer-Maligranda-Pecaric-Rajic Inequality
- [2610.00223](https://hexagonmath.org/abs/2610.00223v1) — Long runs and rare patterns of a random completely multiplicative function
- [2610.00246](https://hexagonmath.org/abs/2610.00246v3) — Algebraicity of Weil classes on abelian sixfolds of Weil type for $\mathbb{Q}(\sqrt{-3})$ with discriminant $-2$
- [2610.00217](https://hexagonmath.org/abs/2610.00217v1) — Low-discrepancy quasi-uniform digital nets in every dimension
- [2610.00231](https://hexagonmath.org/abs/2610.00231v1) — The Watermark and Double Ladder Theorems: the discriminant group of the Néron–Severi lattice of a Fermat surface of prime degree
- [2610.00228](https://hexagonmath.org/abs/2610.00228v1) — Every nonsquare integer not equal to $-1$ is a primitive root modulo a positive lower density of primes
- [2610.00226](https://hexagonmath.org/abs/2610.00226v1) — Milne's rationality conjecture
- [2610.00216](https://hexagonmath.org/abs/2610.00216v2) — A seven-eighths zero-free half-plane for unitary Weil L-functions
- [2610.00220](https://hexagonmath.org/abs/2610.00220v1) — A zero-free strip for the $L$-functions of the elliptic curves $y^2=x^3+d$
- [2610.00215](https://hexagonmath.org/abs/2610.00215v1) — Non-Archimedean Hudzik-Landes-Dragomir-Kato-Saito-Tamura Inequality
- [2610.00219](https://hexagonmath.org/abs/2610.00219v1) — Gonality and quintic points on intermediate modular curves
- [2610.00209](https://hexagonmath.org/abs/2610.00209v1) — An analogue of the Erdos-Kac theorem for signed Iwasawa invariants of modular forms
- [2610.00207](https://hexagonmath.org/abs/2610.00207v2) — Cross-Energy of Dirichlet Partial Sums. Part 35: How long can an off-line zero survive the de Bruijn-Newman heat flow? An explicit lower bound for $\Lambda$ forced by a zero off the critical line
- [2610.00198](https://hexagonmath.org/abs/2610.00198v1) — Infinitely Many Elliptic Curves of Exact Ranks Five, Six, and Seven
- [2610.00200](https://hexagonmath.org/abs/2610.00200v2) — A quasi-Riemann hypothesis for Dedekind zeta functions
- [2610.00191](https://hexagonmath.org/abs/2610.00191v1) — BRUDNO’S FAMILIES OF EQUAL SUMS OF SIXTH POWERS AND BREMNER’S K3 SURFACE
- [2610.00187](https://hexagonmath.org/abs/2610.00187v6) — An Irrationality Measure for Catalan's Constant
- [2610.00178](https://hexagonmath.org/abs/2610.00178v1) — Unconditional implications of the Quasi-Riemann Hypothesis
- [2610.00186](https://hexagonmath.org/abs/2610.00186v1) — Stark units for real quadratic fields and reciprocity laws
- [2610.00165](https://hexagonmath.org/abs/2610.00165v1) — Multi-coverings by lattice translates of convex bodies
- [2610.00161](https://hexagonmath.org/abs/2610.00161v2) — THE CROSS-ENERGY OF DIRICHLET PARTIAL SUMS AND THE ZEROS OF THE RIEMANN ZETA FUNCTION
- [2610.00159](https://hexagonmath.org/abs/2610.00159v1) — The torus with asymptotically the fewest simple closed geodesics
- [2610.00156](https://hexagonmath.org/abs/2610.00156v1) — Modularity of elliptic curves over totally real field and CM fields not containing \zeta_5
- [2610.00153](https://hexagonmath.org/abs/2610.00153v1) — The generalized Fermat equation $x^2+y^5=z^7$
- [2610.00151](https://hexagonmath.org/abs/2610.00151v1) — Square-difference-free sets of exponent 0.7580758
- [2610.00137](https://hexagonmath.org/abs/2610.00137v1) — Proof of the Non-existence of Perfect Cuboids via Mordell-Weil Rank Exhaustion and Minimal Polynomial Irreducibility of the Perfect Cuboid Surface
- [2610.00136](https://hexagonmath.org/abs/2610.00136v2) — The generalized Fermat equation $x^3+y^3=z^n$
- [2610.00135](https://hexagonmath.org/abs/2610.00135v1) — Improved sum-difference inequalities in abelian groups
- [2610.00021](https://hexagonmath.org/abs/2610.00021v1) — A Fourier Consequence for Lattice Kissing Numbers and Average Contacts
- [2610.00017](https://hexagonmath.org/abs/2610.00017v1) — On the ternary pentagonal numbers conjecture
- [2610.00018](https://hexagonmath.org/abs/2610.00018v1) — Linnik's constant is at most $3.99$
- [2610.00016](https://hexagonmath.org/abs/2610.00016v2) — An Exponent of 1.043 for the Unit Distance Problem
- [2609.00128](https://hexagonmath.org/abs/2609.00128v1) — On properties of Plancherel algebras
- [2609.00132](https://hexagonmath.org/abs/2609.00132v1) — Primitive Integer Solutions of x^4 + 3y^3 + 2z^3 = 0
- [2609.00130](https://hexagonmath.org/abs/2609.00130v1) — Primitive Integer Solutions of x^4 + 4y^3 + z^3 = 0
- [2609.00119](https://hexagonmath.org/abs/2609.00119v1) — Hilbert-type inequality with primes
- [2609.00102](https://hexagonmath.org/abs/2609.00102v1) — Inclusions between p-bounded crystalline loci in dimension two
