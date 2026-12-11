# Exact projector-rank thresholds for state-independent contextuality

> Superseded by `paper.tex` (2026-11-11). The paper replaces Lemma 5 below (torus covers of the 18-ray set, repeated projectors) by the Elford–Lisoněk family of parity proofs in R^4, which gives pairwise distinct projectors. This file is kept as the first draft.

Date: 2026-11-11. Status: complete proof by hand; every finite claim is also checked in exact arithmetic by `verify.py`. Not formalised in Lean. Not peer reviewed.

## 1. Where the problem comes from

- Kohlmeyer and Kruer disproved Erdős problem 108 with arc graphs (line digraphs of acyclic digraphs). Nguyen–Walczak, arXiv:2609.40192, give the exposition.
- Westberg (Zenodo 10.5281/zenodo.24074025, 9 Nov 2026) applied those arc graphs to quantum contextuality. He answered a conjecture of Höhn, Xu and Kleinmann (HXK, arXiv:2207.11183, Section 8): for every R there is an exclusivity graph that has state-independent contextuality (SIC) at some rank but at no rank up to R.
- Westberg states what he leaves open (his Section 6): the result does not "determine a prescribed exact minimum rank". This is the stronger requirement of HXK Section 7: graphs for which "rank r is sufficient for SIC, while for r−1 no representation with SIC can be found". HXK have only numerical evidence, and only for r = 2 and r = 3. A proved example exists for r = 2 (Xu–Yu–Kleinmann, New J. Phys. 23, 043025).

**Problem.** For every r, is there a graph whose smallest SIC rank is exactly r?

**Answer (Theorem 1 below).** Yes, for every r.

Two honest remarks on scope, before the proof.

1. The proof does **not** use the Kohlmeyer–Kruer theorem. Their arc graphs give "threshold above R" but cannot give an exact threshold: a graph with an r-fold colouring by q colours has chromatic number at most q, so the large-chromatic-number obstruction and efficiency at rank r exclude each other. The exact problem needs rigidity instead: odd cycles, Kochen–Specker parity proofs, covering graphs.
2. The rank-r representation that shows SIC assigns the same projector to several non-adjacent vertices. HXK's definition of a projective representation allows this (they use such representations themselves, Appendix A). A version with pairwise distinct projectors is not proved here.

## 2. Definitions (those of HXK)

All graphs are finite and simple. All Hilbert spaces are finite-dimensional and complex.

- A *projective representation* (PR) of a graph G on C^d assigns to every vertex v a nonzero orthogonal projector Π_v with Π_u Π_v = 0 for every edge uv. It has *rank s* if every Π_v has rank s.
- STAB(G) is the convex hull of the indicator vectors of independent sets. α(G,w) is the largest w-weight of an independent set.
- A PR *features SIC* if for no density matrix ρ the vector (tr ρΠ_v)_v lies in STAB(G).
- χ_f is the fractional chromatic number. G ∨ H is the disjunctive product: (u,v) ~ (u′,v′) iff u ~ u′ or v ~ v′.
- C_n is the cycle on Z_n with edges {j, j+1}.

## 3. Statement

**Theorem 1.** For every integer r ≥ 1 there is a finite graph F_r such that:

1. F_r has a rank-r PR (Π_v) on C^p, and weights W_v ≥ 0, with Σ_v W_v Π_v = λ·I and α(F_r, W) < λ. Hence every state violates the noncontextuality inequality Σ W_v p_v ≤ α(F_r, W); the PR features SIC, with SIC ratio at least λ/α(F_r,W) > 1.
2. For every s with 1 ≤ s < r and every rank-s PR of F_r, in any dimension, the maximally mixed state gives a vector in STAB(F_r). So no PR of rank below r features SIC.

Explicitly, for r ≥ 2: let D ≥ 4 be the least integer coprime to r, let a be an odd integer with N := 9a² ≥ 4(r−1)(2r+1) + 1, let B be the (D−4)-fold cone (Lemma 6) over the torus datum B_{3a} (Lemma 5), and F_r := B ∨ C_{2r+1}. Then p = D(2r+1) and the SIC ratio is at least λ/α₀ = 1 + 4/(D(N−1)).

