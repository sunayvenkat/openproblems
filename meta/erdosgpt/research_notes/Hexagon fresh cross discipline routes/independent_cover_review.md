# Independent review of the Cayley/subdivision obstructions

15 November 2026. Reviewed `algebra.md` from its stated hypotheses, without importing any producer code. **Verdict: the requested deductions are correct. No mathematical correction is required.** This is an independent review of two restricted witness obstructions, not a proof of Erdős 65(ii).

## 1. Subdivision bookkeeping and the abelian square count

### Takeaway

Four subdivision insertions give exactly the claimed fixed-order/fixed-edge candidate. The translated-square argument correctly counts representations instead of assuming that translated cycles have distinct vertex sets.

### Checks

A finite simple 4-regular graph on N vertices has 2N edges by the degree sum. Inserting a new vertex in an edge replaces one edge by two, increasing both counts by one. Repeating this four times, including insertions on a path already subdivided, gives

    n=N+4,  m=2N+4=2(n−2).

This equals the order and size of K_(2,N+2). At most four ORIGINAL edges are affected. Every original cycle avoiding those edges persists unchanged, independent of how insertions were distributed. Simplicity is preserved by subdivision.

In the abelian Cayley case the four distinct generators a,−a,b,−b are nonzero, and b differs from both a and −a. Thus x,x+a,x+a+b,x+b are four distinct vertices. Their consecutive edges have the required labels.

Fix the undirected positive a-edge {y,y+a}. It occurs in the translated square with start x=y, and in the one with start x=y−b. These starts are distinct because b is nonzero. They are the only starts: the two a-edges in the displayed square start at x and x+b, and an a-edge cannot coincide with a b-edge because a differs from ±b. The analogous count for a b-edge is two, with starts y and y−a. There are N translated square representations in total, and four affected edges meet at most eight of them. Consequently N>8 guarantees an unchanged C_4 and the harmonic mass at least 1/4. Repeated representations of the same cycle do not invalidate this covering argument.

### Verification and limits

The independent checker tests the concrete group (Z/5Z)^2 with standard basis generators. It finds 25 square representations, 50 undirected edges, and exactly two representations per edge. The analytic covering proof handles all groups under the stated hypotheses; the example check is not an enumeration of those groups or of every subdivision pattern.

## 2. Nonabelian alternating cycles, cosets, and surviving lengths

### Takeaway

The left-coset construction is correct for right Cayley generators. It gives an edge decomposition, not merely a cycle cover with uncontrolled multiplicity. The strict order bound guarantees both required distinct lengths survive.

### Checks

Let Gamma=<a,b> be nonabelian, with ord(a)=ord(b)=5, h=ab, and ord(h)=r. The four generators a,a^(-1),b,b^(-1) are distinct: order five excludes self-inverses, and equality between the a and b pairs would make the generated group cyclic. Neither generator is the identity, so the right Cayley graph is simple and 4-regular. Also r≥2, since ab=1 would make b=a^(-1).

The vertices of the alternating closed walk are h^j and h^j a for 0≤j<r. Within either parity class they are distinct because h has order r. A cross-parity equality h^i=h^j a implies a belongs to <h>, and then b=a^(-1)h also belongs to <h>. This contradicts the assumed nonabelian generated group. Thus the walk is a simple 2r-cycle. Its steps are right multiplication by a, then by b, including the closing b-step.

Choose one representative x from each LEFT coset x<h>. For the translated cycles xC:

- The positive a-edge origins are xh^j. Left coset uniqueness makes these origins range over Gamma exactly once.
- The positive b-edge origins are xh^j a. Right multiplication by a is a bijection of Gamma, so these also range over Gamma exactly once. It is not necessary for the individual sets x<h>a to be left cosets of <h>.

If {y,ya}={z,za}, either y=z, or z=ya and ya²=y. The latter would force a²=1, excluded by order five. Hence each positive label represents an undirected a-edge once; the same argument applies to b. An a-edge and b-edge cannot coincide, since that would force a=b or a=b^(-1). Therefore the translated alternating cycles partition ALL 2N undirected edges, with exactly N/r cycles.

The a-generator subgraph separately decomposes into N/5 disjoint 5-cycles, one on each left coset of <a>. These cycles need not form a decomposition of the entire graph; only the a-edge set is relevant.

Four affected original edges hit at most four cycles in either collection. The hypothesis

    N>max(20,4r)

gives N/5>4 and N/r>4. It therefore leaves at least one unchanged cycle in each collection. Repeated subdivision of one original edge only decreases the number of affected original edges and does not weaken the conclusion.

The surviving lengths 5 and 2r are distinct because 2r is even. For every integer 2≤r≤10,

    1/5+1/(2r) ≥ 1/4.

The inequality is strict for r<10 and exact for r=10. Thus multiplicity is not counted as extra harmonic mass, and equality at r=10 still prevents a deficient candidate.

### Verification and limits

No claim is made for r>10, generator orders different from five, or arbitrary finite covers. Nothing here establishes the universal sparse graph inequality or classifies every possible Cayley candidate.

## 3. Exact Heisenberg example and terminal review status

### Takeaway

The order-125 example and its counts are correct. The independent exact checker verifies both edge partitions and the claimed mass lower bound.

### Checks

The operation

    (x,y,z)(u,v,w)=(x+u,y+v,z+w+xv) over F_5

is multiplication of upper unitriangular matrices with entries x,y,z. Thus it defines a group of order 125. For a=(1,0,0) and b=(0,1,0), ab=(1,1,1), while ba=(1,1,0), so the generators do not commute. The commutator aba^(-1)b^(-1)=(0,0,1). Since a^x b^y=(x,y,xy), powers of that commutator supply every central coordinate; a and b therefore generate the whole group.

Both a and b have order five. The j-th power of ab is

    (j,j,j(j+1)/2) modulo five,

so ab also has order five. The Cayley graph consequently has 125 vertices and 250 edges. The alternating decomposition consists of 25 edge-disjoint 10-cycles; the a-generator decomposition has 25 vertex-disjoint 5-cycles. Four insertions leave at least 21 unchanged cycles in each respective collection. The subdivided graph has 129 vertices and 254 edges, and its distinct-length mass is at least

    1/5+1/10=3/10>1/4.

### Independent artifacts

`independent_cover_check.py` uses fresh group arithmetic and explicit edge counters, with no imports from other research scripts. Its completed PASS output is in `independent_cover_check.json`. It verifies generator orders, generation of all 125 elements, inverse identities, positive undirected-edge uniqueness, all 250 graph edges, every alternating cycle's simplicity, the full alternating edge partition, and the a-edge partition. The abelian check is recorded separately in the same output.

### Limitations

The review checks the displayed mathematical deductions and exact example, not the full external Hexagon or large-a theorem proofs, and it performs no Lean replay. It does not enumerate all groups or all four-edge choices. The arbitrary-subdivision conclusion follows from the proved coverage/partition counts, not from sampling subdivision choices. **No corrections to algebra.md are requested; no complete solution of the target follows.**
