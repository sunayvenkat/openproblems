# Erdős #143: Dilation separation and reciprocal-logarithmic weight

**Problem.** Or
$$
\sum_{x \in A} \frac{1}{x \log x} < \infty,
$$ ([catalogue](https://conjectures.io/problems/erdos143-erdos-143-parts-ii))

## Status: Proof drafts / prior disproof

## ErdosGPT progress mapped 2026-11-19

Two manuscripts extend Apicella's existing private-prime counterexample with algebraic independence and rational-power separation, and with contrasting rational dilations. Finite arithmetic checks do not certify the infinite constructions; expert acceptance and priority are unverified.

These are workspace results and source-audit outcomes. Status dates and attribution in the linked notes govern; this import is not a new mathematical or live catalogue review. Read accompanying reviews before using a draft claim.

### Files

- [erdos143-paper.pdf](papers/erdos143-paper.pdf)
- [main.tex](papers/01-algebraic-independence/main.tex)
- [main.tex](papers/02-contrasting-dilations/main.tex)
- [erdos143-paper.tex](papers/erdos143-paper.tex): LaTeX source of `erdos143-paper.pdf` (added 11 December 2026).

### Working drafts, reviews and checks (added 11 December 2026)

These files were in the local workspace root and are uploaded here unchanged.

- `notes/erdos143-counterexample.tex`: verification of Apicella's rational counterexample, with an alternative analytic argument. [erdos143-review.txt](notes/erdos143-review.txt) reviews it.
- Extension drafts, each followed by its adversarial review:
  - [erdos143-algebraically-independent.tex](notes/erdos143-algebraically-independent.tex) → [review](notes/erdos143-algebraic-extension-review.txt)
  - [erdos143-power-separated.tex](notes/erdos143-power-separated.tex) → [review](notes/erdos143-power-separated-review.txt)
  - [erdos143-rational-power-separated.tex](notes/erdos143-rational-power-separated.tex) → [review](notes/erdos143-rational-power-review.txt)
  - [erdos143-common-translate.tex](notes/erdos143-common-translate.tex) and [erdos143-common-translate-powers.tex](notes/erdos143-common-translate-powers.tex) → [review](notes/erdos143-common-translate-review.txt)
  - [erdos143-contrasting-ratios.tex](notes/erdos143-contrasting-ratios.tex) → [review](notes/erdos143-contrast-review.txt)
- `results/*.json`: saved outputs of the finite arithmetic checks. The scripts that wrote them are in `meta/erdosgpt/erdos143-*-check.py`.
- [novelty-audit/REPORT.md](novelty-audit/REPORT.md): a novelty check of the joint extension against Apicella's work and the wider literature, dated 14 November 2026, with three supporting notes. Its links still point to the original workspace paths, and the drafts it cites are in `notes/` above.
- [lean/README.md](lean/README.md): an unfinished Lean 4 formalization of the common-translate extension. The main existence proposition is stated but **not proved**. It expects Lean 4.35.0-rc2, Mathlib and a patched Formal Conjectures snapshot in `../.research-tools/`. Neither snapshot is uploaded. The patch is kept at `meta/erdosgpt/.research-tools/formal-conjectures-audit-fixes.patch`.

To continue: finish the Lean proof in `lean/Erdos143Extension.lean`, or have an expert referee `papers/01-algebraic-independence` and `papers/02-contrasting-dilations` against the reviews listed above.

Scripts and their saved outputs are indexed together in the [complete problem inventory](../meta/erdosgpt/PROBLEM_INDEX.md#erdos-0143). The source snapshot retains sibling files and the original `tasks/` and `research_notes/` layout so script-relative reads remain valid.

See the [import and verification record](../meta/erdosgpt/README.md) for execution instructions, provenance and limits.