For r = 1 take the 18-ray set of Cabello–Estebaranz–García-Alcaine; part 2 is empty.

## 4. Lemmas

**Lemma 1 (odd cycle).** Let (Q_j), j ∈ Z_{2r+1}, be projectors of rank m on C^d with Q_j Q_{j+1} = 0 for all j. Then d ≥ 2m + ⌈m/r⌉.

*Proof.* Let V_j be the range of Q_j and T_j := V_0 ∩ V_2 ∩ … ∩ V_{2j} for 0 ≤ j ≤ r. Both T_j ⊆ V_{2j} and V_{2j+2} lie in the orthogonal complement of V_{2j+1}, which has dimension d − m. So dim T_{j+1} ≥ dim T_j + m − (d − m). Hence dim T_r ≥ m − r(d − 2m). But T_r ⊆ V_0 ∩ V_{2r} = {0}, because 2r and 0 are adjacent. So d ≥ 2m + m/r, and d is an integer. ∎

**Lemma 2 (cube in STAB).** If 0 ≤ t ≤ 1/χ_f(G), then the constant vector t·1 lies in STAB(G).

*Proof.* Normalise an optimal fractional colouring to a probability distribution on independent sets; each vertex v is in the random set with probability m_v ≥ 1/χ_f(G). Keep each chosen vertex independently with probability t/m_v. The result is a random independent set containing each vertex with probability t. ∎

**Lemma 3 (products).** (a) For weights w on G and a on H, α(G ∨ H, w⊗a) ≤ α(G,w)·α(H,a). (b) χ_f(G ∨ H) ≤ χ_f(G)·χ_f(H).

*Proof.* (a) The two coordinate projections of an independent set S of G ∨ H are independent, and S lies in their product. (b) Products I × J of colour classes are independent in G ∨ H; multiply the two fractional colourings. ∎

**Lemma 4 (the cycle factor).** On C^{2r+1} with basis indexed by Z_{2r+1}, let E_j be the projector onto the coordinates jr, jr+1, …, jr+r−1. Then (E_j) is a rank-r PR of C_{2r+1}, Σ_j E_j = r·I, α(C_{2r+1}) = r, and χ_f(C_{2r+1}) ≤ (2r+1)/r.

*Proof.* The blocks of E_j and E_{j+1} are consecutive and have total length 2r < 2r+1, so they are disjoint. Since gcd(r, 2r+1) = 1, each coordinate lies in exactly r of the blocks. For each coordinate c the set I_c = {j : c ∈ block j} is independent (adjacent blocks are disjoint) and has r elements; the 2r+1 sets I_c cover every vertex r times. α(C_{2r+1}) = r is standard. ∎

**Definition (datum).** A *datum of dimension D with parameters (λ, α₀, T)* is a graph B with unit vectors x_b ∈ C^D (b ∈ V(B)), P_b := |x_b⟩⟨x_b|, and weights w_b ≥ 0 such that

- (D1) x_b ⊥ x_{b′} for every edge bb′;
- (D2) Σ_b w_b P_b = λ·I;
- (D3) α(B,w) ≤ α₀ < λ;
- (D4) B contains a clique of size D;
- (D5) χ_f(B) ≤ T.

**Lemma 5 (torus covers of the 18-ray set).** For every odd a ≥ 1 there is a datum of dimension 4 with N = 9a² and parameters λ = N/2, α₀ = (N−1)/2, T = 4 + 4/(N−1).

*Proof.* The CEG set consists of 18 rays in C^4 in 9 orthogonal bases (listed in `ceg.py`); each ray lies in exactly two bases and two bases share at most one ray. So the bases are the vertices and the rays are the edges of a 4-regular graph Γ₀ on 9 vertices. Γ₀ is isomorphic to K₃ □ K₃ = C₃ □ C₃ (`ceg.py` prints an isomorphism).

