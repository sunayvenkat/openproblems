# Proof dependency and formal target

## Is the complete proposed argument mathematically supported?

### Takeaway
I independently read all 576 lines of the common-translate/power manuscript, SHA256 `3abb9a9c6397a6f8b9654a5bd1d8ab7ad5a332d4c0de2376137c74ec88970a46`. I found no mathematical gap in the stated theorem or its interfaces. This is an internal paper-proof audit, not a Lean kernel check.

### Cited Findings
- The claimed result concerns every prescribed positive error function, a dense G_delta set of transcendental parameters, an adaptive rational intercept set, and finite-removal rational-power separation for all numerators and bounded denominators/exponents. The integer anchors are existential, not prescribed. — [Main theorem](<C:/Users/sunay/OneDrive/Documents/ChatGPT/ErdosGPT/erdos143-common-translate-powers.tex:29>)
- Squarefree selection assumes the periodic label set is coprime to one of its periods. That hypothesis is used in the conditional CRT square-divisibility count; it is supplied explicitly for the extension's label set. — [Selection](<C:/Users/sunay/OneDrive/Documents/ChatGPT/ErdosGPT/erdos143-common-translate-powers.tex:63>); [finite extension](<C:/Users/sunay/OneDrive/Documents/ChatGPT/ErdosGPT/erdos143-common-translate-powers.tex:296>)
- Preparation fixes all rational intercepts and changes only their shared rational center. Its denominator contains every small nonprivate prime with exponent exceeding the old negative valuation. Private shifts have valuation at least two; own and foreign private valuations are thereby preserved. — [Preparation lemma](<C:/Users/sunay/OneDrive/Documents/ChatGPT/ErdosGPT/erdos143-common-translate-powers.tex:177>)
- The dense-tree argument protects strict finite-state inequalities on closed intervals, rather than passing to strict inequalities solely through limits. Only finitely many positive multipliers are locally relevant, as proved by the openness lemma. — [Openness](<C:/Users/sunay/OneDrive/Documents/ChatGPT/ErdosGPT/erdos143-common-translate-powers.tex:248>); [dense tree](<C:/Users/sunay/OneDrive/Documents/ChatGPT/ErdosGPT/erdos143-common-translate-powers.tex:452>)

