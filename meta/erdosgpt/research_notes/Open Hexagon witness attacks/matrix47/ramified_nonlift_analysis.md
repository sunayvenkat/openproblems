# Ramified characteristic-zero lifting obstruction for the five F₂ schemes

This is a complete obstruction to a particular framework, **not** a solution of the catalogue's complex rank-47 problem. The five schemes are those in [Hexagon 2611.00375v1](https://hexagonmath.org/pdf/2611.00375v1). Their data were extracted into `schemes.json` by the framework audit.

## Exact independently checked tangent calculation

For each of AT47, KM47, C3, C4 and C5:

| Quantity | Exact value |
|---|---:|
| Factor-entry variables | 2256 |
| Tensor-coefficient equations | 4096 |
| Jacobian rank over F₂ | 2117 |
| Jacobian kernel dimension | 139 |
| Listed infinitesimal gauge generators | 142 |
| Rank of their span over F₂ | 139 |

The independent standard-library program `verify_gauge_span.py` rebuilds both the Jacobian and the gauge generators directly from the bit-encoded schemes, checks that every gauge generator lies in the Jacobian kernel, computes both ranks, and asserts equality of the spaces. Its output is `gauge_span_results.json`. This agrees with the separate full mod-4 calculation in `lift_mod4.py` and the root agent's independent gauge calculation.

There are 94 term-scaling directions (two independent inverse scalings for each of 47 terms) and 48 matrix directions from GL₄³. The three linear dependencies leave rank 139. Merely counting these expected dimensions would be insufficient: in characteristic two the stabilizer could have infinitesimal directions. The direct rank computation removes that concern.

The separate mod-4 computation produces, for each scheme, an explicit binary row vector λ such that λJ=0 and λD=1, where

    F(x) = sum_t a_t ⊗ b_t ⊗ c_t − T,
    D = F(x₀)/2 mod 2,

and x₀ is the binary integer representative of the F₂ scheme. Thus D is not in the image of J. Here T = Σ E_ij ⊗ E_jk ⊗ E_ki is the integer matrix-multiplication tensor. This obstruction allows every factor entry to vary, including entries initially zero.

## General ramified nonlifting lemma

Let F be a polynomial system over Z, x₀ an integer point satisfying F(x₀)≡0 mod 2, and J its Jacobian at x₀ over F₂. Suppose:

1. A group H defined over Z acts on the variables, preserves the exact zero set F=0, and has elementary local elements realizing all of its infinitesimal action directions.
2. The infinitesimal H-orbit at x₀ spans ker J over F₂.
3. D=F(x₀)/2 mod 2 does not belong to im J.

Then there is no solution x of F(x)=0 over **any mixed-characteristic (0,2) discrete valuation ring O** whose reduction is x₀. The residue field k may be any extension of F₂. Completeness and perfection of k are unnecessary.

### Proof

Let π be a uniformizer of O and e=v_π(2), so 2=uπ^e with u a unit. The rank identities and the dual obstruction remain valid after scalar extension F₂→k.

Suppose x is a solution with x≡x₀ mod π. We successively apply elements of H(O) to arrange

    x ≡ x₀ mod π^s

for s=1,2,…,e. For e=1 there is nothing to do. Given the congruence for s<e, write x=x₀+π^s v. Taylor expansion modulo π^{s+1} gives

    0 = F(x) ≡ F(x₀)+π^s Jv ≡ π^s Jv  (mod π^{s+1}),

because F(x₀) is divisible by 2 and e≥s+1. Higher Taylor terms vanish since 2s≥s+1. Thus the residue of v lies in ker J, hence is an infinitesimal gauge direction. Choose an elementary gauge element congruent to the identity modulo π^s whose action on x₀ is −π^s v modulo π^{s+1}. Its action on x has the same first-order correction, so the new solution is congruent to x₀ modulo π^{s+1}. The gauge action preserves F=0 exactly. This completes the finite induction.

Now x=x₀+π^e w. Taylor expansion modulo π^{e+1}, followed by division by π^e, yields over k

    0 = uD + Jw.

The terms quadratic in π^e disappear because 2e≥e+1. Apply the explicit dual vector λ: the right side becomes u, a nonzero residue. This is a contradiction. ∎

### Why the group hypotheses hold here

For each term use inverse unit scalings, for example

    (a_t,b_t,c_t) ↦ (s a_t,s^{-1}b_t,c_t)
    (a_t,b_t,c_t) ↦ (s a_t,b_t,s^{-1}c_t).

