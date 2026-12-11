# Erdős #829: Integers with many representations as a sum of two cubes

**Problem.** Let R(n) count ordered pairs of nonnegative integers (a, b) with a³ + b³ = n. Is R(n) ≤ K (log 2n)^C for absolute constants K, C and every n ≥ 1? A sequence on which R(n) beats every fixed power of log n would disprove it. ([conjectures.io](https://conjectures.io/problems/erdos829-erdos-829), [formal statement](https://github.com/google-deepmind/formal-conjectures/blob/main/FormalConjectures/ErdosProblems/829.lean))

## Status: OPEN (active)

This folder is the most active problem in the project. The copy here is a snapshot taken on 11 December 2026. Work continues in the local `erdos-0829-sums-of-two-cubes/` folder, so newer files may exist there.

Start with these two documents:

1. [reports/Erdős 829 progress and remaining obstacles.md](<reports/Erdős 829 progress and remaining obstacles.md>) gives the overview: the exact reduction, what is proved, and the two open estimates.
2. [reports/Erdős 829 proof checklist.md](<reports/Erdős 829 proof checklist.md>) lists every result with links to its proof and checker. It also lists the remaining tasks.

## The reduction everything uses

Write n = d m³ with d cube-free. Dividing a positive pair by its gcd gives a primitive pair on the twist x³ + y³ = d, with reduced denominator q = m / gcd(a, b). Let P_d(q) count primitive pairs at d q³, and let D_d(m) count the divisors q | m with P_d(q) > 0. Then

U(d m³) = Σ_{q | m} P_d(q), so D_d(m) ≤ U(d m³) ≤ D_d(m) · max_q P_d(q).

- **Estimate A:** bound P_d(q) by a fixed power of log n.
- **Estimate B:** bound D_d(m), the number of occupied denominators, by a fixed power of log n.

Together they prove the conjecture, and each one is necessary.

## What is proved here (unrefereed)

- For every n: log max(1, R(n)) ≤ (0.312418 + o(1)) log n / log log n. The target is O(log log n).
- For occupied denominators the same-scale coefficient is at most 0.165.
- Bounded rational rank gives a fixed logarithmic power. On a set of cube-free d of relative density at least 99.999%, one logarithm suffices for every multiplier m.
- Constructions: at least c (log X)³ integers up to X have four primitive positive representations, and at least c′ Y^{1/15} square-free twists up to Y have rank ≥ 4. On the Elkies–Rogers rank-11 twist, infinitely many n have ≫ (log n)^{11/13} occupied denominators. So any valid exponent satisfies C ≥ 11/13.
- Estimate B holds whenever s[1 + log(1 + r/s)] ≤ K log(2 + log(2 d m³)), where r is the rank spanned by the witnesses and s = ω(m).
- A demonstrated obstruction to Estimate A: some inputs have zero primitive pairs but exp(Ω(log N / log log N)) candidate sums that pass every local test used so far. Any proof of A must use more global information.

The manuscript [paper/primitive-divisors-and-multiple-representations.tex](paper/primitive-divisors-and-multiple-representations.tex) (with PDF and `companion-source.zip`) writes up the sharp primitive-divisor bound and the two constructions.

## What remains open

- **Estimate A** uniformly over all d and q. The local tests over-count, so this needs a new global ingredient. See section A of the progress report and [research_notes/Coupling constraints for Estimate A/](<research_notes/Coupling constraints for Estimate A/>).
- **Estimate B** when the rank r and the prime support s of the witnesses grow together. See section B of the progress report, [reports/Occupied denominators in Estimate B.md](<reports/Occupied denominators in Estimate B.md>) and [research_notes/Occupied denominators in Estimate B/](<research_notes/Occupied denominators in Estimate B/>).
- Conditional routes exist and are recorded in the checklist: uniform rank bounds, or Vojta's height conjecture for A. These are hypotheses, not proofs.

## Layout

| Path | Contents |
|---|---|
| `reports/` | Round summaries. Start with the progress report and the proof checklist above. |
| `notes/` | 150+ research notes. Long descriptive titles name the technique, and subfolders hold multi-file rounds. Notes whose titles claim a "solution" or "full closure" are drafts superseded by the progress report: read the report before relying on any of them. |
| `research_notes/` | Four rounds first kept outside this folder: Estimate A coupling, Estimate B occupied denominators, cube sums with many representations, and the novelty audit. They were moved in on 11 December 2026 and their links were rewritten to resolve here. |
| `code/` | 85 checkers. `check_829_*.{mjs,py,gp}` verify specific notes; `verify-*.{mjs,py}` verify examples and constructions. |
| `scratch/` | Four exploratory Node scripts for the Estimate B parameter search, 7 December 2026. |
| `paper/` | Manuscript source, PDF and companion source archive. |
| `Erdos829.lean` | Standalone Lean 4 file (standard library only; checked with Lean 4.19.0). It records the target and kernel-checked elementary facts. Statements inside `namespace Statements` are definitions, not proofs. |

## Running the checks

Each checker's header names the note it verifies. Run from this folder:

```sh
node code/check_829_large_prime_factors.mjs     # Node.js 18+, no packages
python code/check_829_translated_heights.py     # Python 3; a few scripts need numpy/scipy
gp -q code/check_829_cube_classes.gp            # PARI/GP 2.15+
lean Erdos829.lean                              # Lean 4.19, no Mathlib
```

## How to continue (for a future LLM or researcher)

1. Read the progress report, then the checklist. Treat every claim as unrefereed. Many notes come with an adversarial review or audit, so read it before building on the note.
2. Pick one of Estimate A or Estimate B. The checklist names the precise missing lemma for each route and the barriers already found. Do not retry a route recorded as obstructed.
3. Write new results as a note in `notes/` with a checker in `code/`. Then add a line to the checklist and update the progress report.

No novelty or priority review beyond the [novelty audit](<reports/Erdős 829 novelty audit.md>) has been done.
