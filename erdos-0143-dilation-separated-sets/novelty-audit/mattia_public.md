# Apicella public work comparison

## What does Apicella's accessible public work establish?

### Takeaway

The inspected public result is the rational, linear integer-dilation counterexample. The public main theorem has remained mathematically unchanged across the October 2, October 23 and October 26 manuscripts. The current public repository does not disclose the common-parameter or mixed-power extensions proposed in our draft.

### Cited Findings

- As checked on 14 November 2026, the repository's only public branch is main, at a3af68479376baaff4fa02cab8f40909f48ce772. The public history contains five commits dated October 2, October 23 and October 26. The head adds a missing verification audit; the preceding 3a9189c3e0c6a400e368948fc47ab2d449d1c1de commit adds a second analytic formalization and explicitly says the main theorem is identical to the preceding version. — [Branches](https://api.github.com/repos/mapice/erdos-143-candidate-disproof/branches), [commit history](https://api.github.com/repos/mapice/erdos-143-candidate-disproof/commits?per_page=100).
- The current main theorem is at source lines87–103: there exists a countably infinite rational A contained in [2,infinity), locally finite, with |ka-b|>=1 for distinct ordered pairs and every positive integer k, divergent reciprocal-logarithmic sum, prescribed twelfth-power upper error to the right of integer anchors, and nested finite prefixes with weight at least R/576. — [Current manuscript](https://github.com/mapice/erdos-143-candidate-disproof/blob/a3af68479376baaff4fa02cab8f40909f48ce772/paper/erdos143-candidate.tex#L87).
- The archived October2 main theorem, source lines94–110, has the same mathematical conclusions; the October23 theorem, lines107–123, does as well. None of these three full source files contains the strings translation, Baire, irrational or transcendence (case-insensitive stems were checked). String absence is only a search aid; the theorem statements themselves were also read. — [October2 manuscript](https://github.com/mapice/erdos-143-candidate-disproof/blob/a3af68479376baaff4fa02cab8f40909f48ce772/paper/original-2026-10-02/erdos143-candidate.tex#L94), [October23 manuscript](https://github.com/mapice/erdos-143-candidate-disproof/blob/a3af68479376baaff4fa02cab8f40909f48ce772/paper/submitted-2026-10-23/erdos143-candidate.tex#L107).
- The real-domain Lean conclusion explicitly retains rationality and linear integer-dilation separation, ENNReal sum equal to top, and real-valued nonsummability. It does not state common irrational translates or powers. The strengthened rational conclusion adds local finiteness and tiny positive displacement. The manuscript supplement adds one common nested-prefix witness, not a different separation condition. — [RealConclusion.lean, lines55ff](https://github.com/mapice/erdos-143-candidate-disproof/blob/a3af68479376baaff4fa02cab8f40909f48ce772/Erdos143/RealConclusion.lean#L55), [Definitions.lean](https://github.com/mapice/erdos-143-candidate-disproof/blob/a3af68479376baaff4fa02cab8f40909f48ce772/Erdos143/Definitions.lean), [ManuscriptAudit.lean](https://github.com/mapice/erdos-143-candidate-disproof/blob/a3af68479376baaff4fa02cab8f40909f48ce772/submission/blms-2026-10-23/ManuscriptAudit.lean#L58).
- The stored construction data already allow rational points represented using a private prime, nonprivate numerator and denominator. Thus merely switching notation to flexible rational stored points is not new. The original round preserves all old stored points and has fixed linear separation and gain1/576. — [ConstructionState.lean](https://github.com/mapice/erdos-143-candidate-disproof/blob/a3af68479376baaff4fa02cab8f40909f48ce772/Erdos143/ConstructionState.lean), [RoundExtension.lean, line60](https://github.com/mapice/erdos-143-candidate-disproof/blob/a3af68479376baaff4fa02cab8f40909f48ce772/Erdos143/RoundExtension.lean#L60).
- Public construction documentation explains private-prime budgets, product-grid resets, residue exclusions and virtual roots. The word root in RootResidues refers to the common rational generator of a block, not polynomial-power relations. Its signatures are linear. The six later logarithmic modules prove the same PeriodicPrimitiveSelection interface and do not change the construction. — [Construction correspondence](https://github.com/mapice/erdos-143-candidate-disproof/blob/a3af68479376baaff4fa02cab8f40909f48ce772/docs/Construction-correspondence.md), [RootResidues.lean](https://github.com/mapice/erdos-143-candidate-disproof/blob/a3af68479376baaff4fa02cab8f40909f48ce772/Erdos143/RootResidues.lean), [October26 correspondence](https://github.com/mapice/erdos-143-candidate-disproof/blob/a3af68479376baaff4fa02cab8f40909f48ce772/docs/Logarithmic-correspondence-2026-10-26.md).
- A further primary source, Apicella's October3 author-blog article updated to version1.1, reproduces the rational theorem and revised proof. Its introductory retrospective describes earlier experiments and the two-prime breakthrough. It does not state the proposed affine-coset, Baire-category or mixed-power conclusions. The full 506-line article and its linked formalization summary were inspected; searches for probabilistic, irrational, Baire and translation stems found none. — [Author's article](https://mattiaapicella.com/blog/erdos-143-un-controesempio/).
- The issues and release collections were empty on this check. A repository tree inventory shows the manuscript versions, original proof, analytic revision, verification archives and documentation, with no separately named extension paper. This inventory is not a fresh read of every archived ZIP member. — [Issues](https://api.github.com/repos/mapice/erdos-143-candidate-disproof/issues?state=all&per_page=100), [releases](https://api.github.com/repos/mapice/erdos-143-candidate-disproof/releases), [public tree](https://api.github.com/repos/mapice/erdos-143-candidate-disproof/git/trees/main?recursive=1).

### Inferences

- The mixed-power and generic common-translate statements are absent from the inspected main theorem, strengthened formal conclusion, public manuscript supplement and author exposition. The public source comparison supports classifying them as additional mathematical claims rather than another transcription of Apicella's stated rational theorem.
- The existing flexible stored-point representation, private-prime arithmetic, grid resets, small auxiliary-prime perturbations, density union bounds and nested finite unions remain Apicella's methods and should be credited.
- No evidence here establishes what Apicella may have proved privately.

### Gaps

- This was not a fresh compilation of Apicella's Lean project and not a fresh audit of every source file in each historical verification ZIP. The no-extension finding is based on the statements, relevant construction files, complete manuscript versions, public documentation, author article and repository history.
- The tags REST endpoint was rejected by the connector; the inspected branches/history and tree nevertheless identify the current public source. No separate tag claims are made.
- The README explicitly acknowledges undisclosed probabilistic extensions. Their scope remains unknown. — [README, lines154ff](https://github.com/mapice/erdos-143-candidate-disproof/blob/a3af68479376baaff4fa02cab8f40909f48ce772/README.md#L154).

## Which additions are substantive, and which are routine consequences?

### Takeaway

Two parts are substantive candidates: the bounded-denominator rational mixed-power tail separation, and the generic one-parameter rational-coset construction. Several attractive ancillary conclusions are routine and should not be counted independently as research novelty.

### Cited Findings

The proposed claims and supporting lemmas are in the local full draft: [our proof](<C:/Users/sunay/OneDrive/Documents/ChatGPT/ErdosGPT/erdos143-common-translate-powers.tex>), checked SHA256 3abb9a9c6397a6f8b9654a5bd1d8ab7ad5a332d4c0de2376137c74ec88970a46. Its attribution and earlier review are recorded in [our review](<C:/Users/sunay/OneDrive/Documents/ChatGPT/ErdosGPT/erdos143-common-translate-review.txt>). Comparison baseline: [Apicella's theorem and construction](https://github.com/mapice/erdos-143-candidate-disproof/blob/a3af68479376baaff4fa02cab8f40909f48ce772/paper/erdos143-candidate.tex).

| Proposed feature | Assessment against Apicella's public result |
|---|---|
| Divergent reciprocal-log weight under linear integer-dilation separation | Already Apicella's central result; no novelty credit. |
| Countability, infinitude, local finiteness | Already explicit, or immediate from separation and divergence; no novelty credit. |
| Strict >1 in place of >=1 | Routine global scaling by2 gives strict separation and preserves divergence; no novelty credit by itself. |
| Arbitrary positive error epsilon at construction-selected integer anchors | Routine refinement: his auxiliary prime is chosen last and can make each finite block's displacements arbitrarily small. The fixed twelfth-power error is convenient, not structural. This is an extension of wording, not a credible main research contribution. |
| Transcendental elements alone | Routine: scale his nonzero rational set by a positive transcendental constant. Separation is strengthened, and reciprocal-log divergence is preserved by a constant comparison for sufficiently large points. |
| Field generated by A having transcendence degree1 alone | Also routine under that transcendental scaling: one nonzero rational point recovers the scalar. No separate novelty credit. |
| Every distinct-point ratio irrational | A consequence of a nonrational common rational coset. Unlike transcendental elements alone, global scaling does not give this, because it preserves all ratios. |
| A contained in theta+Q, generic transcendental theta, with divergent weight and separation | Additional substantive conclusion not stated in the inspected public sources. The proof needs common-parameter arithmetic preparation and the dense interval tree; ordinary independent perturbations would not preserve rational differences. |
| Every d,H admits a finite removal with all |(m/n)a^r-b^s|>H, unrestricted m and 1<=n,r,s<=d | Additional quantitative conclusion absent from the public linear theorem. This requires support antichains, roughness against bounded coefficients and prime-power root counts in the proposed proof. Merely avoiding exact algebraic equalities does not supply these uniform quantitative gaps. |
| Rational differences and Q(A)=Q(theta) once A is contained in theta+Q | Immediate field/algebra consequences, correctly useful to describe the result, but not separate new theorems. |
| Fixed-translation nowhere-density obstruction | A separate elementary lemma in the draft. It usefully rules out the simplest fixed-translate reduction. Its elementary nature prevents treating absence of a matching statement in the searched sources as strong evidence of independent research novelty. |

### Inferences

- The strict-separation scaling claim follows because w(2a)/w(a)=log(a)/(2log(2a)) is bounded below by a positive constant on a>=2.
- If c>1 is transcendental and B is Apicella's rational example, every nonzero cb is transcendental and Q(cB)=Q(c). The weight ratio is log(b)/(c log(cb)), again eventually bounded below. This proves the ancillary transcendence and field-degree conclusions are independently routine even without the new coset construction.
- For a_i=theta+q_i with distinct rational q_i, a rational ratio rho would force (1-rho)theta=rho q_j-q_i; rho=1 contradicts distinctness, and rho!=1 would make theta rational. Rational differences and the generated-field equality then follow immediately.
- A global scalar does not remove a bounded rational coefficient when exponents agree: |(m/n)(ca)^r-(cb)^r|=c^r |(m/n)a^r-b^r|. Exact coefficient collisions remain exact. The new rough-label step addresses a genuine obstruction of this kind, rather than changing notation.
- For a fixed unbounded set B, fix b0 in B and choose b large. In every admissible open interval of theta, some positive integer j makes theta=(b-b0)/j-b0 fall in the interval, giving (j+1)(theta+b0)=theta+b. Thus the draft's nowhere-density proof is valid as an elementary argument. It rules out obtaining the generic family by translating one fixed example, or a countable fixed list.

### Gaps

- These are novelty/dependency comparisons, not a fresh complete mathematical correctness review of every analytic estimate in our proof.
- Standard root-counting, squarefree support antichains, inclusion-exclusion, weak/strong approximation ideas and Baire category are existing mathematical tools. Novelty would lie in the resulting theorem and their combined application, not ownership of those techniques.
- Absence from Apicella's public source does not show absence from the whole mathematical literature; the broader-literature researcher must assess that separately.

## Does this comparison pass the novelty gate for Lean formalization?

### Takeaway

It passes a qualified non-restatement test against the inspected public work of Apicella: the combined generic common-coset and rational-power theorem is an additional full proposed result. This evidence does not certify absolute research priority, and the original conjectures.io nonsummability target was already addressed by Apicella.

### Cited Findings

- Apicella's public theorem and real-domain formal result already provide exactly the old kind of counterexample, with no powers or common irrational translates. — [Public theorem](https://github.com/mapice/erdos-143-candidate-disproof/blob/a3af68479376baaff4fa02cab8f40909f48ce772/paper/erdos143-candidate.tex#L87), [formal conclusion](https://github.com/mapice/erdos-143-candidate-disproof/blob/a3af68479376baaff4fa02cab8f40909f48ce772/Erdos143/RealConclusion.lean#L55).
- His README explicitly says exploratory alternatives and later probabilistic extensions are not included. It also says that no open-source license has been selected and requests contacting the author about reuse. The repository metadata returns license:null. — [README](https://github.com/mapice/erdos-143-candidate-disproof/blob/a3af68479376baaff4fa02cab8f40909f48ce772/README.md#L154), [repository metadata](https://api.github.com/repos/mapice/erdos-143-candidate-disproof).
- The user has no access to the unpublished notes and requested independent continuation. This is a task constraint, not evidence about their mathematical contents.
- The local proposed theorem contains additional common-coset and rational-power assertions beyond its original-separation/nonsummability projection. — [Our full theorem](<C:/Users/sunay/OneDrive/Documents/ChatGPT/ErdosGPT/erdos143-common-translate-powers.tex>).

### Inferences

- Recommended gate language: “No matching additional theorem was found in the inspected public work; the combined extension is not a restatement of that public theorem. Proceeding with an independent formalization is reasonable, with priority explicitly unconfirmed.”
- Do not claim that our work newly resolves the original Erdős143(ii) assertion. It would supply a strengthened counterexample construction.
- Formalizing only a bridge to conjectures.io's original nonsummability target would not verify the new theorem. A correct deliverable needs a separate precise Lean statement and proof of the common-coset/power extension, followed by its projection to the catalog's exact counterexample type.
- Importing Apicella's existing conclusion would merely reverify the old counterexample, irrespective of file naming. It cannot stand in for formalizing the added assertions.
- Inspecting and citing public mathematical claims does not grant an open-source license to vendor his Lean files. An independent implementation should cite the prior mathematical construction without silently importing substantial unlicensed source.

### Gaps

- No finite public-source review can ensure that an unavailable unpublished theorem does not overlap. The report must not turn this unknown into either overlap or non-overlap.
- The author’s site links downloadable manuscript and Lean archives. Their explanatory content is the same revised rational result described above, but no fresh binary archive download/exhaustive ZIP audit was undertaken.
- No external contact, submission, repository mutation or Lean compilation was performed by this researcher.

