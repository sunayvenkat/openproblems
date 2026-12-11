# Curated ErdosGPT research

The scope correction retains 40 research entries: 39 numbered Erdős problems and the Erdős–Straus first-return problem with concrete outcomes. [SCOPE.md](SCOPE.md) gives the inclusion criteria and one evidence record per entry; [PROBLEM_INDEX.md](PROBLEM_INDEX.md) indexes only those retained problems. Reference-only pages, catalogue dumps, screening records and unrelated imported material have been removed. Supporting citations inside genuine research are not separate entries.

[SOURCE_MANIFEST.json](SOURCE_MANIFEST.json) records retained source paths and hashes. Original source hashes cover original bytes; published hashes normalize CRLF to LF for UTF-8 text and cover exact bytes for binary files. Earlier exclusions remain in its audit trail.

## Layout and execution

Existing problem layouts are retained. Existing mapped files are refreshed in place; new shared rounds live in this folder under their original `research_notes/`, `tasks/`, `reports/` and root-script paths. This keeps sibling imports, saved input files and relative output locations together without splitting scripts from their inputs. The extensive #930 research and certificates live together in that problem's `research/` folder. The #143 manuscripts and the #137, #389 and #931 preprints are in their respective problem folders.

For scripts in this source snapshot, start in `meta/erdosgpt/` and use the path listed in the inventory, for example `python tasks/verify-erdos151-circulant36.py`. Scripts that explicitly read from their current directory should be run there; inspect their header or argument parser before execution. #930 sibling-based scripts run from `erdos-0930-four-term-square-products/research/`. Existing problem scripts retain their existing instructions. These are research programs, not one integrated package; individual scripts may need NumPy, SciPy, SymPy, python-flint, mpmath, PARI/GP, Magma, Node.js or a solver. No dependencies were added by the import.

Markdown file links have been relocated to repository-relative destinations when the corresponding source is available. Mathematical text is preserved. Existing program portability edits are retained, and three supplemental four-term tool scripts have their data-directory literals relocated to the canonical #930 folder. Historical source manifests, plain-text path strings and external-machine paths inside archived drafts may still describe the original machine. They are provenance, not portable instructions. Optional exploratory GP scripts under `.research-tools/` require the omitted generated `four-block-field37.paribin` cache; the final sibling-based #930 certificate checkers do not use that cache.

## Claim boundaries

- #168(ii) remains unproved; the latest progress and reviews supersede the retracted synthesis and Route P claims.
- #137's unrestricted many-primes result assumes ordinary abc. Its bounded-height results have different hypotheses.
- #389's adjacent-block target is distinct from the first-later-divisible-block theorem in the imported preprint.
- #930's width-four uniqueness uses Baker's explicit abc; unrestricted unconditional uniqueness remains open.
- #931's (3,4) Pell family refutes the unrestricted historical statement, while the modern earlier-longer catalogue statement remains open.
- Saved finite searches, necessary conditions, failed auxiliary lemmas and source-family exclusions are not full solutions of their parent problems. Archived `goal_status` fields describe old research sessions and do not start current tasks.

## Included and excluded artifacts

Included: original proofs, manuscripts, internal reviews, scripts, saved outputs, original preprint PDFs/source archives and compressed proof certificates. The compressed degree-29/31 class-number certificates exceed 2 MB but are retained because they support exact proof verification, unlike disposable scan dumps.

Excluded: downloaded third-party papers/extractions and catalogue HTML, Matrix47/counterexample vendor trees, caches, environments, executables/object files, submission screenshots and raw large witness duplicates. The manifest lists file-level exclusions encountered in the selected research folders. Dedicated non-Erdős matrix/Boolean/lonely-runner work and temporary reference downloads are outside this import. Some retained mixed research rounds discuss non-Erdős targets alongside the mapped work.

## Verification

The import checker validates destination hashes, JSON/JSONL and compressed certificates, Python syntax, unique source destinations, and the local links in the new navigation pages. Focused exact mathematical checkers are rerun separately and recorded in VERIFICATION.md. The scope correction does not rerun every expensive search or certify every infinite proof, published citation, priority claim or catalogue status.

## December 2026 backup

