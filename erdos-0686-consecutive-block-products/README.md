# Erdős #686, ratio-25 variant: products of consecutive blocks

**Target.** Can (m+1)(m+2)⋯(m+k) = 25·(n+1)(n+2)⋯(n+k) hold with disjoint blocks, for unbounded block length k? ([conjectures.io entry](https://conjectures.io/problems/erdos686-erdos-686-variants-twenty-five))

## Status: OPEN. Only k = 3 is treated here.

[notes/erdos686-length-three.tex](notes/erdos686-length-three.tex) treats k = 3. With x = m+2 and y = n+2 the equation becomes x³ − x = 25(y³ − y). This reduces to the 60 Thue equations a³ − 25b³ = −h, one for each h | 15600. The complete solutions come from Magma V2.29-10 (`code/erdos686-thue-check.m`, output in `results/erdos686-thue-results.json`). A postfilter (`code/erdos686-thue-verify.mjs`) then excludes k = 3. Completeness rests on Magma's Thue solver and has not been certified independently. `code/erdos686-elliptic-search.mjs` is an earlier direct search. No novelty claim is made.

## ErdosGPT progress mapped 2026-11-19

Existing ratio-25 length-three Thue reduction supplemented by continued-fraction searches, even small-length checks and ratio-4/25 source audits. Magma-dependent certificates retain their limitations.

These are workspace results and source-audit outcomes. Status dates and attribution in the linked notes govern; this import is not a new mathematical or live catalogue review. Read accompanying reviews before using a draft claim.

### Files

- [erdos686-length-three.tex](notes/erdos686-length-three.tex)
- [erdos686-continued-fractions.tex](../meta/erdosgpt/erdos686-continued-fractions.tex)
- [workspace_and_proofs.md](../meta/erdosgpt/research_notes/Erdos%20theorem%20transfer%20investigation/workspace_and_proofs.md)
- [conjecture_candidates.md](../meta/erdosgpt/research_notes/Hexagon%20conjecture%20solution%20search/conjecture_candidates.md)
- [crossmatch_proof_routes.md](../meta/erdosgpt/research_notes/Hexagon%20conjecture%20solution%20search/crossmatch_proof_routes.md)
- [686-699-647.md](../meta/erdosgpt/research_notes/Hexagon%20finite%20witness%20routes/686-699-647.md)

Scripts and their saved outputs are indexed together in the [complete problem inventory](../meta/erdosgpt/PROBLEM_INDEX.md#erdos-0686). The source snapshot retains sibling files and the original `tasks/` and `research_notes/` layout so script-relative reads remain valid.

See the [import and verification record](../meta/erdosgpt/README.md) for execution instructions, provenance and limits.
