# Import verification history — 19 November 2026

Before the scope correction, the import mapped 1,163 source files across 60 Erdős problem pages (52 new, eight pre-existing), with 224 problem identifiers represented when survey-only references are included. Every imported file has at least one problem association. Original source hashes were rechecked after the import; the workspace research files remain unchanged.

## Structural checks

The original broad import passed these structural checks (historical counts; see SCOPE_VERIFICATION.md for the current scope):

- 1,163 unique destination paths and published SHA-256 hashes;
- syntax parsing for 347 Python scripts;
- parsing for 253 JSON files and all included plain JSONL files;
- full decompression and JSON-line parsing for eight compressed certificates;
- 3,867 local navigation links in the root, meta, import, problem and inventory pages.

A negative control appended a temporary comment to one imported artifact. The checker rejected the modified file with a hash mismatch, and its original bytes were restored. Text hashes normalize CRLF to LF so checkout line endings do not invalidate the record.

Separately, `node --check` passes for all 24 imported JavaScript scripts. All seven included PDFs can be parsed (5, 6, 7, 16, 7, 37 and 7 pages); all three preprint source ZIPs pass member CRC checks. The source ZIPs contain two, nine and two members respectively. These are file-integrity checks, not a visual typesetting or mathematical review.

## Exact checkers rerun

The following ran successfully from an isolated copy of the uploaded files. Paths below are relative to `meta/erdosgpt/`, except where stated. Source outputs were not regenerated in the workspace or overwritten in the repository.

| Checker | Observed result | Scope |
|---|---|---|
| `tasks/verify-erdos151-circulant36.py` | 4,048 connection sets, 818 multiplier classes, 2,072,576 subsets; all witnesses valid | Degree-at-most-eight circulants on 36 vertices only |
| `tasks/verify-erdos151-circulant-jumps.py` | All recorded witnesses at orders 23, 28 and 41; independent-set upper-bound examples also verified | The recorded finite circulant families, not all graphs |
| `tasks/erdos1192-reciprocal-check.py` | Seven energy censuses, four exact missed-target checks, and complete positive control at p=7 pass | Energy identities and failure of a specified curve-cover family |
| `tasks/erdos1192-finite-interface-check.py` | 756 lifting cases, 460 cyclic coverage cases, 756 folding cases and eight dyadic block cases pass | Finite lifting/coverage identities |
| `erdos143-rational-power-check.py` | 27 residue cases, 162 ordered power comparisons and 30 rough-density lower bounds pass | Finite arithmetic controls only |
| `erdos949-finite-checks.py` | 356 sum-free sets, 1,186 greedy sets and 2,118 overlap identities pass | Finite identities, not continuum-cardinality arguments |
| `erdos-0137-singleton-primes-in-blocks/preprints/erdos-137/anc/erdos137_check.py` (from its own folder) | 2,097,408 blocks checked; reported finite-minimum/Ramanujan discrepancy only at length two; largest factorial excess three at length 199, offset 19 | The saved finite range, not an unrestricted abc-conditional theorem |
| `erdos-0930-four-term-square-products/research/explicit-abc.py` (from its own folder) | Coprime normalization, primorial and rational bounds pass; periods 720, 2520 and 7920 leave 194, seven and one parameters | Exact computations used in the conditional argument; does not prove abc |

## Review and limits

The staged Git blob hashes were checked against the publication manifest. The mapping was checked for same-name collisions, duplicate destinations, preservation of existing portable script paths, completeness of problem associations, and the distinctions between open catalogue statements and related historical variants. Three supplemental four-term tool scripts only relocate their data-directory literals; no research algorithm was changed. The credential-pattern scan found no matching GitHub/API/AWS/private-key secrets in the checkout.

No exhaustive rerun of every search, new external referee review, Lean build, Magma/GP proof replay, live catalogue refresh, novelty certification or PDF visual review was performed. The optional exploratory GP scripts under `.research-tools/` need a regenerated field cache; final #930 sibling-based checkers do not use it. The historical `record-151-repair.py` checkpoint recorder requires its original `tasks/conjectures-goal-20261113.json`, which was already absent from the source workspace; the actual #151 search results and independent checkers are included. Historical drafts can retain plain-text machine paths and omitted third-party reference links; the new navigation pages and all available mapped Markdown file links are portable.