For the matrix action use

    (a_t,b_t,c_t) ↦ (P a_t Q^{-1}, Q b_t R^{-1}, R c_t P^{-1}).

The latter fixes T over every commutative ring, by direct cancellation of the three contracted matrix indices. In a DVR, I+π^s M is invertible, and 1+π^s α is a unit. These elements realize the 142 elementary tangent directions used in the computation. Products of elementary elements realize their arbitrary k-linear combinations to first order. They preserve the exact tensor identity, so the induction does not rely on a merely approximate symmetry.

The same conclusion holds if the reduction lies in the orbit of one of the five schemes under GL₄(k)³, individual factor rescalings, and the tensor's cyclic/transpose symmetries: the matrices, units and discrete symmetries can be lifted to O, and an inverse action first reduces to the displayed representative. All ranks and the obstruction then apply unchanged.

The tangent hypothesis is essential. For f(z)=z²+1 at z₀=1 modulo 2, no root exists modulo 4, yet z=i is a root in the ramified extension Z₂[i]. Its Jacobian is zero, so its nonzero tangent direction cannot be removed by a gauge action. The verified equality ker J = gauge image is what prevents this escape in the five matrix schemes.

## Extension to projective term reductions and apparent poles

The same independent program checks that the 47 rank-one tensor vectors of each scheme are linearly independent over F₂: their span has dimension 47. This strengthens the scope beyond a particular choice of integral factor coordinates.

Suppose a rank-47 identity over the fraction field K of O has **projective factor directions** reducing to one of the five displayed configurations, after the actual tensor symmetries and term permutation. Factor entries in the original identity are allowed to have poles. Normalize each of the three factors of each term to a primitive integral vector; absorb all resulting scalars into a weight w_t∈K. Unit rescalings arrange that the reductions of these primitive vectors equal the displayed binary factor vectors. Then the identity has the form

    T = sum_t w_t A_t ⊗ B_t ⊗ C_t,

with A_t,B_t,C_t integral and with the known 47 tensor vectors as reductions.

Choose 47 tensor coordinates giving an invertible 47×47 minor of the reduced rank-one columns. The same minor over O has unit determinant. Restricting the tensor identity to these coordinates and solving this square linear system shows that **all w_t lie in O**, regardless of their original apparent valuations. Reducing the full identity now gives

    T̄ = sum_t w̄_t a_t ⊗ b_t ⊗ c_t.

The displayed F₂ identity already expresses T̄ as the sum of all 47 columns. Their linear independence over k therefore forces w̄_t=1 for every t. Every weight is a unit and can be absorbed into A_t. This produces an integral lift reducing to the known scheme, contradicted by the ramified nonlifting lemma.

Consequently, neither powers of two in term weights nor rescaling individual factors can rescue a characteristic-zero identity while retaining one of these five projective term configurations. A possible characteristic-zero scheme must reduce to **different or colliding projective directions**, rather than merely a different normalization of the published directions.

## Consequences and limits

* No scheme in any of these five residual classes lifts to characteristic zero with good integral reduction at 2, **even after arbitrary ramification or residue-field extension**.
* In particular, a fixed-support search with coefficients 0, ±1, ±i cannot succeed. All four nonzero Gaussian units reduce to 1 modulo (1+i); a putative identity would define precisely the excluded DVR lift. A fourth-root phase SAT search is therefore unnecessary once the gauge-span calculation is checked.
* Changing the F₂ representative by the actual tensor symmetries cannot remove this obstruction. The tensor isotropy used here is GL₄³ with the stated discrete symmetries. An arbitrary GL₁₆³ transformation generally changes T itself and is not a symmetry of this fixed problem.
* This does **not** exclude a complex rank-47 identity with a different projective reduction at 2, a different F₂ decomposition, or a degeneration involving collisions/cancellations of different projective directions. The five classes are the known public/search classes, not a proved classification of every F₂ rank-47 decomposition. The preceding argument does exclude mere scalar poles when the projective directions remain one of those five configurations.
* A rigorously proved 2-adic solution **would imply complex existence**: a finite polynomial system over Q having a point in a characteristic-zero extension has a point over Q-bar by the Nullstellensatz. Producing an explicit finite identity would additionally require reconstruction. Neither form of positive existence is obtained here, because these integral branches are obstructed.

The obstruction closes the proposed direct/ramified lifting routes from the five Hexagon schemes. It does not establish either side of [the complex at-most-47 target](https://conjectures.io/problems/math30catalog-source16).
