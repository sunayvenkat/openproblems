# Independent review of structural completion and the five-cycle guard

## Does the exact elimination argument have correct bookkeeping?

### Takeaway
**PASS after one material correction.** I found an overcount in the original equation (3), reported it to the author and coordinator, and confirmed the author's corrected final text. The finite certificate arguments and the cactus/ear arguments did not depend on the erroneous expression. They pass independently below.

### Cited Findings
- The live target concerns distinct simple-cycle lengths at exactly matching graph order and edge count. A comparison of cycle multiplicities or walks would not suffice. — [Pinned target](https://conjectures.io/problems/erdos65-erdos-65-parts-ii)
- The sufficiently-large-a theorem and dense Hexagon input retain their stated restrictions. Neither is an all-small-a sparse completion theorem. — [Primary Theorem 1.2](https://arxiv.org/html/2609.26401v1); [Hexagon Theorem 2](https://hexagonmath.org/pdf/2611.00028v1)

### Inferences

**Exact-density reduction passes.** A least-order fixed-a deficient graph may be edge-trimmed at that same order to e=a(n-a). The trimmed graph remains deficient and still has minimum possible order, so the previously reviewed minimum-order reductions apply anew. This does not claim arbitrary edge trimming preserves connectivity. Its minimum degree is at least a+1, while its average degree is strictly less than 2a. Hence some degree is d=a+r with 1<=r<=a-1. Deleting that vertex and adding r missing neighbor pairs gives

    e(H)=a(n-a)-(a+r)+r=a((n-1)-a).

Also n-1>=2a, so the smaller graph lies in the target domain.

**Availability of missing pairs passes.** If d<=2a-2, the previously verified small-order cap on G[N[v]] gives d+e(G[N(v)])<=ad/2. Therefore

    missing neighbor pairs
      >= d(d-1)/2 - (ad/2-d)
      = d(r+1)/2 >= r.

If d=2a-1, its closed neighborhood has order 2a and inherits the strict harmonic violation. The verified boundary theorem implies d+e(G[N(v)])<a^2, hence e(G[N(v)])<=a^2-2a. The number of missing neighbor pairs is at least a^2-a+1, which exceeds the required r=a-1. No extra unproved existence assumption is needed here.

**The cycle-set identities pass.** For all neighbor pairs xy, define E_xy as the old lengths of cycles obtained from an x-y simple path in G-v and the two edges xv,vy. Then C(G) is D_0 union all such E_xy, where D_0=C(G-v). For one missing pair xy, write F=E_xy-1. Adding xy produces precisely D_0 union F. For adjacent neighbor pairs, the first identity still uses their possible length-one path; the missing-pair assumption belongs to the second identity. This notational distinction does not change the final claim.

**Correction to the original equation (3).** Originally its gain term was mass(F minus D_0), but its loss term removed only old lengths absent from the completed graph. This wrongly credited a length already in C(G) minus D_0 when completion merely retained it. The correct gain-minus-loss expression is

    s(H)-s(G)
      = mass(F minus C(G))
        - mass(C(G) minus [D_0 union F]).                  (A)

An equivalent expression is

    s(H)-s(G)
      = mass(F minus D_0)-mass(C(G) minus D_0).            (B)

The author changed equation (3) to (A); I reread and confirmed that final text. Equation (B) follows by subtracting the shared mass of D_0. Neither expression has a universally nonpositive sign.

This was a genuine overcount, not merely a choice of notation. A theta with internally disjoint branch lengths 2,2,3 between v and another endpoint has C(G)={4,5}. Deleting v leaves a tree. Joining the neighbor on a length-two branch to the neighbor on the length-three branch gives F={4}, so the new spectrum is {4}. The true change is -1/5, whereas the original expression gives 1/4-1/5=1/20. The independent checker verifies this concrete six-vertex example by its own subset dynamic program. This graph illustrates the formula error only; it is not a target counterexample.

**Downstream dependence.** The cube spectra, projective-plane path certificates, containment proof, and five-cycle cactus/ear arguments are established without equation (3). They survive the correction. For multiple added edges, replacing every added edge by a two-edge route through v can revisit v; the author's warning that this yields only a closed walk is correct.

### Gaps
- No deficient-only completion lemma follows from the corrected set accounting.
- The minimum-order and classical-source reductions from the previous reviewed round were used as already checked groundwork, not re-proved by a new scan.

## Do the finite certificates prove every stated local-completion comparison?

### Takeaway
**PASS by an independent saved-certificate replay.** The new verifier imports no producer code and does not generate another graph family or select another matching. It verifies the mathematical construction, every saved witness, and all 294 exact-density completions. It uses a different subset/endpoint dynamic program for the cube spectra and bit masks for connectivity.

### Cited Findings
- The target's order and edge equality are the conditions against which the examples must be classified. — [Pinned target](https://conjectures.io/problems/erdos65-erdos-65-parts-ii)
- Local input audited: `structural.md`, `structural_completion_check.py`, and `structural_completion_check.json`. New replay artifacts: `independent_structural_check.py` and `independent_structural_check.json` in this same folder.

### Inferences

**Independent implementation and exact input.** I read the producer in full. The replay normalizes all nonzero vectors projectively using inversion in F_3, rather than the producer's representative filter. It derives the same 13 vectors and 52 point-line incidences, then checks the explicitly fixed matching

    (0,14), (1,13), (2,16), (3,15).

These are four valid edges with eight distinct endpoints. Removing them yields exactly the stored 48-edge list and degree multiset eight 3's and eighteen 4's. The certificate input SHA-256 is

    7e860c89f4bf0d4a88bca7244687c94d8a80571467d63e9d548bb1cb8cd9bd1a.

**Cube verification.** The replay's subset dynamic program tracks a visited vertex subset and final endpoint, with the least cycle vertex fixed. Every reached state is a simple path, and every simple cycle occurs through its least vertex, so the procedure is exhaustive. Forest, C_5 and K_4 controls pass. It verifies C(Q_3)={4,6,8} and all 24 deletion/pair choices have spectrum {3,4,5,6,7}. In each completed graph the deleted label is excluded, giving seven vertices and ten edges. The exact masses are 13/24 and 153/140, with difference 463/840>0.

**Projective-plane graph verification.** The stored graph is bipartite and all same-side codegrees are at most one. Thus it contains neither odd cycles nor C_4. I independently checked connectedness after all 1+26+325=352 deletions of at most two vertices, proving 3-connectivity. Saved C_6 witnesses establish girth exactly six. Every possible simple-cycle length is consequently in {6,8,...,26}, proving the entire-spectrum upper bound without pretending to enumerate the full spectrum:

    s(G)<=605453/720720.

**All saved witnesses.** There are exactly 26 distinct vertex records. For each, all four even cycles of lengths 6,8,10,12 were checked against the graph with that vertex absent. Thus 104 even cycle witnesses passed. The saved neighbor-pair records exhaust the 132 possible pairs: 8*3+18*6. Each record contains four paths, so there are 528 simple-path witnesses, not merely 132 paths. Each path has the correct endpoints, omits the deleted vertex, has distinct vertices, and uses only edges of G-v. The added missing pair is its closing edge; the resulting cycle lengths are 5,7,9,11.

**Containment for all density-restoring choices.** After deleting degree d, exactly d-2 neighbor edges are required at a=2. The replay explicitly visits all

    8*binom(3,1)+18*binom(6,2)=294

choices. Every resulting graph has 25 active vertices and exactly 46 edges, equal to 2(25-2). For each choice it rechecks the four even cycles and the four odd cycles from one included pair certificate in the completed edge set. Therefore every completion contains all eight distinct lengths 5,...,12 and has

    s(H)>=28271/27720.

Extra added edges cannot invalidate those simple cycles. Combining the lower bound with the independent entire-spectrum upper bound gives

    s(H)-s(G)>=129593/720720>0.

**Auxiliary distinction.** A degree-four deletion followed by only one edge addition has 45 edges. Those single-edge auxiliary graphs are not exact-density examples at order 25. They are used only as certificate subgraphs of the 46-edge two-edge completions. Degree-three single-edge completions have 46 edges. The replay checks the auxiliary edge-count set is exactly {45,46} and separately checks all 294 exact completions.

The original graph has C_6 and C_8, hence s(G)>=7/24>1/4. Neither this graph nor the cube is a counterexample to 65(ii). They refute only the unconditional local harmonic-nonincreasing step.

**Run status.** The final independent replay exited 0. Its internal elapsed time was approximately 0.0127 seconds; process wall time approximately 0.448 seconds. No graph search, full 26-vertex cycle enumeration, matching menu, or producer import was used. The saved producer's claimed pass is therefore supported by an independently implemented witness check rather than simply rerunning the same checker.

### Gaps
- The exact full cycle spectrum of the incidence graph and its completions was not computed; the proved upper/lower bounds already suffice.
- No novelty or priority claim for these local obstructions was audited.

## Are the five-cycle cactus and external-ear proofs sound, and can they close the full gap?

### Takeaway
**PASS for the stated guards; FAIL as a full solution.** I checked pairwise intersections, the shortest incidence necklace, arc simplicity, distinct lengths, the length-one ear exception, and both ear bounds. The guards admit one further conditional completion repair proved below, but they still do not imply the required all-a theorem.

### Cited Findings
- The benchmark used by the guards is S_2=1/4. For larger a the live problem has a different benchmark; an a=2 guard must not be promoted to an all-a result. — [Pinned target](https://conjectures.io/problems/erdos65-erdos-65-parts-ii)
- The available source theorem remains only sufficiently-large-a in the full generality under consideration. — [September Theorem 1.2](https://arxiv.org/html/2609.26401v1)

### Inferences

**Pairwise overlaps.** Under s(G)<1/4, triangles and C_4 are impossible. If C_5 occurs, no other length 6,...,20 occurs, since 1/5+1/ell>=1/4 there. Two distinct five-cycles sharing at least two vertices have a 2-connected union: after any one vertex deletion their two surviving connected paths/cycles still share a vertex. The union is not a single cycle and therefore contains a theta. Among the three pairwise sums of a theta's branch lengths at least one is even. That even cycle has length at most the union's ten edges. This contradicts the forbidden short lengths. Thus pairwise overlaps have at most one vertex and no edge.

**Shortest incidence necklace.** An incidence cycle through r cycle-nodes has r>=3, as r=2 would mean two shared vertices. A shortest such cycle has no chord to another designated vertex. Nonconsecutive selected five-cycles cannot meet at an undesignated vertex: that intersection would give an incidence path of length two, whose union with the shorter arc of the chosen incidence cycle is a strictly shorter incidence cycle. For r=3 every selected pair is consecutive and the pairwise-overlap result already excludes another intersection. Thus all intersections needed in the necklace proof are exactly the designated successive vertices.

Consequently either arc between the entry and exit of each five-cycle has interior disjoint from every other selected cycle. Choosing one arc per block produces a simple outer cycle, even if ambient G has additional chords. The two arc lengths are {1,4} or {2,3}. Starting with all shorter arcs and changing one block at a time yields r+1 strictly increasing lengths with increments 3 or 1. Each is at most 4r. The mass of these distinct lengths alone is at least (r+1)/(4r)>1/4. No separate 1/5 is added here, so a possible length-five outer cycle is not double counted. The incidence graph is therefore a forest, and the union of the five-cycles is a cactus subgraph of G.

**External ears.** The author's ear definition requires distinct endpoints in one cactus component, interior outside that component, and no edge in the cactus. The last condition is essential at p=1: an already present edge cannot be used as a second parallel edge. The unique block-chain between distinct endpoints traverses r>=1 cycle blocks with distinct entry/exit points in each. The chosen arcs form a simple internal path, whose interior avoids the ear. Their union is a simple cycle. In the p=1 case, an internal path of length one would have the same endpoints as that existing cactus edge, so the required external edge cannot exist in a simple graph; no artificial length-two cycle is counted.

Changing shorter arcs to longer arcs gives r+1 distinct cycle lengths, each at most p+4r. If p<=4, their mass alone is at least (r+1)/(p+4r)>=1/4. A possible length five is included only once; no independent 1/5 is added. If p>=5, every such cycle has length at least six, so the preexisting length five is disjoint from these lengths. Hence

    s(G)>=1/5+(r+1)/(p+4r).

Strict deficiency forces 20(r+1)<p+4r, equivalently p>16r+20. The strict direction and constant are correct; the bound is deliberately conservative.

**Degree-three pair choice.** Two different five-cycles through a degree-three vertex would use two 2-element subsets of its three incident edges and therefore share an incident edge, which the overlap result forbids. At most one neighbor pair belongs to a five-cycle through that vertex. Choosing another pair creates no C_4 when the vertex is deleted and that pair is joined. This does not by itself control the other new lengths.

**A genuinely deficiency-specific conditional repair.** The verified guard does prove the following narrower step. Assume all of the following:

    G is a finite simple graph of order n>=5;
    e(G)=2n-4 and s(G)<1/4;
    G has exactly one five-cycle subgraph;
    a vertex v of that five-cycle has degree exactly three.

The three neighbors of v are pairwise nonadjacent, because G has no triangle. Choose a neighbor pair xy different from the pair used by the unique five-cycle. It is therefore a missing edge. Let H=G-v+xy. It has n-1 vertices and

    e(H)=(2n-4)-3+1=2((n-1)-2),

so it restores exactly the smaller a=2 target density. Deleting v destroys the single global five-cycle, hence D_0 contains no length five. The chosen pair belongs to no five-cycle through v. Every old cycle represented by E_xy consequently has length at least 21: lengths 3,4 are absent; length 5 is excluded by the pair choice; lengths 6,...,20 are forbidden by the existing C_5. Every newly introduced cycle therefore has old length ell>=21 shifted to ell-1>=20.

Put L=s(G)-1/5<1/20. Then both D_0 and E_xy have harmonic mass at most L. Moreover

    1/(ell-1)<= (21/20)/ell for ell>=21.

Using the union bound on harmonic mass, without assuming the two sets are disjoint,

    s(H)<=L+(21/20)L=(41/20)L<41/400<1/4.

Thus a least-order a=2 counterexample cannot satisfy these additional hypotheses: it would have a smaller exact-density counterexample. No connectivity preservation of H is needed for that contradiction, because the target covers all graphs.

**Limits of the repair.** The verified facts do not force a degree-three vertex on a unique five-cycle. If several five-cycles exist, deleting v can leave length five in D_0, invalidating the displayed mass budget. A degree-four deletion requires two added edges, whose combined cycles need not correspond to single old cycles through v. The shortest-cycle-at-least-six case is untouched. The external-ear result gives no uniform order-independent upper bound on ear length. These missing implications cannot be inserted as assumptions and called a proof.

The unproved full step remains: for every remaining small a, show that every genuinely deficient least-order fixed-a graph admits a density-restoring completion still below S_a, or establish the full sparse harmonic inequality by another argument, or exhibit one exact deficient graph. Even a complete a=2 proof would remain partial for the required all-a target.

### Gaps and terminal state
- Full goal unachieved: no complete all-a proof, no exact deficient target graph, and no finite order reduction.
- This review is finished. All certificate checks exited successfully; no solver, process, source request, agent, candidate verification or submission is pending. Only this review and its independent checker/output were created by this assigned review task, in the current folder.
- Skipped: unbounded menus and a novelty audit. Material risk: treating the corrected bookkeeping, the unconditional-induction obstruction, or the unique-C_5 conditional repair as a complete solution would overstate the result.
