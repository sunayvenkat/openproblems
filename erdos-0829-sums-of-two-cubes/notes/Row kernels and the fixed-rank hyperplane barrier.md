# Row kernels and the fixed-rank hyperplane barrier

**Status, December 6, 2026.** This note withdraws Theorem 4(2b) of [Estimate B mixed-scale closure, prime-support decoupling, and lattice-subgroup barriers](Estimate%20B%20mixed-scale%20closure,%20prime-support%20decoupling,%20and%20lattice-subgroup%20barriers.md). That theorem claimed an abstract fixed-rank model with \(k\asymp L^{(r-3)/4-o(1)}\) represented points for \(r\ge8\). Such a model would block the sharp fixed-rank exponent \(r/(r+2)\) for every \(r\ge7\), since \((r-3)/4>r/(r+2)\) exactly when \(r>6\). The model violates the height axiom. With (2b) withdrawn, no obstruction to the sharp exponent \(r/(r+2)\) in fixed rank is known. The note also proves two structural constraints that every future barrier model must satisfy. The second one is arithmetic and is not among (F1)–(F5).

## The abstract model

Fix rank \(r\). Let \(\Gamma\cong\mathbb Z^r\) carry the normalized height norm \(\|v\|^2=\widehat h(v)/t\). Each prime-power level \(\alpha=(p,e)\) with \(p^e\mid m\) has a finite-index subgroup \(G_\alpha=\{v:p^e\mid W(v)\}\cup\{0\}\) and weight \(\lambda_\alpha=(\log p)/t\). Put \(f(v)=\sum_{\alpha:\,v\in G_\alpha}\lambda_\alpha\). The height comparison of [Counting sums of two cubes](../reports/Counting%20sums%20of%20two%20cubes.md#a-common-denominator-gives-a-uniform-height-estimate) gives, with an absolute \(C\),

\[
 f(v)\le\|v\|^2+C\quad(v\ne0),\qquad f(v)\ge\|v\|^2-C\ \text{ at represented positive }v .
 \tag{F2}
\]

Here \(f(v)=\log\gcd(W(v),m)/t\le\log W(v)/t\).

## Lemma 1: a common kernel caps the weight of a whole family

Let \(H\ne0\) be any subgroup of \(\Gamma\) and \(\lambda_1(H)\) its shortest nonzero length. Then

\[
 \sum_{\alpha:\ G_\alpha\supseteq H}\lambda_\alpha\ \le\ \lambda_1(H)^2+C .
\]

*Proof.* Let \(s\) be a shortest nonzero vector of \(H\). Every \(G_\alpha\supseteq H\) contains \(s\). The left side is therefore at most \(f(s)\), which is at most \(\|s\|^2+C\) by (F2). \(\square\)

The lemma is elementary. It applies to a whole family of levels at once, and it is the accounting step that the (2b) verification left out.

## Theorem 1: the hyperplane rows violate (F2)

Recall the model of (2b). Coordinates are \(z=(z_1,z')\) with \(z'\in\mathbb Z^{r-1}\) Euclidean. There are \(J\) rows. Row \(j\) has a linear form \(L_j\) modulo a prime \(q\) and the levels

\[
 G_{j,a}=\ker\bigl(L_j-a z_1\bmod q\bigr),\qquad a\in A_j\subseteq\mathbb Z/q,
\]

each of weight \(\log P\). A slice point \(z=(1,z')\) lies in exactly one level of row \(j\), namely \(a=L_j(z)\). Every represented slice point must be covered in every row, so \(A_j\) contains the \(n_j=\#\{L_j(z):z\in S\}\) residues used by the represented set \(S\). The parameters were \(q\approx L^{1/2}(\log L)^{r/2+2}\), \(J\asymp L^{1/2}/\log L\), \(\log P\asymp\log L\), and \(k=|S|\gg_rL^{(r-3)/4}\).

**Theorem 1.** *(a) For every row \(j\) there is a nonzero \(w\in\ker z_1\) with \(L_j(w)\equiv0\pmod q\) and \(\|w\|^2\le(r-1)\lceil q^{1/(r-1)}\rceil^2\). It lies in every level of row \(j\), so \(f(w)\ge n_j\log P\).*

*(b) If \(L_j\) is uniform among linear forms modulo \(q\) and \(k\ge q\), then \(n_j\ge q/8\) with probability at least \(3/4\), independently over the rows.*

*(c) Consequently (F2) fails with probability at least \(1-4^{-J}\) whenever \((q/8)\log P>(r-1)\lceil q^{1/(r-1)}\rceil^2+C\). At the parameters of (2b) this holds for every \(r\ge3\) and all large \(L\). Thus the model satisfies the axioms with probability tending to zero, and (2b) is withdrawn.*

*Proof.* (a) Put \(B=\lceil q^{1/(r-1)}\rceil\). The box \(\{0,\ldots,B\}^{r-1}\) has more than \(q\) points. By pigeonhole two of them have equal \(L_j\)-value on \(z'\). Their difference \(w=(0,w')\) is nonzero, satisfies \(|w_i|\le B\), and has \(L_j(w)\equiv0\). For every \(a\), \((L_j-az_1)(w)=L_j(w)-a\cdot0\equiv0\), so \(w\in G_{j,a}\) for all \(a\in A_j\).

(b) Two distinct slice points \(z=(1,z'),\ \tilde z=(1,\tilde z')\) are linearly independent modulo \(q\): their first coordinates agree and \(z'-\tilde z'\not\equiv0\) because \(\|z'-\tilde z'\|<q\). For a uniform linear form the values \(L_j(z),L_j(\tilde z)\) are therefore independent and uniform. With \(N_a\) the number of points of \(S\) at residue \(a\), this gives \(\mathbb E\sum_aN_a^2=k+k(k-1)/q\le2k^2/q\) for \(k\ge q\). Markov's inequality gives \(\sum_aN_a^2\le8k^2/q\) with probability at least \(3/4\). Cauchy–Schwarz then gives \(n_j\ge k^2/\sum_aN_a^2\ge q/8\).

(c) Combine (a) and (b) in a single good row. At \(\log L=200\) the logarithm of \(f(w)\) exceeds that of \(\|w\|^2\) by more than \(95\) for \(r=8,10,12\). The general case follows since \(q^{1-2/(r-1)}\log P\to\infty\). \(\square\)

**Where the old check went wrong.** The verifier [check_estimate_b_breakthrough.mjs](../code/check_estimate_b_breakthrough.mjs) (Test 3b) union-bounded only over vectors \(w\in\ker z_1\) with \(\|w\|^2<\log L\). It also charged a row hit at one prime, \(\log P\). A vector of \(\ker z_1\cap\ker L_j\) lies in all \(n_j\) levels of the row, so a row hit costs \(n_j\log P\approx q\log L\). Pigeonhole forces such vectors well below that norm. The Barnes–Wall model of Theorem 4(1) did charge a row hit at full row weight (\(q_0\log X=\ell/J\)), and Theorem 1 does not affect it.

## Proposition 2: what any row design must satisfy

Theorem 1 does not depend on the particular parameters. Let \(H_j=\ker z_1\cap\ker L_j\), and let \(x_j=\sum_{a\in A_j}\lambda_{j,a}\) be the total weight of row \(j\), now with arbitrary weights. Write \(R(z,\tilde z)\) for the set of rows in which two represented slice points \(z\ne\tilde z\) share a residue.

**Proposition 2.** *Every row design satisfying (F2) obeys*

\[
 x_j\le\lambda_1(H_j)^2+C\le(r-1)\lceil q_j^{1/(r-1)}\rceil^2+C,
 \qquad
 \|z-\tilde z\|^2\ \ge\ \sum_{j\in R(z,\tilde z)}x_j\ -\ C .
\]

*Proof.* Every level of row \(j\) contains \(H_j\), so Lemma 1 gives the first bound, and Minkowski's theorem in the rank-\((r-1)\) lattice \(\ker z_1\) gives the second. If \(z,\tilde z\) share residues in the rows of \(R\), then \(z-\tilde z\in H_j\) for each \(j\in R\). Therefore it lies in every level of each such row, and (F2) at \(z-\tilde z\ne0\) gives the second inequality. \(\square\)

Proposition 2 turns a row design into a joint packing problem. Points share residues in a row only if they are far apart, at the full weight of that row. This is the same agreement-versus-distance structure that controls Estimate A in [A spherical code with local cubic roots](height-root-spherical-code.md).

**Heuristic exponent of repaired rows (not a theorem).** Suppose rows are uniform and every slice point uses its own residues, with sphere-slice points of norm about \(M\). Proposition 2 with \(n_j\approx k\) forces \(q\gg(kM/J)^{(r-1)/2}\). The total weight is then \(\ell\approx kM\) with \(k\lesssim M^{(r-3)/2}\), so \(k\lesssim\ell^{(r-3)/(r-1)}\). Since \((r-3)(r+2)<r(r-1)\), this is below the sharp exponent \(r/(r+2)\) for every \(r\). If the balance is right, hyperplane rows give no obstruction to the sharp fixed-rank exponent.

## Lemma 3: every level contains a large saturated sublattice

This constraint comes from the arithmetic of reduction and is not among (F1)–(F5).

**Lemma 3.** *Let \(\Gamma\) be any free subgroup of \(E(\mathbb Q)\) for an elliptic curve over \(\mathbb Q\), and \(G_{p,e}=\Gamma\cap E_e(\mathbb Q_p)\) the formal level subgroups (\(E_0\) = nonsingular reduction, \(E_e\) for \(e\ge1\) the formal filtration). Let \(g\) be the number of generators of \(\Gamma/G_{p,e}\).*

- *At a good prime \(p\ge3\): \(g\le2\) for \(e=1\) and for every flat level (\(G_{p,e}=G_{p,1}\)), and \(g\le3\) for all \(e\).*
- *At any prime: \(g\le5\).*

*Consequently \(G_{p,e}\) contains a saturated sublattice \(U\) of rank at least \(r-g\). By Lemma 1, the levels containing \(U\) have total weight at most \(\lambda_1(U)^2+C\).*

*Proof.* Let \(\bar\Gamma\) be the image of \(\Gamma\) in \(E(\mathbb Q_p)/E_e(\mathbb Q_p)\). It is a subgroup of a finite abelian group, so its number of generators is at most that of the ambient group. The ambient group is filtered by \(E/E_0\), \(E_0/E_1\) and \(E_1/E_e\).

- \(E/E_0\) is the component group, which is cyclic or \((\mathbb Z/2)^2\), so it needs at most \(2\) generators.
- \(E_0/E_1\cong\tilde E_{\rm ns}(\mathbb F_p)\) needs at most \(2\) generators. It is cyclic at bad reduction (\(\mathbb F_p\), \(\mathbb F_p^\times\) or a norm-one torus).
- \(E_1/E_e\cong\hat E(p\mathbb Z_p)/\hat E(p^e\mathbb Z_p)\) is cyclic for \(p\ge3\), because the formal logarithm is an isomorphism onto \(p\mathbb Z_p\) there. At \(p=2\) it needs at most \(2\) generators.

Generator counts add along extensions, which gives the stated bounds. At good \(p\ge3\) one has \(E=E_0\) and \(E/E_1\cong\tilde E(\mathbb F_p)\), which needs at most \(2\) generators. By the Smith normal form there is a basis \(e_1,\ldots,e_r\) of \(\Gamma\) and integers \(d_1\mid\cdots\mid d_r\) with \(G=\bigoplus d_ie_i\) and \(\Gamma/G\cong\bigoplus\mathbb Z/d_i\). At most \(g\) of the \(d_i\) exceed \(1\), so \(U=\bigoplus_{d_i=1}\mathbb Z e_i\subseteq G\) is saturated of rank at least \(r-g\). [Silverman, Proposition VII.2.1 and Theorem IV.6.4](https://www.math.ens.psl.eu/~obenoist/refs/Silverman.pdf) \(\square\)

**Lemma 3′ (the cubic twists, every depth).** *Let \(\Lambda=\phi F_d(\mathbb Q)\subset E_d(\mathbb Q)\), \(E_d:Y^2-dY=X^3\), and \(p\ge5\). For every \(e\ge1\), \(\Lambda/\Gamma_{p,e}\) needs at most \(2\) generators, and at most \(1\) when \(p\mid d\). Hence every level at \(p\ge5\), at every depth, contains a saturated sublattice of corank at most two, and of corank at most one if \(p\mid d\).*

*Proof.* If \(p\nmid 6d\), reduction is good and \(N_p=\#\tilde E_d(\mathbb F_p)\) is prime to \(p\). For \(p\equiv2\bmod3\) the reduction is supersingular and \(N_p=p+1\). For \(p\equiv1\bmod3\), \(3\mid N_p\) because \((0,0)\) has order three, and the only multiple of \(p\) in the Hasse interval is \(p\) itself. In the exact sequence \(0\to E_1/E_e\to E/E_e\to\tilde E(\mathbb F_p)\to0\) the kernel is cyclic of order \(p^{e-1}\) (formal logarithm, \(p\ge3\)) and the quotient has order prime to \(p\). The sequence therefore splits, and \(\mathbb Z/a\oplus\mathbb Z/b\oplus\mathbb Z/p^{e-1}\cong\mathbb Z/a\oplus\mathbb Z/bp^{e-1}\) needs two generators. If \(p\mid d\), the quotient \(E_d(\mathbb Q_p)/E_e\) is cyclic of order \(3p^e\), by Pannekoek's theorem and the component computation in [A rank-two denominator estimate using complex multiplication](cm-denominator-nets.md#counting-local-subgroups-by-their-index). Subgroups need at most as many generators, and the Smith-form step of Lemma 3 finishes the proof. \(\square\)

Thus on these curves the corank bound holds at **all** depths, including the growing formal levels, and only \(p=2,3\) are exempt. In rank three every level at \(p\ge5\) contains a primitive line \(\mathbb Zu\), and the total weight carried by the levels through a fixed line is at most \(\|u\|^2+C\). The levels at prime divisors of \(d\) are hyperplane congruences \(\{z:\langle w,z\rangle\equiv0\bmod n\}\) with \(w\) primitive in the dual lattice.

**What Lemma 3 adds.** In rank \(r\ge3\), every ordinary kernel \(G_{p,1}\) at a good odd prime contains a saturated sublattice of corank two. Its weight is bounded by the squared minimum of that sublattice. Generic finite-index subgroups have no such sublattice, so an abstract barrier built from them is not arithmetic. A model should be checked against Lemma 3 before it is treated as an obstruction. In rank three, every ordinary level is the pullback of a rank-two problem along a primitive line \(\mathbb Zu\) with total weight at most \(\|u\|^2+C\).

## Consequences for the checklist

- Theorem 4(2b) and the audit built on it in [Direct lcm bounds and prime reuse across directions](Direct%20lcm%20bounds%20and%20prime%20reuse%20across%20directions.md) (the comparison \((r-3)/4>2r/9+1/3\) for \(r\ge40\)) no longer stand.
- The "fixed-rank thick-ball hyperplane barrier \(L^{(r-3)/4-o(1)}\)" should be removed from the list of obstructions surviving 4-fold Vojta + GRH + BSD + ABC.
- Whether \(R(dm^3)\ll_rL^{r/(r+2)}\) for every fixed rank \(r\) is now an open question with no known abstract obstruction. The lower bound \(\gg_d(\log X)^{r/(r+2)}\) is proved in [Counting sums of two cubes](../reports/Counting%20sums%20of%20two%20cubes.md#the-cube-free-part-determines-the-elliptic-curve). The upper bound proved is \(O_r(L^{r/4})\), with the higher-moment improvement at \(r\ge5\).

[Exact check of Theorem 1 at the (2b) parameters and on an explicit rank-six instance](../code/check_829_row_kernel_refutation.py)
