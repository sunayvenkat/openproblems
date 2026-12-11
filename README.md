# openproblems

Working research on open problems from the [Erdős Problems](https://www.erdosproblems.com) database, Ben Green's open-problems list and the [conjectures.io](https://conjectures.io/problems) catalog. Each problem has its own folder. Every folder starts with a `README.md` that gives the statement, the current status and a map of its files.

Nothing in this repository has been externally refereed. A result marked **proved** has a written proof here, but it still needs independent human checking.

Only problems with concrete research progress are listed below: partial results, reductions, checked exclusions, or completed targeted computations. Reference-only screening and known-source expositions are excluded. [Inclusion criteria and evidence](meta/erdosgpt/SCOPE.md) explain each retained entry.

## Problems

| Folder | Problem | Research status (November 2026) |
|---|---|---|
| [erdos-0009-two-power-prime-covers](erdos-0009-two-power-prime-covers/) | Erdős #9: Prime plus two powers of two | **OPEN / NUM**. Finite congruence-cover and prime-palette searches; no complete cover certificate or positive-density proof obtained. |
| [erdos-0013-divisibility-free-sets](erdos-0013-divisibility-free-sets/) | Erdős #13: General divisibility-free sets | **OPEN / NUM**. Finite r=3 checks and divisibility reductions; no uniform extremal theorem. |
| [erdos-0044-sidon-extension](erdos-0044-sidon-extension/) | Erdős #44: Extending finite Sidon sets | **OPEN**. Perfect-difference-set and finite-field repair interfaces audited; the arbitrary-prefix extension remains missing. |
| [erdos-0049-prime-extremal-sets](erdos-0049-prime-extremal-sets/) | Erdős #49: Prime extremal-set variant | **OPEN / NUM**. Saved finite search through 100,000,000; not an all-N extremal theorem. |
| [erdos-0065-reciprocal-cycle-spectrum](erdos-0065-reciprocal-cycle-spectrum/) | Erdős #65: Reciprocal sums of distinct cycle lengths, part (ii) | **OPEN**. Exact three-terminal spectra, support-conversion and structural reductions with independent reviews; the required uniform harmonic inequality remains open. |
| [erdos-0085-c4-threshold-monotonicity](erdos-0085-c4-threshold-monotonicity/) | Erdős #85: Eventual monotonicity of the C4 threshold | **OPEN**. Odd-square constraints, polarity-deletion and parity audits; no infinite drop family or eventual-monotonicity proof. |
| [erdos-0124-positive-exponent-power-sums](erdos-0124-positive-exponent-power-sums/) | Erdős #124: Complete sums of positive powers | **OPEN / partial**. All-cutoff subclass using balanced ternary and bounded-gap sums; exact finite tail certificates for selected tuples. The full reciprocal-weight-one target remains open. |
| [erdos-0137-singleton-primes-in-blocks](erdos-0137-singleton-primes-in-blocks/) | Erdős #137: Primes occurring exactly once in consecutive products | **COND / partial**. Ordinary abc gives the full eventual many-primes variant and sharp asymptotic (1/2+o(1))L/log L. Unconditional bounded-height and minimizing-start results; manuscript and checker included. Full-range conclusion remains conditional. |
| [erdos-0143-dilation-separated-sets](erdos-0143-dilation-separated-sets/) | Erdős #143: Dilation separation and reciprocal-logarithmic weight | **Proof drafts / prior disproof**. Two manuscripts extend Apicella's existing private-prime counterexample with algebraic independence and rational-power separation, and with contrasting rational dilations. Finite arithmetic checks do not certify the infinite constructions; expert acceptance and priority are unverified. |
| [erdos-0151-maximal-clique-transversals](erdos-0151-maximal-clique-transversals/) | Erdős #151: Maximal-clique transversals and triangle-free independence | **OPEN / NUM**. Exact restricted circulant exclusions and witness verification, private-neighbour extension obstructions, Ramsey repair searches, SRG audits, and a refuted triangle-edge deletion lemma. No counterexample to #151. |
| [erdos-0153-sidon-sumset-gaps](erdos-0153-sidon-sumset-gaps/) | Erdős #153: Squared gaps of Sidon sumsets | **OPEN**. Cusp/quantile and autoconvolution models with independent scope review; no uniform divergence theorem. |
| [erdos-0155-sidon-record-gaps](erdos-0155-sidon-record-gaps/) | Erdős #155: Local record gaps for optimal Sidon sets | **OPEN**. Necessary endpoint-gap and stability reductions; the optimality step remains missing. |
| [erdos-0168-triple-free-density](erdos-0168-triple-free-density/) | Erdős #168: maximum density c of subsets of {1..N} with no triple {n,2n,3n}; (i) find c, (ii) is c irrational? | (i) **Proved here**: finite min-cover formula, explicit increment rule, c = 0.800965755006558989090420… certified to 128 digits. (ii) **Open**: six proof routes, each with one missing infinite-supply / separation lemma. |
| [erdos-0243-sylvester-rational-reciprocals](erdos-0243-sylvester-rational-reciprocals/) | Erdős #243: if a_{n+1}/a_n² → 1 and Σ1/a_n is rational, must a_n follow Sylvester's recurrence eventually? | **Open**. Conditional rigidity criterion (log-log rise bound), polynomial / quadratic / periodic-error exclusions, finite counterexample searches. |
| [erdos-0269-smooth-lcm-irrationality](erdos-0269-smooth-lcm-irrationality/) | Erdős #269: Irrationality of the repeated running-LCM series | **OPEN / partial**. Exact boundary recursion, fixed-term Subspace extension and sparse-return interfaces. The known two-prime case is attributed; universal finite-prime-set irrationality is not proved. |
| [erdos-0295-egyptian-fraction-length](erdos-0295-egyptian-fraction-length/) | Erdős #295: Excess length of Egyptian fraction representations | **OPEN / partial**. Bounded-excess and height-gap analysis; the cited representation theorem gives an upper bound, not the required divergent lower excess. |
| [erdos-0307-prime-reciprocal-products](erdos-0307-prime-reciprocal-products/) | Erdős #307: Products of two prime reciprocal sums | **OPEN / NUM**. Partition-free necessary square tests with exact recovered-witness checks; finite support searches found no witness. Classical derivative-cycle reformulation is attributed. |
| [erdos-0357-distinct-consecutive-sums](erdos-0357-distinct-consecutive-sums/) | Erdős #357: Distinct sums of consecutive terms | **OPEN / NUM**. Sidon and sorted finite-field offset/gap tests; neither density-zero nor the reciprocal-sum variants are resolved. |
| [erdos-0366-consecutive-full-integers](erdos-0366-consecutive-full-integers/) | Erdős #366: Consecutive 2-full and 3-full integers | **OPEN / NUM**. Exact Pell-family search and residual factorization checks; no new complete solution. |
| [erdos-0373-factorial-product-solutions](erdos-0373-factorial-product-solutions/) | Erdős #373: Factorial product solutions | **OPEN**. Maximal-solution variant and factorial-cone construction audited; no complete finiteness or maximality result. |
| [erdos-straus-first-divisible-blocks](erdos-straus-first-divisible-blocks/) | Erdős–Straus (1977): first later divisible blocks | **Working proofs** of O_k(n^(k-1)) upper bounds for all k>=3 and a determinant lower-bound argument; manuscript, scripts and preprint included. |
| [erdos-0396-central-binomial-divisibility](erdos-0396-central-binomial-divisibility/) | Erdős #396: for every k, is there n with n(n−1)⋯(n−k) \| C(2n,n)? | **Partly proved here**: E₁ and E₂ infinite unconditionally (Theorems C, D; awaiting independent check). E_k for k ≥ 3 open. |
| [erdos-0423-greedy-consecutive-sums](erdos-0423-greedy-consecutive-sums/) | Erdős #423: Greedy sequence of consecutive sums | **OPEN / NUM**. Saved pattern computation through 2,000,000; no proof of the asserted asymptotic. |
| [erdos-0461-smooth-parts-in-intervals](erdos-0461-smooth-parts-in-intervals/) | Erdős #461: Distinct smooth parts in short intervals | **OPEN / partial**. Exact finite-period/gcd model and typical-shift concentration around 1-exp(-gamma), with saved finite profiles. The uniform minimum over all shifts remains open. |
| [erdos-0535-equal-gcd-sunflowers](erdos-0535-equal-gcd-sunflowers/) | Erdős #535: Equal pairwise gcds and sunflower growth | **COND / partial**. Exact extended-real asymptotic constant identified with uniform sunflower growth; the requested finite upper constant is conditional on the fixed-petal sunflower conjecture. Prior embeddings and unresolved manuscript claims are distinguished. |
| [erdos-0617-balanced-edge-colourings](erdos-0617-balanced-edge-colourings/) | Erdős #617: Balanced colourings of complete graphs | **OPEN / NUM**. Core-packing exclusion and source screening only; no general colouring theorem or counterexample. |
| [erdos-0624-full-palette-set-maps](erdos-0624-full-palette-set-maps/) | Erdős #624: H(n) − log₂ n → ∞? | **Open**. Proved upper bound H(n) ≤ log₂ n + log₂ log₂ n + O(1); several barrier theorems; SAT witnesses for small n. |
| [erdos-0686-consecutive-block-products](erdos-0686-consecutive-block-products/) | Erdős #686, ratio-25 variant: (m+1)⋯(m+k) = 25·(n+1)⋯(n+k) | **Open**. Block length k = 3 excluded via 60 Thue equations (Magma-dependent). |
| [erdos-0770-exponential-gcd-orders](erdos-0770-exponential-gcd-orders/) | Erdős #770: Infinitely many h(n)=3 | **OPEN / partial**. Exact coprimality/order reduction and elementary size bound; fixed-level residue theorems do not supply the required growing-level exclusion. |
| [erdos-0835-johnson-large-set-colourings](erdos-0835-johnson-large-set-colourings/) | Erdős #835: Full colourings of the middle layer | **OPEN / partial**. Complement/design and Johnson-topology reductions; recorded finite exclusions do not produce the full large set required at a surviving parameter. |
| [erdos-0873-short-lcm-blocks](erdos-0873-short-lcm-blocks/) | Erdős #873: Counting short LCM blocks | **OPEN / partial**. Prime-cover packing/incidence reductions and a proposed equivalence with #886, including square normalization. Equivalence is not a resolution and has no independent expert certification. |
| [erdos-0886-divisors-near-square-root](erdos-0886-divisors-near-square-root/) | Erdős #886: Divisors just above the square root | **OPEN / partial**. Proposed equivalence with #873 and exact normalization checks, including restriction to perfect squares; neither conjecture is proved. |
| [erdos-0893-mersenne-divisor-doubling](erdos-0893-mersenne-divisor-doubling/) | Erdős #893: f(n) = Σ_{k≤n} τ(2^k−1); does f(2n)/f(n) → ∞? Sub-problem: the constant β_K | **Open**. Proved f(2n) ≥ 3f(n), conditional theorems, exact reduction; β_K = 0 conjecture unresolved, barrier theorems. Paper draft included. |
| [erdos-0930-four-term-square-products](erdos-0930-four-term-square-products/) | Erdős #930: Perfect powers from disjoint blocks: four-term boundary | **COND / partial**. Baker's explicit abc implies uniqueness of the square-producing pair (33,1680) at width four. Unconditional Pell-index exclusions, finite/all-height certificates, class-number data and density bounds are included. Unconditional uniqueness and the full #930 remain open. |
| [erdos-0931-equal-radicals-in-blocks](erdos-0931-equal-radicals-in-blocks/) | Erdős #931: Equal radicals in disjoint consecutive blocks | **OPEN / related disproof**. The ordered k1>=k2>=3 catalogue target remains open. A Pell family with earlier length 3 and later length 4 refutes the unrestricted 1976 assertion and the cited 2025 conjecture. Counting, fixed-curve and branching results and preprint included; the length-order distinction is essential. |
| [erdos-0944-critical-graphs-all-orders](erdos-0944-critical-graphs-all-orders/) | Erdős #944 all-orders form: f₄(N) → ∞ for vertex-critical 4-chromatic edge-robust graphs | **Solved, not new**. Order-completion theorem (N ≥ 45g²) proved and audited; the same bridge was published by others on 2 Oct 2026. |
| [erdos-0949-sum-free-complements](erdos-0949-sum-free-complements/) | Erdős #949: Large sumsets outside sum-free sets | **OPEN / partial**. Ramsey and invariant-mean sufficient conditions and counterexample constraints; finite identity checks do not prove the continuum-cardinality statement. |
| [erdos-1060-divisor-sum-fibres](erdos-1060-divisor-sum-fibres/) | Erdős #1060: Fibres of k sigma(k), part (ii) | **OPEN / partial**. An explicit family refutes a proposed powerful-core auxiliary little-o bound, not #1060; squarefree-completion restrictions remain uncontrolled. |
| [erdos-1082-general-position-distances](erdos-1082-general-position-distances/) | Erdős #1082: Distinct distances in general position, part (i) | **OPEN / partial**. Exact inversion-orbit, local Jacobian rigidity and centroid-switch family exclusions for the sixteen-point source. No general classification or counterexample. |
| [erdos-1192-thin-additive-bases](erdos-1192-thin-additive-bases/) | Erdős #1192: order-r bases A with Σ_{n≤x} f_{r,A}(n)² = O(x), every r ≥ 2 | **Open**. Exact finite reformulation; a gluing obstruction removed. |
| [green-15-additive-square-free-words](green-15-additive-square-free-words/) | Green #15: infinite additive-square-free word over a finite set of integers | **Retired**. Solved externally (approved 11 Sep 2026). Our spectral sufficient condition and searches are kept for reference. |
| [hxk-sic-exact-rank-thresholds](hxk-sic-exact-rank-thresholds/) | Höhn–Xu–Kleinmann: for every r, a graph whose minimal rank for state-independent contextuality is exactly r | **Proved here** (Nov 2026; not peer reviewed). F_r = (Elford–Lisoněk KS set, coned) ∨ C_{2r+1}; manuscript, PDF and verifiers included. Mixed-rank case open. |
| [kochen-specker-3d-order-24](kochen-specker-3d-order-24/) | Smallest Kochen–Specker set in dimension 3: does one with 24 vectors exist? (bounds 24 ≤ min ≤ 31) | **OPEN / NUM**. Own CDCL+symmetry solver reproduces published candidate counts through order 20 and proves all 147 order-20 candidates unembeddable; pruning-lemma measurements show no ≥10x speedup; order 24 remains a cluster-scale job. |
| [marcus-block-permanent-conjecture](marcus-block-permanent-conjecture/) | Marcus: per(A) ≥ per(G), G = matrix of block permanents of PSD A | **Open in general**. Proved (with equality case) for (m,k) = (3,2), (4,2), (3,3), via exact SOS certificates. |
| [marcus-de-oliveira-conjecture](marcus-de-oliveira-conjecture/) | Marcus–de Oliveira: det(A+B) for normal A, B lies in the convex hull of permutation products | **Open**. Numerical counterexample search; none found. |

## Conventions

- Folder names are `<source>-<number>-<short-topic>`. Erdős numbers are zero-padded to 4 digits so they sort.
- Inside a problem folder: `notes/` holds proofs, write-ups and reviews (`.tex`, `.md`, `.txt`). `code/` holds scripts. `results/` holds their saved outputs. Larger problems have their own `README.md` layout instead.
- Status words: **PROVED** means a written proof exists here; **COND** means conditional on a named hypothesis; **NUM** means numerical evidence only; **OPEN**; **FALSE** means refuted.
- Files named `*review*`, `*audit*` or `codex_review.md` are adversarial checks of the neighbouring work. Read them before relying on a claim.

## What was left out

To keep the repository small, these were omitted. Each one is third-party material or can be regenerated:

- third-party papers and their text extractions (`*.pdf.txt`, `seed-source.*`, `NoPreparata.troff`). Links to them are kept as citations.
- downloaded datasets: `perfect15` for #624, from arXiv:0806.2513 (SHA-256 is recorded in `research_state.json`).
- generated blobs over 2 MB: one 3 MB Green-15 SMT file. The script that wrote it is included. (The #396 `rscan_*` scan data *is* included: `rscan_m1.npz` as is, the two >80 MB text dumps xz-compressed.)
- compiled binaries and LaTeX build by-products (`*.exe`, `*.obj`, `*.aux`, `*.log`, `*.toc`, `*.out`). Sources are included.
- vendored dependencies, caches and `__pycache__`.

The ErdosGPT import retains compressed proof certificates even when larger than 2 MB; see [its provenance and verification record](meta/erdosgpt/README.md).

The full #396 git history (formerly the separate repository `sunayvenkat/erdos396`, now deleted) is preserved on the branch [`archive/erdos396-history`](https://github.com/sunayvenkat/openproblems/tree/archive/erdos396-history).

## Continuing the work (for humans and LLMs)

1. Pick a folder from the table and read its `README.md` first: it states the problem, what is proved, what is open, and maps every file.
2. Larger folders (#168, #396, #624, #893, the Kochen–Specker and HXK folders) have their own status ledgers (`STATUS.md`, `M0-spec.md`, `LEMMAS.md`, `PROOF.md`, paper `.tex`); the README says which file is authoritative when drafts disagree.
3. Re-run the folder's verification scripts before building on a numerical claim; most are plain Python 3 (some need `sympy`, `numpy`, `networkx` or `python-sat`).
4. Treat every **proved here** claim as unrefereed until an independent check is recorded next to it.
