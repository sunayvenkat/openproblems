# Broader literature novelty check

## Do Haight or the logarithmic density theorem already imply or contradict the extension?

### Takeaway

The located central prior results do not supply the joint existence theorem in the draft. They impose sparsity on separated real sets; the draft's divergent reciprocal-logarithmic weight can coexist with that sparsity. This is a logical comparison, not a proof of research priority.

### Cited Findings

- Koukoulopoulos, Lamzouri and Lichtman distinguish divergent reciprocal-logarithmic weight, their condition (1.2), from positive upper logarithmic density, condition (1.3). Their Theorem 1 establishes the dilation-approximation conclusion under (1.3). The arXiv record was submitted 13 February 2025; the accessed HTML displays a manuscript date of 24 August 2026. — [Primary paper, introduction and Theorem 1](https://arxiv.org/html/2502.09539v1); [arXiv record](https://arxiv.org/abs/2502.09539)
- That introduction attributes to Haight the all-irrational-ratio case and the stronger conclusion that a separated set in that case has natural density zero. Its Section 1.2 calls all-irrational-ratio sets the random extreme of its structural analysis. — [Primary paper, equations (1.4), (1.9) and Section 1.2](https://arxiv.org/html/2502.09539v1)
- Haight's publisher identifies the article as J. Haight, “On multiples of certain real sequences,” Acta Arithmetica 49 (1988), 303–306, DOI 10.4064/aa-49-3-303-306, and advertises a free CC-BY download. A secondary bibliographic notice gives 1987 instead; the publisher's 1988 date agrees with the mathematical papers citing it. — [Publisher record](https://www.impan.pl/en/publishing-house/journals-and-series/acta-arithmetica/all/49/33/105613/on-multiples-of-certain-real-sequences); [Bibliographic notice with different year](https://geodesic.mathdoc.fr/articles/10.4064/aa-49-3-303-306/)
- Erdős already recorded an unpublished Haight density-zero theorem for rationally independent real elements in his 1977 survey. Thus “irrational elements behave differently from integer primitive sets” is a longstanding theme, not a new research observation here. — [Erdős, Problems and results on combinatorial number theory III, printed page 68](https://www.renyi.hu/~p_erdos/1977-27.pdf)

### Inferences

- Natural density zero and zero upper logarithmic density do not entail convergence of the reciprocal-logarithmic series. Therefore these located density theorems do not refute the draft.
- The draft does not improve the cited upper-density theorem: it constructs a set on the zero-density side while adding a lower bound on a different weighted sum.
- Conversely, a necessary sparsity theorem is not an existence theorem for a divergent-weight example. Neither the cited theorem nor its irrational-ratio specialization is a restatement of the draft's joint existence assertion.
- The distinction must be explicit in any paper or formalization; describing the draft as contradicting Koukoulopoulos–Lamzouri–Lichtman would be incorrect.

### Gaps

- I could not fully inspect Haight's four-page proof. The publisher's actual download link returned HTTP403. A Dartmouth-hosted PDF ending with the beginning of Haight's article had no extractable lines and did not furnish a usable full proof in this tool. The precise theorem comparison above relies on the detailed attribution in the later primary research paper, not a claimed full audit of Haight's original.
- These observations establish compatibility and distinguish statements. They cannot establish that no stronger unpublished or obscure result exists.

## Do nearby affine-copy or generic-set theorems make the result a routine restatement?

### Takeaway

The closest located affine-copy theorems concern different objects and hypotheses. Classical category/free-set arguments explain the topological pattern of the draft, but do not by themselves supply the necessary weighted arithmetic extension.

### Cited Findings

- Gao, Mooroogen and Yip, “On an Erdős similarity problem in the large,” arXiv2311.06727v3, revised 18 March 2025, construct large real sets avoiding all affine copies of specified sequences. Their Theorems 1.3 and 1.5 give criteria involving exceptional-set packing dimension or positive upper Banach density of integer parts. — [Primary paper, Theorems 1.3 and 1.5](https://arxiv.org/html/2311.06727v3)
- Their Theorem 1.7 states that for a sequence whose integer parts have positive upper Banach density, the real parameters avoiding an assigned interval modulo one at every index form a countable set. It generalizes results of Amice, Kahane and Haight. — [Primary paper, Theorem 1.7](https://arxiv.org/html/2311.06727v3)
- Mycielski's classical theorem produces a perfect independent set for a countable family of meager relations on a perfect Polish space. This generic avoidance mechanism was already classical by 1964. — [Kubiš, presentation of Mycielski's theorem, slide 4](https://users.math.cas.cz/~kubis/gadki/KubisW--InnsbruckAnalysis2015.pdf); [Doležal and Kubiš research paper, quoted Mycielski theorem](https://d-nb.info/1108379869/34)
- The search also returned “Weighted dilation graphs, smooth shifted primes and totient fibers.” Its actual Theorems 1.1 and 1.2 concern totient multiplicities and smooth predecessors of primes, despite the shared “dilation” vocabulary. — [Accessible manuscript reproduction, introduction](https://wcook04.github.io/plectis-atlas/papers/Weighted-Dilation-Graphs-Smooth-Shifted-Primes-and-Totient-Fibers-September-24-2026.html)
- The proposed theorem and its finite-extension mechanism are explicitly stated in the local manuscript being evaluated. — [Local proof](<C:/Users/sunay/OneDrive/Documents/ChatGPT/ErdosGPT/erdos143-common-translate-powers.tex>)

### Inferences

- The affine-copy problem asks for a large ambient set avoiding translated and scaled copies of a fixed sequence. Our problem asks for a countable sequence with a divergent weighted sum and internal exclusions between pairs of its own points. The quantifiers and the constructed objects differ.
- The draft's growing tail separation includes growing ordinary pairwise gaps (take m=n=r=s=1). Consequently the integer parts of its increasing enumeration have upper Banach density zero. The positive-upper-Banach-density hypothesis of Gao–Mooroogen–Yip therefore supplies no automatic route to the draft's theorem.
- Mycielski's theorem cannot be applied directly to the desired quantitative exclusion: even the bad relation |a-b|<=1 contains an open strip in the real plane, hence is not meager. It can generically avoid exact algebraic equalities, but that does not yield divergent reciprocal-log mass together with uniform positive gaps.
- A countable dense interval tree, removal of algebraic parameters, preservation of open finite conditions, and the resulting dense G_delta conclusion are standard category techniques. They should not be advertised as new theorems of topology.
- The nonroutine bridge in this draft is instead the claim that, inside every allowed parameter interval, one can prepare all coordinates using one common rational shift and then add a uniformly weighted finite block under every required power/coefficient exclusion. The searched generic-set theorems do not provide that bridge.

### Gaps

- No general existing theorem was located whose hypotheses transparently specialize to this entire quantitative weighted extension.
- “No matching theorem located” is a bounded search outcome. It is not logically equivalent to worldwide absence.
- I did not independently certify the correctness of the draft; a separate proof audit is required.

## What novelty verdict is justified, and what must a Lean proof preserve?

### Takeaway

The joint common-coset and rational-power theorem provisionally passes this broader-literature check: no located primary theorem implies it by a routine specialization, and no located result contradicts it. Absolute research priority remains unresolved. Individual elementary corollaries and standard proof ingredients must not be counted as independent breakthroughs.

### Cited Findings

- The actual draft simultaneously claims a dense G_delta family of transcendental parameters theta, a divergent-weight separated set A_theta inside theta+Q, arbitrary prescribed integer-approximation errors at construction-selected anchors, and growing mixed-power gaps for all numerator multipliers with bounded denominator and exponent ranges. — [Local theorem](<C:/Users/sunay/OneDrive/Documents/ChatGPT/ErdosGPT/erdos143-common-translate-powers.tex>)
- The public catalog's original part(ii) type only asserts summability for all well-separated real sets. It does not encode the extra parameter family or power exclusions. The problem page permits a counterexample as well as a proof. — [Conjectures.io target and original Lean type](https://conjectures.io/problems/erdos143-erdos-143-parts-ii)
- The independent current repository comparison with Mattia Apicella is assigned to another researcher. The source at issue is his published rational counterexample manuscript, not the earlier density papers. — [Pinned public manuscript](https://github.com/mapice/erdos-143-candidate-disproof/blob/3a9189c3e0c6a400e368948fc47ab2d449d1c1de/paper/erdos143-candidate.tex)

### Inferences

- From A_theta subset theta+Q and theta transcendental, pointwise transcendence, irrational distinct-point ratios, rational differences, and Q(A_theta)=Q(theta) follow by elementary algebra. Their novelty derives from obtaining the structured divergent example, not from these implications themselves.
- Replacing a fixed inverse-power integer-error bound by an arbitrary positive error at selected anchors is a routine “choose the auxiliary denominator larger” refinement. It should not carry the novelty claim.
- The fixed-translate obstruction is a useful check that a generic family cannot come from countably many fixed rational examples. Its proof is elementary; its presence alone would not justify calling the whole project a research breakthrough.
- A fair claim, if the proof is correct, is: “a new quantitative extension of the disclosed rational construction, combining a common rational translate with growing rational-power exclusions.” A stronger claim of first publication anywhere is not established.
- A Lean proof of the catalog refutation alone would verify the already-known base assertion. To verify the purported new contribution, the formal development must include a statement carrying the common-coset/generic-parameter and rational-power additions, then derive the catalog counterexample as a corollary.
- Provisional pass means “the explicit joint theorem survived comparison with the located relevant prior art,” not “unknown work has been proven nonexistent.” It is reasonable to start formalization with that qualification; it is not reasonable to certify absolute novelty.

### Gaps

- Search was bounded to the accessible central bibliography and focused queries as of 14 November 2026. Query families included Haight's exact title; integer-dilation approximation with powers, Baire category and rational translates; Erdős143 with cosets, transcendence and algebraic independence; reciprocal-logarithmic counterexamples and irrational ratios; generic independent-set theorems; and power-primitive sequences.
- Keyword queries produced many irrelevant matrix-dilation, wavelet and elementary-geometry results, which were not treated as mathematical evidence.
- I found no primary common-coset/generic-parameter/rational-power theorem matching the joint draft. I did not inspect every historical primitive-set paper, every possible unpublished note or unindexed repository. Mattia's acknowledged unavailable probabilistic extensions cannot be ruled in or out.
- No external messages, author contact, public posting or source-code reuse occurred.

