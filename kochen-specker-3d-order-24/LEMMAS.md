# Lemma hunt for order 24: what was tried and what it bought

Date: 2026-11-11. Everything here is **computed with my own code** unless marked otherwise; nothing is Lean-checked. Timings were taken while 14 other solver processes were running, so compare decision and conflict counts, not seconds.

Baseline: `ks 17` needs 438,962 decisions and 410,848 conflicts (19.3 s on an idle machine).

| # | Idea | Status of the statement | Measured effect | Verdict |
|---|------|------------------------|-----------------|---------|
| 1 | Edge-criticality: it is enough to consider graphs G in which G − e is 010-colourable for every edge e (`ks <n> crit`) | proved by hand (M0 condition 11) | Candidates 8 → 2 at order 19 and 27 → 5 in an order-20 sample. Decisions at order 17: 438,962, identical to baseline. | Shrinks the list to embed. No search speedup. |
| 2 | Eager colouring: refute a branch as soon as the graph of true plus undecided edges is colourable | sound by monotonicity | Conflicts at order 17: 378,687 (−7.8%). | Removed from the code. |
| 3 | Forbid the 17 minimal unembeddable graphs of order 10 to 12 as subgraphs at every node (`ks <n> forbid`, patterns in `minunemb.pat`) | published list (Li–Bright–Ganesh repository); 10 of the 17 re-proved unembeddable over R^3 by `embed.py`, 7 undecided by my prover | Conflicts at order 17: 358,225 (−12.8%), 0 candidates left, but 3x slower because of the subgraph matcher. Every candidate found so far (1 at order 17, 8 at 19, 27 at 20) contains one of the 17. | Removes candidates. No useful search speedup. |
| 4 | Reducible configurations (extension lemmas in the style of Nguyen–Walczak Lemma 3.3) | conjectured | Critical graphs have many degree-3 vertices (up to 9 of 20). A single degree-3 vertex and two adjacent degree-3 vertices are not reducible (checked by hand). | No lemma found. |

## Why solution-count lemmas do not help

Li–Bright–Ganesh keep only 41 candidates at order 23 after blocking unembeddable subgraphs and still need 12,116 CPU-hours. Kirchweger–Peitl–Szeider keep 3,747,950 candidates and need 11,922 CPU-hours. My three measurements agree: the cost is the refutation, not the enumeration.

What the refutation is: decisions are "edge present", so the solver walks through edge-maximal C4-free graphs, colours each one, and learns a clause. Colourability is inherited by subgraphs, so one colouring covers everything below a maximal graph. The work is therefore roughly the number of maximal C4-free graphs up to isomorphism that survive learned clauses: 410,848 conflicts at order 17 against only 438 colouring clauses.

Where the time sits: at order 19, 10 of 5,069 cubes take 72% of the time and 50 take 91%. All heavy cubes start with a root of degree 5 whose neighbours also have degree about 5, laid out as a breadth-first tree.

## Open directions, with honest odds

- **Geometric colouring from a point p on the sphere** (conjectured, low odds): colour greedily in decreasing order of (v·p)^2. A basis is missed only when p lies near one of its four body diagonals and each of its three vectors is blocked by another vector. A KS set must make these failure regions cover the whole sphere. An area count gives a lower bound on the number of bases (about 11, matching the 11 to 13 seen), not yet on the number of vectors.
- **Real-algebraic prover**: 7 of the 17 published unembeddable graphs need a positivity certificate my `embed.py` cannot find (it has only a discriminant test). Needed for M7 regardless of the search method.
- **Known route**: published tools at 13x to 19x growth per order put order 24 at roughly 20 to 40 CPU-years. That is a cluster job.
