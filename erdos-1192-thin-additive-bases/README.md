# Erdős #1192: thin bases with bounded mean-square representations

**Problem.** For each r ≥ 2, is there A ⊆ ℕ₀ such that rA contains all large integers and Σ_{n≤x} f_{r,A}(n)² = O(x)? Here f_{r,A}(n) counts ordered representations. Ruzsa (1990) proved the case r = 2. ([conjectures.io](https://conjectures.io/problems/erdos1192-erdos-1192))

## Status: OPEN

[notes/erdos1192-finite-reduction.tex](notes/erdos1192-finite-reduction.tex) proves two things:
- an energy triangle inequality, E_r(∪B_j)^{1/2r} ≤ Σ E_r(B_j)^{1/2r};
- an **exact finite reformulation**: such an A exists iff there are uniformly bounded-energy finite families at every dyadic scale.

This removes a proposed gluing obstruction, but it does not construct the needed finite families. `code/erdos1192-curves.mjs` is an exploratory construction search, with output in `results/`. `notes/erdos1192-review.txt` is the adversarial review.

## ErdosGPT progress mapped 2026-11-19

Exact finite reformulation supplemented by curve energy identities, explicit coverage failures, fixed-prime/pruning obstructions, torus-cover and complement audits. Low energy alone does not give an all-order asymptotic basis.

These are workspace results and source-audit outcomes. Status dates and attribution in the linked notes govern; this import is not a new mathematical or live catalogue review. Read accompanying reviews before using a draft claim.

### Files

- [erdos1192-finite-reduction.tex](notes/erdos1192-finite-reduction.tex)
- [Hexagon additive matrix constructions.md](../meta/erdosgpt/reports/Hexagon%20additive%20matrix%20constructions.md)
- [Hexagon circle and saturation routes.md](../meta/erdosgpt/reports/Hexagon%20circle%20and%20saturation%20routes.md)
- [Hexagon covering and polynomial routes.md](../meta/erdosgpt/reports/Hexagon%20covering%20and%20polynomial%20routes.md)
- [coding_bases.md](../meta/erdosgpt/research_notes/Hexagon%20additive%20matrix%20constructions/coding_bases.md)
- [finite_higher_curves.md](../meta/erdosgpt/research_notes/Hexagon%20additive%20matrix%20constructions/finite_higher_curves.md)
- [sidon_saturation.md](../meta/erdosgpt/research_notes/Hexagon%20circle%20and%20saturation%20routes/sidon_saturation.md)
- [review_unmixed.md](../meta/erdosgpt/research_notes/Hexagon%20covering%20and%20polynomial%20routes/review_unmixed.md)
- [unmixed_products.md](../meta/erdosgpt/research_notes/Hexagon%20covering%20and%20polynomial%20routes/unmixed_products.md)
- [torus_cover.md](../meta/erdosgpt/research_notes/Hexagon%20cyclic%20product%20covers/torus_cover.md)

Scripts and their saved outputs are indexed together in the [complete problem inventory](../meta/erdosgpt/PROBLEM_INDEX.md#erdos-1192). The source snapshot retains sibling files and the original `tasks/` and `research_notes/` layout so script-relative reads remain valid.

See the [import and verification record](../meta/erdosgpt/README.md) for execution instructions, provenance and limits.
