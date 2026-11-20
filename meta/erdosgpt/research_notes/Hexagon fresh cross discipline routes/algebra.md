# Fresh algebraic cover attack on Erdős 65(ii)

## Which full target was selected and verified?

### Takeaway
The selected target is the fixed-order, fixed-edge form of Erdős 65(ii), not an asymptotic surrogate. No complete proof or counterexample was obtained. The initially considered reciprocal-series target 243 was abandoned when the parent identified the same exact defect identity in the previous round.

### Cited Findings
- The live pinned statement quantifies over every finite simple graph G with n vertices and m edges, and every complete bipartite graph K_(a,b) with a+b=n and ab=m. It asks s(G) >= s(K_(a,b)), where s counts each distinct simple-cycle length once. The page listed no complete attempts on 15 November 2026. — [Live target and exact Lean type](https://conjectures.io/problems/erdos65-erdos-65-parts-ii)
- Writing a<=b and S_a=sum_(j=2)^a 1/(2j), the target benchmark is S_a. In particular a=2 requires s(G)>=1/4 whenever e(G)=2|G|-4. This follows directly from the even cycle spectrum of K_(a,b). — [Pinned target](https://conjectures.io/problems/erdos65-erdos-65-parts-ii)
- The primary September paper proves the conjectured inequality for all sufficiently large a, and even under the stronger edge hypothesis e(G)>(a-1)(n-a+1). Its theorem does not state a numerical threshold and does not cover every fixed small a. — [Milojević–Montgomery–Pokrovskiy–Sudakov, Theorem 1.2](https://arxiv.org/html/2609.26401v1)
- The relevant Hexagon input is Tang's Theorem 2: for ell in {6,7,8,9,10}, a 2-connected graph H of order n>=2ell-1 with e(H)>=floor(n^2/4)-n+ell+1 contains C_ell, with nonbipartiteness required for odd ell. This is a quadratic-density statement. Theorem 1 additionally assumes Hamiltonicity and e(H)>floor(n^2/4)+1. — [Hexagon 2611.00028v1, pp. 2–3](https://hexagonmath.org/pdf/2611.00028v1)
- Hexagon explicitly says repository acceptance is not peer review or a judgment of correctness or novelty. Its publication status is therefore distinguished here from independent validation. — [Repository statement](https://hexagonmath.org/)

### Inferences
- A finite graph at the exact edge count with s(G)<S_a would refute the pinned assertion outright. Finite verification of a list of graphs without a counterexample would not establish it.
- For fixed a and unbounded n, neither the Hexagon Hamiltonicity theorem nor its quadratic-density cycle theorem supplies the sparse inequality. Their hypotheses fail eventually because a(n-a) is linear in n while floor(n^2/4)-n+ell+1 is quadratic.
- The other researcher is proving a block-compression reduction. The present note does not claim or duplicate that proof; it attacks regular-cover witnesses that would survive a restriction to 2-connected graphs.

### Gaps
- No live source inspected here states the full all-small-a inequality. No assertion that the problem is mathematically solved was made.
- The exact large-a threshold was not extracted from the parameter hierarchy. A finite but unspecified number of a values still leaves infinitely many graph orders for each remaining a.

## What exact algebraic witness mechanism was tried?

### Takeaway
A 4-regular graph on N vertices becomes an exact a=2 candidate after four subdivision insertions: n=N+4 and m=2N+4=2(n-2). Algebraic Cayley constructions give natural finite covers, but two concrete infinite source classes already contain enough robust short cycle lengths to defeat the candidate. These are diagnostic exclusions, not a solution of 65(ii).

### Cited Findings
- The fixed-density benchmark used in this calculation is exactly the live a=2 specialization. — [Pinned target](https://conjectures.io/problems/erdos65-erdos-65-parts-ii)
- The reason for seeking sparse covers rather than applying the dense Hexagon theorem is the explicit edge hypothesis in its Theorem 2. — [Hexagon theorem](https://hexagonmath.org/pdf/2611.00028v1)

### Inferences

The following arguments are deductions of this investigation; no novelty claim is made for them.

**Exact density bookkeeping.** A simple 4-regular graph H has N vertices and 2N edges. Each subdivision insertion raises both counts by one. Four insertions, distributed arbitrarily over original edges and possibly repeated on an edge, yield a simple graph G with N+4 vertices and 2N+4 edges. Thus G has the same order and size as K_(2,N+2). A cycle of H whose original edges receive no insertion survives in G with unchanged length. At most four original edges are affected.

**Abelian square obstruction.** Let H be a simple Cayley graph of a finite abelian group of order N with generating set {a,-a,b,-b}, all four distinct. For every x the four vertices x,x+a,x+a+b,x+b give a simple 4-cycle. A fixed edge of generator a belongs to exactly two of these N translated square representations (starts x and x-b), and the same holds for an edge of generator b. Four affected original edges therefore meet at most eight representations. If N>8, an unchanged 4-cycle survives the subdivision operation and s(G)>=1/4. This proof counts translated representations, so it does not require incorrectly asserting that all translated vertex sets are distinct.

**Nonabelian short-relation obstruction.** Let Gamma=<a,b> be finite and nonabelian, with ord(a)=ord(b)=5 and ord(ab)=r. Assume N=|Gamma|>max(20,4r). Its undirected right Cayley graph with generators a,a^-1,b,b^-1 is simple and 4-regular. Indeed the four generators are distinct: an equality between the a and b pairs would make Gamma cyclic.

Put h=ab. The alternating closed sequence

    1, a, h, ha, h^2, h^2a, ..., h^(r-1), h^(r-1)a, 1

is a simple cycle of length 2r. Within either parity class, distinctness follows from ord(h)=r. An equality h^i=h^j a between parity classes would put a in <h>, hence also b=a^-1 h in <h>, contradicting nonabelianness.

Choose one representative x from each left coset of <h>. The translates xC of this alternating cycle form an edge decomposition of H: each positively labelled a-edge y--ya occurs once with y=xh^j, and each positively labelled b-edge y--yb occurs once with y=xh^j a. Since a and b have order 5, these positive labels each represent their undirected edge exactly once. There are N/r edge-disjoint 2r-cycles. Separately, the a-generator edges decompose into N/5 disjoint 5-cycles.

Four affected original edges hit at most four cycles in either collection. Because N/r>4 and N/5>4, the subdivided graph retains a C_5 and a C_(2r). For 2<=r<=10,

    s(G) >= 1/5 + 1/(2r) >= 1/4.

For r<10 this is strict. The r=10 case meets the benchmark and also cannot refute it. These are distinct lengths, so no multiplicity has been counted as additional harmonic mass.

For example, the order-125 Heisenberg group over F_5 has a=(1,0,0), b=(0,1,0), with multiplication (x,y,z)(x',y',z')=(x+x',y+y',z+z'+xy'). Both generators and ab have order 5, and they generate a nonabelian group. Any four-insertion subdivision of its Cayley graph has n=129 and m=254, and retains distinct lengths 5 and 10. Consequently s(G)>=3/10>1/4. This is an exact failed candidate, not a counterexample.

### Gaps
- The short-relation lemma is conditional on the displayed generator orders and r<=10. It does not classify arbitrary nonabelian covers or exclude graphs whose relevant relation lengths grow.
- There was no all-graphs finite enumeration and no claim of one. No numerical spectrum was substituted for a proof.

## Did the mechanism close the full sparse gap?

### Takeaway
No. The exact unsolved step for this approach is already the universal statement s(G)>=1/4 for arbitrary 2-connected simple G with e(G)=2|G|-4. The inspected Hexagon theorem does not supply this step, and the algebraic cover obstructions above do not imply it.

### Cited Findings
- The primary current harmonic-spectrum paper gives only sufficiently large smaller part in its full generality; its introduction emphasizes that controlling distinct lengths across scales is the substantive issue. — [Theorem 1.2 and introduction](https://arxiv.org/html/2609.26401v1)
- The dense Hexagon cycle theorem has the precise stronger hypotheses recorded above. — [Theorem 2](https://hexagonmath.org/pdf/2611.00028v1)

### Inferences
- A spectral trace or an Ihara-type count would count closed walks, primitive walks, or cycle multiplicities. The target counts a length once. No justified inequality converting such a counting bound into the needed distinct-length harmonic lower bound was established.
- Uniform blow-up does not preserve the putative deficit: it creates additional short cycles and intervals of lengths. The large-a theorem cannot be pulled back without a new bound controlling the resulting distinct-length sum relative to S_(ta). No such bound was proved.
- No surviving concrete graph with a certified deficient cycle spectrum was found. The complete objective remains unachieved. These exact deductions should not be described as a new solution or as a classification of all cover constructions.

### Gaps
- No full-target proof, counterexample, Lean verification, external submission, or novelty-priority validation was produced.
- No unbounded computation or background process was launched. All work in this note is terminal; further progress requires a new universal sparse-spectrum inequality or an actual finite deficient graph.
