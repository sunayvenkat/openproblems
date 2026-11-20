# Cyclotomic smooth blocks and the remaining carry problem in Erdős 396

Audit date: 15 November 2026. The proposed smooth-block construction is valid and classical in substance. It solves the large-prime-factor obstruction, but does not yet supply all prime-power valuations required by the pinned target. No complete solution of 396 is claimed.

## Is the proposed simultaneous cyclotomic construction correct?

### Takeaway

Yes. For each fixed k and each positive delta, it produces infinitely many n such that all of n,n−1,...,n−k are n^delta-smooth. The constants and polynomial degree may be extremely large; this does not affect the existence argument.

### Cited Findings

- Balog and Wooley, [On strings of consecutive integers with no large prime factors](https://www.math.purdue.edu/~twooley/publ/1998%20consec.pdf), J. Austral. Math. Soc. (Series A) 64 (1998), 266–276, prove a stronger result in Theorem 1: for every fixed u>1, infinitely many strings have all prime factors at most n^(1/u), with string length growing on an iterated-logarithm scale. Lemma 2.2 and its proof explicitly use Chinese-remainder exponent choices to put several binomial values into perfect-power-minus-one form, then factor them cyclotomically. Thus the present idea should not be presented as a new smooth-block theorem.
- The publisher's [article record](https://doi.org/10.1017/S1446788700001750) confirms the authors, 1998 volume, pages, and stated smooth-string conclusion.

### Inferences

The following is a direct verification of the proposed fixed-length construction.

Fix k≥0 and 0<epsilon<1. Choose pairwise disjoint finite prime sets and let d_b, for 1≤b≤k+1, be their products, so that

`phi(d_b)/d_b<epsilon`.

This is possible successively because the sum of reciprocals of the primes diverges even after a finite set is removed. In particular the d_b are pairwise coprime. Set D=product_b d_b.

For each prime p≤k+1, use the Chinese remainder theorem to solve

`E_p ≡ v_p(b) (mod d_b)` for every b.

Add a sufficiently large multiple of D to make E_p≥max_b v_p(b). Then define

`A_0=product_(p≤k+1) p^E_p`.

All prime factors of b lie in this product. For each b, every valuation E_p−v_p(b) is nonnegative and divisible by d_b; hence

`A_0/b=U_b^d_b`

for a positive integer U_b. With A(t)=A_0 t^D, one has the exact identity

`A(t)−b=b[(U_b t^(D/d_b))^d_b−1]`

`       =b product_(d|d_b) Phi_d(U_b t^(D/d_b))`.

Each factor is a nonzero integer for sufficiently large integer t. Its degree in t is

`(D/d_b) phi(d) ≤ D phi(d_b)/d_b < D epsilon`.

The inequality phi(d)≤phi(d_b) holds for d|d_b; here it is especially immediate because the chosen d_b are squarefree. All roots of Phi_d lie on the unit circle, so the evaluated factor has absolute value at most `(U_b t^(D/d_b)+1)^phi(d)`. Since all parameters other than t are fixed, every such value is O(A(t)^epsilon). There are only finitely many factors, so all their prime factors, and those of b, are at most A(t)^(2epsilon) once t is sufficiently large.

Take n=A(t)−1. Then n−i=A(t)−(i+1) for 0≤i≤k. Given delta>0, choosing 2epsilon<delta and increasing t if necessary gives the claimed n^delta-smooth block. In particular delta<1/2 removes the large-prime obstruction in the earlier binomial audit.

### Gaps

- Smoothness controls the size of prime divisors. It does not determine the base-p digits or the p-adic exponent of the central binomial coefficient.
- The theorem is not a construction of a 396 witness until all the corresponding carry inequalities are proved.

## Which carry inequalities can be forced uniformly by the exponent choices?

### Takeaway

All primes p≤k+1 can be handled uniformly for every integer t. The unresolved primes are the new prime divisors of the cyclotomic values.

### Cited Findings

- The [pinned 396 target](https://conjectures.io/problems/erdos396-erdos-396) requires the entire product n(n−1)...(n−k) to divide C(2n,n), including the sum of valuations when a small prime divides several factors. The exact parameter audit is in `binomial.md` in this folder.
- Kummer's carry interpretation is recalled with its source in [Hexagon 2610.00239v1, §1.3](https://hexagonmath.org/pdf/2610.00239v1). The uniform consequences below are direct deductions for the cyclotomic family.

### Inferences

Enlarge each E_p, preserving its residue class modulo D, until

`E_p>max_(1≤b≤k+1) v_p(b)` and `E_p≥v_p((k+1)!)`.

For any integer t≥1, v_p(A(t))≥E_p. Consequently

`v_p(A(t)−b)=v_p(b)`

for every b in the block: the two terms in the difference have unequal p-adic valuations. Summing gives

`v_p(product_b(A(t)−b))=v_p((k+1)!)`.

On the other hand, n=A(t)−1 has at least E_p trailing base-p digits equal to p−1. Doubling n produces a carry at each of those positions. Thus

`v_p(C(2n,n))≥E_p≥v_p((k+1)!)`.

This proves the required inequality simultaneously at every p≤k+1, with no averaging over t.

One can include any additional fixed finite set of primes in A_0. For a new p>k+1, set E_p to a positive multiple of D. Then p divides A(t), but none of the numbers A(t)−b, since 1≤b≤k+1<p. Thus every chosen finite prime set can be disposed of without spoiling the perfect-power identities.

The remaining p>k+1 divides at most one neighbor, since it cannot divide a nonzero difference b−c of magnitude at most k. Write that neighbor as A(t)−b. The target then requires

`sum_(j≥1) [ {n/p^j} ≥ 1/2 ] ≥ v_p(A(t)−b)`.

This is precisely Legendre's formula for v_p(C(2n,n)). When p>2k, its first summand is zero because n mod p=b−1≤k<p/2. At least the necessary number of carries must therefore occur at higher positions.

For primes not dividing the cyclotomic index, a cyclotomic divisor imposes an order congruence on U_b t^(D/d_b) modulo p. That congruence does not specify these higher digits of n. No argument turning it into the displayed carry bound was found.

### Gaps

- A full proof still needs a parameter t for which the inequality holds for **every new prime factor**, with its full multiplicity, simultaneously.
- CRT at a fixed finite collection of primes does not control primes that appear only after t has been chosen.
- An ordinary residue-class sieve over t≤T does not automatically give the required uniformity for prime factors as large as a positive power T^e of a high-degree polynomial value. Summing the individual counting errors can exceed the interval being searched; no estimate that repairs this was supplied.

## Does cyclotomic shape itself force the missing higher carries?

### Takeaway

No. Even arbitrarily strong fixed smoothness together with perfect-power-minus-one shape can coexist with zero carries at a prime divisor. Selecting successful parameters, rather than merely factoring the neighbors, is the essential remaining step.

### Cited Findings

- The small example n=63 has base-7 expansion 120. Doubling gives 240 with no carry, so 7 divides n but does not divide C(126,63), even though 7<sqrt(126). This is an exact arithmetic example, not a claim against the existential conjecture.
- Balog–Wooley's [1998 theorem](https://www.math.purdue.edu/~twooley/publ/1998%20consec.pdf) supplies prime-factor size bounds. Its statement does not include central-binomial carry inequalities.

### Inferences

There is an infinite family showing that the same issue persists within the cyclotomic mechanism itself.

Fix any integer D≥2 satisfying phi(D)/D<epsilon. For every sufficiently large prime p, put

`n=(p+1)^D−1`.

Its cyclotomic factors Phi_d(p+1), d|D, have degree at most phi(D). Hence n is n^(2epsilon)-smooth for all sufficiently large p, by exactly the size estimate used above.

But

`n=sum_(j=1..D) C(D,j) p^j`.

If `p>2 max_j C(D,j)`, this is already the base-p expansion: its units digit is zero and its other digits are the displayed binomial coefficients, all strictly below p/2. Doubling n therefore has no carry anywhere. It follows that

`p|n` but `v_p(C(2n,n))=0`.

There are infinitely many such primes p. Thus arbitrarily strong fixed smoothness and this perfect-power-minus-one structure do **not** force even one required carry at a dividing prime. This single-neighbor example does not rule out a careful successful choice of t in the simultaneous multi-neighbor family; it rules out treating the factorization itself as a carry theorem.

For a two-neighbor numerical illustration, n=64 and n−1=63 have only prime factors 2,3,7, all below sqrt(128). Nevertheless n=64 has base-7 digits 121, doubling to 242 without carries, so the factor 7 in n−1 is absent from C(128,64).

### Gaps

- No successful averaging theorem or deterministic higher-digit argument for all cyclotomic prime divisors was proved.
- The verified lemma is a classical smooth-block construction plus a uniform treatment of any prescribed finite prime set. It remains insufficient to claim a full solution of Erdős 396.
