# Coding and Cayley-cover constructions for Erdős 1192

15 November 2026. **No full solution.** The comparison found no all-order family meeting both covering and energy requirements. It proved exact exclusions for fixed-seed binary QM concatenation and for the inspected cyclic degree–diameter families. It also identified an additional binary-to-cyclic transfer gap. No random construction search was run, and no process remains active.

## What coding statement would actually imply the finite criterion?

### Takeaway

A covering-radius assertion controls coverage and mean multiplicity, not the required second moment. The binary parity-check interpretation gives an exact low-weight-enumerator criterion, but a family in elementary binary groups still needs a separate transfer to cyclic groups before it can resolve the audited1192 reduction.

### Cited Findings

- The [pinned primary1192 statement](https://raw.githubusercontent.com/google-deepmind/formal-conjectures/7d1a8c9912747679d0093f6d1216420c33ee5ffa/FormalConjectures/ErdosProblems/1192.lean) asks for every r≥2 an asymptotic r-basis A⊂N with ∑_{n≤x}f_{r,A}(n)²=O(x), counting ordered representations with repetitions. It records Ruzsa's r=2 theorem separately from the all-order open question.
- The independently audited local `../../erdos1192-finite-reduction.tex` proves equivalence, for each fixed r, with full r-bases B_j⊂Z/2^jZ having E_r(B_j)=O_r(2^j) uniformly for all sufficiently large j. Its additional sufficient construction uses fixed dimension r over growing **prime** fields F_p. It does not assert sufficiency of arbitrary growing elementary abelian groups.
- Parity-check columns and syndrome covering are the basic framework of [Davydov–Marcugini–Pambianco–Wu, arXiv2609.16078v2, Sections1 and3](https://arxiv.org/html/2609.16078v2).

### Inferences

Let H have n distinct columns a_1,…,a_n in G=F₂^m, and let C=ker H⊂F₂^n. With A={a_i}, the code has covering radius at most r exactly when every syndrome is a sum of at most r distinct columns. Adding0 to A then makes rA=G, because zero pads shorter sums; conversely repetitions in characteristic2 cancel in pairs and give an error support of size at most r. Adding0 preserves an existing E_r(A)=O(|G|) estimate by the finite-group energy triangle inequality:

\[
E_r(A\cup\{0\})^{1/(2r)}\le E_r(A)^{1/(2r)}+1.
\]

Write A_w(C) for the number of weight-w codewords. For a fixed support S of size w, let D_{t,w}(n) count length-t index sequences whose odd-occurrence support is exactly S. It depends only on n,w. Its exponential generating function and recurrence are

\[
D_{t,w}(n)=t![z^t](\sinh z)^w(\cosh z)^{n-w},
\]
\[
D_{0,w}=\mathbf1_{w=0},\qquad
D_{t+1,w}=wD_{t,w-1}+(n-w)D_{t,w+1}.
\tag{1}
\]

Since subtraction equals addition in G, an energy tuple is exactly a length-2r index sequence whose odd support is a codeword. Therefore

\[
\boxed{E_r(A)=\sum_{j=0}^{r}A_{2j}(C)D_{2r,2j}(n).}
\tag{2}
\]

For each fixed r,j with j≤r, assigning one occurrence to each of the2j prescribed odd indices and a pair to r−j new distinct indices gives

\[
D_{2r,2j}(n)
=\frac{(2r)!}{2^{r-j}(r-j)!}n^{r-j}
+O_r(n^{r-j-1})
\tag{3}
\]

when j<r; for j=r its exact value is (2r)!. All other multiplicity patterns use fewer new indices, which proves the error estimate. Nonnegativity in(2) consequently proves the equivalence

\[
E_r(A)=O_r(n^r)
\quad\Longleftrightarrow\quad
A_{2j}(C)=O_r(n^j)\quad(1\le j\le r).
\tag{4}
\]

The constants may depend on r and the family, but not on n. Thus a radius-r family with n^r≍_r2^m and(4) really would supply the requested **binary-group** objects. Covering and Cauchy–Schwarz imply respectively n^r≥|G| and E_r(A)≥n^{2r}/|G|, so n^r≍|G| is also the necessary scale for such objects.

**The group transfer is additional.** The finite-field carry argument in the audited file uses r coordinates modulo a growing prime p. Repeating it with m binary coordinates would introduce a correction set of size(2r+1)^m, rather than a scale-independent constant. Also, identifying F_{2^s} with integers modulo2^s does not preserve its addition. A homomorphism from F₂^m into a cyclic2-group has image of size at most2, so a quotient homomorphism does not solve this issue either.

An exact small example demonstrates that ordinary binary labels do not preserve even the covering assertion. Put

\[
A=\{0,1,2,4,8,15\}\subset F_2^4
\]

using four-bit labels. Its XOR two-sum multiplicities are6 at0 and2 at each nonzero syndrome, so2A=F₂⁴ and E₂(A)=96. Under the same labels in Z/16Z, ordinary2A misses11 and13. This does not rule out a more elaborate transfer; it rules out the implicit same-label one.

### Gaps

- No general binary-to-cyclic construction with bounded energy loss was proved.
- In the prime-field setting, standard q-ary covering allows arbitrary nonzero error coefficients. Taking the resulting A to contain all scalar multiples of each column introduces a full affine line of length p, already forcing E_r≥p^{2r−1}, far above p^r. Coefficient1 restricted covering is an extra requirement.
- A nonlinear covering code has no linear syndrome quotient unless an additional additive structure is supplied. A Gray map from Z/4Z to F₂² preserves relevant distances but not addition, so its covering theorem cannot silently be read as a binary additive-basis theorem.

## Do known covering-code or cyclic diameter constructions meet the energy bound?

### Takeaway

The inspected families meet one condition and fail the other. BCH columns have the desired energy but miss syndromes at radius r. Fixed-seed QM concatenation and the inspected circulant constructions cover efficiently but contain large structured pieces whose energy is too high.

### Cited Findings

- Primitive binary BCH parity-check columns have the form h_e(x)=(x,x³,…,x^{2e−1}) over F_{2^s}; their binary redundancy is es for fixed e and sufficiently large s. The ordinary covering radius is2e−1 in that range. — [Xiong–Yip–Zullo, arXiv2608.30961v1, Section1 and Theorem1.2](https://arxiv.org/html/2608.30961v1).
- The binary QM construction replaces a seed column h_j by all columns(h_j,ξ,β_jξ,…,β_j^{R−1}ξ), ξ∈F_{2^s}, with the stated analogous block for β_j=*. It has redundancy r₀+Rs and length2^s n₀+N_s, N_s=O_R(2^s). — [Davydov et al., Section3, equations3.1–3.12](https://arxiv.org/html/2609.16078v2). The paper's new infinite families concern covering radii2 and3.
- Bevan–Erskine–Lewis construct large cyclic directed covers at fixed diameter. Their Theorem9 generator set contains complete coordinate cyclic fibres; Theorem12 stitches two covers using n₂S₁∪S₂ in Z/(n₁n₂)Z. — [Large circulant graphs of fixed diameter and arbitrary degree, Theorems9 and12](https://arxiv.org/pdf/1506.04962).
- The bounded-density result of Krivelevich–Sudakov–Vu is stated for covering codes without a linearity restriction. It supplies no parity-check spectrum assertion. — [Covering Codes With Improved Density, Introduction and Theorem1.2](https://www.ias.edu/sites/default/files/math/csdm/02-03/mkrivelevich_covering_codes_with_improved_density.pdf).

### Inferences

**BCH: exact missing-syndrome obstruction, not a speculative radius improvement.** Set e=r. The BCH minimum-distance bound2r+1 annihilates all A_{2j} with1≤j≤r. Equation(2) then gives E_r(A)=D_{2r,0}(n)=O_r(n^r), and n^r≍2^{rs} is correct. However a syndrome whose first r−1 field coordinates vanish and whose last coordinate is nonzero cannot come from≤r columns. Such a representation would be a word in the preceding BCH code C_{r−1} but not C_r; the former has minimum distance at least2r−1>r. Thus the efficient-energy curve does not cover, for every r≥2 in the full-rank range. Shortening this curve cannot fill its existing holes.

**General structured-piece obstruction.** If S⊂A lies in a coset of a subgroup K, then rS lies in a coset of K. Cauchy–Schwarz gives

\[
E_r(A)\ge E_r(S)\ge |S|^{2r}/|K|.
\tag{5}
\]

For a full affine subgroup S of size L, equality holds: each sum in its r-fold coset has L^{r−1} representations and E_r(S)=L^{2r−1}. In particular, if |A|≈n, |G|≈n^r, and A contains a positive-fraction subset inside a subgroup of order O(n^d) with d<r, then E_r(A)/|G| grows at least as n^{r−d}. Group automorphisms preserve this obstruction, and adding further generators cannot lower energy.

**Fixed-seed QM is excluded for every R≥2.** Put q=2^s and fix the seed parameters r₀,n₀. For each seed column, the displayed new block is an affine F₂-subspace of size q: multiplication by a fixed β_j is F₂-linear, and the ξ coordinate makes the parametrization injective. Therefore

\[
E_R(A)\ge q^{2R-1},\qquad
|G|=2^{r_0}q^R,
\qquad
E_R(A)/|G|\ge2^{-r_0}q^{R-1}\longrightarrow\infty.
\tag{6}
\]

The low-weight failure is visible even earlier. An affine binary q-set contains exactly

\[
q(q-1)(q-2)/24
\]

four-element zero-sum subsets: choose three distinct points and take their XOR as the fourth; each four-set has24 ordered choices of the initial triple. Hence the full parity-check code has A₄=Ω(q³)=Ω(n³), violating the O(n²) requirement in(4). This covers the inspected fixed-seed, s→∞ QM mechanism, irrespective of its good covering density. It does **not** classify arbitrary iterations with changing seeds or uniformly bounded fibre sizes.

**Theorem9 circulants are excluded.** In the published fixed-diameter families, the coordinate orders are q−a_i with fixed offsets and the auxiliary factor w is fixed. Their degree is Θ_r(q) and group order Θ_r(q^r). One listed generator fibre is a full cyclic subgroup of size q−a₁ minus0. The other coordinate fibres are entire cosets of cyclic subgroups. Applying(5) to any such Θ(q)-sized fibre gives E_r(A)=Ω_r(q^{2r−1}), not O_r(q^r). Inserting0 for exact-r padding only adds generators and does not fix this.

**Theorem12 stitching is also excluded at its balanced optimal scale.** Suppose the two input degrees are Θ(n), their diameters are r₁,r₂≥1, and their orders are Θ(n^{r₁}), Θ(n^{r₂}). Put r=r₁+r₂. The new connection set contains n₂S₁, which lies in the cyclic subgroup of order n₁. Thus

\[
E_r(A)\ge |S_1|^{2r}/n_1
=\Omega(n^{2r-r_1}),
\]

whereas the ambient order is Θ(n^r); the quotient grows as n^{r₂}. The conclusion applies to this stitching operation at the scale used for the optimal-order asymptotics, rather than asserting that every possible circulant construction has bad energy.

### Gaps

- Bounded covering density alone gives no bound on(2). No inspected source supplied bounded low-weight counts jointly with radius r for every fixed r.
- A concatenation that genuinely removes the growing affine fibres and retains all syndrome representations would be different from the excluded fixed-seed QM mechanism. No such all-order construction was derived.
- The circulant exclusions concern the exact fibre/stitching constructions inspected, not the entire degree–diameter problem. No theorem classifying all cyclic covers was asserted.

## Does an actual Hexagon result close either missing condition?

### Takeaway

Hexagon supplies a genuine moment-counting framework, but its controlled fibres are pattern occurrences, not the required r-sum syndrome fibres. The Sidon/autocorrelation result supplies upper constraints, not an all-order covering construction. The all-r1192 target remains unresolved.

### Cited Findings

- [Hexagon2611.00246v1](https://hexagonmath.org/abs/2611.00246v1), [primary PDF](https://hexagonmath.org/pdf/2611.00246v1), proves uniform convergence of the second factorial moment of length-s pattern counts in dual Melas words to1. Its proof expresses collisions through a norm form and bilinear Kloosterman sums; it also identifies quadratic-map fibres. The theorem is about these pattern counts, with first moment1−2^{−s}, rather than all r-fold sums of parity-check columns.
- [Hexagon2611.00395v1](https://hexagonmath.org/abs/2611.00395v1) improves an autoconvolution lower constant to1.337 and derives a size upper bound for sufficiently large-g generalized Sidon sets. This statement neither constructs full finite r-bases nor bounds their higher additive energies from above.
- The local audited finite reduction explicitly ends with the missing construction of full cyclic bounded-energy bases for every r≥3. Its finite moment-curve experiments are not an asymptotic coverage theorem. — `../../erdos1192-finite-reduction.tex` and `../../erdos1192-review.txt`.

### Inferences

The genuine methodological connection is to the energy side of the proposed coding interface: a Kloosterman/norm-form collision calculation can in principle control a specified low-weight word count or Fourier moment. The Hexagon Melas theorem cannot be cited as controlling A_{2j}(C) in(4), because its random variables count consecutive bit patterns, and no identity equating the two was found. Even a correct bounded moment estimate would leave the minimum syndrome multiplicity/covering condition to prove. The paper's desired Poisson profile is particularly different from a theorem that every fibre is nonempty.

The exact remaining finite object can be stated without relaxing any quantifier. For each fixed r≥3, one needs full cyclic r-bases at all large comparable scales with E_r≤K_r|G|, where K_r is independent of scale. Alternatively one needs the audited prime-field version C_p⊂F_p^r for all sufficiently large primes, using **unweighted** r-sums and E_r(C_p)≤K_rp^r. A binary covering-code construction would first have to supply (4) and then a valid additional group-transfer theorem.

The necessary condition(5) gives a concrete filter on any future proposal: every positive-fraction subset of the generators must have r-fold sumset of order at least a positive fraction of the ambient group. Appending an efficient-energy curve to an axis-based cover cannot repair the latter's high energy, because energy is monotone. Thus a successful construction must change the structured covering pieces, not merely supplement them.

**Verification completed.** `verify_coding_energy.py` checked(2) in1,024 exact cases: every subset of F₂³ for r=1,2,3,4, by comparing XOR convolution with codeweight enumeration. It also checked the affine energy and four-word formulas in dimensions1–4 and the stated F₂⁴ versus Z/16Z example. All checks passed; `coding_energy_checks.json` records the results. These checks support the finite identities, not an asymptotic existence or impossibility theorem. The root agent reran this same script successfully, including all1,024 cases and affine examples; that was a rerun verification, not an independently implemented checker.

Command used:

```powershell
& 'C:\Users\sunay\AppData\Local\Python\pythoncore-3.14-64\python.exe' 'research_notes/Hexagon additive matrix constructions/verify_coding_energy.py'
```

### Gaps

- No all-r bounded-energy covering family, binary or cyclic, was constructed.
- No genuine Hexagon theorem was found which simultaneously proves coverage and the required all-order energy. The coding comparison therefore supplies no full1192 solution.
- No next target or new search was started after this comparison. There are no pending solver/session handles.
