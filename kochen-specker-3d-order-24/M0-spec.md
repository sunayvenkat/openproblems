# M0 — Ground truth for the order-24 3D Kochen–Specker search

Date: 2026-11-11. Labels: **[P]** proved (argument given here, by hand, not yet in Lean), **[L]** from the literature (cited, not re-derived by me), **[C]** computed by others and not re-checked by me, **[?]** conjectured or from memory.

## 1. Current bounds (searched 2026-11-11)

- Upper bound 31 (Conway–Kochen, in Peres 1993). **[L]**
- Lower bound 24, i.e. no KS system on at most 23 vectors, over both R^3 and C^3: Li–Bright–Ganesh, IJCAI 2024 (arXiv 2306.13319v7), with DRAT certificates of 6.1 TiB (order 22) and 40.3 TiB (order 23); independently Kirchweger–Peitl–Szeider, IJCAI 2023 (arXiv 2306.10427), who report verifying only 5% of their order-23 proofs. **[C]**
- No improvement to either bound found after 2024. Kernaghan (arXiv 2603.16988v9, Aug 2026) surveys coordinate alphabets and states the gap is still 24 to 31; it is a single-author preprint and I did not check it. **[L]**
- The definition used throughout is the original one (vectors, 010-colouring), not the hypergraph variant used by Pavičić and others, for which the bounds differ.

## 2. Conditions on a candidate graph G of order 24

Let G be the orthogonality graph of a hypothetical 24-ray KS system. Given the order-23 result **[C]**, every proper induced subgraph of G is 010-colourable, so G is *vertex-critical*.

| # | Condition | Status | Source or proof |
|---|-----------|--------|-----------------|
| 1 | Not 010-colourable: no vertex set that is independent and meets every triangle | definition | Li et al. 2024, Def. 3–7 |
| 2 | C4-free | [P] | Two distinct rays span a plane whose orthogonal complement is one ray, in R^3 and C^3 alike. Two common neighbours of a pair would be collinear. |
| 3 | Every edge lies in at most one triangle; each neighbourhood induces a matching; K4-free | [P] | A diamond or K4 contains a C4. |
| 4 | Every vertex lies in a triangle | [P] | If v is in no triangle, colour G−v and set v=0. Arends–Ouaknine–Wampler 2011. |
| 5 | Minimum degree at least 3 | [P] | By 4, a degree-2 vertex v has adjacent neighbours a,b. Colour G−v; set v=1 if a=b=0, else v=0. Same source. |
| 6 | Connected | [P] | A non-colourable component would be a smaller KS graph. |
| 7 | Chromatic number at least 4 | [P] | In a proper 3-colouring each triangle uses all three colours, so one colour class is a 010-colouring. |
| 8 | Embeddable: injective map to pairwise non-collinear rays in R^3 (or C^3) sending edges to orthogonal pairs | definition | Li et al. 2024, Def. 6 |
| 9 | Contains none of the 17 minimal unembeddable graphs of order at most 12 (2, 5, 10 of orders 10, 11, 12) | [C] | Li et al. 2024, Table 3 |
| 10 | Edge count between 36 and ex(24; C4) = 59 | lower [P], upper [?] | Lower from 5. Upper is OEIS A006855 from memory; verify before use. |
| 11 | May be assumed edge-critical | [P] | 010-colourability and embeddability are both monotone under edge deletion, so an edge-minimal non-colourable spanning subgraph is again a 24-vertex KS graph. Not used by prior work as far as I can tell; must be checked for compatibility with orderly generation before it is used. |

Not claimed: 2-connectivity, or that every edge lies in a triangle. I tried both and found no proof.

Note on counts: Kirchweger–Peitl–Szeider (Table 4) additionally require 4-colourability, which holds for real embeddings, and report 1, 0, 8, 147, 2497, 88282, 3747950 KS candidates of orders 17 to 23 **[C]**. My encoding uses conditions 1 to 5 only and does not impose 4-colourability, so my counts can only be equal or larger. At orders 17 to 19 they are equal (M1, computed with my own code).

## 3. What the Erdős-108 papers do and do not give us

Verified to exist: Nguyen–Walczak, arXiv 2609.40192 (v2, 1 Oct 2026); it cites Kohlmeyer–Kruer's two manuscripts (one on Kohlmeyer's page, one AI-generated from Lean on Conjectures.io). Westberg's Zenodo preprint (10.5281/zenodo.24074025, 9 Nov 2026) applies their arc graphs to projector-rank thresholds for contextuality; it is self-posted with a Lean file and I have not checked it.

- The link is condition 7: a KS graph is a C4-free graph with chromatic number at least 4, and Nguyen–Walczak Theorem 1.4 builds host graphs in which every C4-free subgraph is 3-colourable. So **no KS graph is a subgraph of such a host**. [P] given their theorem [L].
- **Direct transfer is vacuous.** Lemma 3.2 and Lemma 3.3 concern subgraphs of line digraphs of *acyclic* digraphs, which are triangle-free. A triangle-free graph is trivially 010-colourable, and by condition 4 every vertex of G is in a triangle. The lemmas as stated exclude nothing at order 24. [P]
- What does transfer is the method of Lemma 3.3: colour along an elimination order with small lists. For 010-colouring this suggests a *reducible configuration* programme: find small subgraphs D with a prescribed attachment pattern such that every 010-colouring of G−D extends to G. Conditions 4 and 5 are the two smallest instances. Each such configuration is a finite case check (easy to formalise) and becomes a clause set over edge variables. This is the Phase 4 candidate. [?] — no speedup measured yet.
- Second candidate, from the fractional-chromatic side that Westberg uses: an embedding in dimension 3 forces the Lovász theta number of the complement to be at most 3. That is a polynomial-time unembeddability filter with a rational dual certificate, usable on subgraphs during search. [?] — it may be weak on C4-free graphs.

## 4. Published compute, and what order 24 would cost

Total CPU time [C], Li et al. 2024, Tables 4 and 5:

| Order | SAT+CAS (with proofs) | SMS |
|-------|----------------------|-----|
| 17 | 0.3 min | 0.2 min |
| 18 | 1.8 min | 1.2 min |
| 19 | 9.0 min | 8.4 min |
| 20 | 140.5 min | 100.8 min |
| 21 | 32.4 h | 26.2 h |
| 22 | 932 h (26,646 cubes) | 628 h |
| 23 | 12,116 h (173,097 cubes) | 11,922 h |

Growth per order over the last three steps is 13x to 29x. Naive extrapolation for order 24: 160,000 to 350,000 CPU-hours (18 to 40 CPU-years) and an uncompressed proof of roughly 0.5 to 1.2 PiB. A TU Wien news item is reported to quote Szeider at 100 to 200 CPU-years for the next bound; I saw that only in a search summary. These are **[?]** until M2 replaces them with a fitted estimate.

## 5. Risks

- Without a lemma worth at least 10x, order 24 is a cluster job, not something this Windows machine can run.
- A full DRAT certificate at order 24 is near a pebibyte; "independently checkable" needs either the new lemmas or on-the-fly checked LRAT with only hashes kept.
- Conditions 9 and the vertex-criticality premise rest on other groups' computations.
