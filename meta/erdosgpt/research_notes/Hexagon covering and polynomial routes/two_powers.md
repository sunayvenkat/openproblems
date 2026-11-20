# Erdős 9: periodic two-power covers

Checked 2026-11-15. **No complete solution was obtained.** The new finite result here is an exact capacity certificate excluding every congruence cover whose prime orders divide 128. It does not exclude covers at other periods or settle Erdős 9. No old solver searches were repeated.

## 1. What is the exact target, and would a finite cover already solve it?

### Takeaway

Yes. A finite cover of every exponent pair by one prescribed residue for each odd prime would prove positive lower density, which is stronger than the listed positive-upper-density target. The construction would overcome an explicit conjectural obstruction raised by Erdős; the sources inspected do not supply a theorem forbidding it.

### Cited Findings

- The [live catalogue target](https://conjectures.io/problems/erdos9-erdos-9) is open. The [formal source](https://raw.githubusercontent.com/google-deepmind/formal-conjectures/main/FormalConjectures/ErdosProblems/9.lean) asks whether odd natural numbers not expressible as a prime plus two powers of 2 have positive upper density. Exponents are nonnegative and may be equal.
- In the primary [Erdős 1980 paper, printed p. 96](https://www.renyi.hu/~p_erdos/1980-03.pdf), Erdős asks whether a fixed finite prime set can divide all positive differences of the form \(n_j-2^u-2^v\) along an infinite sequence. He tentatively conjectures a negative answer. This is a stated conjecture, not an impossibility theorem.
- [Pan, *On integers not of the form \(p^\alpha+2^a+2^b\)*, Theorem 1.1](https://www.impan.pl/shop/publication/transaction/download/product/83300), DOI 10.4064/aa148-1-4, proves a lower bound of the shape
  \[
  x\exp\!\left(-C\log x\,\frac{\log\log\log\log x}{\log\log\log x}\right).
  \]
  This implies \(\gg_\varepsilon x^{1-\varepsilon}\), not positive density. Pan credits Crocker's earlier infinitude result. Pan's CRT modulus and sieve construction depend on the size parameter; they do not provide a finite cover of all exponent pairs.

### Inferences

Here is the exact sufficient certificate. Choose a finite set \(Q\) of odd primes, residues \(r_q\), and an integer \(L\) divisible by every \(d_q=\operatorname{ord}_q(2)\), such that
\[
\forall(a,b)\in(\mathbb Z/L\mathbb Z)^2\quad
\exists q\in Q:\quad 2^a+2^b\equiv r_q\pmod q. \tag{1}
\]
CRT gives a residue \(R\) modulo \(M=2\prod_{q\in Q}q\) satisfying \(R\equiv1\pmod2\) and \(R\equiv r_q\pmod q\). If \(n\equiv R\pmod M\) and \(n=p+2^a+2^b\), condition (1) forces some \(q\mid p\), hence \(p=q\). Up to \(x\), these exceptions number at most
\[
|Q|\bigl(1+\lfloor\log_2x\rfloor\bigr)^2.
\]
Therefore the exceptional set in Erdős 9 would have lower density at least \(1/M\). This handles nonnegative, equal, and unequal exponents without additional assumptions.

The inspected primary sources do not justify announcing that such a cover cannot exist. Conversely, they do not make a finite cover routine: obtaining one would contradict the finite-divisor conjectural expectation in the 1980 source.

### Gaps

No residues satisfying (1) were found. The existing numerical failures are not certificates that all finite covers fail.

## 2. What does the actual Hexagon framework transfer, and where does it stop?

### Takeaway

Hexagon supplies a precise residue-cover/CRT construction and finite-hole repair framework. Its hole repair concerns ordinary integer intervals; an exponent cell represents infinitely many pairs. A new periodic completion argument is required.

### Cited Findings

- [Alben Weeks, *Computing Jacobsthal's Function on Primorials: Exact Values and Constructive Bounds*, 2610.00660v1](https://hexagonmath.org/2610.00660v1), especially [PDF §7.2, pp. 25–27](https://hexagonmath.org/pdf/2610.00660v1), works with one residue per prime, CRT, and explicit interval-cover certificates. Its backward capacity recurrence gives sufficient finite-hole completion conditions. Its later repair procedures assign unused primes to individual holes or compatible pairs of holes. Its exact upper bounds require completed exhaustive searches; they are not inferred from incomplete searches.
- Pan's [primary construction](https://www.impan.pl/shop/publication/transaction/download/product/83300) uses Fermat-related zero residues to handle many exponent differences, and additional odd-order primes and sieving for the remaining differences. This is a genuine two-power CRT mechanism, but its surviving parameter-dependent sieve loss is material.

### Inferences

Let \(H_q=\langle2\rangle\subset\mathbb F_q^*\). The residue relation \(x+y=r_q\) is an involution matching on the values in \(H_q\), with a possible fixed point. Its pullback to exponents is a union of residue-cell pairs. There is one diagonal exponent class modulo \(d_q\) if \(r_q\in H_q\), and none otherwise, because \(2\in H_q\). Thus every full pair cover contains a one-power cover of all diagonal exponents; that necessary condition does not cover the off-diagonal pairs.

For a fixed difference \(h\),
\[
2^a+2^{a+h}=2^a(1+2^h).
\]
If \(r_q\ne0\), the prime covers exactly one class of \(a\pmod{d_q}\) when \(1+2^h\ne0\) and \(r_q/(1+2^h)\in H_q\), and covers no class otherwise. If \(r_q=0\), it covers the whole difference line exactly when \(2^h=-1\). Thus (1) is equivalent to a coherent family of one-dimensional covers for every \(h\pmod L\), using the same residues throughout. Independently chosen Sierpiński covers do not establish this coherence.

Zero residues at Fermat primes cover specified classes of the 2-adic valuation of \(a-b\). They leave diagonal classes. A diagonal cover added afterward need not cover those remaining off-diagonal pairs.

The exact boundary of finite-hole repair is also simple. If an unused prime \(q\) has \(d_q\mid L\), choosing \(r_q=2^a+2^b\pmod q\) repairs every lift of a hole cell \((a,b)\pmod L\). If \(d_q\nmid L\), that choice repairs the displayed representative, but need not repair its lifts. Replacing \(L\) by a common multiple creates additional cells that must be covered. Hexagon's interval-hole argument does not solve this new lifting obligation.

### Gaps

The precise missing construction is a finite completion in which all old hole lifts are covered after every new prime is added. Neither the interval repair theorem nor the difference-line identity supplies it. No general impossibility theorem for this completion has been proved here.

## 3. What exact obstruction was proved, and what remains possible?

### Takeaway

For a prescribed finite prime palette, a two-component probability measure gives an exact necessary capacity inequality. Optimizing its rational weight proves that **no palette consisting of primes with \(\operatorname{ord}_q(2)\mid128\) can work**, regardless of the chosen residues. The same test does not exclude the existing palette of all odd primes at most 61. This is a bounded palette result, not a solution of Erdős 9; no novelty claim is made for the capacity method.

### Cited Findings

- The earlier local reduction is [erdos9-congruence-cover.tex](../../erdos9-congruence-cover.tex), implemented in [erdos9-congruence-cover.py](../../erdos9-congruence-cover.py). Saved numerical searches at periods 24, 60, 64, 120, 128, and 180 reported infeasibility without exact mathematical certificates. The period-240 and period-360 runs timed out. They were read, not rerun.
- Larger sampled-palette assignments have explicit missed-pair certificates in [erdos9-cover-verification.json](../../erdos9-cover-verification.json). These reject those assignments, not their whole palettes: the recorded missed pairs are \((3066512672,1167332208)\) for the palette through 1000 and \((3969105682,749734034)\) for that palette augmented by the saved Fermat-related primes.
- The new standard-library exact checker is [verify_two_power_capacity.py](verify_two_power_capacity.py), with its executed output in [two_power_capacity_checks.json](two_power_capacity_checks.json). It performs no solver search. It verifies all nine primalities by trial division, the complete factorization product, multiplicative orders, ordered-pair counts, and rational breakpoints. Its 158 small-prime/all-residue self-checks passed. The completed refined run took 0.089 seconds internally, exited successfully, and has no pending process handle.

### Inferences

**Capacity lemma.** Write \(d=|H_q|\) and define
\[
t_q=\#\{x\in H_q:1-x\in H_q\},\qquad
M_q=\max_{r\notin H_q}\#\{(x,y)\in H_q^2:x+y=r\}.
\]
For \(0\le w\le1\), put probability \(w\) on a uniform diagonal pair \((a,a)\pmod L\), and probability \(1-w\) on an independent uniform pair \((a,b)\pmod L\). If \(r_q\in H_q\), multiplication by \(r_q^{-1}\) shows that its ordered-pair count is exactly \(t_q\), while its diagonal probability is exactly \(1/d\). If \(r_q\notin H_q\), its diagonal probability is zero and its ordered-pair count is at most \(M_q\). Consequently every full cover must satisfy, for every \(w\in[0,1]\),
\[
\boxed{\quad
\sum_{q\in Q}\max\left\{\frac{w}{d_q}
 +(1-w)\frac{t_q}{d_q^2},\ (1-w)\frac{M_q}{d_q^2}\right\}\ \ge1.
\quad} \tag{2}
\]
This follows from the union bound under the stated probability measure, without assuming independence between different primes.

The sum in (2) is convex piecewise linear. Its minimum occurs at an endpoint or at one of the rational crossings
\[
w=\frac{M_q/d_q^2-t_q/d_q^2}
 {1/d_q-t_q/d_q^2+M_q/d_q^2}
\]
that lies in \([0,1]\); checking those finitely many values is exact. Also, \(M_q\le d_q\). If \(d_q\) is even, residue zero attains equality. If \(d_q\) is odd, equality would imply \(r-H_q=H_q\). Summing these sets in \(\mathbb F_q\) forces \(d_qr=0\), hence \(r=0\), and then \(-1\in H_q\), a contradiction. Thus \(M_q<d_q\) for odd orders.

A simpler necessary condition is \(\sum_q1/d_q>1\). The diagonal gives the weak inequality. At equality, every selected residue would have to belong to \(H_q\), whereas \(t_q\le d_q-1\) makes the sum of their uniform-pair capacities strictly less than one, contradicting full coverage.

**Complete period-128 exclusion.** The exact factorization checked is
\[
2^{128}-1=3\cdot5\cdot17\cdot257\cdot641\cdot65537
 \cdot274177\cdot6700417\cdot67280421310721.
\]
An odd prime has order dividing 128 if and only if it divides this integer. Thus the table is the complete possible palette, not a chosen sample. At \(w=1/3\), its exact contributions to (2) are:

| Prime \(q\) | \(d_q\) | \(t_q\) | \(M_q\) | Capacity at \(w=1/3\) |
|---:|---:|---:|---:|---:|
| 3 | 2 | 1 | 2 | \(1/3\) |
| 5 | 4 | 3 | 4 | \(5/24\) |
| 17 | 8 | 3 | 8 | \(1/12\) |
| 257 | 16 | 3 | 16 | \(1/24\) |
| 641 | 64 | 9 | 64 | \(1/96\) |
| 65537 | 32 | 3 | 32 | \(1/48\) |
| 274177 | 128 | 3 | 128 | \(1/192\) |
| 6700417 | 64 | 3 | 64 | \(1/96\) |
| 67280421310721 | 128 | 3 | 128 | \(1/192\) |

Their sum is \(23/32<1\). This certifies impossibility for this palette and every subset, for arbitrary residue choices and even if one describes those same primes using a larger common period. The exact breakpoint calculation confirms that \(w=1/3\) minimizes this particular family of bounds. The simpler equal-mixture calculation also excludes it: \(\sum(1/d_q+t_q/d_q^2)=12435/8192<2\).

For all 17 odd primes at most 61, the exact minimum is instead
\[
\frac{3820731834542369}{2708108779050675}>1,
\qquad w=1/3.
\]
Passing this necessary condition supplies neither a cover nor a contradiction to the earlier numerical infeasibility report.

### Gaps

There is no certificate satisfying (1), and (2) has not been shown to fail for every finite palette. The remaining mathematical action is a structured periodic completion proof or an obstruction applying uniformly to arbitrary palettes. Enlarging a SAT period or passing a capacity filter would not, by itself, supply either. **Erdős 9 remains unresolved by this work.**
