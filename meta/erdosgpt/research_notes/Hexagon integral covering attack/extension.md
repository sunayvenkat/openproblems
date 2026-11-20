# Erdős 624: three-witness patterns and the removal-lemma gap

Research round: 15 November 2026 UTC. **No complete solution of 624 was obtained.** This extension checks the literature scope of the preceding \(2/3\) bound and proves exactly which three-witness pattern survives the attempted improvement. No additional finite random search was run.

## Does the primary literature already contain the 2/3 bound?

### Takeaway

The two primary sources inspected do not state the asymptotic \(2/3\) bound proved in [integrality.md](integrality.md). That bounded check does **not** establish novelty. The result should be described as derived in this investigation, with priority unassessed, and never as a complete solution.

### Cited Findings

The four-page [Erdős–Hajnal original, 1968](https://users.renyi.hu/~p_erdos/1968-01.pdf), printed pp. 345–348, gives the strict elementary lower bound \(H(n)>\log_2n\), the upper bound with an additive logarithmic-logarithmic term, and the conjecture that the additive difference tends to infinity. Its map is required to choose a point outside its input set, a restriction not imposed by the current catalogue definition. The displayed proof of its strict lower bound uses two equally coloured pairs, not the light-colour argument from this investigation.

Section IV-C, Lemma 1, Proposition 4, and Corollaries 3–4 of [Chee–Etzion–Kiah–Vardy, *Cooling Codes*, 2018](https://ymchee66.github.io/home/PDF/coolingjournal.pdf) give the arbitrary-message bound \(M\le2^{n-t}-1\) in the nontrivial range. The integer-bit statement \(k\le n-t-1\) follows by rounding \(\log_2M\); it is not an arbitrary-message bound \(M\le2^{n-t-1}\). The conclusion identifies other large-hot-set parameter regimes as requiring improved bounds. No \(2/3\) constant appears in the inspected general upper-bound statements.

### Inferences

These checks prevent two incorrect attributions: the integer-bit cooling bound does not already prove a uniform multiplicative factor \(1/2\) for arbitrary message counts, and the original strict lower bound does not itself give the uniform additive constant \(\log_2(3/2)-o(1)\). They do not rule out that another paper contains that constant or a stronger result.

### Gaps

No comprehensive priority determination was completed. Searches for the exact constant did not identify a primary match, but absence from those search results is not evidence of novelty.

## What three-witness pattern genuinely survives all one-colour controls?

### Takeaway

On the original large ground set, a single full antichain cover can simultaneously have bounded balanced mass, satisfy the global lightness bounds, and have exactly three minimal witnesses in a positive proportion of \((h+1)\)-cubes. The witnesses have supports \(A,B,A\triangle B\). Thus global lightness alone cannot remove this pattern. A proof excluding it must use the packing of many different colours.

### Cited Findings

This section is a self-contained probabilistic linear-algebra argument, extending the binary-kernel countermodel in [integrality.md](integrality.md). It does not invoke a classification or an unverified structural conjecture.

### Inferences

**Three-witness survival lemma.** Let \(h+1\le N\le2^h\). For all sufficiently large \(h\), there is an antichain \(\mathcal F\) of nonempty subsets of \([N]\) which covers every \(h\)-set and has the following properties:

1. Its balanced mass on a uniformly random \(h\)-set is at most eight.
2. For every rank \(1\le r\le h\),
   \[
   \frac{|\mathcal F\cap\binom{[N]}r|}{\binom Nr}\le h^2/N.
   \]
3. On at least \(1/2-o(1)\) of all \((h+1)\)-sets \(Z\), the restricted family \(\mathcal F\cap2^Z\) consists of exactly three sets. They are pairwise intersecting, have empty total intersection, and their incidence vectors are the three nonzero vectors of a two-dimensional binary subspace.

Here the error tends to zero uniformly in \(N\) in the displayed range. Property 2 is exactly the preceding lightness condition with reference colour count \(q=N\) and \(K=h^2\). It is a property of this one family; the lemma does not construct \(N\) disjoint families.

**Proof.** Choose an \((h-1)\times N\) binary matrix \(M\) with independent uniform entries. Let \(\mathcal F\) consist of the inclusion-minimal supports of nonzero vectors in \(\ker M\). Every \(h\)-column restriction has a nonzero kernel, so \(\mathcal F\) covers every \(h\)-set and is an antichain of sets of size at most \(h\).

Let \(U(M)\) be the balanced mass of **all** nonzero kernel vectors, before minimalization. As proved in the preceding note,

\[
\mathbb E U(M)=(2^h-1)2^{-(h-1)}<2.
\]

Thus \(\Pr(U(M)>8)<1/4\). Also, for each fixed nonempty set \(A\), its incidence vector is a kernel vector with probability \(2^{-(h-1)}\). Consequently, for each rank \(r\), the expected density of \(\mathcal F\) is at most \(2^{-(h-1)}\). Markov's inequality and a union bound give

\[
\Pr\!\left(\exists r:\alpha_r(\mathcal F)>h^2/N\right)
\le\frac{hN}{h^2 2^{h-1}}\le2/h.
\tag{2}
\]

Now choose a uniformly random \((h+1)\)-set \(Z\). Its restricted matrix has full row rank with probability

\[
p_h=\prod_{k=3}^{h+1}(1-2^{-k})\ge3/4.
\]

The inequality follows from \(\prod(1-a_k)\ge1-\sum a_k\) and \(\sum_{k=3}^\infty2^{-k}=1/4\). Conditional on full row rank, the restricted kernel is a uniformly random two-dimensional binary subspace of \(\mathbf F_2^{h+1}\).

Choose an ordered basis \((a,b)\) of that subspace. For unconditioned independent uniform vectors, each coordinate pattern \((a_j,b_j)\) is uniform on \(00,01,10,11\). The probability that at least one of \(01,10,11\) is absent is at most \(3(3/4)^{h+1}\). Conditioning on linear independence increases this bound by at most the reciprocal of

\[
(1-2^{-(h+1)})(1-2^{-h}),
\]

so the conditional failure probability is \(o(1)\).

If all three nonzero coordinate patterns occur, the supports of \(a,b,a+b\) are pairwise incomparable and pairwise intersecting. Their total intersection is empty because at each coordinate either zero or two of these vectors have a one. These are all the nonzero vectors of the restricted kernel. They are also globally minimal: any smaller nonzero kernel support contained in one would lie inside \(Z\) and contradict their pairwise incomparability. Hence \(\mathcal F\cap2^Z\) consists of exactly those three sets.

Let \(T(M)\) be the proportion of \(Z\)'s with this property. We have shown

\[
\mathbb E T(M)\ge3/4-o(1).
\]

Discard matrices with \(U(M)>8\) or failure of (2). Since \(0\le T(M)\le1\), their discarded contribution to its expectation is at most \(1/4+2/h\). Some remaining matrix therefore has

\[
T(M)\ge1/2-o(1),
\]

and satisfies both the mass and lightness requirements. \(\square\)

**An exact local packing model.** When \(v=h+1\) is even, identify \(\mathbf F_2^v\) with \(\mathbf F_4^{v/2}\). Its nonzero vectors partition into the nonzero parts of one-dimensional \(\mathbf F_4\)-subspaces. Each class contains three vectors and is a two-dimensional binary subspace with zero removed. Every coordinate hyperplane meets each such subspace nontrivially. Giving each class its own colour, and zero a separate colour, therefore produces a polychromatic colouring of every coordinate \(h\)-face with

\[
q=1+(2^{h+1}-1)/3=(2/3+o(1))2^h
\]

colours. Minimalize each class to obtain disjoint antichain covers. After a suitable invertible binary change of basis, all but \(o(q)\) of the classes retain all three incomparable supports: averaging the preceding coordinate-pattern estimate over changes of basis proves that choice exists.

This is a model on only \(h+1\) ground coordinates, so its number of colours is much larger than its ground-set size. It is not a counterexample to 624. It shows concretely that the three-witness geometry and a dense packing of it inside one local cube are both consistent.

### Gaps

The survival lemma supplies one globally light family, whereas the local spread supplies many disjoint families on a small ground set. Neither supplies many disjoint families on the large ground set required by 624. Combining those two properties is precisely the unresolved cross-colour issue; they cannot be combined merely because each is individually possible.

## Can triangle removal eliminate the surviving pattern or amplify the constant?

### Takeaway

No justified removal-lemma transfer or density increment was obtained. The standard removal argument needs control of **mixed** configurations, which the colouring condition does not prohibit. In addition, the cube-size normalization must be preserved in any bounded-witness exclusion.

### Cited Findings

The [primary graph-removal theorem of Fox](https://annals.math.princeton.edu/2011/174-1/p17) states that a graph with sufficiently few copies of a fixed graph can be made free of that graph by deleting comparatively few edges. In its triangle application, a dense family of distinguished edge-disjoint triangles yields a contradiction only after bounding all other triangles. Merely identifying distinguished triples is insufficient.

### Inferences

For the local spread model above, the distinguished triples satisfy \(a+b+c=0\). But mixed-colour triples are abundant, rather than forbidden. If \(u\) and \(v\) lie on different \(\mathbf F_4\)-lines, then \(u+v\) lies on neither line: otherwise linear closure would place the other summand on that same line. Hence the spread has

\[
(2^v-1)(2^v-4)
\]

ordered mixed-colour triples \((u,v,u+v)\). These are additional triangles in the usual sum-relation encodings. The principal hypothesis needed to turn a distinguished-triangle packing into a removal contradiction is therefore absent. No proof was found that global disjoint covers force an appropriate induced-matching or mixed-triangle-free encoding.

There is also a necessary normalization in the proposed bounded-witness strategy. Let \(Z\) have size \(h+s\), and let \(M_c(Z)=|\mathcal F_c\cap2^Z|\). If all but \(o(q)\) colours have more than \(m\) witnesses, disjointness yields only

\[
(m+1)(q-o(q))\le2^{h+s},
\qquad
\frac q{2^h}\le\frac{2^s}{m+1}+o(1).
\]

Thus allowing \(s=s(m)\) arbitrarily does not close the target. One needs \((m+1)/2^{s(m)}\) unbounded, or an equivalent uniformly normalized statement. For a contradiction at a fixed density \(q\ge\varepsilon2^h\), it would suffice to prove the small-witness exclusion for some fixed \(s,m\) satisfying \(\varepsilon(m+1)>2^s\). That is the correctly quantified bridge, not a proved theorem here.

### Gaps

Neither this normalized exclusion nor a valid density increment has been proved. The \(2/3\) constant remains the strongest general upper bound established in these notes. The new completed output is the explicit globally light three-witness survival lemma and the precise obstruction to the proposed removal argument. No processes remain running.
