# Erdős #364: Three consecutive powerful integers

**Problem.** Are there three consecutive positive integers t−1, t, t+1 that are all powerful? An integer is powerful if every prime dividing it divides it at least twice. Erdős conjectured that no such triple exists. ([conjectures.io](https://conjectures.io/problems/erdos364-erdos-364), [Erdős Problems AI](https://erdosproblems.ai/wiki/problems/diophantine_problems/E0364))

## Status: OPEN / partial (an unconditional lower bound, plus conditional exclusions)

Write t² − 1 = D z² with D squarefree, and let u + v√D be the fundamental Pell unit. A triple forces 4 | t, D ≡ 7 (mod 8) and D | z. These conditions reduce the search to Pell indices that are odd multiples of D / gcd(D, v).

**Proved here, unconditionally.** Every branch with D < 10⁶ has t ≥ 10^20000. The same bound holds for every D with gcd(D, v) ≤ 150. All 101,329 eligible squarefree D < 10⁶ are certified, and 0 remain:

- 68,878 exceed the height threshold directly;
- 331 are excluded using 403 small prime witnesses;
- 2 are excluded using explicit large prime certificates.

**Conditional on Baker's explicit abc conjecture.** Any triple needs D ≥ 10⁶, (D / gcd(D, v)) log₁₀ D < 28000 and gcd(D, v) > 214. The Pell exponent must be odd and at most 4665. Two discriminants that Reinhart (2024) left open are also certified to have t ≥ 10^20000.

The Pell formulation and earlier exclusions are due to Mollin–Walsh, Stephens–Williams, Chim–Shorey–Sinha, Chim–Nair–Shorey and Reinhart. The note cites them. The new contribution is the explicit certified range above. No novelty review has been done.

## Files

- [notes/powerful-triples.md](notes/powerful-triples.md) has the full argument, the certificate tables and citations.
- `code/pell_powerful_discriminants.mjs` runs the complete D < 10⁶ computation, using exact BigInt arithmetic. Every witness is cross-checked two ways.
- `code/pell_powerful_triples.mjs` recomputes the certificates for the two Reinhart discriminants.

```sh
node code/pell_powerful_discriminants.mjs
node code/pell_powerful_triples.mjs
```

Origin: the workspace round "Searching for an Erdős counterexample" (28 November 2026). It was uploaded on 11 December 2026.

## How to continue

Push the unconditional D bound beyond 10⁶. Or show that gcd(D, v) is small for all D in some infinite family. The forcing lemma in the note, where p ∥ T_b(u) implies p | m/b, lets you test divisibility without constructing the huge Pell numbers.
