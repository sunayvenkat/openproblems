# Exact first lifting obstruction for the five Hexagon rank-47 schemes

This directory records a failed route to the live [complex4×4 rank≤47 target](https://conjectures.io/problems/math30catalog-source16). It does not prove or refute that target.

## Source and encoding

Primary source: Tejasvi Singh Tomar, [*Local optimality of rank-47 schemes for4×4 matrix multiplication over F2*, Hexagon2611.00375v1](https://hexagonmath.org/2611.00375v1). The PDF, saved as `2611.00375v1.pdf`, has SHA-256

`a805e27e30acc4ebed401f410924db61bf2bab0275c767b5fba19f4782ae28dc`.

The 47 rows of Table6, on PDF page23, were automatically parsed from the web tool's text representation of that version. Each row contains15 four-digit hexadecimal numbers, grouped as three factors for AT47, KM47, C3, C4 and C5. The resulting `schemes.json` has SHA-256

`7c6f49a62ef4c6c9812967320863d428c3be98f64de469377576157606424aa2`.

For a factor matrix M, bit4i+j is its entry(i,j), with0≤i,j<4. The convention is the cyclic tensor

T=Σ_(i,j,k) E_ij⊗E_jk⊗E_ki.

Every one of the five parsed schemes was expanded independently of any claimed rank/local-optimality certificate and agrees with T modulo2 in all4096 coordinates. The new class in the paper is C4; the paper's local-optimality theorem is purely characteristic two.

The source's complete certificate archive is [Zenodo23652770](https://doi.org/10.5281/zenodo.23652770), distinguished from the paper's bibliographic record23721965. This calculation only needs Table6 and did not download or execute that large archive.

## What was computed

Let x0 be one of the published0/1 factor lists, and F(x) the sum of its47 outer products. There are2256 factor entries and4096 tensor equations. Allow **every** entry to change, including entries that reduce to zero. A lift modulo4 has the form x=x0+2δ, δ over F2, and satisfies

F(x0+2δ)=F(x0)+2Jδ (mod4).

Thus a necessary and sufficient first lifting condition is

Jδ=b, where b=(T−F(x0))/2 (mod2).

`lift_mod4.py` constructs J exactly with Python integer bitsets and performs Gaussian elimination while tracking combinations of the original equations. It also outputs full right and left nullspace bases. Variable48t+16p+i is coordinate i of factor p of term t. Equation256a+16b+c is the coordinate E_a⊗E_b⊗E_c.

| Scheme | rank J | dim ker J | dim coker J | Inconsistent left-basis relations |
|---|---:|---:|---:|---:|
| C4 |2117|139|1979|512|
| AT47 |2117|139|1979|22|
| KM47 |2117|139|1979|157|
| C3 |2117|139|1979|290|
| C5 |2117|139|1979|34|

All five systems are inconsistent. The final column depends on the chosen elimination basis and is not an invariant beyond being positive.

## Exact certificates and validation

Each `{scheme}_mod4.json` records:

- the first inconsistency certificate as an explicit subset of original equation indices;
- all139 kernel basis vectors, encoded as hexadecimal2256-bit integers;
- all1979 cokernel basis vectors and their paired right-hand-side values, encoded as hexadecimal4096-bit integers.

For an obstruction vector λ, a verifier checks λᵀJ=0 and λᵀb=1 over F2. This is a complete finite certificate that Jδ=b has no solution. The script verifies **every** emitted cokernel relation and every emitted kernel vector. Two seeded dense finite-difference checks independently compare J with F(x0+2δ) modulo4; a small inconsistent toy system checks the provenance/elimination path. All checks passed. `mod4_summary.json` records source/data/script hashes. Reproduce with:

```powershell
& 'C:/Users/sunay/AppData/Local/Python/pythoncore-3.14-64/python.exe' 'research_notes/Open Hexagon witness attacks/matrix47/lift_mod4.py'
```

The script uses only Python's standard library. It does not import or run source-paper programs. A separate agent's `verify_gauge_span.py` and the parent independently reproduced the differential/gauge conclusion.

## Strength and limits

The direct certificate excludes lifts over Z/4Z, and consequently excludes fixed-support sign lifts and any integral Z2 lift reducing to these representatives. It permits changes at initially zero coordinates, so its scope is stronger than merely trying±1 signs.

The team independently verified that the139-dimensional kernel consists exactly of tangent directions from matrix-multiplication isotopies and term rescalings. The separate `ramified_lift_obstruction.md` and `ramified_nonlift_analysis.md` discuss the resulting obstruction for integral ramified DVR lifts. That argument needs the gauge action in addition to the mod4 computation; inconsistency modulo4 alone must not be described as excluding arbitrary ramified lifts.

None of this excludes a complex rank-47 decomposition with different reduction, a decomposition over a residue extension not equivalent to one of these classes, or an algorithm with genuinely bad reduction at2. It supplies neither a global rank≥48 theorem nor a complex rank47 construction. The active user goal remains unachieved.

## Concrete characteristic-zero data for the next phase

- [University of Lille primary rank48 page](https://fmm.univ-lille.fr/4x4x4.html).
- [Rational LRP data](https://fmm.univ-lille.fr/4x4x4_LRP.mpl.bz2), downloaded here as `4x4x4_LRP.mpl.bz2`; compressed SHA-256 `cdee0e01d6becca3033a62e081c3883f567d3960dd084b6f50b5223e4537046a`.
- The standard-library decompression `4x4x4_LRP.mpl` has6247 bytes and SHA-256 `2afae2bca201874fd474e455063fa0bb26147cfde1605de00b63d82f2734692f`.
- [Rational tensor data](https://fmm.univ-lille.fr/4x4x4_tensor.mpl.bz2), not downloaded.
- [Dumas–Pernet–Sedoglavic paper](https://arxiv.org/html/2506.13242v1), AppendixA, links the three `4x4x4_48_rational_{L,R,P}.sms` files in [their PLinOpt data directory](https://github.com/jgdumas/plinopt/tree/main/data).
- [Original AlphaEvolve mathematical-results notebook](https://github.com/google-deepmind/alphaevolve_results/blob/master/mathematical_results.ipynb).

The downloaded LRP file explicitly warns that its encoding is **not** PLinOpt's convention. The parent subsequently converted it: transposing all three matrix-factor coordinate orders gives the cyclic trace tensor used here. Clearing the output denominator8 verifies all4096 tensor coefficients exactly. `char0_als.py` records the source hash and checks this equality before any search.

## Characteristic-zero searches completed

The first four deleted-term starts, each with1000 alternating least-squares iterations over complex coefficients, stalled at residual norm approximately1. The sixteen additional starts in `char0_als_multistart.py` used four perturbation sizes and4000 iterations each. Their outcomes are in `multistart/results.json`; the smallest norm was again approximately1. Larger perturbations often produced growing term norms without a small residual. None supplies a rank47 certificate or a lower bound.

`char0_curvature.py` refined one stalled point to residual norm1 and gradient norm3.4e-13. Its analytic real gradient and Hessian-vector map passed central finite-difference and symmetry checks. The eigensolver did **not converge**: the original2001-iteration attempt returned no converged eigenvectors; a bounded81-iteration repeat likewise returned none. `curvature_results.json` records this explicitly. No conclusion about positive semidefiniteness or absence of an improving direction is justified.

A separate exact route used [Smirnov's46-product approximation](https://arxiv.org/abs/1412.1687). Its complete Laurent-polynomial expansion was reconstructed and independently checked. The error has a flattening minor with determinant x^21, proving rank(error)≥11 at every nonzero complex parameter. Thus adding one or two products cannot make that particular scalar-parameter family exact. The small hand-checkable minor, complete data, proof and verifiers are in `smirnov/`. The parent reran both the complete expansion and the independent nine-entry minor verifier successfully.

No complex rank47 algorithm or universal impossibility proof was obtained.
