# Unmixed products in the twenty-one-line torus construction

15 November 2026. **No complete solution of a listed problem was obtained.** The remaining unmixed products admit a common Frobenius obstruction. The result below concerns one finite construction family; it neither refutes nor proves Erdős1192. No mixed-chart calculation was rerun, and no computation remains active.

## 1. What remains after the completed mixed-chart exclusion?

### Takeaway

Let q=2^m, 3∤m, K=Fq(θ), θ³+θ+1=0, and H=F8*. Let A be the H-translates of the three lines θ+Fq, θ²+Fq and (θ²+θ)+Fq. Put S=A∪A^−1. The completed work excluded A²/A and A/A². The remaining A³ and A^−3 reduce to 42 cubic root covers and 14 sextic root covers, whose monodromies can be controlled jointly.

### Cited Findings

- [ROUND_STATE.md](../Hexagon%20cyclic%20product%20covers/ROUND_STATE.md) is authoritative for the completed252 mixed charts and global norm residuals. Its independent checker and negative duals supply a regular elementary-abelian AS cover with a compatible Frobenius element making every mixed obstruction have trace one. This note uses that result as input and does not repeat its calculation.
- The [live1192 target](https://conjectures.io/problems/erdos1192-erdos-1192) still asks for every order r≥2. A construction or exclusion just at r=3 does not settle it.
- The actual Hexagon framework remains [2611.00246v1, Propositions3/5 and Lemmas7–8](https://hexagonmath.org/pdf/2611.00246v1): norm-fibre elimination, exact characteristic-two trace criteria, and character counts. Its second-moment theorem is not a full-cover theorem. Here the same trace/norm language is extended by ramification and joint monodromy.
- The new coordinate identities and elimination checks are [unmixed_symbolic.py](unmixed_symbolic.py) and [its exact output](unmixed_symbolic.json). The cubic grouping is [unmixed_cubic_branches.py](unmixed_cubic_branches.py) and [its output](unmixed_cubic_branches.json).

### Inferences

The three line types are R, R² and R⁴, where R(t)=θ+t, and squaring/repeated squaring just reparameterizes Fq. There are ten unordered numerator-line multisets, and seven global H translates, hence70 unmixed charts. Applying the Fq-automorphism σ:θ↦θ² reduces the ten multisets to four types:111,112,114,124. Write the output as z=z0+z1θ+z2θ².

For the first three types, any representation necessarily supplies an Fq-root of respectively

`F111(T)=T³+z2T²+(z1+1)T+z0+1`,

`F112(T)=T³+z2T²+(z0+z2+1)T+z0+z1+1`,

`F114(T)=T³+z2T²+(z0+z1+z2+1)T+z1+z2+1`.

These polynomial identities hold before dividing by any exceptional coefficient. Consequently making the cubic rootless excludes the corresponding product even on the denominator-degenerate slices of the usual inversion formulas.

After all H and σ target transforms, the63 cubic charts collapse to **21 exactly identical coefficient triples**, each appearing once from111, once from112 and once from114. This is stronger than sharing a discriminant. Each distinct polynomial is the generic monic cubic `T³+aT²+bT+c` after an invertible affine F2 change of z-coordinates. Its geometric splitting group is S3. Its sign quotient has AS pole at the smooth irreducible quadric

`Q=ab+c`.

The21 Q are distinct, have constant term one, and are separate from the old mixed poles. The cubic Berlekamp numerator is `a³c+abc+b³+c²`; on Q=0 it becomes `b(a²+b)²`, which is nonsquare in the divisor field. Thus this sign character is genuinely ramified there.

Inverting z adds21 cubic covers. Their branch closures have degree6: explicitly, for `Q=1+L+G`, the inverse equation is

`Q^ι(z)=N(z)²+N(z)L(adj(z))+G(adj(z))`,

where N=Norm and `adj(z)=N/z`. These have no Norm factor and are irreducible because inversion is an isomorphism of the torus. They are distinct from each other and from the forward quadrics. The saved certificate checks the degree and Norm assertion for all21.

### Gaps

- This reduction alone does not provide a common rootless specialization. The joint-group argument in Question3 is needed; separate rootless examples would not suffice.
- A generic common obstruction is enough to disprove this finite family's full coverage. No claim is made that every field element, or every exceptional slice, has a uniform obstruction.

## 2. What is the actual monodromy of the all-distinct124 chart?

### Takeaway

It is S6, established by generation by generic inertia, not by transitivity plus one transposition. The proof checks that the irreducible sextic branch divisor is the only branch divisor of the finite projective cover, including the norm and infinity boundaries.

### Cited Findings

- [unmixed_branch.py](unmixed_branch.py) and [its certificate](unmixed_branch.json) verify absolute irreducibility of the branch polynomial, the one-double-root fibre, the Jacobian boundary checks, and the degree18 inverse branch equation.
- An adversarial reviewer found no remaining blocking gap in the geometric or joint-group argument and independently checked the factorization, Jacobian and fibre assertions; see [the independent verification record](verify_unmixed_certificate.json). This is separate from rerunning the producing scripts.
- The required primary general facts are [SGA1](https://arxiv.org/html/math/0206203v2), §28.1 (purity) and §29.1 (étale simple connectedness of projective space). They imply that generic divisor inertia normally generates a connected Galois cover of P3.

### Inferences

For `z=(θ+x)(θ²+y)(θ²+θ+t)`, the exact coordinates are

`z0=txy+t+x+y+1`,

`z1=ty+t+xy+y`,

`z2=tx+xy+x+y`.

Put `M(t)=t³+t+1`, `P=z0+tz2+t²(z1+z2)`, and

`X=(z1+z2)M+tP`,

`Y=(1+z1+z2)M+(t+1)P`,

`R=(z2+t(z1+z2)+1)M+(t²+1)P`.

Then x=X/M, y=Y/M, and their compatibility is the monic sextic

`F124(t)=XY+RM=0`.

The exact program checks its degree, its identity on the original product map, and

`Res_t(F124,M)=N(z)²`,

`Res_t(F124,∂F124/∂t)=N(z)² D(z)²`.

Here D has total degree6 and is completely specified in the saved certificate. Away from N=0 the displayed inverse identities give a split injection from the monogenic algebra into the source algebra: M(t) is invertible by its resultant, and x,y have the displayed expressions. Both algebras have generic rank6, while the source algebra is torsion-free over the target ring; the complementary summand is therefore zero. Thus the monogenic algebra is precisely the smooth source algebra on this open set and is normal. The Norm factor in the discriminant is an artifact of the t projection; D is the actual remaining affine branch divisor.

**Absolute irreducibility of D.** Kronecker substitution `(z0,z1,z2)=(u,u⁷,u⁴⁹)` produces a degree245 squarefree polynomial with irreducible factor degrees

`3,5,10,31,41,63,92`.

The certificate verifies each univariate factor by Rabin's irreducibility criterion and verifies their product. Every proper factor of a total-degree6 polynomial has a factor of degree≤3. Its Kronecker image must be one of126 nonempty proper products of these seven factors. Decoding all126 products in base7 leaves only the possible degree≤3 candidate `z0³+z0+1`, which does not divide D. Hence D is F2-irreducible. It has the smooth F2-point `(1,0,0)`, gradient `(1,0,0)`; an irreducible polynomial with such a point is absolutely irreducible, because conjugate geometric components would all contain that point and make it singular. Its only F2-point is `(1,0,0)`.

**The finite projective cover.** Homogenizing the three input parameters gives a morphism

`f:(P1)³→P3`

with pullback hyperplane bundle O(1,1,1). It has no base point. Indeed, when an input parameter is infinite, that factor is a nonzero scalar in all three split embeddings. Each of the remaining at most two factors can vanish in only one embedding, since its three conjugate constants are distinct. Their product therefore cannot vanish in all three embeddings. The hyperplane pullback is ample, so f is finite, and its degree is `(H1+H2+H3)³=6`. The affine Jacobian is nonzero, so it is separable.

**No omitted boundary branch.** The ramification section has multidegree(2,2,2), from `ω_(P1³)⊗f*ω_P3^−1`. The saved Jacobian has degree exactly two in each input, with nonzero top coefficient. Its multihomogenization therefore contains no input infinity component. The pullback of N is the product of the three minimal-polynomial factors M(x),M(y),M(t). The Jacobian has gcd one with all three. Equivalently, an F2 polynomial of degree≤2 in one input cannot vanish identically at an F8 constant of degree3. Hence no norm-boundary component is critical. The only projective branch divisor is the closure of D=0.

**Generic inertia and generation.** At z=(1,0,0), N=1 and

`F124=t(t+1)²(t³+t²+1)`.

There is exactly one double root and four simple geometric roots; ∂F124/∂z0 at the collision is one. The double-root pattern is therefore the generic pattern on the irreducible D (higher collisions form a closed subset). To identify inertia in characteristic two, pass to the strict henselization of the generic D-DVR. Hensel's lemma splits off the four simple residual roots. The remaining rank-two factor is normal: on N≠0 the coordinate algebra is the smooth source algebra, and normality is preserved by this étale localization. Its special fibre is connected, including when its residue root is purely inseparable. If its generic algebra split into two fraction fields, normality would force the product of two copies of the DVR, contradicting that connectedness. Thus it is a separable quadratic field extension. The strictly henselian residue field has no separable quadratic extension, so the full C2 is inertia, acting on precisely the colliding pair. Inertia is therefore a single transposition without a tameness assumption.

In the Galois closure, quotienting by the normal subgroup generated by this inertia removes all codimension-one ramification. Purity makes that quotient étale over P3, and P3 is simply connected. Thus the geometric group is generated by transpositions. It is transitive on six roots, so the transposition graph is connected and the group is S6.

There are seven H translates of this cover. Their D divisors are distinct: each has a different unique F2-point in H. Inversion adds seven further covers; the saved inverse equation is irreducible of degree18 with no Norm factor. These fourteen divisors are mutually distinct. They also differ from the cubic branch divisors: forward D has degree6 and constant term one, whereas inverse cubic branch equations have degree6 and constant term zero; inverse D has degree18.

### Gaps

- The computational certificates prove the displayed algebraic assertions. They do not themselves formalize the projective compactification, inertia, purity, or group argument; those are provided above as mathematical proofs.
- This is a monodromy calculation for this particular degree-six cover, not a statement about every separated rational curve product map.

## 3. Can one Frobenius element obstruct every mixed and unmixed chart?

### Takeaway

Yes. The new42 S3 and14 S6 factors have independent sign characters over the completed mixed AS cover. A group argument gives the full product of their nonabelian kernels. Choosing cubic3-cycles, sextic6-cycles, and all old mixed traces one gives a common derangement. Hence S³ fails to cover K* for all sufficiently large suitable q.

### Cited Findings

- The completed mixed AS cover and its all-trace-one element are inputs from [ROUND_STATE.md](../Hexagon%20cyclic%20product%20covers/ROUND_STATE.md), not a new calculation.
- The finite-field existence step is the regular-cover/Chebotarev consequence of [Lang–Weil](https://kskedlaya.org/weil-cohom/chapter-8.html), Theorems8.1.1 and8.1.3. It is applied to a twist of the common Galois cover, after deleting finitely many branch and degeneracy divisors.

### Inferences

**Sign independence.** Every new S3 sign character ramifies at its own Q or Q^ι divisor. Every new S6 sign character ramifies at its own D or D^ι divisor, because the generic inertia there is a transposition. All56 divisors are distinct. The old AS functions have poles only at the49 mixed quadratic divisors, N, and possibly infinity. Thus any nonempty combination of the new characters has a unique finite ramified prime not present in the other characters. The56 new quadratic characters are geometrically independent over the mixed cover. Distinct branch divisors are used for this precise abelian statement, not as a shortcut to nonabelian independence.

**Joint-group lemma.** Let B be an elementary-abelian2-group and let G be a subgroup of

`B×S3^a×S6^b`

surjecting onto each factor. Suppose its projection onto B and all sign quotients is the full elementary-abelian product. Then G is the full displayed product. To prove this, let N0 be the kernel of all these quadratic quotients. Its projection to every C3=A3 and A6 kernel is onto: the quotient index is a power of two. The C3 part is an F3-vector subspace stable under independent coordinate inversions. Subtracting a vector from its image under one such inversion isolates that coordinate, proving the full C3 product. A subdirect product of copies of nonabelian simple A6 is a product of diagonal blocks, by the usual induction with Goursat's lemma. An independent odd sign in just one S6 coordinate acts by an outer automorphism on that A6, while even coordinates act by inner automorphisms; it cannot preserve a nontrivial diagonal block. Thus every A6 block is a singleton. There is no coupling between the C3 and A6 products, because A6 is perfect and has no C3 quotient. Hence N0 is the full product of the kernels; surjectivity on the quadratic quotient proves the lemma.

Apply this with a=42,b=14 and B the mixed AS group. The geometric joint group is full. The arithmetic group lies in the same product and contains the geometric group, so there is no extra constant-field obstruction.

Choose an element of this product as follows:

- In B, choose the completed all-mixed-traces-one element.
- In every S3 factor, choose a3-cycle, making its cubic rootless.
- In every S6 factor, choose a6-cycle, making its sextic rootless.

The regular-cover twist and Lang–Weil estimate produce Fq targets with this Frobenius class for every sufficiently large q=2^m with 3∤m. We may require N≠0 and avoid all finite degeneracy loci. At such a target, every mixed chart fails its AS condition; every repeated-line unmixed chart fails its necessary cubic identity; and every all-distinct unmixed chart fails its necessary sextic identity. Both forward and inverse charts are included.

Therefore there exists m0 such that

`(A∪A^−1)³ ≠ F_(2^(3m))*`

for every m≥m0 with 3∤m. This completes the exclusion of the entire twenty-one-line candidate, including A³ and A^−3. It is an asymptotic construction-family theorem; no numerical threshold m0 is asserted.

### Gaps

- This supplies no full product basis and no counterexample to1192. Other curve families are not excluded. The user's all-order objective remains unresolved.
- The one-C+/two-line additive quartic and its S4 pairing resolvent belong to a different separated family. A root of the pairing cubic still requires its remaining quadratic split; the present argument neither supplies nor assumes that split.
- No new family, broad finite-field sweep, or all-order claim is launched in this round. The written geometric proof has received adversarial review with no remaining blocking gap; the present torus line family can be retired as a full-cover candidate.
