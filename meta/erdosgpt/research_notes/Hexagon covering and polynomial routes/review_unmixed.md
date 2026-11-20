# Adversarial review of the unmixed-product family exclusion

15 November 2026. Reviewed [unmixed_products.md](unmixed_products.md), including its later strict-henselian clarification. **No blocking gap was found in the new unmixed extension.** The geometric and group arguments below justify the claimed family theorem, conditional on the previously established regular mixed AS cover and its compatible all-trace-one element. That earlier geometric input is not re-proved by this review. This is not a solution of Erdős 1192.

## 1. Do the finite map, branch calculation, and characteristic-two inertia give geometric S6?

### Takeaway

Yes, with normality and the rank-two strict-henselian factor made explicit. The inference is normal generation by all divisor inertia on projective space; it does not use the false shortcut that a transitive group containing a transposition must be symmetric, and it needs no tameness hypothesis.

### Cited Findings

- In the primary [SGA 1 text](https://arxiv.org/html/math/0206203v2), the **Théorème de pureté 28.1** in “Application du théorème de pureté” concerns a quasi-finite dominant map of integral schemes with normal source, regular locally Noetherian target, and separable generic extension. A nonempty non-étale locus has a codimension-one component. The statement makes no tameness or perfect-residue-field assumption. The **Proposition 29.1** under “Espaces projectifs, variétés unirationnelles” states that projective space over an algebraically closed field is étale simply connected. These are the relevant assertions, rather than the unrelated flatness assertions carrying the same numbers earlier in the HTML.
- The exact coordinate and resultant assertions are saved in [unmixed_symbolic.json](unmixed_symbolic.json); the branch, Jacobian, and fibre assertions are in [unmixed_branch.json](unmixed_branch.json). The parent reran the producer implementations successfully. That is a rerun, not a second implementation of the resultant calculation.
- The separately written [verify_unmixed_certificate.py](verify_unmixed_certificate.py) independently checks the small factor, smooth-point, Jacobian, and fibre certificates; its [executed output](verify_unmixed_certificate.json) is detailed in Question 3.

### Inferences

**Base points and finiteness.** Work over an algebraic closure of F2. In split coordinates the four sections are the homogenizing product and the three embedding products
\[
w=u_1u_2u_3,\qquad
p_j=\prod_{i=1}^3(v_i+\alpha_i^{2^j}u_i),\quad j=0,1,2,
\]
with \(\alpha=(\theta,\theta^2,\theta^4)\). If \(w\ne0\), the sections cannot all vanish. If some \(u_i=0\), its factor is a nonzero scalar in every embedding. Each remaining finite factor can vanish at at most one of the three embeddings, since its three conjugate constants are distinct. There are at most two such factors, so not all three \(p_j\) vanish. This proves base-point-freeness, including intersections of infinity divisors.

The pullback of O(1) is O(1,1,1), which is ample. A positive-dimensional projective fibre would contain a curve on which this ample bundle has degree zero, a contradiction. Thus the proper map is quasi-finite, hence finite. Its image has dimension three and is all P3. Its total degree is
\[
(H_1+H_2+H_3)^3=6.
\]
The independently recomputed Jacobian is nonzero, so the degree-six generic extension is separable. A finite map between these smooth equidimensional varieties is flat; alternatively, the local monogenic algebra used below is explicitly free of rank six.

**No missing branch component.** The determinant of the differential is a section of
\[
\omega_{(\mathbf P^1)^3}\otimes f^*\omega_{\mathbf P^3}^{-1}
=\mathcal O(2,2,2).
\]
The affine Jacobian has degree exactly two in each input, so its multihomogenization has no infinity component. This is a statement about the global differential, not merely an affine discriminant.

The norm pullback is \(M(x)M(y)M(t)\), with \(M(s)=s^3+s+1\). An F2 polynomial of degree at most two in an input cannot vanish identically when that input is a degree-three F8 constant: Galois conjugation would force divisibility by M. Thus none of the geometric norm-boundary components is critical. A critical divisor mapping into infinity would have to lie in the inverse image of infinity, already handled.

On \(N\ne0\), the resultant identities and inverse formulas give the monic sextic algebra. There is a small but necessary normality detail here. Set
\[
A=\overline{\mathbf F}_2[z_0,z_1,z_2,N^{-1}],\qquad C=A[t]/(F_{124}).
\]
The identity \(\operatorname{Res}(F_{124},M)=N^2\) makes M invertible in C. The displayed formulas \(x=X/M\), \(y=Y/M\), and the three verified output identities define a map back to the source algebra. Its composition on C fixes A and t, giving a split injection from C into that source algebra. Both have generic rank six. Since the source algebra is A-torsion-free, the complementary summand has rank zero and must vanish. Consequently C is the source algebra on this open set and is normal, indeed smooth over the constant field.

The sextic discriminant therefore bounds the true branch there by D=0. The factor certificate proves D absolutely irreducible, and the boundary argument rules out N and infinity. Thus its projective closure is the sole possible branch divisor. The multiple-root fibre on D makes it an actual branch divisor.

**Wild-safe inertia.** At \(z=(1,0,0)\), N=1 and
\[
F_{124}(t)=t(t+1)^2(t^3+t^2+1).
\]
The cubic factor is squarefree and avoids 0 and 1. Hence there is exactly one double root and four simple geometric roots. The higher-collision strata in the space of monic sextics are closed. Since irreducible D contains this point, its generic polynomial has this same geometric multiplicity pattern. The smooth-point and target-derivative checks are consistent with this, but no claim about a tame ramification index follows merely from them.

At the generic D-DVR, pass to the strict henselization R. The four simple residual roots lie in its separably closed residue field and Hensel-lift to four linear factors. The remaining factor has degree two. Its algebra is normal, by the preceding identification and preservation of normality under étale base change, and has connected special fibre. If its generic quadratic split, normality would force the algebra to be \(R\times R\), contradicting that connectedness. It is therefore a separable quadratic field extension. Over a strictly henselian DVR its inertia is the full C2: the maximal unramified subextension is trivial. It fixes the four separated sheets and interchanges exactly the remaining two.

This argument allows a purely inseparable quadratic residual field and fierce ramification with ramification index one. It does not assume that the ramification index is two or that the Jacobian has tame order one.

**Normal generation.** Let G be the geometric Galois group, and let J be the normal subgroup generated by inertia above D. All conjugate inertia generators are transpositions. The quotient normalization in the fixed field of J is finite, normal, and generically separable over regular P3. It is unramified at every codimension-one point: D-inertia was killed and there is no other branch divisor. Purity makes the quotient étale everywhere. Simple connectedness of P3 makes it trivial. Hence J=G. The degree-six source is geometrically irreducible, so G is transitive. A transitive group generated by transpositions is S6, as follows from the connected graph whose edges are those transpositions.

### Gaps

- The independent checker does not recompute the resultants. Their role is explicit and the producer was rerun, but this is not a second resultant implementation.
- The strict-henselian argument must retain normality of the rank-two algebra. A multiple polynomial fibre of a nonnormal model alone would not justify the claimed inertia. The current note includes this clarification.

## 2. Do distinct ramification primes and the subgroup lemma establish the entire joint group?

### Takeaway

Yes, given the stated mixed-cover input. Distinct branch primes prove independence of the quadratic sign characters; the separate subgroup argument then removes nonabelian couplings. Both steps are necessary.

### Cited Findings

- The [unmixed note](unmixed_products.md) and [cubic certificate](unmixed_cubic_branches.json) identify 21 distinct generic cubic coefficient triples and their inverses. The previous [round state](../Hexagon%20cyclic%20product%20covers/ROUND_STATE.md) supplies the mixed AS group and its compatible element as an input, and explicitly distinguishes finite certificate checking from the prior geometric descent argument.
- The cited [Lang–Weil statement, Theorems 8.1.1 and 8.1.3](https://kskedlaya.org/weil-cohom/chapter-8.html), requires a geometrically irreducible variety and gives a leading point count of its dimension with a smaller-order error. The application must be to a geometrically irreducible twist of the common cover; dominance of individual product maps would not meet that condition.

### Inferences

**Branch separation.** The forward cubic branch quadrics have constant term one, unlike the old mixed quadrics. Their irreducibility and smoothness follow directly from Q=ab+c after an invertible affine coefficient change. The 21 are distinct because the saved triples give distinct Q. Their inverse closures are irreducible degree-six polynomials without a norm factor: inversion is an isomorphism on the norm torus, so clearing its denominator can add only norm-boundary factors, which are excluded by the saved check. Their constant terms are zero.

The forward D-translates are distinct because D has one F2 point, and multiplying by the seven H elements moves this point to seven different nonzero F2 vectors. Their inverse divisors are again distinct by torus inversion. Forward D has degree six and constant term one; inverse cubic divisors have degree six and constant term zero. Inverse D has degree eighteen. These distinguish all remaining cross-types. All are separate from the old quadratic poles and norm components.

For a generic cubic, the sign-AS numerator restricted to Q is
\[
b(a^2+b)^2.
\]
It is nonsquare in \(\overline{\mathbf F}_2(a,b)\). Thus an order-two AS pole cannot be removed by an AS correction, whose order-two leading residue would be square. The sign is genuinely ramified there. Each sextic sign is ramified at its branch because inertia is a transposition. Inversion preserves these statements on the torus. All other new covers and the old mixed AS cover are unramified at that particular finite prime. Therefore any nonempty combination of new signs, even multiplied by an old mixed character, is still ramified at a unique selected prime. This proves the required full elementary-abelian projection, not just pairwise independence.

**Subgroup lemma audit.** Write
\[
G\le B\times S_3^a\times S_6^b,
\]
and assume projection onto B and all sign coordinates is full, and each symmetric factor is surjective. Let N0 be the kernel of that elementary-abelian quotient. The quotient of a symmetric factor by the image of N0 is a quotient of the abelian group G/N0, hence is abelian. The image of N0 therefore contains that symmetric factor's commutator subgroup. As N0 lies in all sign kernels, its images are exactly C3 and A6.

Its projection V into C3^a is an F3-vector space stable under independent coordinate inversions, since every independent sign pattern lifts to G. For a vector with nonzero ith coordinate, subtracting its image under inversion of just that coordinate isolates a nonzero vector supported there. Surjectivity in every coordinate then gives V=C3^a.

A subdirect product of copies of the nonabelian simple group A6 is a product of diagonal blocks. This follows by induction using the fact that the only normal subgroups of a simple factor are itself and the identity. A block involving coordinates i and j would force conjugation actions of every normalizing element to have matching outer classes in those coordinates, after the block's identifying automorphism. But a lifted sign pattern odd only at i gives an outer conjugation there and an inner conjugation at j. This is impossible. Odd conjugation is outer even for A6: if it agreed with conjugation by an even permutation, an odd permutation would centralize A6, whereas its centralizer in S6 is trivial. The exceptional additional outer automorphisms of A6 do not change this argument, since an automorphism cannot carry a nontrivial outer class to the identity.

Thus the A6 projection is A6^b. Finally, a coupling of C3^a with A6^b would require a common nontrivial quotient. The former is abelian, while every quotient of the latter is perfect, so there is none. Therefore N0 is the full kernel product, and surjectivity on the elementary-abelian quotient proves the full displayed G.

This establishes geometric \(B\times S_3^{42}\times S_6^{14}\). Because the arithmetic group is a subgroup of the same product containing this geometric group, it equals it; no extra constant-field coset restricts the chosen Frobenius pattern. Choose the old compatible mixed element, a 3-cycle in each cubic factor, and a 6-cycle in each sextic factor. Each new polynomial is rootless under that Frobenius pattern.

For each sufficiently large Fq, twist the common Galois cover by that element. Regularity makes the twist geometrically irreducible; Lang–Weil then gives points outside the finitely many deleted divisors. Its use is uniform here because the cover and finite group are fixed. Requiring 3 not to divide m ensures that the target coordinates really describe the cubic field extension used by the 21-line construction. All four product types are then obstructed. This is exactly the stated asymptotic exclusion of that family.

### Gaps

- The old mixed-cover regularity and compatible element are accepted inputs. This review does not independently re-prove normality, filtered-degree bounds, or AS descent for its 252 charts. Their earlier finite algebra checker alone does not establish those geometric inputs.
- Neither the family theorem nor the subgroup lemma gives a threshold m0, a full product basis, or a result for every order required by Erdős 1192.

## 3. What was independently executed, and what does that validation establish?

### Takeaway

The small branch certificate passed a separately implemented standard-library check. This supplements the mathematical review; it is not a computer formalization of monodromy, purity, or the entire family theorem.

### Cited Findings

- [verify_unmixed_certificate.py](verify_unmixed_certificate.py) was written without importing producer code or SymPy. Its [output JSON](verify_unmixed_certificate.json) records `verified: true`, an internal elapsed time of 0.0063 seconds, and the exact input hashes.
- The actual command was `C:\Users\sunay\AppData\Local\Python\pythoncore-3.14-64\python.exe` followed by `research_notes/Hexagon covering and polynomial routes/verify_unmixed_certificate.py`. It exited with code zero. No process or session remains active.

### Inferences

The checker independently verified:

- sparse GF2 polynomial and binary-product/remainder self-checks;
- equality of the two saved D polynomials, total degree six, its sole F2 zero (1,0,0), and gradient (1,0,0);
- all seven saved univariate factors by Rabin's criterion, their degrees 3,5,10,31,41,63,92, and their product equal to the degree-245 Kronecker substitution;
- all 126 proper nonempty factor subsets, the sole admissible degree-at-most-three candidate, and its rejection by an independently implemented multivariate division;
- the Jacobian recomputed directly from the three saved coordinate polynomials and its exact degree two in every input;
- monicity and degree six of the saved sextic, its specified special fibre, coprimality/squarefreeness of the remaining cubic, and target z0 derivative one at the double root.

The factor enumeration proves F2 irreducibility: any proper factorization of D would have a factor of total degree at most three, whose injective base-seven Kronecker encoding must occur among those subset products. The smooth rational point then proves absolute irreducibility: if an F2-irreducible hypersurface had multiple conjugate geometric components, all would contain that rational point, making it singular.

The exact checked input SHA-256 values were:

- `unmixed_branch.json`: `de6ade20f60761cc62de068bf87ad0d6b776d5c898a4a50bcfaca3d79c3d3631`.
- `unmixed_symbolic.json`: `f5c604299e30baa988f11685016c77fc5a72075e7dd9cf201dae7741c349aece`.

### Gaps

- The checker accepts the displayed coordinate map and saved sextic/D as inputs. It does not independently derive the original curve parametrization, compute either resultant, regroup every cubic chart, or repeat the completed mixed calculations.
- Projective compactification, rank-two normality and inertia, purity, the subgroup lemma, regularity and Lang–Weil are mathematical arguments reviewed above, not machine-checked assertions.
- No source-family theorem here is a new complete solution to the listed all-order conjecture. No new construction or search was undertaken in this validation task.
