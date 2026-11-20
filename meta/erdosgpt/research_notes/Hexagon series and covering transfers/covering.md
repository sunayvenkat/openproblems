# Erdős 624: exact packing reduction and a local rank obstruction

Research round: 15 November 2026 UTC. **Outcome: no complete solution or counterexample to Erdős 624 was obtained.** This note records the precise remaining assertion, a proved necessary condition, and why the tested transfers do not establish the required diverging additive gap. The lemma below was proved in this investigation; its novelty in the literature has not been established.

## What is the exact target and equivalent combinatorial bottleneck?

### Takeaway

The problem is an integral packing problem for mixed-rank antichains. For every fixed positive constant \(\varepsilon\), one must rule out, for all sufficiently large \(h\), **\(n\) pairwise disjoint antichain covers of all \(h\)-subsets of an \(n\)-element set whenever \(n\ge\varepsilon 2^h\)**. No theorem established in this round rules out those packings. All ground-set sizes and all \(h\) below are positive; the finitely many zero cases do not affect the asymptotic target.

### Cited Findings

The [current catalogue target](https://conjectures.io/problems/erdos624-erdos-624) asks for \(H(n)-\log_2 n\to\infty\). The [primary formal statement and definition of H](https://raw.githubusercontent.com/google-deepmind/formal-conjectures/main/FormalConjectures/ErdosProblems/624.lean) use a colouring of all subsets of an \(n\)-element ground set with \(n\) colours. Every set of size at least \(h\) must have every colour among its subsets. Thus it suffices to impose the property on sets of size exactly \(h\), provided \(n\ge h\).

### Inferences

Write \(P(n,h)\) for the existence of such a colouring. In the nonvacuous range \(n\ge h\), the following are equivalent:

1. \(P(n,h)\) holds.
2. There exist pairwise disjoint families \(\mathcal A_1,\ldots,\mathcal A_n\), each an antichain of subsets of \([n]\) of size at most \(h\), such that every \(h\)-set contains a member of every \(\mathcal A_c\).

**Proof.** From a colouring retain, for each colour, its inclusion-minimal members of size at most \(h\). Every witness inside an \(h\)-set contains such a minimal witness. The retained families are antichains and are disjoint because a set has only one colour. Conversely, give the members of \(\mathcal A_c\) colour \(c\), and assign all other sets any colours. Every required witness remains present. Exactly one minimal family contains the empty set, and that family is \(\{\varnothing\}\). All other minimal families consist of nonempty sets. \(\square\)

Define

\[
p(h)=\max\{n:P(n,h)\}.
\]

This maximum exists. For \(n\ge h\), any single \(h\)-cube has \(2^h\) members, so \(n\le2^h\); the vacuous cases \(n<h\) are also bounded by \(2^h\). Existence is monotone in the ground-set size: restrict a colouring to a smaller ground set and merge its colours by a surjection onto the required smaller colour set. Therefore \(P(n,h)\) holds exactly for \(n\le p(h)\), and \(H(n)\le h\) exactly when \(n\le p(h)\).

The complete target is equivalent to

\[
\boxed{p(h)/2^h\longrightarrow0.}
\]

Indeed, if this limit holds, put \(h=H(n)\). Then \(h\ge\log_2 n\to\infty\), and

\[
2^{-(H(n)-\log_2n)}=n/2^{H(n)}\le p(H(n))/2^{H(n)}\to0.
\]

Conversely, if \(p(h_j)\ge\varepsilon2^{h_j}\) for unbounded \(h_j\), then \(n_j=p(h_j)\to\infty\) while

\[
H(n_j)-\log_2 n_j\le h_j-\log_2 p(h_j)\le\log_2(1/\varepsilon),
\]

contradicting the target.

An exact finite integer program makes the remaining bottleneck explicit. Use binary variables \(x_{c,A}\), for colours \(1\le c\le n\) and subsets \(|A|\le h\), with

\[
\sum_c x_{c,A}\le1,\qquad
\sum_{A\subseteq Y}x_{c,A}\ge1\quad(|Y|=h),\qquad
x_{c,A}+x_{c,B}\le1\quad(A\subsetneq B).
\]

Its feasibility is exactly \(P(n,h)\). The necessary asymptotic statement is infeasibility for every \(n\ge\varepsilon2^h\), for all sufficiently large \(h\), for each fixed \(\varepsilon>0\). Checking finitely many \((n,h)\) does not establish this statement.

### Gaps

Neither one-colour covering bounds at a fixed rank nor a first-moment estimate gives the required bound for these **simultaneously disjoint, mixed-rank** families. No reduction eliminating that distinction was proved.

## What was fully proved in this round?

### Takeaway

Every nonempty colour cover has a large incidence-vector span on every restriction. This works over every field. It is a rigorous necessary condition, but its cardinality consequence recovers only \(n\le2^h\), not the desired factor tending to zero.

### Cited Findings

This section is a self-contained argument. It does not rely on an asserted external rank theorem or on an unverified computational certificate.

### Inferences

**Local rank lemma.** Let \(\mathcal F\) be a family of nonempty subsets of an \(n\)-element set such that every \(h\)-subset contains a member of \(\mathcal F\). Let \(Z\) have size \(v\ge h\). For any field \(K\),

\[
\dim_K\operatorname{span}\{\mathbf 1_A:A\in\mathcal F,\ A\subseteq Z\}\ge v-h+1.
\]

**Proof.** Let the displayed span be \(W\), of dimension \(d\). A rank minor supplies a coordinate set \(I\subseteq Z\), \(|I|=d\), such that the coordinate projection \(W\to K^I\) is injective. If \(d\le v-h\), choose an \(h\)-set \(Y\subseteq Z\setminus I\). The covering property supplies a nonempty \(A\in\mathcal F\) with \(A\subseteq Y\). Its incidence vector is a nonzero vector of \(W\) whose coordinates on \(I\) all vanish, contradicting injectivity. Nonempty incidence vectors remain nonzero in every field, so the proof also applies in characteristic two. \(\square\)

**Packing corollary.** If \(P(n,h)\) holds, then for every \(h\le v\le n\),

\[
(n-1)(v-h+1)\le\sum_{j=1}^h\binom vj.
\]

To prove it, restrict the minimal colour families to a fixed \(v\)-set. Each colour other than the empty-set colour contributes at least \(v-h+1\) nonempty sets by the rank lemma, and disjointness prevents counting any set twice. Only \(\sum_{j=1}^h\binom vj\) nonempty subsets of size at most \(h\) are available.

At \(v=h\) and \(v=h+1\), this yields \(n\le2^h\). The calculation below shows that its right-hand side is at least \((v-h+1)(2^h-1)\) for every larger \(v\), so these restrictions also permit \(n=2^h\). Thus it does **not** prove a positive unbounded additive gap for \(H(n)\).

**A precise limitation of the basic linear relaxation.** Even after fixing the unique empty-set colour and imposing every antichain chain inequality, the relaxed packing program is feasible whenever

\[
h+1\le n\le2^h.
\]

Here is an explicit feasible fractional assignment:

\[
x_{0,\varnothing}=1,\qquad x_{0,A}=0\ (A\ne\varnothing),
\]

and, for each other colour \(c\),

\[
x_{c,\varnothing}=0,\qquad x_{c,A}=1/(n-1)\quad(1\le|A|\le h).
\]

For each set, the sum over colours is one. On every \(h\)-set, each nonempty colour has cover mass \((2^h-1)/(n-1)\ge1\). Along any inclusion chain there are at most \(h\) nonempty sets of size at most \(h\), so each such colour has chain mass at most \(h/(n-1)\le1\). The empty-set colour satisfies its chain inequalities as well.

This assignment also satisfies **all local cardinality inequalities supplied by the rank lemma**. On a \(v=h+s\) set, each nonempty colour has total mass

\[
\frac{\sum_{j=1}^h\binom{h+s}{j}}{n-1}\ge
\frac{\sum_{j=1}^h\binom{h+s}{j}}{2^h-1}\ge s+1.
\]

For the last inequality, put \(N_h(v)=\sum_{j=1}^h\binom vj\). Then \(N_h(h)=2^h-1\), and Pascal's identity gives

\[
N_h(v+1)-N_h(v)=\sum_{j=0}^{h-1}\binom vj\ge2^h-1\qquad(v\ge h).
\]

Induction supplies \(N_h(h+s)\ge(s+1)(2^h-1)\). Consequently, adding those cardinality cuts to the first-moment and antichain relaxation cannot close the problem. Actual incidence rank, integrality, or a stronger cross-colour obstruction is needed.

### Gaps

The local rank lemma alone controls each family separately. No proved inequality in this round converts the simultaneous ranks of disjoint families into \(n=o(2^h)\). Such a conversion is the substantive missing step, not a routine consequence of the lemma.

## Which Hexagon framework transfers, and what is the next exact mathematical action?

### Takeaway

Hexagon's finite covering argument gives a legitimate covering-design framework and a model for exact local certificates. Its currently proved finite parameter does not imply the necessary growing-parameter packing theorem. The next action is to seek an integral **cross-colour** inequality for the explicitly stated program, rather than another first-moment, single-rank, or ordinary Property B bound.

### Cited Findings

[Hexagon 2610.00669v1](https://hexagonmath.org/abs/2610.00669v1), *The covering number C(13,7,4) is 30: A classification-assisted exact proof*, reports a finite lower bound obtained by taking point links, using a classification of smaller minimum coverings, and checking compatibility of the forced outside blocks. Its abstract explicitly makes the prior classification an input; it does not claim a uniform theorem for all covering parameters. This is the relevant published finite covering framework from the 999-work archive.

The near-complete-overheating regime of [Chee–Etzion–Kiah–Vardy's cooling codes](https://ymchee66.github.io/home/PDF/coolingjournal.pdf) is an exact external formulation of the same packing problem: disjoint binary codesets must each contain a word zero on every prescribed collection of \(t\) coordinates. Setting \(t=n-h\) makes that word's support a subset of every prescribed free \(h\)-set. Their exclusion of perfect cooling codes in the nontrivial range yields at most \(2^h-1\) codesets, rather than a multiplicative loss tending to infinity. Their near-capacity constructions in other parameter ranges do not supply a constant-loss construction when \(h\) is about \(\log_2 n\).

[Cherkashin's nonuniform Property B paper](https://arxiv.org/pdf/2303.03803) explains the diverging lower bound of order \(\log r\) for the weight \(\sum_E2^{-|E|}\) of a non-two-colourable hypergraph of minimum edge size \(r\). That is a different weighting from the fixed-size-cube weighting needed here. No transfer identifying the two weight budgets was proved.

The earlier [Hexagon relevant-variable paper](https://hexagonmath.org/abs/2610.00694v3) assumes bounded real polynomial degree. The colouring property in 624 gives no such global degree bound. Restricting a colour indicator to an \(h\)-cube gives degree at most \(h\), but then its number of relevant coordinates is already at most \(h\); the reported bound of order \(2^h\) supplies no useful restriction. This previously rejected route was not counted as progress.

### Inferences

**Exact covering-design duality.** A uniform \(r\)-family hitting every \(h\)-subset of \([n]\) corresponds, by taking complements, to a covering of every \((n-h)\)-set by \((n-r)\)-sets. Thus its minimum size is

\[
C(n,n-r,n-h).
\]

Hexagon's \(C(13,7,4)=30\) corresponds to uniform rank \(r=6\) and \(h=9\). This is a valid finite restriction, not a bound for all ranks and all growing \(h\). No justified iteration or tensorization from that finite bound to the asymptotic assertion was found.

**Why the ordinary Property B normalization fails.** Restrict a nonempty colour family to a \(2h\)-set \(Z\). It is non-two-colourable: one part of every bipartition has size at least \(h\), and so contains a member. However the sum of ordinary Bernoulli weights over all available subsets is bounded by

\[
\sum_{A\subseteq Z}2^{-|A|}=(3/2)^{2h}=(9/4)^h.
\]

Even a logarithmic lower bound for each colour at this normalization leaves a budget exponentially larger than \(2^h\). In contrast, the correct fixed-size weight is

\[
w_h(A)=\frac{\binom{2h-|A|}{h-|A|}}{\binom{2h}{h}}
\quad(|A|\le h),
\]

the probability that a uniformly random \(h\)-subset of \(Z\) contains \(A\). Double counting gives

\[
\sum_{\substack{A\subseteq Z\\|A|\le h}}w_h(A)=2^h.
\]

A single covering family can have total weight exactly one: take every \(h\)-subset. Its minimum rank is \(h\), so no growing lower bound in the minimum rank can hold for **each** family at the needed normalization. An improvement must exploit the packing of many different colours. Citing ordinary nonuniform Property B does not establish it.

**Next exact mathematical action.** Seek a family of valid cross-colour inequalities for the binary packing program above that excludes its explicit fractional solution for \(n\ge\varepsilon2^h\), uniformly for each fixed \(\varepsilon>0\). A useful inequality must use integral membership, actual incidence-vector dependence, or overlapping minimal-witness constraints of different colours; it must also handle mixed ranks. A bound for a single fixed \((n,h,r)\), or a constant improvement in its covering density, is insufficient unless accompanied by a proved uniform amplification argument.

### Gaps

There is no such cross-colour inequality proved here, no verified amplification of the Hexagon finite covering certificate, and no construction contradicting the target. A proposed global rainbow-antichain principle remains unproved and is not used. The exact packing bottleneck and the local rank lemma are the completed outputs of this round. No search process is left running.
