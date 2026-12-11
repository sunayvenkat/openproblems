# Smallest Kochen–Specker set in dimension 3: is there one with 24 vectors?

**Problem.** Find the minimum number of vectors in a Kochen–Specker (KS) set in R^3 or C^3.
- Upper bound: 31 (Conway–Kochen).
- Lower bound: 24. Li–Bright–Ganesh (IJCAI 2024, arXiv:2306.13319) showed there is none on ≤ 23 vectors, using SAT+CAS with DRAT certificates. Kirchweger–Peitl–Szeider (arXiv:2306.10427) got the same result independently.

The next step is to decide order 24.

## Status: OPEN / NUM (work stopped 2026-11-11)

What was done, all with our own code (nothing Lean-checked):

1. **Ground-truth spec** (`M0-spec.md`). It covers current bounds and sources, and 11 necessary conditions on a candidate orthogonality graph (C4-free, every vertex in a triangle, min degree ≥ 3, χ ≥ 4, …). Each condition is labelled proved [P], literature [L], computed by others [C], or conjectured [?]. Condition 11 (WLOG **edge-critical**) is proved here and appears to be unused in prior work. The spec also says why the Erdős #108 arc-graph results (Nguyen–Walczak arXiv:2609.40192) transfer only vacuously. It ends with a compute-cost extrapolation for order 24: about 18–40 CPU-years with published tools.
2. **Own exhaustive search** (`ks.cpp`). This is a self-written minimal CDCL solver with SMS-style lex-leader symmetry breaking and lazy 010-colourability blocking clauses. It is run cube-and-conquer by `run_cubes.py`. It independently **reproduces the published candidate counts**:

   | order | 12–16 | 17 | 18 | 19 | 20 |
   |---|---|---|---|---|---|
   | candidates (`out/cand<n>.txt`) | 0 | 1 | 0 | 8 | 147 |
   | edge-critical (`out/crit<n>.txt`) | – | 1 | – | 2 | 25 |

   Order 20 used 25,185 cubes and 180,900 CPU-s (`out/run20.log`). Its counts match Kirchweger–Peitl–Szeider Table 4. `embed.py` then proved **all 147 order-20 candidates unembeddable over R^3** (`out/embed20.log`). This independently re-confirms, over R^3 only, that there is no KS set of order ≤ 20, which was already known. C^3 embeddability was not tested by our code.
3. **Lemma hunt** (`LEMMAS.md`). Four pruning ideas were measured at order 17:
   - Edge-criticality shrinks the embed list 8→2 at order 19, with no search speedup.
   - Eager colouring cut conflicts by 7.8% and was dropped.
   - Forbidding the 17 published minimal unembeddable subgraphs cut conflicts by 12.8%, but ran 3x slower.
   - Reducible configurations: none found.

   **Conclusion:** the cost is the refutation (walking edge-maximal C4-free graphs), not the enumeration. No lemma found gives the ≥10x speedup needed to make order 24 feasible on one machine.

## Open directions (from LEMMAS.md and M0-spec.md §3)

- Geometric colouring from a point on the sphere: an area-count argument bounds the number of bases, not yet the number of vectors. Low odds.
- A real-algebraic prover: `embed.py` cannot decide 7 of the 17 published minimal unembeddable graphs. It has only a discriminant test and needs positivity certificates.
- A Lovász-theta (≤ 3) unembeddability filter with rational dual certificates, applied during search. Untested.
- Otherwise order 24 is a cluster job: about 160k–350k CPU-hours.

## Files

| File | What it is |
|---|---|
| `M0-spec.md` | Ground-truth spec: bounds, conditions table, Erdős-108 transfer analysis, cost table, risks. Read first. |
| `LEMMAS.md` | What each pruning idea bought, with measurements, and the open directions. |
| `ks.cpp` | Solver source. Usage: `ks <n>`, `ks <n> sqfree` (self-test vs OEIS A006786), `ks <n> cubes <k>`, `ks <n> cube <bits>`, plus a trailing `crit` or `forbid`. Output is one line of edge bits per candidate, in order (0,1),(0,2),(1,2),(0,3),… |
| `build.bat` | MSVC build: `build.bat [out.exe]`, which runs `cl /O2 /EHsc /std:c++17 ks.cpp`. Edit the vcvars64 path for your machine. With g++: `g++ -O2 -std=c++17 ks.cpp -o ks`. |
| `run_cubes.py` | Cube-and-conquer driver: `python run_cubes.py <n> <k> [workers]`. Writes `out/cand<n>.txt` and `out/cubes<n>.log`. |
| `verify.py` | Independent re-check of a candidate file: C4-free, min degree 3, triangles, no 010-colouring, pairwise non-isomorphic. |
| `crit.py` | Filters a candidate file down to its edge-critical graphs. |
| `embed.py` | Unembeddability prover over R^3, after Uijlen–Westerbaan: fix a triangle as a basis, then propagate cross products. |
| `minunemb.txt`, `minunemb.pat`, `mkpat.py` | The 17 published minimal unembeddable graphs (graph6, from the Li–Bright–Ganesh repository) and the pattern file for `forbid`. |
| `out/` | All run outputs. `log<n>.txt` holds sequential-solver stats, `cubes<n>.log` per-cube timings (it shows that 10 of 5,069 cubes take 72% of the time at order 19), and `*_partial.txt` the output of an interrupted earlier order-20 run. |

Compiled binaries (`ks.exe`, `ksc.exe`, `ks.obj`) were not kept; rebuild them from `ks.cpp`. `ksc.exe` was another build of the solver (`build.bat` takes the output name as an argument); which revision of `ks.cpp` it came from was not recorded, and `ks.cpp` here is the final source.

Related: [hxk-sic-exact-rank-thresholds](../hxk-sic-exact-rank-thresholds/) is a completed result from the same thread.
