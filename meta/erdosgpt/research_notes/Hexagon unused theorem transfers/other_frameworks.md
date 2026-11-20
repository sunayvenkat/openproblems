# Erdős120 through Hexagon's finite-tree avoidance framework

## 1. Is the full listed target still eligible, and what does the Hexagon theorem prove?

### Takeaway

No complete listed problem was resolved. Erdős120 remains live and open; the genuinely different connection examined here is Hexagon's finite-tree construction for affine avoidance, rather than a matrix or Sidon construction. The source theorem does not cover arbitrary infinite sets. [Live target, checked 15 November 2026](https://conjectures.io/problems/erdos120-erdos-120); [Hexagon2610.00176v1](https://hexagonmath.org/pdf/2610.00176v1).

### Cited Findings

- The pinned problem asks whether, for **every** infinite real set (A), there exists measurable (E) with positive Lebesgue measure such that (b+sA\not\subseteq E) for **every** (b\in\mathbb R), (s\in\mathbb R\setminus\{0\}). The definition does not exempt small scales or almost-every scale. The live page reports no complete proof/refutation; the pinned source marks the main statement `research open`. [Live target](https://conjectures.io/problems/erdos120-erdos-120); [exact pinned definition, lines32–40](https://raw.githubusercontent.com/google-deepmind/formal-conjectures/7d1a8c9912747679d0093f6d1216420c33ee5ffa/FormalConjectures/ErdosProblems/120.lean).
- Actual framework: *Superexponentially decaying sequences in the Erdős similarity problem*, Hexagon2610.00176v1, Theorem1. For a bounded union of configurations \(\{c_j,c_j+b_{j,1},\ldots,c_j+b_{j,m_j}\}\), where offsets decrease positively and adjacent logarithmic gaps are at least \(\varepsilon_j\in(0,1]\), put
  \[
  \ell_j=\log(e/\varepsilon_j),\qquad B_j=m_j/\ell_j,
  \qquad L_j=\log(b_{j,1}/b_{j,m_j}).
  \]
  Its sufficient conditions are \(B_j\to\infty\) and \(L_j=o(m_j\log\log B_j)\). Its conclusion is compact affine avoidance inside \([0,1]\) with measure exceeding \(1-\eta\), for every \(\eta>0\). This is a source theorem claim, not an independently certified resolution of120. [Theorem1](https://hexagonmath.org/pdf/2610.00176v1).

### Inferences

The full source was read, including the repair and dilation argument. The dyadic passage really handles all nonzero scales: if a periodic (H_k) hits every normalized copy with (t\in[1,2]), then
\[
C=\bigcup_{k\in\mathbb Z}\bigl(2^kH_k\cup(-2^kH_k)\bigr)
\]
hits every (b+sA). Indeed write (s=2^kt) for positive (s), divide the copy by (2^k), and use reflection for negative (s). If the density of (H_k) is at most (2p_k), periodicity bounds its dilated contribution in \([0,1]\) by (2p_k\max(1,2^k)). Choosing \(4\sum_kp_k\max(1,2^k)<\eta\) leaves room for a compact complement. Thus arbitrarily small scales are not the gap in this framework. This paragraph spells out the source's Section6 reduction independently. [Section6](https://hexagonmath.org/pdf/2610.00176v1).

An exact barrier to applying Theorem1 by mere subselection or re-anchoring can be proved for
\[
A_* =\{0\}\cup\{a_n:n\ge0\},\qquad a_n=2^{-2^n}.
\]
Consider a one-sided configuration with (m\ge2\) other points and anchor in \(\overline{A_*}=A_*\).

If its points lie **above** the anchor, write their original indices \(n_1<\cdots<n_m\). At anchor0 its logarithmic span is exactly \((2^{n_m}-2^{n_1})\log2\). At anchor \(c=a_t<a_{n_m}\), the largest offset is at least \(a_{n_1}/2\) and the smallest at most \(a_{n_m}\), since \(c\le a_{n_m}^2\) and \(a_{n_1}\le1/2\). In either case,
\[
L\ge (2^{m-1}-2)\log2.
\]
As \(B\le m\), this excludes the required small-span condition whenever \(B\to\infty\).

If its points lie **below** \(c=a_t\), reflect, obtaining offsets \(c-a_n\) and possibly \(c\) itself. Every offset is at least \(c/2\). The largest two differ by at most \(a_{t+m-1}\): among (m\) selected points below (c\), the second-smallest original value has index at least (t+m-1\), counting0 as the smallest when present. Consequently
\[
\min\log(b_i/b_{i+1})\le\frac{2a_{t+m-1}}c,
\quad
\ell\ge1+(2^{m-1}-2)\log2,
\quad B\to0.
\]
Translations and a common nonzero scaling do not alter these quantities. Therefore no sequence of one-sided configurations contained in \(\overline{A_*}\) can satisfy Theorem1. This is a direct theorem-framework obstruction, **not** a universality theorem for (A_*\). The proof above is the source for this new deduction; no novelty claim is made.

### Gaps

The source's positive conclusions remain restricted by their hypotheses. A full120 proof would need a genuinely different treatment of configurations such as (A_*\), not a normalization, a further subsequence, or an appeal to closedness. None was obtained.

## 2. Can a prefix-only repair remove the large-gap entropy cost?

### Takeaway

A precise prefix-only proposal fails sharply. More strongly, one real scale parameter can implement the entire adverse upper-triangular array of later sparse-window outputs for a late finite block of (A_*\), outside an explicitly bounded exceptional set of centers. These are method barriers, not the requested full solution.

### Cited Findings

At a source stopping vertex, an outgoing edge with (r\) tests is called good when its logarithmic start-to-last-descendant span is at most (pMr/8\). Conditional failure is bounded by \(e^{-pMr/4}\); the scale-address union bound pays an exponential in that span. Thus replacing only the global minimum-gap prefactor does not remove the principal entropy cost. [Sections4–5](https://hexagonmath.org/pdf/2610.00176v1).

The statements and proofs below are self-contained deductions of this round. [Exact finite controls](prefix_scale_checks.json); [control implementation](check_prefix_scale.py). They do not depend on accepting the Hexagon proof.

### Inferences

**Prefix lemma, with sharp constant.** Let (\Omega=\{0,\ldots,q-1\}^m\), with uniform measure, (q\ge2\), and let (B\subseteq\Omega\) have measure \(\beta\). Fix a permutation \(\tau_i\) of the alphabet for each coordinate. Call (x\notin B\) robustly caught at (i\) if
\[
\{(x_1,\ldots,x_{i-1},\tau_i(x_i),y_{i+1},\ldots,y_m):y_j\in[q]\}\subseteq B.
\]
Then the measure of robustly caught points outside (B\) is at most \(\beta\). Consequently, if (B\) together with its robustly caught outside points must cover all but an exceptional set of measure \(\eta\), then
\[
\boxed{\beta\ge(1-\eta)/2.}
\]

*Proof.* Decompose the full prefix cylinders contained in (B\) into maximal ones. They are pairwise disjoint and their total measure is at most \(\beta\) (in a finite product they in fact partition (B\)). For a robustly caught (x\notin B\), its target prefix cylinder at depth (i\) cannot have a full ancestor of depth less than (i\), because that ancestor would also contain (x\). The target cylinder is therefore maximal. Charge (x\) to its unique predecessor cylinder, obtained by replacing its last digit with \(\tau_i^{-1}\). That predecessor has the same measure as the target. The union bound over maximal targets gives the claim. If \(\tau_i(t)=t+1\pmod q\) and (B\) is one prefix cylinder, its predecessor is disjoint from it and has equal measure, proving sharpness. In the binary first-coordinate example, (B=\{x_1=1\}\) catches its entire complement and has measure exactly1/2. ∎

**Guarded scale-encoding lemma.** Fix positive integers (m,L,H\). Set (q=2^L\), and choose (N\) so large that
\[
2^N>H+L+3.
\]
Use the consecutive index block (I=\{N,\ldots,N+m-1\}\), (k_i=2^i\), and digit windows
\[
W_i(x)=\lfloor2^{k_i}x\rfloor\pmod q.
\]
These observe the (L\) binary digits ending at position (k_i\). There is a set (G\subseteq[0,1)\) of centers with
\[
|G|\ge1-\eta_0,\qquad
\eta_0=m2^{-H}+\sum_{N\le j<i\le N+m-1}2^{1+k_j-k_i},
\]
such that, for every (x\in G\) and **every** independently prescribed array \((v_{ij}\in\mathbb Z/q\mathbb Z)_{i<j}\), a **single** real \(\lambda\in[1,1+2^{-H})\) satisfies
\[
W_j(x+\lambda a_i)=
\begin{cases}
W_j(x),&j<i,\\
W_i(x)+1\pmod q,&j=i,\\
v_{ij},&j>i.
\end{cases}
\]

*Proof, including carries.* Remove centers for which
\[
\{2^{k_i}x\}\ge1-2^{-H}
\quad\text{or}\quad
\{2^{k_j}x\}\ge1-2^{1+k_j-k_i}\quad(j<i).
\]
Their measure is at most \(\eta_0\). For every remaining center and every allowed \(\lambda\), the first exclusions make the own-window integer part increase by exactly1; the second prevent any integer-part change in every earlier window.

For (i<j\), put (D_{ij}=k_j-k_i\). The numbers (D_{ij}\) are pairwise distinct: the exact power of2 dividing (2^j-2^i\) recovers (i\), and then (j\). They are multiples of (2^N\), so distinct ones are separated by at least (2^N\). The bits of \(\lambda\) at positions
\[
D_{ij}-L+1,\ldots,D_{ij}+3
\]
determine \(\lambda2^{D_{ij}}\pmod q\) up to an interval of length1/8. All these bit blocks are disjoint and occur after the first (H\) fractional bits. Set those first (H\) bits to0, so \(\lambda\) is in the required scale interval.

For a fixed center, the condition
\[
\lfloor2^{k_j}x+u\rfloor\equiv v_{ij}\pmod q
\]
specifies an arc of length1 for (u\in\mathbb R/q\mathbb Z\). It contains a closed dyadic interval of length1/8 strictly inside the arc. Assign the indicated (L+3\) scale bits to select that interval. All later bits together perturb (u\) by less than1/8 and remain inside the selected cell; the three guard bits therefore handle the carries. Disjointness of the blocks permits every (v_{ij}\) to be prescribed simultaneously. Set all otherwise unused bits to0 to obtain one dyadic real \(\lambda\). ∎

**Consequence for sparse-window holes.** Let \(\mathcal B\subseteq(\mathbb Z/q\mathbb Z)^m\), with density \(\beta\), and let
\[
H_{\mathcal B}=\{x:(W_N(x),\ldots,W_{N+m-1}(x))\in\mathcal B\}.
\]
The disjoint digit windows make the word uniformly distributed for uniform (x\), so (H_{\mathcal B}\) has density \(\beta\). If \(2\beta+\eta_0<1\), some center is good, outside \(\mathcal B\), and outside its robust catchable set. For each own-coordinate increment, choose a later suffix escaping \(\mathcal B\); the scale-encoding lemma realizes all these suffixes together. Hence
\[
\bigl(x+\lambda\{0,a_N,\ldots,a_{N+m-1}\}\bigr)\cap H_{\mathcal B}=\varnothing.
\]
Complete hitting of this finite selected pattern thus requires \(\beta\ge(1-\eta_0)/2\). An (m\)-to-one small-density gain cannot survive arbitrary later-window perturbations in this model.

There is an optional, separately justified **tail** extension. Add to the exceptional-set bound
\[
\sum_{j=N}^{N+m-1}2^{1+k_j-k_{N+m}}.
\]
For every center outside these extra boundary events, all windows remain unchanged under every later shift \(\lambda a_n\), (n\ge N+m\), since \(0<\lambda a_n<2a_{N+m}\). The same construction then misses the full late tail \(\{0\}\cup\{a_n:n\ge N\}\). No earlier point (a_0,\ldots,a_{N-1}\) is controlled by this assertion.

Exact finite controls passed: all 65,536 hole sets for \(q=2,m=4\), all 512 for \(q=3,m=2\), and all 65,536 for \(q=4,m=2\); 120 independent guarded prescriptions at 12 dyadic centers with \(N=4,m=4,L=2,H=8\); all earlier, own, later, and first-unused-tail window identities. These validate the implementation on finite instances; the proofs above carry the general statements. The illustrative tail exception bound is approximately 0.015655518. [Results](prefix_scale_checks.json).

### Gaps

The scale lemma realizes the full later-**observed-window** adversary. It does not realize independently arbitrary digits in the intervening long gaps. A general measurable hole set may depend on those intervening digits and on correlations among them. The proof gives no hitting-density lower bound for arbitrary measurable holes, and no universality statement for (A_*\). Likewise, a copy of a late finite block or late tail is not a copy of the full original (A_*\).

## 3. What exact full-target bridge remains after this audit?

### Takeaway

The simple proposed bridge is disproved within its own finite model. No complete proof or counterexample to Erdős120 was obtained, and this work must not be reported as completing the user's goal.

### Cited Findings

The target quantifies over every infinite (A\) and all nonzero real scales. The selected Hexagon theorem is a sufficient finite-configuration criterion with explicit restrictions, rather than this universal statement. [Pinned problem](https://raw.githubusercontent.com/google-deepmind/formal-conjectures/7d1a8c9912747679d0093f6d1216420c33ee5ffa/FormalConjectures/ErdosProblems/120.lean); [Hexagon theorem](https://hexagonmath.org/pdf/2610.00176v1).

### Inferences

A precise sufficient bridge would be the following **unproved** quantitative lemma: for every decreasing positive sequence (a_n\to0\) and every (p>0\), there exist a finite set (F\subseteq\{0,a_0,a_1,\ldots\}\) and a measurable1-periodic (H\), of density less than (p\), meeting every (x+tF\), (x\in\mathbb R\), (t\in[1,2]\). The source supplies this only for its controlled configurations. Combined with the all-dilation argument in Question1 and closedness, this would solve the countable bounded core of120. Unbounded (A\) are avoided by a sufficiently small bounded interval; a bounded infinite (A\) has an accumulating sequence, whose translated/reflected closure is of the displayed form. These reductions explain exactly why the missing lemma is strong enough, without assuming it.

Merely replacing minimum-gap bounds by independent later-window robustness cannot prove that lemma: the sharp prefix bound and guarded encoding show a density barrier near1/2 for that proposal. A successful repair must exploit structure of **intervening digits**, constrain the correlated scale in another way, or use a construction beyond these sparse-window/prefix rules. The finite obstruction does not establish that such a repair is impossible.

### Gaps

- The general low-density normalized hitting lemma is unproved; there is no surviving concrete proof of it in this round.
- No arbitrary-measurable-set universality theorem, strict counterexample to120, or all-infinite-set avoidance construction was obtained.
- No novelty claim is attached to the two elementary finite-model lemmas. They are proved here as an audit of the proposed transfer.
- All computations are terminal. The only job was the exact finite control script, which exited0. There is no optimizer, external submission, pending reconstruction, or live process.
