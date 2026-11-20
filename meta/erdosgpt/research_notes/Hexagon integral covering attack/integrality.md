# Erdős 624: integral collision bounds and the binary-kernel obstruction

Research round: 15 November 2026 UTC. **No complete proof or counterexample to Erdős 624 was obtained.** The strongest positive bound derived in this round is an asymptotic constant improvement, \(p(h)\le(2/3+o(1))2^h\). It does not give \(p(h)=o(2^h)\). A separate, fully proved countermodel rules out the proposed one-colour middle-rank almost-cover lemma, even on an exponentially large ground set. No claim of literature novelty is made for these intermediate results.

## What is the exact integral target?

### Takeaway

For a ground set of size \(N\), a colour family \(\mathcal F_c\) consists of its inclusion-minimal witnesses of size at most \(h\). These are disjoint antichains, and every \(h\)-set contains at least one witness of each colour. The exact 624 target takes the number of colours \(q=N\) and asks for \(p(h)=o(2^h)\), where \(p(h)\) is the maximum possible \(N\).

### Cited Findings

The [catalogue statement](https://conjectures.io/problems/erdos624-erdos-624) and [primary formal definition](https://raw.githubusercontent.com/google-deepmind/formal-conjectures/main/FormalConjectures/ErdosProblems/624.lean) require \(H(N)-\log_2 N\to\infty\). The exact equivalence with \(p(h)/2^h\to0\), and the minimal-antichain reformulation, are proved in [the preceding covering note](../Hexagon%20series%20and%20covering%20transfers/covering.md).

The relevant finite Hexagon framework remains [2610.00669v1](https://hexagonmath.org/abs/2610.00669v1): taking links of an assumed optimal cover and checking compatibility of the resulting forced witnesses. It proves a fixed covering parameter, not the growing-parameter cross-colour assertion needed here. The [cooling-code formulation](https://ymchee66.github.io/home/PDF/coolingjournal.pdf) is exact after setting the number of prescribed zero coordinates to \(N-h\).

### Inferences

Write

\[
\alpha_{c,r}=\frac{|\mathcal F_c\cap\binom{[N]}r|}{\binom Nr}.
\]

Disjointness gives \(\sum_c\alpha_{c,r}\le1\) at every rank. For a uniformly random \(h\)-set \(Y\), the balanced witness mass of colour \(c\) is

\[
\mu_c=\mathbb E|\mathcal F_c\cap2^Y|
=\sum_{r=0}^h\alpha_{c,r}\binom hr.
\]

Coverage gives \(\mu_c\ge1\), while disjointness gives \(\sum_c\mu_c\le2^h\). A solution would require a genuinely simultaneous obstruction: at \(q=N\ge\varepsilon2^h\), these masses cannot all fit into that budget.

### Gaps

It is false that each single middle-rank cover, or almost-cover, must have mass tending to infinity. The countermodel below establishes this on arbitrary \(N\), including \(N\asymp2^h\). Thus a one-colour strengthening cannot be silently substituted for the cross-colour assertion.

## What does an actual same-colour collision count prove?

### Takeaway

Most colours are globally light at every rank. In a random \((h+1)\)-set, almost all of those colours have pairwise intersecting witness families. Coverage nevertheless forces each such family to have empty total intersection, requiring at least three witnesses. This gives the constant \(2/3\), but not a diverging loss.

### Cited Findings

The following statements are proved directly. No assumed rainbow-antichain principle, unverified tensorization, or external covering-density theorem is used.

### Inferences

**Light-colour lemma.** Fix \(K>0\). Excluding the unique empty-set colour, call \(c\) light when

\[
\alpha_{c,r}\le K/q\qquad(1\le r\le h).
\]

There are at most \(hq/K\) non-light colours: each rank has at most \(q/K\) colours exceeding the threshold, and there are \(h\) ranks.

**Disjoint-pair lemma.** Let \(Z\) be a uniformly random \(v\)-subset, where \(N\ge2v\). Let \(D_c(Z)\) count ordered pairs of disjoint nonempty members of \(\mathcal F_c\) contained in \(Z\). Then

\[
\mathbb E\sum_{c\text{ light}}D_c(Z)
\le e^{2v^2/N}\frac Kq\,3^v.
\]

**Proof.** For ranks \(r,s\ge1\) with \(r+s\le v\), the number of ordered disjoint pairs in colour \(c\) is at most

\[
|\mathcal F_{c,r}|\,|\mathcal F_{c,s}|.
\]

Each such disjoint pair lies in a random \(v\)-set with probability \(\binom{N-r-s}{v-r-s}/\binom Nv\). Consequently its expected contribution is at most

\[
\alpha_{c,r}\alpha_{c,s}
\binom vr\binom{v-r}s
\frac{\binom Ns}{\binom{N-r}s}.
\]

The final ratio is

\[
\prod_{j=0}^{s-1}\left(1+\frac r{N-r-j}\right)
\le\exp\!\left(\frac{rs}{N-v}\right)
\le e^{2v^2/N}.
\]

For every pair of ranks,

\[
\sum_{c\text{ light}}\alpha_{c,r}\alpha_{c,s}
\le\frac Kq\sum_c\alpha_{c,s}\le\frac Kq.
\]

Finally,

\[
\sum_{r,s\ge1,\ r+s\le v}\binom vr\binom{v-r}s
=3^v-2^{v+1}+1\le3^v.
\]

Combining the inequalities proves the claim. \(\square\)

**Consequence for \(v=h+1\).** For every nonempty colour and every such \(Z\),

\[
\bigcap_{A\in\mathcal F_c\cap2^Z}A=\varnothing.
\]

Otherwise a common coordinate \(x\) could be deleted from \(Z\), leaving an \(h\)-set with no witness of that colour. If the local family has no disjoint pair, it is pairwise intersecting. A pairwise intersecting family with empty total intersection must have at least three members.

The expected number of light colours having a disjoint pair is at most half the ordered-pair bound. Since different colours cannot use the same witness, counting the remaining colours gives the quantitative inequality

\[
3\left(q-1-\frac{hq}{K}
-e^{2(h+1)^2/N}\frac{K3^{h+1}}{2q}\right)
\le2^{h+1}.
\tag{1}
\]

This argument counts actual members of integral families; the fractional assignment from the preceding note cannot supply a pairwise-intersecting family of fewer than three members with empty total intersection.

**Asymptotic constant bound.** Take \(q=N\ge\varepsilon2^h\), with fixed \(\varepsilon>0\), and \(K=h^2\). Then the two exceptional fractions satisfy

\[
\frac hK=1/h\to0,\qquad
e^{2(h+1)^2/N}\frac{K3^{h+1}}{2q^2}
=O_\varepsilon\!\left(h^2(3/4)^h\right)\to0.
\]

Thus (1) gives \(3(q-o(q))\le2^{h+1}\). Sequences with \(q/2^h\to0\) already satisfy the desired upper bound, so altogether

\[
\boxed{p(h)\le(2/3+o(1))2^h.}
\]

Equivalently, this argument gives only

\[
H(N)-\log_2N\ge\log_2(3/2)-o(1).
\]

This is an additive constant. It is not the requested limit to infinity.

### Gaps

Pairwise intersection does not imply a common vertex: three witnesses can have empty total intersection. Nor can the disjoint-pair proof be applied to arbitrary tuples whose **total** intersection is empty. Such tuples can overlap, so their global counts do not factor as products of rank counts. Assuming that factorization would invalidate the proof. A correct amplification of (1) is not established here.

## Why does the proposed middle-rank almost-cover theorem fail?

### Takeaway

A binary linear kernel supplies a full antichain \(h\)-cover of balanced mass below two for some choice of matrix. Moreover, after deleting ranks outside \(h/2\pm\sqrt{h\ln h}\), one can retain an antichain almost-cover of mass at most four covering at least \(1-16/h^2\) of the \(h\)-sets. This holds for every ground size \(N\ge h\), including the exponentially large regime of 624. The missing condition is packing many such families disjointly.

### Cited Findings

These countermodels are proved directly by linear algebra and elementary binomial concentration. Their relationship to linear-code cooling constructions is consistent with the [primary cooling-code paper](https://ymchee66.github.io/home/PDF/coolingjournal.pdf), but that paper is not needed for the proof here.

### Inferences

Choose an \((h-1)\times N\) binary matrix \(M\) with independent uniform entries, and let \(C=\ker M\). Let \(\mathcal F\) be the inclusion-minimal supports of nonzero vectors of \(C\).

Every \(h\)-coordinate subspace has dimension \(h\), whereas \(M\) has at most \(h-1\) rows. Thus every \(h\)-set supports a nonzero kernel vector, and therefore contains a member of \(\mathcal F\). These minimal supports form an antichain and have size at most \(h\).

For every fixed nonzero binary vector \(a\),

\[
\Pr(a\in C)=2^{-(h-1)}.
\]

For a uniformly random \(h\)-set \(Y\), it follows that

\[
\mathbb E_M\mathbb E_Y|\{a\in C\setminus\{0\}:\operatorname{supp}(a)\subseteq Y\}|
=(2^h-1)2^{-(h-1)}<2.
\]

The minimal-support mass is no greater. Hence for at least one matrix \(M\), the full antichain \(h\)-cover \(\mathcal F\) has balanced mass below two. No claim of a growing one-colour mass can hold without additional hypotheses.

For the sharper middle-rank statement, let

\[
W_h=\{r:|r-h/2|\le\sqrt{h\ln h}\}.
\]

Let \(T(M)\) be the balanced mass of all nonzero kernel supports whose ranks lie outside \(W_h\). A binomial tail estimate gives

\[
\mathbb E_M T(M)
\le2\Pr\bigl(|\operatorname{Bin}(h,1/2)-h/2|>\sqrt{h\ln h}\bigr)
\le4/h^2.
\]

The elementary tail estimate used here follows from
\(\mathbb E e^{t(B-h/2)}=\cosh(t/2)^h\le e^{ht^2/8}\), followed by Markov's inequality and optimizing \(t\), separately for each tail.

The total nonzero-kernel mass has expectation below two. Markov's inequality therefore gives a matrix for which both

\[
\text{total mass}\le4,\qquad T(M)\le16/h^2
\]

hold: the failure probabilities are less than \(1/2\) and at most \(1/4\), respectively.

For this matrix retain only those members of the minimal-support antichain \(\mathcal F\) whose ranks lie in \(W_h\). If an \(h\)-set loses coverage, every one of its minimal witnesses was a tail witness. The proportion of such \(h\)-sets is at most the tail mass \(T(M)\). The retained middle-rank antichain thus has balanced mass at most four and covers at least \(1-16/h^2\) of all \(h\)-sets.

**Bounded exact checks.** [The verification script](verify_countermodel.py) enumerates all \(h\)-sets for three small matrices, verifies the full antichain covers, and checks the coefficient identity in the disjoint-pair proof. [Its saved output](countermodel_checks.json) records the matrices and exact rational mass numerators and denominators. A narrow fixed window is used in this finite illustration; the asymptotic proof above does not depend on these examples.

| h | Ground size | All h-sets checked | Full-cover mass | Coverage after retaining ranks h/2 ± 2 |
|---|---:|---:|---:|---:|
| 6 | 12 | 924 | 1.542208 | 0.988095 |
| 8 | 16 | 12,870 | 1.641725 | 0.970085 |
| 10 | 20 | 184,756 | 2.495015 | 0.989960 |

### Gaps

These are single-colour constructions, not \(N\) pairwise disjoint colour covers, so they do not refute 624. Spans or kernels from different colours may overlap on low-weight vectors; an arbitrary colour family need not contain every small vector in its span. Consequently a coding-theoretic impossibility for a common linear-spine construction is not a converse for general colourings.

The precise unresolved step is a uniform cross-colour amplification of the integral bound (1), or another obstruction to \(q=N\ge\varepsilon2^h\) disjoint covers. No valid such amplification or converse is proved in this file. No processes remain running.
