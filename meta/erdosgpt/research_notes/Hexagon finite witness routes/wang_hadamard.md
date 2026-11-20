# Wang's Hadamard permanent problem: an exact symmetry obstruction

Research round: 15 November 2026 UTC. **No zero-permanent real Hadamard matrix and no universal nonvanishing proof were obtained.** The proposed sign-reversing monomial symmetry is impossible for every real Hadamard matrix of order greater than two, as proved below. That rules out one construction mechanism; it does not prove Wang's conjecture.

## What is the exact target, and which results are already known?

### Takeaway

The target concerns every real sign Hadamard matrix, with no restriction to Sylvester, circulant, regular, or group-developed matrices. A complete counterexample would be one exact integer sign matrix \(H\), of order \(n>2\), satisfying \(HH^{\mathsf T}=nI\) and \(\operatorname{per}H=0\).

### Cited Findings

The live catalogue snapshot lists `FullOldProblemsCatalog.WangHadamardPermanentNonvanishing.conjecture` as open. Its [pinned task metadata](https://github.com/conjectures-io/conjectures-tasks/blob/ab3ecc93d19428ced0f14cdc467a6a075e3dd852/versions/fc-v2-wanghadamardpermanentnonvanishing-conjecture-5f0551dde92c57fbf12e4df4-formalized/source-metadata.json) and [primary proposition definition](https://github.com/conjectures-io/conjectures-tasks/blob/ab3ecc93d19428ced0f14cdc467a6a075e3dd852/staged/historical-open-20261023/statements/Statements.lean) were read through the GitHub connector. The definition is exactly the integer sign-matrix condition and orthogonality stated above, with universal quantification over all orders greater than two.

[Wanless, *Permanents of matrices of signed ones*, 2005](https://users.monash.edu.au/~iwanless/papers/wangconjLAMA.pdf) verifies nonvanishing through order 28 and observes the exact dyadic valuation \(v_2(\operatorname{per}H)=v_2(n!)\) there. [Chabaud's primary proof](https://arxiv.org/html/1802.08001) proves that valuation, and hence nonvanishing, for every Sylvester matrix of order at least four. It uses the group structure of the rows, which is not a property of arbitrary real Hadamard matrices.

[Lavi's current author progress page](https://yair-lavi.com/mincs-list/problem-5/) claims the exact valuation for every real Hadamard order below 128, including all matrices of each order rather than an enumeration. No full proof of those newly claimed extensions was independently checked in this round. The page still marks the general problem open.

### Inferences

An exact Sylvester computation would repeat a proved infinite family. Searching below 128 would repeat the claimed finite-order progress unless the claim itself were first audited. An arbitrary zero-permanent sign matrix, such as the known non-Hadamard examples, does not refute this target: orthogonality is essential.

### Gaps

No matrix of an unrestricted new order was constructed, and no unproved progress claim was used as a premise for a universal conclusion. No broad random Hadamard sampling was launched.

## Can a sign-reversing monomial self-equivalence force a zero permanent?

### Takeaway

That mechanism is impossible. For every real Hadamard matrix of order \(n>2\), any signed row/column permutation preserving the matrix has total row-sign product and total column-sign product both equal to one. Allowing transposition still leaves their combined product equal to one.

### Cited Findings

The standard row/column equivalences and the restriction \(4\mid n\) for real Hadamard orders \(n>2\) are described in the primary sources above. The argument below is self-contained and does not assume permanent nonvanishing.

### Inferences

**Row- and column-product lemma.** Let \(H\) be a real sign Hadamard matrix of order \(n>2\). All rows have the same entry product, and all columns have the same entry product.

**Proof.** We have \(4\mid n\). Any two rows differ in exactly \(n/2\) positions, so the product of their coordinatewise quotients is \((-1)^{n/2}=1\). Their entry products are therefore equal. The identical argument applies to columns, since \(H^{\mathsf T}H=nI\). \(\square\)

Write the common row and column products as \(r,c\in\{1,-1\}\). Suppose

\[
H=D_a P H Q D_b,
\]

where \(P,Q\) are permutation matrices and \(D_a,D_b\) are diagonal sign matrices. Put

\[
\rho=\prod_i a_i,\qquad\gamma=\prod_j b_j.
\]

Taking the product of entries in any row gives \(r=r\gamma\), because its row multiplier occurs to the even power \(n\), and column permutation does not change a row product. Hence \(\gamma=1\). Taking a column product similarly gives \(\rho=1\). Therefore

\[
\boxed{\rho\gamma=1.}
\]

The permanent transformation law is

\[
\operatorname{per}(D_a P H Q D_b)
=\rho\gamma\operatorname{per}H.
\]

Thus no such self-equivalence can supply \(\operatorname{per}H=-\operatorname{per}H\). This conclusion follows without knowing whether the permanent is zero.

There is a corresponding automorphism parity restriction. Taking determinants in the same identity and using \(\det H\ne0\) yields

\[
\operatorname{sgn}(P)\operatorname{sgn}(Q)=1;
\]

the row and column permutations necessarily have the same parity.

**Transposition does not evade the obstruction.** If instead

\[
H=D_a P H^{\mathsf T} Q D_b,
\]

then row and column products give \(r=c\gamma\) and \(c=r\rho\). Hence \(\rho=\gamma=rc\), and again \(\rho\gamma=1\). Since the permanent is invariant under transposition, this cannot reverse its sign either. The determinant again forces matching permutation parities.

**A signed equivalence invariant.** The quantity

\[
I(H)=rc\operatorname{per}H
\]

is unchanged by signed row/column permutations and by transposition. A single row sign change reverses both \(c\) and the permanent; a column sign change reverses both \(r\) and the permanent. Permutations preserve the common products. In a dephased matrix \(r=c=1\), so this invariant is its signed permanent. This observation does not establish that \(I(H)\) is positive or nonzero.

### Gaps

The lemma excludes a global monomial cancellation symmetry. It does not exclude a more complicated sign-reversing involution on individual permanent terms, nor does it provide such an involution. Claiming that absence of this symmetry proves nonvanishing would reverse the logical implication.

## Do the three Hexagon papers supply another complete route?

### Takeaway

None of the inspected statements proves the required permanent identity or provides a new exact zero witness. Their restrictions cannot be dropped.

### Cited Findings

[2611.00418v1, *Higher invariants of complex Hadamard matrices*](https://hexagonmath.org/pdf/2611.00418v1), studies fixed-vector dimensions and quantum permutation groups. Its real-matrix section includes Paley and conference constructions and infinite-depth results. Its text contains no permanent statement. Several reported invariant computations are explicitly numerical; they must not be promoted to exact permanent certificates.

[2611.00102v1, *Hadamard difference sets in groups with a cyclic odd quotient*](https://hexagonmath.org/abs/2611.00102v1), proves nonexistence for specified difference-set groups. It neither rules out all Hadamard matrices nor asserts nonvanishing of permanents of existing ones.

[2611.00221v1, *On Fourier and Hadamard matrices of prime order*](https://hexagonmath.org/pdf/2611.00221v1), concerns complex prime-order Hadamard recognition under regularity, Butson, corner, or symmetry assumptions. The only possible real prime-order Hadamard order is two, which the Wang target excludes.

### Inferences

For the quantum-invariant paper, a new theorem relating its fixed-vector dimensions to the scalar \(\operatorname{per}H\) would be needed; none was found or derived. For the difference-set theorem, excluding a restricted construction class does not resolve a statement about all existing matrices. For the prime-order paper, real Hadamard order restrictions remove the relevant parameter range entirely.

Diţă deformations do give genuine structured families of sign Hadamard matrices when their phase parameters are restricted to signs. However, no exact permanent formula was established that vanishes at an allowed parameter. Merely noting the existence of a large deformation family is not a counterexample construction.

### Gaps

The full Wang problem remains unresolved by this investigation. The completed mathematical result is the universal obstruction to the suggested sign-reversing symmetry, including its transpose variant. No candidate permanent was asserted to vanish, no generic numerical sample was treated as a proof, and no process remains running.
