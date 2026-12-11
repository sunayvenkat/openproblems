# Marcus's block-permanent conjecture

**Problem.** Let A ∈ ℂ^{mk×mk} be Hermitian PSD, split into m×m blocks A_ij of size k×k, and let G_ij = per(A_ij). Conjecture: per(A) ≥ per(G). For k ≥ 2 with positive definite diagonal blocks, equality should hold iff every off-diagonal block is zero. ([conjectures.io](https://conjectures.io/problems/fulloldproblemscatalog-marcusblockpermanent-conjecture), [problem list](https://yair-lavi.com/mincs-list/conjecture-9/index.html))

## Status: OPEN in general. Three cases proved here.

| (m,k) | Result | Where |
|---|---|---|
| (3,2) | **PROVED**, with the equality case: explicit positive-integer SOS for three quadratic forms in ≤ 5 variables, plus a projection argument | `notes/marcus-three-pairs-proof.tex` |
| (4,2), (3,3) | **PROVED**, with the equality case: exact rational SOS certificates, verified by two independent implementations | `notes/marcus-further-cases-proof.tex`, `results/marcus-invariant-exact-4-6.json`, `results/marcus-invariant-exact-3-9-k3.json` |
| general | OPEN. A natural stronger inductive inequality **fails** (exact counterexample). | `notes/marcus-induction-obstruction.tex` |

Re-verify a certificate (Node built-ins and BigInt only):

```bash
node code/marcus-invariant-verify.mjs results/marcus-invariant-exact-4-6.json
```

Other material:
- `notes/marcus-goal-state.txt`: running state and how to read the certificates.
- `notes/marcus-block-working.tex`, `notes/marcus-amplification-interpolation.tex`, `notes/marcus-reflection-experiments.tex`: working notes.
- `code/`: counterexample searches (block, chaos, replica, spectral, Gaussian interpolation, vector SDP) and the SDP certificate pipeline. Their outputs are in `results/`.

### 13–14 November 2026 searches (uploaded 11 December 2026)

These later rounds found no counterexample and proved no new case. The updated `notes/marcus-goal-state.txt` logs each run, its best value and the routes not to repeat.

- `code/marcus-endpoint-spectral.py`: tests a dimension-uniform endpoint inequality, with 1,100 restarts over (m,k,r) = (3,2,6), (4,2,7), (3,3,6), (5,2,8), (5,3,4). No negative value appeared beyond roundoff. A negative value would not refute Marcus anyway.
- `code/marcus-split-spectral.py`: one-linear-factor Rayleigh minimisation on the real Marcus domain.
- `code/marcus-binary-replica-correction.py`: an independent moment check of the fourth-cumulant correction now added to `notes/marcus-amplification-interpolation.tex`. The correction can be negative on a nonsplit feature polynomial, but that is not a Marcus counterexample.
- `code/marcus-theta-transfer.py`: tensor-network tests on three disjoint paths with shared endpoints.
- `code/marcus-fano-search.mjs`: a Fano-plane structured search.
- `code/marcus-block-search.mjs` now takes an optional support mask.

Each script's outputs are in `results/` with the run date in the filename (`131126` means 13 November 2026). See also `meta/erdosgpt/reports/Hexagon matrix counterexample routes.md` and its `research_notes/` folder, which tested both Marcus conjectures with permanent/Fock and mixed-determinant frameworks. That round proved one restricted order-four specialisation and found no counterexample.

To continue, read `notes/marcus-goal-state.txt` first. One route is to push the exact SOS pipeline to the next unproved (m,k) (`code/marcus-invariant-sdp.py` → `code/marcus-invariant-certify.py` → `code/marcus-invariant-verify.mjs`). Alternatively, find a proof strategy that avoids the failed inductive inequality.

No novelty check has been done.
