# Round state: Hexagon cyclic product covers

15 November 2026. **No new complete solution of a still-open listed target. Goal unresolved. All computations and agents finished; no solver session or complete candidate awaits verification.**

## Completed all-order energy and feasibility

- Positive curve C_a={lambda(theta+a lambda)} has ordered r-product multiplicity at most 2r! and energy O_r(q^r), with all repeated-root/small-characteristic cases retained.
- Inverse curve C^-={lambda/(theta+lambda)} has multiplicity at most r!, but is a translated/inverted classical Bose–Chowla set with one point omitted. No priority claim.
- Bounded base-field scalar translates of the positive curve fail to cover in sufficiently large odd characteristic. This is a source-family exclusion only.
- In characteristic two, three translates remove the first quadratic trace obstruction. COMPLETE POLYNOMIAL SPLITTING IS STILL MISSING.
- Cyclic multiplicative groups F_(2^(mr))^* have usable comparable scales; do not confuse them with additive XOR groups. A uniform full product cover would transfer through the audited finite reduction.
- Cubic additive-quartic chart and base-field-unit slice are valid but do not cover all extension units or every order. See torus_energy.md.

## Final mixed-chart norm computation: COMPLETED

For M=T^3+T+1 and q=2^m with 3 not dividing m, the F8* translates of three Bose lines form a 21-line family A. All 252 mixed quadratic charts, including inverse targets and GLOBAL NORM RESIDUALS, have been processed.

- 49 pole groups.
- 1,113 local kernel-basis vectors and identities.
- Both global parity systems have explicit negative duals. Polynomial functional is zero for even m and extraction of coefficient z0^6 for odd m.
- Global span rank is 20; adjoining the target increases it to 21, for both parities.
- Source-family scope: A^2/A and A/A^2 ONLY. NOT A^3 or A^-3; not the entire union of A and its inverse.
- The recorded normality/filtered-degree/AS-descent/Lang–Weil argument is separate from the finite algebra checker.
- Order-four exponent chart (4,2,1,-1) has a genuine cubic intermediate extension; the naive AS-only tower fails only for that chart.

The norm system is finished. Do not relaunch it as an unexecuted or pending next step. See torus_cover.md and f8_global_norm_relations.json.

## Terminal normal-matrix work

Known Drury/Holden rational real-orthogonal seed reconstructed exactly, with signed permutation weights and compound marginals. Seed is NOT new. The compound obstruction is not scalar Marcus–de Oliveira separation.

One bounded deterministic surrogate fit failed; no candidate. Exact 1,200-case spectral grid: all determinants strictly inside actual hulls, zero exterior/boundary cases, maximum normalized gap -4/49. No universal impossibility follows. Hexagon2611.00117 concerns Hermitian mixed-determinant hyperbolicity cones and a determinant multiplier, not arbitrary complex scalar hulls. See normal_matrices.md.

## Completed verification and its limits

Root reran the SAME implementations successfully:
verify_torus.py, verify_normal_facet.py, check_normal_grid.py, torus_symbolic.py, f8_quadratic_classes.py and f8_inverse_classes.py.

Root also independently checked the negative dual pairings, degree/group bounds, twenty norm-boundary monomials and Norm^2 parity.

The separately implemented standard-library verify_f8_norm_certificate.py then passed all 1,113 polynomial identities and independently recomputed all 49 local matrix ranks/nullities and saved basis ranks, proving local basis independence/completeness. It reconstructed 252 chart descriptors and checked 126 saved translations. Both global target-rank tests passed. Root reran it successfully; exact input hashes and scope are in verify_f8_norm_certificate.json.

This checker imports no producer code. HOWEVER, the eighteen base charts are inputs. It does not independently prove parametrizations, normality, filtered-degree/descent, AS geometry, Lang–Weil or coverage. No complete1192 proof follows from these finite checks.

## Continuation boundary

The remaining finite-cover questions are unmixed A^3 and A^-3 or a genuinely different correlated separated cover, PLUS the full all-order requirement. Low energy, first trace feasibility, a generic slice, unrelated finite covers, and a cubic-only construction do not complete1192. Do not repeat terminal norm calculations or the exhausted bounded normal-matrix grid as pending work.

Report: C:/Users/sunay/OneDrive/Documents/ChatGPT/ErdosGPT/reports/Hexagon cyclic product covers.md.