On 11 December 2026 the full local ErdosGPT workspace was hash-compared against this repository and its whole git history. Before deleting the workspace, everything authored that was still missing was uploaded. Text files were also matched after normalising Markdown link targets, because the earlier import had relocated links.

**Added to problem folders.**

| Folder | Added |
|---|---|
| [erdos-0829-sums-of-two-cubes](../../erdos-0829-sums-of-two-cubes/README.md) | New folder: the whole active workspace (notes, reports, checkers, manuscript, Lean file). It also includes four rounds that were kept in the workspace's `research_notes/`/`reports/`, with links rewritten to resolve inside the folder. |
| [erdos-0307-prime-reciprocal-products](../../erdos-0307-prime-reciprocal-products/README.md) | 38 proof notes, 70 code files and 6 result files. Before this the folder held only its README. |
| [erdos-0143-dilation-separated-sets](../../erdos-0143-dilation-separated-sets/README.md) | Extension drafts with their reviews, check outputs, the novelty audit, the unfinished Lean development and the paper's `.tex` source. |
| [marcus-block-permanent-conjecture](../../marcus-block-permanent-conjecture/README.md), [marcus-de-oliveira-conjecture](../../marcus-de-oliveira-conjecture/README.md) | The 13–14 November search rounds and hull reductions. The newer local versions replace three Marcus files. |
| [erdos-0141-eleven-consecutive-primes-in-ap](../../erdos-0141-eleven-consecutive-primes-in-ap/README.md), [erdos-0364-consecutive-powerful-triples](../../erdos-0364-consecutive-powerful-triples/README.md) | New folders from the round "Searching for an Erdős counterexample". |

**Added here at their original relative paths.**

- `reports/Hexagon {boundary jet attacks, conjecture solution search, determinant degree structure, matrix counterexample routes, unused theorem transfers, weighted Boolean completions}.md`. These are summaries of framework rounds on the Marcus conjectures, Boolean sensitivity versus degree, and catalogue cross-matching. None claims a full solution.
- `research_notes/Open Hexagon witness attacks/matrix47/` and `research_notes/Hexagon integral covering attack/matrix47_global/`. These record a failed lifting route for the 4×4 rank-≤47 matrix-multiplication target, with exact certificates. Third-party PDFs were dropped.
- `research_notes/Hexagon matrix counterexample routes/*.json` (Fock/ternary search outputs) and `research_notes/Hexagon conjecture solution search/crossmatch_proof_routes.md`.
- `research_notes/Lonely runner two swap classification/search.mjs`, `tasks/conjectures-goal-*.json` and `tasks/original-breakthrough-goal-20261114.json`. The task files are goal records and do not start tasks.
- `.research-tools/record-conjectures-20261113.py`, `.research-tools/formal-conjectures-audit-fixes.patch` (the patch the #143 Lean development expects) and `.research-tools/four-block37-ideal-intervals/` (generated #930 interval cache).

**Deliberately not uploaded.**

- Third-party papers, text extractions and catalogue snapshots. These include the #944 seed source and page images, the theorem-transfer `*.pdf.txt` files, catalogue HTML/JSON and arXiv PDFs.
- The Mathlib build cache, the Lean 4.35, Formal Conjectures and Mathlib snapshots, the vendored Python, Node and npm trees, and the uv cache.
- The PARI/GP installer and the generated `four-block-field{19,37}.paribin`.
- Compiled `*.exe`/`*.obj`, `__pycache__`, and LaTeX by-products and page renders (`tmp/pdfs`, `tmp/erdos931-article`).
- The raw #307 search logs `tmp/erdos307-*.txt` (about 2 GB). The notes record their counts.
- Zenodo/Hexagon upload screenshots and receipts.
- The 3 MB Green-15 `.smt2` file, which `green15-marker-z3.mjs` regenerates.
- The workspace's own cleanup audit files (`deletion-audit.csv`, `cleanup-inventory.csv`, `onedrive-unverified.csv`, `git-drafts/`) and a stale copy of this import (`tmp/erdos-import-check`).

Seven #168 scripts and one #243 review prompt differ from their workspace originals only in machine-specific paths. The portable versions here were kept.
