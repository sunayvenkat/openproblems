# Höhn–Xu–Kleinmann: exact projector-rank thresholds for state-independent contextuality

**Problem.** Höhn, Xu and Kleinmann (HXK, arXiv:2207.11183, Section 7) ask for exclusivity graphs where rank r is enough for state-independent contextuality (SIC) and rank r−1 is not. They had only numerical evidence, and only for r = 2 and r = 3. A proved example existed only for r = 2 (Xu–Yu–Kleinmann, New J. Phys. 23, 043025). Westberg (Zenodo 10.5281/zenodo.24074025, 9 Nov 2026) used the Kohlmeyer–Kruer arc graphs from the Erdős #108 disproof to show that SIC can need rank above any R. He states that his method does not give an exact minimum rank (his Section 6).

**Question.** For every r, is there a graph whose smallest SIC rank is exactly r?

## Status: PROVED here (2026-11-11), not peer reviewed, not formalised

**Theorem 1 (paper.tex).** For every r ≥ 1 there is a finite graph F_r with these two properties:

1. F_r has a projective representation by pairwise distinct rank-r projectors that features SIC.
2. No representation of F_r by projectors of one common rank s < r features SIC, in any dimension. In each such representation the maximally mixed state is noncontextual.

**Construction.** F_r = B ∨ C_{2r+1}. This is the disjunctive product of an odd cycle with a rank-one contextuality set B. The fractional chromatic number of B exceeds its dimension by an arbitrarily small amount. B comes from the Elford–Lisoněk family of Kochen–Specker parity proofs in R^4. A coning step raises the dimension by one.

**Proof outline.**
- Lemma 1 (odd cycle): rank-m projectors along C_{2r+1} need dimension d ≥ 2m + ⌈m/r⌉.
- Lemma 2: t·1 lies in STAB(G) when t ≤ 1/χ_f(G).
- Lemma 3: α and χ_f are submultiplicative under ∨.
- Lemma 4: the cycle factor has a rank-r representation with Σ E_j = r·I.

Combining these gives SIC at rank r and the maximally-mixed-state obstruction at every rank s < r.

**Scope limits (paper.tex, "Scope and open points").**
- Part 2 covers only uniform rank. Mixed ranks, all below r, are not decided.
- The rank-r representation is not claimed to be faithful.
- Nothing is claimed for ranks s > r that are not multiples of r.
- Sizes and violation ratios are far from optimal.

## Files

| File | What it is |
|---|---|
| `paper.tex`, `paper.pdf` | **Current version.** Manuscript using the Elford–Lisoněk base, so the projectors are pairwise distinct. Includes an AI-disclosure section. |
| `PROOF.md` | First draft. Its base is a torus cover of the Cabello–Estebaranz–García-Alcaine 18-ray set, which repeats projectors. **Superseded by paper.tex**; kept because its lemmas and explicit parameters (D, a, N) are written out in full. |
| `verify.py` | Exact rational check of every finite claim in PROOF.md: `python verify.py [r ...]` (default 2 3 4 5). Needs numpy and networkx. |
| `verify_el.py` | Check of the paper.tex construction: `python verify_el.py [r ...]` (default 2..6). Combinatorial claims are exact; vector identities are floating point (tol 1e-9). |
| `ceg.py` | The CEG 18-ray / 9-basis KS set in C^4 and its basis graph. Imported by verify.py. |

## What still needs doing

- An independent human check of Lemmas 1–3, condition (D3), and the final deduction. These are proved on paper only, with no script.
- Literature priority check against anything posted after Nov 2026.
- Optional: formalise in Lean, settle the mixed-rank case, and find smaller F_r.

Related work in this repo: [kochen-specker-3d-order-24](../kochen-specker-3d-order-24/) is the same research thread (Erdős #108 arc graphs, applied to contextuality).