Let m = 3a and Γ = C_m □ C_m on Z_m², with N = m² vertices (odd) and 2N edges. Reduction mod 3 maps Γ onto Γ₀ and is a bijection on the four edges at each vertex. Give the edge e of Γ the ray x_e of its image edge. Then the four rays at each vertex of Γ form an orthonormal basis.

Let B = L(Γ), the line graph: vertices are the edges of Γ, adjacent when they share an endpoint. Take w ≡ 1.

- (D1): adjacent edges lie in a common basis.
- (D2): Σ_e P_e = ½ Σ_v Σ_{e∋v} P_e = ½ Σ_v I = (N/2)·I.
- (D3): an independent set of L(Γ) is a matching of Γ, which has at most ⌊N/2⌋ = (N−1)/2 edges because N is odd.
- (D4): the four edges at a vertex.
- (D5): the group G generated by the translations of Z_m² and the swap (x,y) ↦ (y,x) has order 2N and acts transitively on the 2N edges, hence simply transitively. Γ has a matching M₀ with (N−1)/2 edges: in every row match (0,1),(2,3),…,(m−3,m−2), then match the last column the same way. Each edge lies in exactly |M₀| = (N−1)/2 of the 2N matchings gM₀. Give each weight 2/(N−1). Every vertex of B is covered exactly once, with total weight 4N/(N−1). ∎

**Lemma 6 (coning).** From a datum of dimension D with parameters (λ, α₀, T) one obtains a datum of dimension D+1 with parameters (Dλ + α₀, (D+1)α₀, T+1).

Note that T − D and the sign of λ − α₀ are preserved: (Dλ + α₀) − (D+1)α₀ = D(λ − α₀).

*Proof.* Let e_0, …, e_D be the standard basis of C^{D+1} and J_i : C^D → e_i^⊥ the coordinate embedding. B′ has D+1 disjoint copies of B, with vertices (i,b), and D+1 further vertices a_0, …, a_D (apexes). Edges: the copies of the edges of B; a_i ~ (i,b) for all b; a_i ~ a_j for i ≠ j. Vectors: x′_{(i,b)} = J_i x_b and x′_{a_i} = e_i. Weights: w′_{(i,b)} = w_b and w′_{a_i} = α₀.

- (D1): J_i is an isometry with range e_i^⊥.
- (D2): Σ_i [λ(I − |e_i⟩⟨e_i|) + α₀|e_i⟩⟨e_i|] = (Dλ + α₀)·I.
- (D3): an independent set contains at most one apex. Without an apex its weight is at most (D+1)α₀. With a_i it avoids copy i, so its weight is at most α₀ + Dα₀.
- (D4): a D-clique of copy i together with a_i.
- (D5): T ≥ χ_f(B) ≥ D. Regard a fractional colouring of B of weight T as a schedule on a time interval of length T. Use a time line of length T+1: unit slots I_0, …, I_D, then a tail of length T − D. Colour a_i during I_i. Copy j runs its schedule during the D slots other than I_j and during the tail, total time T. At each moment the coloured set is a union of independent sets in different copies, plus at most one apex a_i whose own copy i is idle. So it is independent, and every vertex is covered for time at least 1. ∎

## 5. Proof of Theorem 1

Let r ≥ 2. Choose D, a, N as in the statement. Applying Lemma 5 and then Lemma 6 (D−4 times) gives a datum B of dimension D with λ > α₀ and

  T − D = 4/(N−1) ≤ 1/((r−1)(2r+1)).  (∗)

Let F = B ∨ C_{2r+1}.

**Part 1.** Put Π_{(b,j)} = P_b ⊗ E_j on C^D ⊗ C^{2r+1}, a projector of rank r, and W_{(b,j)} = w_b/r. If (b,j) ~ (b′,j′) then P_b P_{b′} = 0 or E_j E_{j′} = 0, so this is a PR of F. By (D2) and Lemma 4, Σ W Π = (Σ_b w_b P_b) ⊗ (Σ_j E_j/r) = λ·I. By Lemma 3(a), (D3) and α(C_{2r+1}) = r, α(F,W) ≤ α₀·1 < λ. For every state ρ, Σ W_v tr(ρΠ_v) = λ > α(F,W), so the vector of probabilities is outside STAB(F).