### Inferences
The following were checked directly against the manuscript, not inferred from earlier review records:
1. Selection: the weighted Omega first moment is at most 3(log log X)^2+O(log log X). For small primes not dividing the period, CRT gives relative density delta/p^2; primes dividing the period are absent. A fixed large-prime tail costs at most delta/8 of the leading logarithmic weight. The squarefree mass and the Omega cutoff leave enough weight among O((log log X)/delta) levels to force a level of weight >delta^2/1000. The constants and the floor in the cutoff are valid.
2. Preparation: at private primes, old valuations are exactly1 at the assigned prime and <=0 at all others, whereas the common shift has valuation>=2. At a nonprivate p<=Y, shift valuation -K_p strictly dominates every old coordinate. Reduced numerator quotients have no prime factor<=Y. Inclusion-exclusion yields allowed numerators in any signed real interval because phi(B_Y)/2^{omega(B_Y)} tends to infinity. Their heights are O_state,J(B_Y), hence sum of reciprocal quotient-prime divisors <=m*pi(Y)/Y+o(1). The elementary pi(Y)=o(Y) proof using a fixed primorial and finite Euler products is valid. This works for arbitrarily large finite states; no uniform bound on Y is required.
3. Integer geometry: squarefree common-Omega labels form a prime-support antichain. Primes>C cannot be absorbed by h<=C, so equality k(Dn)^r=h(Dn')^s forces n=n'. Ordinary primitivity would not suffice.
4. Residues: the coefficient of ell^s is a unit modulo (pq)^r. At most s roots modulo each prime lift uniquely because p,q>s, giving at most s^2 roots modulo (pq)^r. Summation over r,s,h<=C yields 3RC^5/D.
5. Extension: the old points at the start of the round are controlled by the common product grid; points born inside the round are controlled by their private-prime residue filters. These cover all current points. The old rational lattice gives a uniform all-multiplier margin before perturbing the new target. The opposite order follows from the large birth threshold. All private-prime invariants are maintained, including foreign private denominators.
6. Gain: delta>.75delta_C and J=floor(delta_C D/(16RC^5)) give gain >delta_C^3/(256000RC^5)>=1/(256000RC^8). The threshold on D makes the floor estimate valid.
7. Topology: a child can be constructed inside every parent open subinterval. Enumerating rational interval bases produces pairwise disjoint closed children with dense union of interiors. Each level union is open dense; removing the countable algebraic numbers preserves a dense G_delta. Every selected theta follows a coherent unique branch. Tags/caps with t_j^9<=j<(t_j+1)^9 preserve a harmonic lower bound on birth weight, and the birth windows retain at least a quarter of it.
8. The final tail division is correct: tags>dH and caps>=d imply |ma^r-nb^s|>dH, and division by n<=d gives the stated rational-dilation inequality.
9. Rational differences, irrational ratios, transcendence of each point and Q(A)=Q(theta) follow directly from the rational-coset structure and transcendental theta. They are not independent construction steps.

### Gaps
- I did not compile Lean, repeat finite arithmetic checks, or obtain external expert review.
- No historical-priority conclusion follows from a proof-validity audit. Literature and Mattia-source comparisons are assigned separately.
- The proof is nonconstructive and no effective bounds are supplied for its choices. Its theorem does not promise effectiveness.

## Is it merely an affine restatement of one rational counterexample?

### Takeaway
No. The manuscript's fixed-translation obstruction excludes that explanation, and in fact excludes arbitrary affine images of any one fixed rational counterexample from yielding the comeager parameter family. This is a precise non-restatement certificate, not a claim of logical independence or historical priority.

### Cited Findings
- The manuscript proves that for every fixed unbounded-above B, the parameters theta for which B+theta is positive and globally separated lie in a closed nowhere dense set. — [Fixed-translation theorem](<C:/Users/sunay/OneDrive/Documents/ChatGPT/ErdosGPT/erdos143-common-translate-powers.tex:542>)
- The common-parameter preparation is an additional lemma before the uniform power extension and dense tree; it does not follow by relabeling the statement of a rational example. — [Preparation](<C:/Users/sunay/OneDrive/Documents/ChatGPT/ErdosGPT/erdos143-common-translate-powers.tex:177>); [one-parameter interface](<C:/Users/sunay/OneDrive/Documents/ChatGPT/ErdosGPT/erdos143-common-translate-powers.tex:431>)

### Inferences
A sharpened elementary consequence of the fixed-translation obstruction is useful:
- Fix any A0 subset Q with at least two points. Suppose an affine image u*A0+v lies in theta+Q and is a candidate positive unbounded example. Choose distinct a,b in A0. Since u(a-b) is rational and a-b is a nonzero rational, u must be rational (and nonzero for an infinite image).
- Then v-theta is rational, by considering one point. Write q=v-theta in Q. Every such image has the form theta+(u*A0+q), with u,q in Q.
- There are only countably many pairs (u,q). Each unbounded-above fixed set u*A0+q has a nowhere dense good-parameter superset by the manuscript's theorem. Sets not unbounded above cannot produce the required positive unbounded separated infinite set by translation.
- Therefore the parameters supplied by all affine images of A0 lie in a meager set. They cannot cover a dense G_delta family. The same holds for a countable collection of fixed rational examples.
- Thus irrational scaling of one rational example does not solve the problem: it preserves its rational ratios and generally makes its differences irrational. Translation can make ratios irrational, but cannot give the generic family with separation.

Substantive additions, relative to a rational linear example, are the quantitative rational-power control and the common-parameter arithmetic preparation enabling the generic family. Much of the surrounding mathematics is standard: weighted first moments, squarefree sieving, prime-power root lifting, density of reduced fractions, Baire category, and nested protecting intervals. Novelty, if established by the literature review, is in the precise theorem and the needed synthesis, not invention of these general methods.

Routine corollaries/refinements should receive little or no novelty weight: arbitrary positive anchor errors via the auxiliary denominator; strict>1 instead of>=1; transcendence and field identities after obtaining a transcendental rational coset; removal of countably many algebraic parameters. The fixed-translation theorem is useful and complete, but elementary.

### Gaps
- Failure of countably many affine transforms does not exclude some more elaborate routine construction from an existing general theorem. The broader-literature audit must test that possibility.
- No assertion is made about unavailable unpublished probabilistic extensions.

## What must the Lean verification actually establish?

### Takeaway
The conjectures.io target asks only whether every well-separated set has a summable reciprocal-logarithmic family. Its negation is already the content of a rational counterexample. A Lean proof of only that negation would not certify any novel addition: the full extension must be stated and proved separately, and the site's target must then follow as a corollary from that extension.

### Cited Findings
- The current default page displays the universal type over all real sets, with source hash d67e6578eee8f3a70ba0d0b5c0035e56073ee6d2505bee0c99f768e41e21e73d and formalized task fc-v2-parts-ii-d3badd6ab63cd25eec477446-formalized. — [Default task page](https://conjectures.io/problems/erdos143-erdos-143-parts-ii)
- The pinned Formal Conjectures source defines WellSeparatedSet as A subset Ioi1, infinite, countable, and all ordered distinct x,y with every natural k>=1 satisfying 1<=abs(k*x-y). Its part(ii) conclusion is Summable over the subtype A. — [Pinned source](https://github.com/google-deepmind/formal-conjectures/blob/7d1a8c9912747679d0093f6d1216420c33ee5ffa/FormalConjectures/ErdosProblems/143.lean)
- The counterexample page and challenge explicitly use target type negation of fcTypeOfName% for Erdos143.erdos_143.parts.ii. The accessible web cache shows an obsolete task fc-v2-parts-ii-ad8dbe475c817e1cda95de3e-counterexample and commitment6299b12b11e68fb83f597d38f70ae279731c64be7bb2929d7123fe1fa4caf5d7. The source universal type hash d67e65... and generated negated target hash14eb34... are intentionally different; their difference alone is NOT a version mismatch. The changed task IDs/commitments are the cache warning. — [Cached counterexample page](https://conjectures.io/problems/erdos143-erdos-143-parts-ii?mode=counterexample); [Counterexample challenge](https://conjectures.io/problems/erdos143-erdos-143-parts-ii/challenge?mode=counterexample)
- The actual current bundle was subsequently verified directly through GitHub at commit ab3ecc93d19428ced0f14cdc467a6a075e3dd852, path versions/fc-v2-parts-ii-5a760eeda330ce6e8fab27e0-counterexample. Its Challenge proves the negated universal type; manifest source_type_hash is d67e6578eee8f3a70ba0d0b5c0035e56073ee6d2505bee0c99f768e41e21e73d and generated_target_type_hash is14eb34f1c55a61ae7e546b131e428afd2df88a35c489c8b817f8a686ae333b6a. — [Current Challenge](https://github.com/conjectures-io/conjectures-tasks/blob/ab3ecc93d19428ced0f14cdc467a6a075e3dd852/versions/fc-v2-parts-ii-5a760eeda330ce6e8fab27e0-counterexample/Challenge.lean); [Current manifest](https://github.com/conjectures-io/conjectures-tasks/blob/ab3ecc93d19428ced0f14cdc467a6a075e3dd852/versions/fc-v2-parts-ii-5a760eeda330ce6e8fab27e0-counterexample/manifest.json)
- That task-version file pins Lean leanprover/lean4:v4.35.0-rc2, Lean commit11acb17ec6b07a8f9e9173e6845197929540936b and mathlib065356127b1dc0016f66b7283ce0ce2c4055aa55. The manifest expressly forbids dependency on Erdos143.erdos_143.parts.ii and permits only propext, Quot.sound and Classical.choice. Source metadata records sorryAx in the original unproved declaration; importing the source is not evidence of a valid proof of either direction. — [Task environment](https://github.com/conjectures-io/conjectures-tasks/blob/ab3ecc93d19428ced0f14cdc467a6a075e3dd852/versions/fc-v2-parts-ii-5a760eeda330ce6e8fab27e0-counterexample/task-version.json); [Manifest](https://github.com/conjectures-io/conjectures-tasks/blob/ab3ecc93d19428ced0f14cdc467a6a075e3dd852/versions/fc-v2-parts-ii-5a760eeda330ce6e8fab27e0-counterexample/manifest.json); [Source metadata](https://github.com/conjectures-io/conjectures-tasks/blob/ab3ecc93d19428ced0f14cdc467a6a075e3dd852/versions/fc-v2-parts-ii-5a760eeda330ce6e8fab27e0-counterexample/source-metadata.json)
- The default formalized challenge proves the unnegated type, which our construction refutes; using that challenge without changing mode would be the wrong direction. — [Formalized challenge](https://conjectures.io/problems/erdos143-erdos-143-parts-ii/challenge?mode=formalized)

### Inferences
A faithful formalization requires:
1. A closed theorem for the full extension, including dense G_delta transcendental parameters, existence of a countably infinite set in theta+Q, strict original separation, nonsummability or explicitly infinite nonnegative weight, selected distinct integer anchors for arbitrary epsilon, and the exact finite-tail power/dilation quantifiers. The finite-tail theorem must quantify over all numerators, with only denominator and exponents bounded.
2. All arithmetic and analytic inputs must be proved in Lean or imported from trusted existing theorems, not assumed as new axioms. Stating sparse preparation or finite extension as hypotheses would be only a conditional formalization.
3. A clean implication from the new closed theorem to an A satisfying the pinned WellSeparatedSet and not Summable of the exact subtype function. Since all a>2, the terms are nonnegative; the manuscript's infinite finite-subsum weight can be converted to real nonsummability. It must not infer divergence solely from a real tsum value.
4. A final theorem with exactly the counterexample challenge type, under one chosen pinned bundle/toolchain; run kernel compilation and print axioms. Standard foundations propext, Classical.choice, Quot.sound are expected; sorryAx or new mathematical axioms would fail the verification goal.
5. An audit that the new extension theorem is a genuine dependency of the final refutation, rather than importing Mattia's existing rational refutation and leaving the extension unused.

### Gaps
- Root verified the live page's commitment24bf82ab978419a2de04f8b61ed6363b1f5a45a8b10476f95ea0df4bec70260b and patched source commit33b3c405...; those two fields were not independently retrieved by this researcher. The Challenge, source metadata, manifest and task-version environment above were independently fetched directly through GitHub. Root handles actual installation and compilation.
- I performed no Lean build. The mathematical audit gives a conditional pass to attempt full formalization, contingent on the separate broader novelty review; it does not certify a completed formal proof.

