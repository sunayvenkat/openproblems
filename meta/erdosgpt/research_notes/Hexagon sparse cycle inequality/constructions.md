# Exact three-terminal parallel construction for Erdős 65(ii)

## What is the full target and the selected construction mechanism?

### Takeaway
The live full target was rechecked. I selected one new construction mechanism: parallel copies of one graph joined along three independent terminals. It can reach the exact a=2 density while remaining 3-connected, and its entire distinct-cycle spectrum has an exact path-support description. No block producing a deficient spectrum was found, so this is not a complete solution or counterexample.

### Cited Findings
- The live target still displays no complete attempts. Its pinned type compares a graph and a complete bipartite graph at the same order and edge count; the sums range over distinct simple-cycle lengths. Its source type hash remains `fc453ffa060cb914f7109b59f6354da3842cbad2e6ac352c3861b16155b70546`. Rechecked 15 November 2026. — [Live target](https://conjectures.io/problems/erdos65-erdos-65-parts-ii)
- The precise normalized assertion is s(G)>=S_a=sum_(j=2)^a 1/(2j) for every a>=1, n>=2a and e(G)=a(n-a). The September primary paper covers sufficiently large a, not all a. — [Theorem 1.2](https://arxiv.org/html/2609.26401v1)
- The available Hexagon cycle theorem has near-quadratic density hypotheses. It does not give the needed linear-density inequality at a=2. — [Hexagon 2611.00028v1, Theorem 2](https://hexagonmath.org/pdf/2611.00028v1)

### Inferences

The previous-round reductions are taken as reviewed groundwork: a least-order fixed-a counterexample is 3-connected, has minimum degree at least a+1 and has at least 2a+1 vertices. No old Cayley, Heisenberg, four-subdivision, incidence, or bounded-negative menu was rerun.

Let B be a finite simple graph of order v and size m, with three distinct independent vertices S={1,2,3}. Form G_r from r vertex-disjoint copies of B by identifying corresponding vertices of S, and making no other identifications or edge additions. Independence is important: it ensures edges are not duplicated and discarded at the identification. Then exactly

    n(G_r)=3+r(v-3),       e(G_r)=rm.

At the a=2 threshold the exact surplus is

    e(G_r)-2(n(G_r)-2)=r[m-2(v-3)]-2.

In particular, if

    m=2v-5,

then G_2 has n=2v-3 and e=4v-10=2n-4, exactly the order and size of K_(2,2v-5). Each block B itself lies one edge below its own a=2 threshold. This is the reason to consider the construction: the already completed articulation and two-vertex-cut arguments do not prohibit a three-terminal assembly of pieces below their individual thresholds.

**Correct sufficient connectivity hypothesis.** Assume B itself is 3-connected. Delete any at most two vertices from G_r. In each copy, the remaining induced subgraph is connected, because at most two of that copy's vertices were removed. At least one of the three common terminal vertices survives. Every remaining copy contains that same surviving terminal, so their union is connected. Thus G_r is 3-connected. Merely sharing an independent terminal triple would not suffice if B lacked this robustness.

No inference is made that surplus-edge trimming preserves 3-connectivity. A deficient graph above threshold would still yield a full exact-edge witness by trimming, because the full target concerns all graphs.

### Gaps
- No 3-connected block B of the critical size with the necessary deficient path support was obtained.
- The density and connectivity formulas by themselves say nothing about the harmonic sum. They do not turn a candidate family into a counterexample.

## Can the entire cycle-length set be controlled exactly?

### Takeaway
Yes: for the selected parallel construction the entire spectrum, including long cycles, is an explicit union of simple-path sumsets. This gives a precise certificate endpoint for a positive candidate. It has not produced such a candidate.

### Cited Findings
- The target counts supported lengths once, so a set-union formula rather than a count of cycles or walks is required. — [Pinned target](https://conjectures.io/problems/erdos65-erdos-65-parts-ii)

### Inferences

All statements in the rest of this section are direct deductions for the construction above; no novelty claim is made.

Define the following finite sets of integer lengths in the single block B:

    C = {lengths of simple cycles in B};

    P_ij = {lengths of simple i-j paths whose internal vertices avoid S},
            for distinct i,j in S;

    R_(ik|j) = {lengths of simple i-k paths that contain j},
            where {i,j,k}=S.

Because a path is simple and S has exactly three elements, a path counted by R_(ik|j) encounters terminal j once and has no further terminal in its interior. Write A+D={x+y:x in A,y in D} for a sumset.

The exact spectrum of two copies is

    C(G_2)
      = C
        union Union_(i<j) (P_ij+P_ij)
        union Union_({i,j,k}=S, middle j) (R_(ik|j)+P_ik).       (1)

**Proof of inclusion from left to right.** A simple cycle visits each vertex of S at most once, so it visits at most three terminals.

- With zero or one terminal visited, all its edges belong to one copy, hence its length is in C.
- With two terminals visited, cutting there gives two simple terminal-to-terminal paths. If both paths use one copy the cycle is already counted in C. Otherwise the two paths use different copies, their interiors avoid S, and its length belongs to P_ij+P_ij.
- With three terminals visited, cut at the three terminal vertices. If all three segments use one copy, its length is again in C. Otherwise, because only two copies exist, two consecutive segments use one copy. Together these form a simple path through their common middle terminal j, counted by R_(ik|j). The remaining segment in the other copy is counted by P_ik. Its length is in the final union of (1).

Every segment's interior lies in one copy, since changing copies is possible only at S. Independence of S ensures no segment is a shared terminal edge with ambiguous copy membership.

**Reverse inclusion.** A cycle in B embeds in either copy. Any two paths counted by P_ij, including two instances of the same path, can be placed in distinct copies; their interiors are disjoint after identification and form a simple cycle. Likewise, a path counted by R_(ik|j) in one copy and a path counted by P_ik in the other share only endpoints i,k: the latter avoids j and the copy interiors are disjoint. Their union is a simple cycle. Thus every length on the right of (1) occurs.

For r>=3 the exact formula is

    C(G_r)=C(G_2) union (P_12+P_23+P_31).                    (2)

The only additional case is a cycle with three terminal-to-terminal segments in three distinct copies. Conversely any such three paths placed in distinct copies form a simple cycle. A cycle cannot use four distinct copies because that would require at least four terminal visits. Therefore the spectrum stabilizes at r=3:

    C(G_r)=C(G_3) for every r>=3.

In particular, increasing r does not silently remove long cycles. Formula (1) must be used for the exact two-copy candidate; substituting (2) may add genuinely new lengths and change its harmonic sum.

An exact positive certificate for this mechanism would therefore consist of one explicit finite B, its independent terminal triple, a proof of its size and 3-connectivity, complete finite sets C,P,R, and the exact rational evaluation of the harmonic sum of the union in (1). Finding only some short cycles or bounding only short path lengths would not certify deficiency.

### Gaps
- No complete C,P,R data with harmonic union below 1/4 were obtained.
- A degree-surplus estimate forcing sufficient mass in these sets was not proved. The formulas are exact structural accounting, not a substitute for that estimate.

## Does the mechanism produce a full counterexample or a uniform theorem?

### Takeaway
No. The attempt reached an exact finite construction criterion and eliminated an attractive but invalid small seed immediately; the remaining realizability problem is unproved. No positive candidate was hidden behind a partial spectrum computation.

### Cited Findings
- The available primary theorem leaves the small-a full statement unresolved in its stated range, and the dense Hexagon theorem does not close that gap. — [September theorem](https://arxiv.org/html/2609.26401v1); [Hexagon theorem](https://hexagonmath.org/pdf/2611.00028v1)

### Inferences

**Necessary feasible-deficit conditions.** For an a=2 counterexample produced by G_2:

- B contains neither a triangle nor a 4-cycle, because these lengths survive in G_2 and each by itself reaches or exceeds 1/4.
- Every terminal pair has distance at least 3 in B. A terminal path of length 2 in both copies would give a 4-cycle via the P_ij+P_ij term of (1).
- If P_ij contains p<q, then G_2 contains the three distinct lengths 2p,p+q,2q. Thus it is necessary that

      1/(2p)+1/(p+q)+1/(2q) < 1/4

  for every such pair, after also accounting for all other supported lengths. For example p=5,q=6 already gives 181/660>1/4; this is an exact rejection test, not a claim that larger path values suffice.
- If B contains C_5 and any other cycle length at most 20, its own inherited mass is at least 1/5+1/20=1/4. A critical-density block of order at most 20 containing a C_5 therefore cannot be a seed unless all its cycle lengths equal 5. A 2-connected graph other than a cycle contains a theta (a cycle plus an ear gives one); among a theta's three pairwise path-length sums, at least one is even. Thus a 3-connected B cannot have only length 5. No absence claim for a larger seed follows.

The smallest natural density seed is the Petersen graph: v=10,m=15=2v-5. One concrete definition has the ten 2-element subsets of a 5-element set as vertices, with adjacency meaning disjointness; each vertex has degree 3. Distinct nonadjacent vertices overlap in one element, so the 2-element complement of their union is adjacent to both. This proves diameter 2. Every independent terminal triple therefore has pairwise terminal paths of length 2, and (1) immediately supplies C_4. This check uses no graph enumeration and no unsupported absence of long cycles. It was not promoted to a candidate or used for an infinite negative claim.

I also checked whether the source's sparse cycle constructions based on trees could provide a block with few path lengths. The current primary tree/degree-critical paper explicitly records forced short cycles in its degree-3-critical graphs, so its missing-length constructions cannot be treated as deficient-harmonic examples. Merely lacking a fixed length such as 23 is insufficient. — [Di Braccio–Katsamaktsis–Ma–Malekshahian–Zhao, introduction](https://link.springer.com/article/10.1007/s00493-026-00205-2)

**Exact remaining construction problem.** Find a finite 3-connected graph B with an independent terminal triple, m=2v-5, and

    sum_(ell in the exact union in (1)) 1/ell < 1/4,

or prove such a block impossible by a new path-support inequality. No such block or inequality was obtained. A block impossibility theorem would only close this construction mechanism, whereas a single block satisfying the displayed inequality would give a complete counterexample to the live full target.

**Coordination and terminal state.** The exact P/R formulation was sent to the structural and probabilistic researchers. The structural researcher's vertex-completion mechanism is different and was not duplicated. No new script, numerical family menu, cycle enumeration, external submission, agent, solver, or background process was launched for this construction task. All source calls returned. The assigned construction investigation is terminal, with the full goal unachieved.

### Gaps
- No complete solution, exact deficient graph, all-small-a theorem, or priority claim.
- Skipped: blind graph enumeration and already rejected source families. Material risk: the exact path-support formulas must not be described as a deficient witness, and the sufficient 3-connectivity hypothesis on B must not be dropped.
