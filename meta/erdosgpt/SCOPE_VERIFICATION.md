# Scope-correction verification

The current repository retains 40 research entries: 39 numbered Erdős problems and the Erdős–Straus first-return problem. Each has a concrete outcome and an evidence link in [SCOPE.md](SCOPE.md). Reference-only problems have no standalone page, root-table row or problem-inventory heading.

The verifier checks the exact retained problem set, inventory headings, source associations, retained artifact hashes and syntax/data integrity. The earlier eight mathematical checker runs are recorded in [the verification history](VERIFICATION.md); this cleanup changes selection, links and validation, without changing research algorithms or mathematical conclusions. Current structural counts are recorded after the final check below.

## Current checks

- Exactly 39 numbered problem pages and inventory headings, plus the retained Erdős–Straus research entry.
- 1,058 retained imported files with matching publication hashes.
- Syntax checks for 331 Python scripts; 214 JSON files and all included JSONL parse.
- Eight compressed certificates decompress and parse completely.
- 2,070 local navigation links resolve.
- Negative control: temporarily reintroducing a removed reference-only page makes the scope check fail; the temporary page was removed.

The original ErdosGPT source files and research algorithms were not changed. Expensive searches and complete mathematical proofs were not rerun for this selection-only cleanup.

## December 2026 additions

On 11 December 2026 three numbered entries were added: #141, #364 and #829. The scope is now 42 numbered Erdős problems plus the Erdős–Straus entry. `verify_import.py` passes with the updated `retained_problem_ids`. The added files are not hash-listed in `SOURCE_MANIFEST.json`; [README.md](README.md#december-2026-backup) describes them.
