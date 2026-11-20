# Arithmetic witness audit: Erdős11 and local CRT laws

## 1. Is there a fresh eligible target with a defensible complete transfer?

### Takeaway

No complete listed problem was resolved, and no defensible unused full transfer survived this pass. The single concrete arithmetic target examined was Erdős11. It is eligible, but the only related Hexagon CRT ingredient inspected does not establish a full proof or a counterexample.

### Cited Findings

- The [live Erdős11 page](https://conjectures.io/problems/erdos11-erdos-11), checked 15 November 2026, asks whether every odd integer \(n>1\) is a squarefree integer plus a power of2. It reports no complete proof/refutation. Its pinned mathematical type is
  \[
  \forall n\in\mathbb N,\quad n\text{ odd},\ n>1
  \ \Longrightarrow\ \exists k,\ell\in\mathbb N:
  k\text{ squarefree},\quad n=k+2^\ell.
  \]
  In particular \(\ell=0\) is allowed; omitting the remainder \(n-1\) would invalidate a counterexample.
- The [live Hexagon feed](https://hexagonmath.org/) was checked, using the saved archive only as an index. Hexagon explicitly states that publication is not peer review or a correctness judgment.
- The relevant actual source inspected was [Hexagon2610.00651v1, Sections4 and6](https://hexagonmath.org/pdf/2610.00651v1), *Power-Kernel Fluctuations, the Lambert W Subpolynomial Source, and a Local CRT Conditional Law*. Its local distribution concerns varying \(a\) and \(b=c-a\), not the deterministic orbit \(a=2^\ell\) at one fixed \(c=n\).

### Inferences

A precise finite counterexample criterion is available. For an odd \(n>1\), let \(K=\lfloor\log_2n\rfloor\). Then every remainder \(n-2^\ell\), \(0\le\ell\le K\), is positive. The full Erdős11 assertion is false at \(n\) exactly when, for every such exponent, one can certify a prime \(p_\ell\) with
\[
p_\ell^2\mid n-2^\ell.
\]
These finitely many exact divisibility certificates would refute the entire listed universal statement. No such \(n\) was produced here.

For \(\ell\ge1\), every remainder is odd, so every certificate prime is odd. For \(\ell=0\), the prime2 may be used when \(n\equiv1\pmod4\). This offers an exact CRT formulation, rather than a probabilistic surrogate.

### Gaps

The available source does not construct the required self-consistent finite covering of all exponents through \(\log_2n\), and it does not prove that an uncovered exponent always exists. There was no credible bounded full-witness menu to run, so no numerical search was launched.

## 2. Does the published conditional law hold under its stated finite hypotheses?

### Takeaway

Theorem4.2 is false under its literal fixed-finite-interval interpretation. Its proof computes a different complete-residue probability space. The local residue calculation can be stated correctly, but cannot be used as the asserted exact finite-interval theorem.

### Cited Findings

Theorem4.2 fixes \(c\), samples \(a\) uniformly from positive integers \(a<c/2\) coprime to \(c\), and sets \(b=c-a\). For \(p\nmid a,c\), its caseC assigns
\[
\Pr(v_p(b)=0)=\frac{p-2}{p-1},\qquad
\Pr(v_p(b)=j)=p^{-j}\quad(j\ge1).
\]
Its proof changes to uniform reduced residues modulo arbitrary prime powers. Later sections discuss finite-size errors and restricted effective ranges, but Theorem4.2 itself is stated as an exact law in the fixed-\(c\) setting. [Source, Theorem4.2 and its proof; Sections4.2 and6](https://hexagonmath.org/pdf/2610.00651v1).

### Inferences

**Exact countercheck.** Set \(c=5\). The sample space is \(a\in\{1,2\}\), so \(b\in\{4,3\}\), with equal probabilities. For \(p=3\), the caseC condition \(p\nmid a,c\) holds at both sample points. Nevertheless
\[
\Pr(v_3(b)=1)=\frac12\ne\frac13,\qquad
\Pr(v_3(b)=2)=0\ne\frac19.
\]
Equivalently, \(Y_3=(v_3(b)-1)_+\log3\) is identically0 in this sample, whereas the claimed law puts positive mass at \(\log3\). This is an elementary exact counterexample to the finite statement, not a numerical discrepancy or a refutation of Erdős11.

**Correct complete-residue version.** For a fixed \(p\nmid c\), sample \(a\) uniformly from the units modulo \(p^H\). For \(1\le j<H\), exactly
\[
(p-1)p^{H-j-1}
\]
of the \(p^{H-1}(p-1)\) unit residues satisfy \(v_p(c-a)=j\), giving probability \(p^{-j}\). The probability of valuation0 is \((p-2)/(p-1)\), and the terminal event \(v_p(c-a)\ge H\) has probability \(1/[p^{H-1}(p-1)]\). CRT combines these counts over a complete product modulus. Passing to the associated \(p\)-adic distribution gives the infinite geometric table. A short interval of integers is not that probability space.

This audit rejects that exact finite transfer. It does not claim that every other theorem in the22-page source is false; its other analytic claims were not independently audited.

### Gaps

An applicable interval theorem would need explicit remainders and hypotheses sufficient for the range actually used. Even such a theorem would not automatically control powers of2, as explained next. The finite-size discussion in the source does not supply either required full bridge.

## 3. What exactly would a valid CRT witness construction still have to prove?

### Takeaway

Uniformity over residues cannot replace a proof about the single exponent orbit. The exact remaining requirement is a finite covering whose CRT solution has no additional uncovered exponents below its own logarithm.

### Cited Findings

The target quantifies over all odd \(n>1\), while the inspected source's conditional law varies \(a\) and concerns local divisibility distributions. [Live target](https://conjectures.io/problems/erdos11-erdos-11); [Hexagon source, Theorem4.2](https://hexagonmath.org/pdf/2610.00651v1).

### Inferences

For each odd prime \(p\nmid n\), put
\[
d_p=\operatorname{ord}_{p^2}(2).
\]
The obstruction \(p^2\mid n-2^\ell\) either never occurs, or occurs in exactly one exponent class
\[
\ell\equiv a_p\pmod{d_p}.
\]
This follows because the powers of2 form a cyclic subgroup modulo \(p^2\). If \(p\mid n\), no such exponent exists. These statements are exact; they involve subgroup orbits, not uniform sampling of all unit residues.

The periods \(d_p\) for different primes may have common factors. Their exponent events are therefore not independent merely because the prime-square moduli are pairwise coprime. CRT independence in the varying integer \(n\) and distribution along the fixed orbit \(2^\ell\) are different assertions.

A sufficient certificate strategy would be:

1. Choose finitely many odd primes \(p\) and exponent classes \(a_p\bmod d_p\).
2. Solve
   \[
   n\equiv1\pmod4,\qquad n\equiv2^{a_p}\pmod{p^2}
   \]
   to obstruct exponent0 and the chosen positive-exponent classes. The condition modulo4 is a convenient sufficient choice, not a necessary property of every possible counterexample.
3. Prove that these classes cover every integer \(1\le\ell\le\lfloor\log_2n\rfloor\) for the **actual resulting \(n\)**.

Covering a predetermined finite exponent interval is insufficient if the CRT solution is larger than its allowed height: newly relevant powers must then also be obstructed. A finite covering of every positive exponent would suffice for an infinite CRT progression of counterexamples, but none was constructed or asserted.

No passage from average prime-square densities, fixed-modulus independence, a local CRT law, or finite verification to the required full coverage was justified. This is why the initially plausible source match was not promoted to a full result.

### Gaps

- No complete proof of Erdős11 and no exact equality/divisibility counterexample was obtained.
- The inspected source is not a valid complete framework bridge under the needed hypotheses.
- The pass stopped after this concrete audit. No new optimizer, bounded scan, external submission, or running process remains. The user's full goal remains unresolved.
