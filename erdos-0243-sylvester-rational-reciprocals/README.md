# Erdős #243: rational reciprocal sums with Sylvester-like growth

**Problem.** Let a₁ < a₂ < … be positive integers with a_{n+1}/a_n² → 1 and Σ 1/a_n ∈ ℚ. Must a_{n+1} = a_n² − a_n + 1 for all large n? ([erdosproblems.com/243](https://www.erdosproblems.com/243), [conjectures.io](https://conjectures.io/problems/erdos243-erdos-243))

## Status: OPEN

Write S = p/s, D_n = s∏_{j<n} a_j, and C_n = D_n Σ_{j≥n} 1/a_j. These give the integer state recurrences D_{n+1} = a_n D_n and C_{n+1} = a_n C_n − D_n. The notes prove only restricted results:

| Note | Result |
|---|---|
| `notes/erdos243-loglog-barrier.tex` | **COND.** If the numerator increments are eventually ≤ α log log C_n + O(1) with α ≤ 1/log 2, the tail is eventually Sylvester. Also sieve and CRT constraints on the denominator prime support. |
| `notes/erdos243-polynomial-obstruction.tex` | Excludes some exact numerator patterns, including jumps much larger than log log. Finite-state modular exclusions, verified computationally. |
| `notes/erdos243-quadratic-exclusion.tex` | Restricted exclusion of quadratic numerator profiles, using gcd stabilisation and a square obstruction. |
| `notes/erdos243-quadratic-rate.tex` | Irrationality under the much stronger rate a_n²/a_{n+1} = 1 + 2/n + o(n⁻²). Uses two Magma integral-point computations (`results/erdos243-elliptic-magma-certified.xml`). |
| `notes/erdos243-reduced-periodic-errors.tex` | Rules out eventually periodic signed errors and two bounded error alphabets. |
| `notes/erdos243-small-alphabet.tex` | Necessary switching conditions for the alphabet {−1, −3}. Exact search of 140,000 rational starts: all reach zero error. |
| `notes/erdos243-counterexample-search.tex` | No infinite counterexample. Six computed rational starts all enter a Sylvester tail. |

The rational-tail framework is from Koizumi (2026). No novelty claim has been checked.

## Layout

`notes/` holds the write-ups and adversarial reviews (`*-review.txt`). The prompts given to reviewers are in `notes/review-prompts/`. `code/` holds Node/Magma verifiers. `results/` holds their outputs.

## ErdosGPT progress mapped 2026-11-19

Conditional rigidity and polynomial, quadratic and periodic-error exclusions; newer exact rational dynamics and modular necessary-state certificates do not settle the sequence problem.

These are workspace results and source-audit outcomes. Status dates and attribution in the linked notes govern; this import is not a new mathematical or live catalogue review. Read accompanying reviews before using a draft claim.

### Files

- [erdos243-counterexample-search.tex](notes/erdos243-counterexample-search.tex)
- [erdos243-loglog-barrier.tex](notes/erdos243-loglog-barrier.tex)
- [erdos243-polynomial-obstruction.tex](notes/erdos243-polynomial-obstruction.tex)
- [erdos243-quadratic-exclusion.tex](notes/erdos243-quadratic-exclusion.tex)
- [erdos243-quadratic-rate.tex](notes/erdos243-quadratic-rate.tex)
- [erdos243-reduced-periodic-errors.tex](notes/erdos243-reduced-periodic-errors.tex)
- [erdos243-small-alphabet.tex](notes/erdos243-small-alphabet.tex)
- [243_dynamics.md](../meta/erdosgpt/research_notes/Hexagon%20finite%20witness%20routes/243_dynamics.md)
- [Hexagon finite witness routes.md](../meta/erdosgpt/reports/Hexagon%20finite%20witness%20routes.md)
- [workspace_and_proofs.md](../meta/erdosgpt/research_notes/Erdos%20theorem%20transfer%20investigation/workspace_and_proofs.md)

Scripts and their saved outputs are indexed together in the [complete problem inventory](../meta/erdosgpt/PROBLEM_INDEX.md#erdos-0243). The source snapshot retains sibling files and the original `tasks/` and `research_notes/` layout so script-relative reads remain valid.

See the [import and verification record](../meta/erdosgpt/README.md) for execution instructions, provenance and limits.