**Part 2.** Let 1 ≤ s < r and let (Π_v) be a rank-s PR of F on C^d. Let K be a D-clique of B (D4) and Q_j := Σ_{b∈K} Π_{(b,j)}. For fixed j the vertices (b,j), b ∈ K, are pairwise adjacent, so Q_j is a projector of rank sD. If j ~ j′ then all (b,j), (b′,j′) are adjacent, so Q_j Q_{j′} = 0. By Lemma 1,

  d ≥ 2sD + ⌈sD/r⌉.

Since gcd(D,r) = 1 and 0 < s < r, r does not divide sD, so ⌈sD/r⌉ ≥ sD/r + 1/r. Hence d ≥ sD(2r+1)/r + 1/r.

By Lemma 3(b), Lemma 4 and (D5), χ_f(F) ≤ T(2r+1)/r. With (∗),

  s·χ_f(F) ≤ sD(2r+1)/r + s(T−D)(2r+1)/r ≤ sD(2r+1)/r + 1/r ≤ d.

For the maximally mixed state every vertex has probability s/d ≤ 1/χ_f(F). By Lemma 2 this vector is in STAB(F). So the PR does not feature SIC. ∎

**Why the coprimality is needed.** If gcd(D,r) > 1, then for s = r/gcd(D,r) < r the bound of Lemma 1 has no rounding gain and the argument fails (the script shows this for r = 2, D = 4). Parity proofs exist only in even dimension, so even r needs an odd D; that is the purpose of Lemma 6.

## 6. Smallest instances (output of `verify.py`)

| r | D | N | vertices of F_r | dimension | SIC ratio ≥ |
|---|---|---|---|---|---|
| 2 | 5 | 81 | 4075 | 25 | 101/100 |
| 3 | 4 | 81 | 1134 | 28 | 81/80 |
| 4 | 5 | 225 | 20295 | 45 | 281/280 |
| 5 | 4 | 225 | 4950 | 44 | 225/224 |

The construction is not optimised for size or violation.

## 7. What the script checks, and what it does not

`python verify.py 2 3 4 5` builds the datum for each r and checks, with integers and fractions only: (D1) on every edge; (D2) as a matrix identity; (D4); that every colour class of the explicit fractional colouring is independent and every vertex is covered, giving T = D + 4/(N−1); the cycle facts of Lemma 4; the maximum matching size of the torus; and the final inequality 2sD + ⌈sD/r⌉ ≥ s·T(2r+1)/r for all s < r. For the 18-ray set it also computes the independence number by brute force.

Proved by hand only: Lemma 1, Lemma 2, Lemma 3, and the bound (D3) after coning.

## 8. Not claimed

- Pairwise distinct or faithful projectors in the rank-r representation (see remark 2 in Section 1).
- Representations with different ranks at different vertices. HXK define rank for uniform rank only and name the inhomogeneous case as future work; Part 2 covers uniform rank s < r.
- Minimality of the number of projectors or of the dimension.
- Priority. I searched on 2026-11-11 and found no proof of exact thresholds for r ≥ 3; Westberg's paper of 6 Nov 2026 lists it as not established. That is a search result, not a guarantee.

## 9. Sources

- Höhn, Xu, Kleinmann, arXiv:2207.11183 (definitions, Sections 7 and 8).
- Westberg, Zenodo 10.5281/zenodo.24074025 (Lemma 2 is his Lemma 2.2; the open point is in his Section 6).
- Nguyen, Walczak, arXiv:2609.40192; Kohlmeyer, Kruer, https://jenwin.io/papers/erdos108-arc-graphs.pdf.
- Cabello, Estebaranz, García-Alcaine, Phys. Lett. A 212 (1996) 183 (the 18 rays).
- Lemma 1 is the dimension count behind the known value 2 + 1/r of the projective rank of C_{2r+1} (Mančinska–Roberson).
