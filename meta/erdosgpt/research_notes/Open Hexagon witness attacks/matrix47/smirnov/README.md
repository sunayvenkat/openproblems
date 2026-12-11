# Exact Smirnov error test

Source: A. V. Smirnov, [The Approximate Bilinear Algorithm of Length 46 for Multiplication of 4×4 Matrices](https://arxiv.org/abs/1412.1687), 2014, 8 pages. The downloaded PDF is preserved here with SHA-256 `90db5ad757a7b22d8c40556a8bde870673f96a548d6ba04826b01ebe006d898e`.

**Outcome: no nonzero scalar parameter makes this particular approximation exact with a rank-one or rank-two error correction.** This is an exclusion of a proposed route, not a solution of the complex rank-47 catalogue problem.

## Exact reconstruction

The table prints 46 triples `(gamma, alpha, beta)` of 4×4 coefficient matrices at x=1/10. Reading the rows across the three adjacent matrices gives 352 nonzero entries among 2208. There is one important exception to the monomial rule: gamma in term 46 at row 2, column 3 is `x+x²`, printed as `0.11`. All other nonzero entries are ±x^e for e in {-1,0,1,2}.

Let

`S(x)_(c,a,b) = sum_t gamma_t[c] alpha_t[a] beta_t[b]`

in row-major coordinates, with c the output coordinate C_ik, a the input A_ij, and b the input B_jk. Let T be the exact multiplication tensor and E(x)=S(x)−T.

`smirnov_exact.py` extracts the original PDF table, checks the term and coefficient counts, expands all 4096 coordinates using exact Laurent-polynomial arithmetic, and checks that every constant coefficient is T and every negative-power coefficient cancels. The error has 133 nonzero coordinates. Its sum of coordinate squares, for the real formal parameter, is exactly

`37 x² + 53 x⁴ + 37 x⁶ + 3 x⁸ + 4 x¹⁰ + 2 x¹²`.

The first three terms agree with the independently printed objective expansion in the paper. `factors.json`, `error_tensor.json`, and `exact_error_certificate.json` preserve the complete exact data.

## Small certificate excluding rank one or two

Flatten E along its alpha coordinate. Choose rows A11,A12,A13 and columns

`(C11,B41), (C12,B11), (C11,B34)`.

The resulting submatrix is

```text
[-x³   0    0 ]
[ 0   -x    0 ]
[ 0    0    x³]
```

Every corresponding entry of T is zero. The three diagonal values come respectively from terms 26, 31, and 45 alone. The only off-diagonal contributions are the two cancelling constants from terms 13 and 26 in coordinate `(C11,A12,B41)`; the remaining off-diagonals have no contributing term.

Its determinant is x⁷. Thus the flattening has rank at least three for every nonzero complex x, and therefore so does E(x). A one- or two-term rank-one correction cannot equal −E(x). This excludes every nonzero complex parameter at once, including roots of unity and algebraic specializations; no numerical root search is needed.

`verify_small_minor.py` independently recomputes these nine coordinates from the saved factor table using only Python's standard library. It writes `small_minor_certificate.json` and asserts every entry exactly.

## Stronger certificate and limits

The complete exact expansion also supplies diagonal monomial minors of orders 10,11,9 in the gamma,alpha,beta flattenings, with determinants x²⁰,x²¹,x¹⁶ respectively. Consequently **rank(E(x))≥11 for every x≠0**. At x=1 all three flattenings have rank 16.

This also rules out retaining 42 or more of the 46 original terms and obtaining an exact decomposition with at most 47 terms at the same parameter: changing s original terms and adding one new term would express E as a sum of at most 2s+1 rank-one tensors, whereas s≤4 gives at most 9. It does not rule out larger changes to the approximation, different parameterized families, or an unrelated rank-47 decomposition.

The singular limit x=0 remains an approximate/border-rank statement. Several displayed factors contain x^(-1), so substituting zero into the individual terms does not produce an exact rank-46 algorithm.

## Reproduction

Run `smirnov_exact.py` to re-extract and expand the full PDF. It requires pypdf (installed in the workspace's `.research-tools/python`) and SymPy. Then run `verify_small_minor.py`, which requires only the standard library and `factors.json`.

No main ALS files were altered. The full 46-term tensor was not deformed or optimized in this round; only the all-parameter correction route was tested and excluded exactly.
