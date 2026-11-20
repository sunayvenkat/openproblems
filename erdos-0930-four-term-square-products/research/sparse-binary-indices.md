# Binary digits in the balancing index of two square-producing blocks

**Theorem.** Let two positive disjoint blocks of four consecutive integers have square joint product. If their mixed Pell representation has balancing index \(j\) with at most six ones in its binary expansion, their starts are \(33,1680\). Thus any further mixed pair has at least seven nonzero binary digits in \(j\), even when the positions of the digits and both Pell exponents vary independently. [Pell reduction and boundary case](binary-neighbors.md) · [Exact verifier](sparse-binary-indices.py)

## Why finitely many digit patterns suffice

Write \(\beta=3+\sqrt8\), \(\beta^j=U_j+\sqrt8 V_j\). For a mixed pair there are positive odd \(r,h\) and \(t\ge2\) with \(V_j=T_h(t)\) and \(4T_r(t)+5=y^2\), where \(T_r\) is the first-kind Chebyshev polynomial. Then \(j\) is odd. The established prime exclusions give \(\gcd(rh,510510)=1\). These exclusions include 17. [Luca and Walsh, pp. 282–285](https://hrcak.srce.hr/file/27924#page=2) · [Single-block exclusions](prime-indices.md)

Every auxiliary prime \(\ell\) used below satisfies \(\beta^\Delta=1\) in the quadratic algebra over \(\mathbb F_\ell\), where \(\Delta=2^{20}(2^{60}-1)\). Thus all tests depend on \(j\bmod\Delta\). Keep bit positions \(1,\ldots,19\) as they are. Replace every \(a\ge20\) by \(20+((a-20)\bmod60)\), preserving \(2^a\bmod\Delta\). If two bits occupy the same position, carry them to the next position; a carry to position 80 returns to 20. Each carry reduces the number of summands. A nonempty set of positions at or above 20 remains nonempty and stays in that range throughout the process.

It follows that every candidate of weight at most six is represented by
\[
  j'=1+\sum_{a\in A}2^a,\qquad A\subseteq\{1,\ldots,79\},\quad |A|\le5 .
\]
If the resulting pattern is \(j'=1\) or \(j'=5\), the original index was that exact integer. Indeed, neither pattern has a bit at or above position 20, while the original low bits were already distinct. The positive-start case \(j=5\) has the unique partner pair \(33,1680\); \(j=1\) gives start zero. [Boundary proof](binary-neighbors.md)

## How all odd partner exponents are tested

At each prime \(\ell\), set \(v=V_{j'}\bmod\ell\) and skip \(v=\pm1\). The eigenvalue of \(v\), a root of \(X^2-2vX+1\), has order \(d\) dividing \(G=\ell-(\frac{v^2-1}{\ell})\). Use this condition only if all prime factors of \(G\) are at most 17. An eigenvalue of \(t\) lies in the same cyclic group and its \(h\)-th power is an eigenvalue of \(v\). Hence on the least common multiple of any collection of tested orders there is a single unit \(e=rh^{-1}\). Every \(5+4T_e(v)\) must be a square or zero modulo the corresponding prime. This argument permits arbitrary \(h\), and the two eigenvalues have identical half-traces at every exponent. [Finite-field proof](binary-neighbors.md) · [Periodic residue implementation](mixed-density.py)

The first sieve works with \(u=(j'-1)/2\) modulo \(720720\). Exactly 168 primes through 75,000 satisfy \(\beta^{2\cdot720720}=1\); here \(2\cdot720720\mid\Delta\). Six exponent moduli leave 1,335 possible residues for \(u\). Split the ordered bit positions into left and right groups. Once the sum of the left powers of two is fixed, each admissible residue specifies a unique required residue for the right sum. The verifier enumerates all right sums of that residue and requires the first right position to exceed the last left position. This includes every set of distinct positions exactly once.

The next sieve uses all 440 primes through 75,000 satisfying \(\beta^\Delta=1\) and eleven exponent moduli. In the final sieve, primes through \(10^6\) having the same periodicity supply their exact eigenvalue orders. Starting with the unique unit modulo two, each step lifts **every** surviving exponent residue to the new least common multiple, then tests all applicable square conditions. The choice of which modulus to process next affects only runtime. The independent phase computation that preceded this verifier used the Pell and Chebyshev implementations from the original block search for its final intersections. The saved version evaluates the final quadratic characters with the separate binary-neighbor implementation. [Complete calculation and prime selection](sparse-binary-indices.py) · [Independent quadratic arithmetic](binary-neighbors.py)

| Binary digits in \(j'\) | After the first sieve | After the fixed exponent moduli | Final possibilities other than 5 |
|---:|---:|---:|---:|
| 2 | 1 | 1 | 0 |
| 3 | 0 | 0 | 0 |
| 4 | 3 | 0 | 0 |
| 5 | 1,810 | 42 | 0 |
| 6 | 30,903 | 716 | 0 |

## A stronger restriction when 37 divides either marked index

Let \(s_b(n)\) be the sum of the base-\(b\) digits. Every positive multiple of \(b^m-1\) has \(s_b(n)\ge m(b-1)\). Replace powers of \(b\) by their residues modulo \(m\) in the exponent. Carry \(b\) identical terms to the next position, cyclically. Each carry reduces the number of terms by \(b-1\), and a positive input leaves at least one term. The final represented value lies between 1 and \(b^m-1\), so divisibility forces all \(m\) digits to equal \(b-1\).

When \(37\mid rh\), the earlier congruence gives one sign \(\sigma\) with \(M=32\,057\,588\,742\,379\,200\mid j-\sigma\). Both \(2^{12}-1\) and \(10^6-1\) divide \(M\). Thus \(s_2(j-\sigma)\ge12\) and \(s_{10}(j-\sigma)\ge54\). Since \(j\) is odd, \(s_2(j-1)=s_2(j)-1\), \(s_2(j+1)\le s_2(j)\), \(s_{10}(j-1)=s_{10}(j)-1\) and \(s_{10}(j+1)\le s_{10}(j)+1\). Every such \(j>1\) therefore has at least 12 binary ones and decimal digit sum at least 53. [All-cofactor degree-37 congruence](class37-local.md)

Luca and Walsh state a conjecture on every marked index, and Bauer and Bennett exhibit the positive pair \(33,1680\). Neither cited paper gives these digital restrictions. The unrestricted pair problem remains open beyond the families proved here. [Luca and Walsh, p. 282](https://hrcak.srce.hr/file/27924#page=2) · [Bauer and Bennett, §4](https://www.math.ubc.ca/~bennett/Erdos-Graham.pdf#page=4)
