# Marcus–de Oliveira determinant conjecture

**Problem.** For normal n×n matrices A and B with eigenvalues a_i and b_i, det(A + B) lies in the convex hull of the permutation products ∏_i (a_i + b_σ(i)). One exactly certified counterexample would refute it.

## Status: OPEN. No counterexample found.

`code/mdo-search.mjs` samples unitaries U. Half of them come from the Drury skew-conference family and half are random Givens products. It then optimises the spectra, computing the signed gap between det(diag(a) + U diag(b) U*) and the permutation-product polygon. A positive gap would be a numerical candidate. The latest batch ran 1,000 restarts. Its best normalised gap was −0.0024, so it produced no positive candidate. All runs are floating point, with no certificate either way. The method and how to rerun it are in [notes/mdo-search-notes.txt](notes/mdo-search-notes.txt):

```bash
node code/mdo-search.mjs --distinct 1000
```

The batch outputs are in `results/`.

## 13–14 November 2026 rounds (uploaded 11 December 2026)

[results/mdo-current-pass-summary.json](results/mdo-current-pass-summary.json) indexes these rounds. They found no counterexample and do not prove the conjecture.

**Exact reductions.** [notes/mdo-hull-reductions.tex](notes/mdo-hull-reductions.tex) proves two of them:

- the partial-product hull recurrence P(k,J) = conv ∪_j (a_k + b_j) P(k−1, J∖{j}), which replaces the n! permutation products with 2^n hull states;
- an equivalent linear program when one eigenvalue moves.

**Floating-point searches.** Each script is in `code/` and writes dated JSON to `results/` (`131126` = 13 Nov, `141126…` = 14 Nov):

- `mdo-spectral-lp.py` alternates fixed unitaries with spectral LP steps. `mdo-spectral-lp-verify.py` recomputes the saved gaps without NumPy or SciPy.
- `mdo-hull-unitary.py` and `mdo-hull-coordinate.py` run hull dynamic programming with unitary ascent and coordinate LPs, up to order 14.
- `mdo-joint-search.py` alternates both kinds of step.
- `mdo-conference-spectral.py` searches the skew-conference family. In that family the stronger compound-matching conjecture fails, but MOC does not.
- `mdo-circle-tangent.py` tests a first-order condition at common-circle spectra.

Every best normalised signed gap stayed ≤ 0, up to about −10⁻¹⁵ at order 10. Related boundary first-jet work, including a first-order theorem for one quaternion family, is in `meta/erdosgpt/reports/Hexagon boundary jet attacks.md` and `meta/erdosgpt/reports/Hexagon matrix counterexample routes.md`.

To continue, look for a counterexample near the boundary cases recorded in the summary. Any positive gap needs an exact certificate. Alternatively, try to prove MOC for a structured unitary family by using the hull recurrence.
