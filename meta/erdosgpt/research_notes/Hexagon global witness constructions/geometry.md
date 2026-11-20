# Global geometric switching toward Erdős 1082(i)

## Can one centroid-reflection switch give a complete counterexample?

### Takeaway

No switch of the specified sixteen-point seed can remove all its collinear triples. The complete prescribed subset menu terminates before any distance computation is needed: its collinear-triple hypergraph has no proper two-colouring. This is **not** a solution of Erdős 1082(i).

### Cited Findings

- The live target asks whether a planar n-point set having no three collinear determines at least floor(n/2) distances; it remains listed with no published solution or attempt. Thus sixteen distinct points in general position with at most seven distances would refute the full statement, not just an asymptotic version. — [Conjectures.io target](https://conjectures.io/problems/erdos1082-erdos-1082-parts-i)
- Section 10 supplies the triangular-coordinate seed with Q(a,b)=a²+ab+b²: the thirteen lattice points with Q in {0,1,3}, together with (-2,0),(0,2),(2,-2). The paper attributes older sixteen-point examples to Erdős–Fishburn; this is not a newly discovered configuration. — [Hexagon 2610.00534v1, Section 10](https://hexagonmath.org/pdf/2610.00534v1)
- The exact reconstruction has sixteen points, squared-distance multiplicities {1:33,3:24,4:18,7:24,9:9,12:6,13:6}, and 42 collinear triples. The single complete menu considers all 65,534 nonempty proper subsets, and every one fails the necessary hypergraph two-colouring condition. It finishes exit 0 in 0.0312228 seconds internally (0.476 seconds including process overhead), with no process handle left running. — [Producer](subset_switch.py), [complete exact data](subset_switch.json)
- An independent non-search check verifies reflection isometry and involution on one nonconcyclic and one centroid-concyclic control subset, the exact cross-distance identity below, and every geometric incidence used in the hand proof. It terminates PASS, exit 0, about 0.492 seconds including process overhead. — [Independent check](verify_switch.py)

### Inferences

Let U be a nonempty proper subset of X, and write m for its centroid. Reflect its points by p↦2m−p and leave X\U fixed. A collinear triple lying wholly in U stays collinear because a rigid motion preserves collinearity. A triple wholly outside U stays fixed. Consequently, a general-position output requires that U and X\U both contain no source collinear triple. This is exactly a proper two-colouring of the source triple hypergraph.

The menu represents every subset by its sixteen-bit mask. It tests all masks from 1 through 65,534 once, with a 75-second deadline. A triple whose bit mask is e is monochromatic exactly when mask&e is 0 or e. All masks fail this exact check. Hence no geometric survivor exists on which to perform the final 120 pair checks and 560 triple checks. The survivor code nevertheless includes those complete checks, sixteen-point distinctness, and an internal reflection-isometry/involution assertion. No candidate, approximate numerical evidence, or successful distance-preserving repair was produced.

**Correction to the proposed symmetry reduction:** the switches of U and its complement are not generally congruent. Reflecting the whole U-switched configuration about m_U turns it into the configuration obtained by reflecting the complement about m_U, whereas its own prescribed switch uses m_(X\U). Those centres need not coincide. Accordingly, no complement reduction was used. The centroid and total second moment of a switched configuration are preserved; these invariants do not rescue the incorrect complement argument.

The two-colouring obstruction actually rules out **any** construction that applies one rigid motion to U and another rigid motion to its complement, irrespective of their centres, rotations, translations, or distance palette. It does not rule out constructions with three or more rigid pieces, successive switches through intermediate configurations, another seed, or an arbitrary disconnected realization.

### Gaps

- No general-position seven-distance sixteen-point set was found.
- No theorem about all sixteen-point seven-distance sets, let alone all n, follows.
- The first prescribed bounded menu is complete and terminal. A separately authorized final round classifies fixed-palette intermediate states and their entire composition component; see the third section.

## Why is the source triple hypergraph not two-colourable?

### Takeaway

A short counting argument and an odd triangle give a hand proof. The obstruction is therefore not dependent on trusting the enumeration or numerical coordinates.

### Cited Findings

- All six central lines, six noncentral four-point lines, outer-edge midpoints, and final three pair incidences in the following proof are checked independently using integer determinants and incidence multiplicities. — [Independent exact incidence check](verify_switch.py)
- The underlying exact point list and all 42 source triples are recorded for direct replay. — [Source data](subset_switch.json)

### Inferences

Suppose the source has a red/blue colouring with no monochromatic collinear triple. Exchange colour names so O=(0,0) is red. Let

T={(-2,0),(0,2),(2,-2)},

H={p∈X:Q(p)∈{1,3}}.

Thus |T|=3, |H|=12, and X={O}∪H∪T.

The six lines through O in directions

(1,0), (0,1), (1,-1), (-2,1), (-1,-1), (-1,2)

partition the other fifteen source points into disjoint groups of sizes 3,3,3,2,2,2. Each can contain at most one further red point. Therefore there are at most seven red points and at least nine blue points.

Now use the six noncentral lines

a=-1, a=1, b=-1, b=1, a+b=-1, a+b=1.

Each contains four points of H, and each point of H lies on exactly two of these lines. Each line contains at most two blue points. Counting blue incidences gives 2|B∩H|≤12, so |B∩H|≤6. There are at most three blue points in T and none at O; thus |B|≤9. Equality is forced throughout: exactly nine points are blue, all three points of T are blue, exactly six points of H are blue, and each noncentral four-point line contains exactly two blue points.

The three outer edges have source midpoints

(-1,1), (0,-1), (1,0).

Because both endpoints of each edge are blue, these three midpoints are red. The central four-point lines then force the other three unit-shell points

(-1,0), (0,1), (1,-1)

to be blue.

Consider the three radius-√3 points

A=(-2,1), B=(1,-2), C=(1,1).

Line a+b=-1 contains A,B and the already oppositely coloured unit points (-1,0),(0,-1). Because the line has exactly two blue points, A and B must have opposite colours. Line a=1 similarly forces B and C opposite; line b=1 forces C and A opposite. Three vertices cannot be pairwise oppositely coloured. Contradiction.

### Gaps

This proves a necessary obstruction for two-piece rigid repairs of this source only. It supplies no complete solution of the target and no assertion of independent publication novelty.

## Do palette-preserving intermediates permit a successful composition?

### Takeaway

No. The newly authorized fixed-palette menu has 779 survivors, and every survivor is literally X or −X. Centroid-switch equivariance therefore excludes **every finite composition** keeping sixteen distinct points and all positive squared distances in the original fixed palette at every intermediate step. This remains a source-and-palette restriction, not a solution of the conjecture.

### Cited Findings

- The exact identity, including its nonconcyclic correction term, is independently tested on rational-coordinate controls; the test does not import producer helpers and performs no search. — [Independent algebra check](verify_switch.py)
- The source consists of the origin, both alternating equilateral triangles on the unit circle, both alternating equilateral triangles on the radius-√3 circle, and one triangle on the radius-two circle. This follows directly from its triangular-coordinate definition. — [Hexagon source, Section 10](https://hexagonmath.org/pdf/2610.00534v1), [exact source list](subset_switch.json)
- The final authorized menu tests all 65,534 nonempty proper subsets against a **new criterion**: allow collinear intermediate states but require sixteen distinct points and all cross squared distances to stay in S={1,3,4,7,9,12,13}. It completes exit 0 in 0.5420348 seconds internally (1.036 seconds including process overhead). There are 64,755 failures and 779 survivors, all isometric to the seed; there are no noncongruent classes and no running handle. — [Final menu producer](palette_component.py), [all exact survivor coordinates and isometry certificates](palette_component.json)
- Direct exact aggregation of the saved coordinates gives 652 survivors equal to X and 127 equal to −X. Every survivor has 42 collinear triples. The counts by subset cardinality 1 through 15 are 16,120,25,160,39,146,41,96,35,47,21,19,7,6,1. This aggregation is not an additional search. — [Saved terminal certificates](palette_component.json)
- A fresh researcher independently reconstructed all 779 switches, checked all 120 squared distances and all 560 triple determinants for each, and replayed every complete-set isometry certificate. All passed; the completeness loop was inspected without rerunning its menu. Terminal certificate SHA-256: f52e6f22e98453a9174ac0189c68914713394912c70c20c3bdd267de9cd2904a. — [Reviewed certificate data](palette_component.json)

### Inferences

**General exact formula.** Write the Euclidean inner product in triangular coordinates as

⟨(a,b),(c,d)⟩=ac+(ad+bc)/2+bd,

so Q(p)=⟨p,p⟩. For p_i∈U set a_i=p_i−m and r_i²=Q(a_i); let r̄² be the mean of these squared radii. For q outside U set b=q−m, d_iq=Q(a_i−b), and d̄_q the mean of the d_iq over i∈U. Since Σa_i=0,

d̄_q=r̄²+Q(b).

Reflection gives

d′_iq=Q(-a_i−b)=2(r_i²+Q(b))−d_iq

and therefore

**d′_iq=2d̄_q−d_iq+2(r_i²−r̄²).**

Internal U distances and internal complement distances stay fixed. For a specified squared palette S, the necessary and sufficient cross-palette condition is that the displayed expression belong to S for every cross pair. If the two internal blocks already realize every member of S, this condition is also necessary for the whole switched set to retain at most |S| distances. Otherwise a new palette could drop some old cross-only colours, so preserving S is a stronger requirement than merely retaining seven distances.

Let Q_U=(2/|U|)J−I. It is an orthogonal involution and Q_U1=1. On the point-coordinate rows it always implements centroid reflection. If the U-points lie on a circle centred at their centroid, all r_i² are equal and d′_q=Q_U d_q. Extend Q_U by the identity on the complement, giving H. In that concyclic case the full squared-distance matrix obeys

**D′=H D H.**

For a general subset, write v for the squared distances of all points from m, and use the same H. The correct full formula is

D′=H D H+(v−Hv)1ᵀ+1(v−Hv)ᵀ.

The correction cannot be discarded without the centroid-concyclic hypothesis.

**Why ordinary simultaneous distance-colour switching is trivial.** Consider the usual Godsil–McKay cross-column requirement for each distance colour: among k=|U| vertices, every outside vertex has 0, k/2, or k neighbours of that colour. Assume U is on a circle centred at its centroid, as needed for the clean distance-matrix conjugation above. A point outside U other than the circle centre has any given distance to at most two U-points, because two distinct circles meet in at most two points. For even k≥6 neither k/2 nor k is possible; for odd k≥3 the half-count is unavailable and k is impossible. Thus every outside point must be the circle centre. There can be at most one such point, and reflecting U while fixing that centre is a global central reflection, hence a congruent configuration. For k=2 reflection merely swaps the pair; for k=4 a centroid-centred cyclic quadrilateral is a rectangle, and central reflection also merely permutes it. k=1 is the identity. Consequently these ordinary cross-colour conditions cannot produce a new planar realization in this centroid-concyclic setting. This is a conditional geometric derivation, not a claim that all aggregate palette switching is excluded.

**Attempted analytic escape through multiple rigid pieces.** The natural decomposition into five equilateral triangles and O does not repair the seed by half-turns about the common centre. Reflecting only one alternating triangle on either complete six-point shell collides with the other triangle; reflecting both just permutes that shell. The outer triangle can flip, but then the whole set is the original seed rotated by 60 degrees. Arbitrary independent triangle rotations avoid this particular collision argument, but the origin and antipodal points create collinearities whenever either complete shell remains, while seven-distance compatibility for the genuinely moved triangles is unsolved. No extra menu or unverified candidate is hidden in this observation.

**Final authorized intermediate-state menu.** A composition was genuinely outside the first test: its first state can retain collinear triples. The coordinator therefore authorized one final 75-second menu using the fixed source palette and allowing collinear intermediates. The code uses only integer coordinates until optional noncongruent-state canonicalization, which is never needed. For U of size k and coordinate sum s, the numerator of the new cross difference is

Δ=2s−k(p_i+q).

The cross pair is compatible exactly when Q(Δ) belongs to k²S. Zero is absent, so cross collisions fail immediately. Within each block all distances are unchanged. All 65,534 masks were visited; no earlier hypergraph prune was used. Each survivor is checked for sixteen distinct points, all 120 pair distances, all 560 triples, and exact source congruence.

For congruence, the source anchors are O=(0,0) and e=(1,0). If their candidate image numerators are b and b+v with Q(v)=k², multiplication by the unit Eisenstein number v/k has triangular-coordinate matrix

R(v)/k, with R(a,b)=[[a,-b],[b,a+b]].

The reflected alternative uses F(x,y)=(x+y,-y), which fixes e and reverses orientation. Both alternatives map O and e to the prescribed anchors. Testing every ordered candidate unit pair therefore covers every Euclidean isometry from the source: an isometry's translation is determined by O, its rotation/reflection by e. The code compares the **whole exact coordinate set**, not a distance histogram. A radial-distance-profile filter removes impossible image origins before this complete anchor test. All 779 survivors pass.

The saved-data refinement is stronger: every survivor is literally X or −X in these coordinates, in counts 652 and 127 respectively. The latter count has an analytic explanation. Write X=H₀∪T with H₀={p:Q(p)∈{0,1,3}}. H₀ consists of O and six antipodal pairs, while T is the outer equilateral triangle and has centroid O. Let U include all of T, any union of those six pairs, and optionally O. Its centroid is O; reflection swaps the selected antipodal pairs internally and sends T to −T, yielding −X. There are 2^7 choices, of which the full-set switch is excluded from the proper-subset menu, leaving 127. All other 652 survivors return X itself; because the complement stays fixed and there are no collisions, those U sets are internally invariant under their centroid reflection.

**Composition closure.** For every Euclidean isometry g and every subset U,

m_(gU)=g(m_U), and Switch_(gU)(gX)=g(Switch_U(X)).

The first identity follows from the affine centroid formula; the second follows by applying the affine isometry to 2m_U−p. If a current state is isometric to X, pull any proposed switch subset back under such an isometry to a source subset U. Fixed-palette compatibility is preserved by isometry. The complete source menu says its switched state is again isometric to X. Induction proves that **every finite composition preserving this fixed S and sixteen distinct points at each intermediate stage stays congruent to the seed and therefore retains 42 collinear triples**. Empty subsets are the identity, and full-subset reflection is a global isometry, so excluding those two masks from the menu leaves no gap. Because all actual source outputs are X or −X and switching commutes with negation, the reachable coordinate component is in fact exactly {X,−X}.

No optional second-step menu was necessary, because no noncongruent first intermediate exists. No new seed, different palette, general optimization, or further enumeration was launched after this final authorized round.

### Gaps

- Compositions that temporarily change to a different seven-value palette, or introduce more than seven intermediate distances, are not covered. Neither are states with collisions at an intermediate stage.
- Different seeds and general multi-block rotations have no supplied complete finite reduction, exact successful candidate, or global exclusion.
- No Lean proof, submission, independent newness audit of an alleged solution, or complete conjecture resolution is warranted. All launched processes are terminal.
