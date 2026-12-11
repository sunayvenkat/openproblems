# Global 47-term deformation: completed numerical search

Status: all runs completed on 15 November 2026. **No exact rank-47 matrix-multiplication scheme was found. No rank lower bound follows.** The user’s full new-solution goal remains unresolved.

The target is exact complex 4×4 matrix multiplication using at most 47 scalar products, [the live catalogue entry](https://conjectures.io/problems/math30catalog-source16). These runs start from [Smirnov’s 46-term border-rank construction](https://arxiv.org/abs/1412.1687), append a 47th rank-one term, and optimize the full factors over complex numbers. All coefficients of all 47 terms, including initially zero entries, may change. This is broader than asking whether one correction term cancels the error of a fixed scalar specialization.

## Source and checks

The earlier exact Smirnov reconstruction supplies the Laurent-polynomial factors and error tensor. The source factors have SHA256 `4bf34ad5516147976fb258f0f88a992846a8f41419eb8a5a45b77efc9a4359b6`. The source audit is in [the earlier reconstruction folder](<C:/Users/sunay/OneDrive/Documents/ChatGPT/ErdosGPT/research_notes/Open Hexagon witness attacks/matrix47/smirnov/README.md>).

Each sampled specialization was checked numerically against the reconstructed target-plus-error tensor in all 4,096 coordinates, with maximum discrepancy below 1e−8. The L-BFGS objective’s analytic gradient passed directional finite-difference checks. Every ridge stage checked that its first full alternating sweep did not increase the regularized objective beyond its stated numerical tolerance. The error-aligned starts checked that fitting the extra rank-one term did not worsen the starting error. These are implementation checks, not exact solution certificates.

The residual reported below is the Frobenius norm of the complete 4,096-coordinate tensor error. A term norm is the product of the Euclidean norms of its three factors. Every JSON manifest explicitly has `exact_certificate: false`.

## Completed runs

| Method | Bounded scope | Best residual norm | Largest term norm at that result |
|---|---|---:|---:|
| L-BFGS norm-penalty continuation | 3 initial specializations, 18 stages, at most 450 iterations each | 0.13090900733391342 | 64197.45301366372 |
| Regularized alternating least squares | 2 deformed starts, 8 stages, at most 1,500 sweeps each | 0.09480916546300086 | 25704.168662298747 |
| Error-aligned extra-term starts | 2 starts, 6 stages, 1,000/1,000/4,000 sweeps per start | 0.09882579999736253 | 100677.11332054011 |

The L-BFGS specializations were epsilon=0.03, 0.1, 0.3; the ridge starts continued the latter two. The aligned starts used epsilon=0.3 and 0.7; the epsilon=0.7 continuation ended at residual 0.15568890144945516 with largest term norm 32094.286509538335. Lower penalties led to large cancelling terms rather than an exact decomposition. The small residuals are floating-point approximation results with no certified error enclosure or algebraic reconstruction.

The three executed entry points are [deform.py](<C:/Users/sunay/OneDrive/Documents/ChatGPT/ErdosGPT/research_notes/Hexagon integral covering attack/matrix47_global/deform.py>), [ridge.py](<C:/Users/sunay/OneDrive/Documents/ChatGPT/ErdosGPT/research_notes/Hexagon integral covering attack/matrix47_global/ridge.py>), and [aligned.py](<C:/Users/sunay/OneDrive/Documents/ChatGPT/ErdosGPT/research_notes/Hexagon integral covering attack/matrix47_global/aligned.py>). Full stage records are in [results.json](<C:/Users/sunay/OneDrive/Documents/ChatGPT/ErdosGPT/research_notes/Hexagon integral covering attack/matrix47_global/results.json>), [ridge_results.json](<C:/Users/sunay/OneDrive/Documents/ChatGPT/ErdosGPT/research_notes/Hexagon integral covering attack/matrix47_global/ridge_results.json>), and [aligned_results.json](<C:/Users/sunay/OneDrive/Documents/ChatGPT/ErdosGPT/research_notes/Hexagon integral covering attack/matrix47_global/aligned_results.json>). Saved NPZ files preserve the numerical factors.

## Exact limits

There is no exact candidate awaiting verification, and no search process remains running. The source is a border-rank construction; approaching it with large cancelling terms does not establish exact rank at most 47. The earlier fixed-specialization error-rank obstruction does not prohibit these global deformations, and these failed global deformations do not exclude other rank-47 schemes. No complete listed target was resolved.
