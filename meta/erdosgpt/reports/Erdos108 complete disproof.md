# A complete disproof of Erdős 108

**Status and attribution.** This is a self-contained exposition of an existing result, not a newly solved open problem. [Conjectures.io already records Erdős 108 as disproved](https://conjectures.io/problems/erdos108-erdos-108), crediting the Kohlmeyer–Kruer arc-graph construction. Its [accepted source](https://conjectures.io/results/8c083793-9c3c-4960-8a23-869e54fcb584/solution) is available. Nguyen and Walczak also give an [exposition and a stronger bound](https://arxiv.org/abs/2609.40192).

**The Hexagon connection is bibliographic, not a new reduction.** [Hexagon 2611.00344v1](https://hexagonmath.org/pdf/2611.00344v1), introduction and references 7–8, points to this framework while discussing projector-rank thresholds. It explicitly says its own exact-rank proof does not use the Kohlmeyer–Kruer theorem. Consequently, the proof below does not establish a new implication from that paper's main theorem. The explicit parameter hierarchy and calculations below are written out to make the complete argument inspectable without Lean or an external existence lemma.

## The statement to refute

The question asks whether, for every pair of integers \(r\ge4\), \(k\ge2\), there is a finite threshold \(f(k,r)\) such that every graph with chromatic number at least that threshold contains a subgraph with girth at least \(r\) and chromatic number at least \(k\).

We prove the following stronger counterexample statement.

**Theorem.** For every positive integer \(t\), there is a finite graph \(G\) with \(\chi(G)>t\) such that every subgraph of \(G\) containing no cycle of length four is six-colorable.

Taking \(r=5\), \(k=7\) then disproves the question completely. All graphs below are finite and simple. Subgraphs may delete both vertices and edges. Write \(e_F(X)\) for the number of edges of \(F\) with both endpoints in \(X\).

## 1. A base graph with two competing properties

We first construct an ordered graph \(F\) such that:

1. \(\chi(F)>2^t\).
2. Its orientation from earlier to later vertices has outdegree at most a fixed integer \(d\).
3. Every subgraph \(J\subseteq F\) with maximum degree at most \(K=d+\binom d2\) is four-colorable.

These properties will be proved together by a finite random construction.

Set

\[
Q=2^t,\quad C=32Q^2,\quad d=C-1,\quad
K=d+\binom d2,
\]
\[
D=2(K+1),\quad \eta=1/D,\quad
A=16K(K+1),\quad R=D+2.
\]

For \(0\le i<C\), put

\[
a_i=R^C-R^i,\qquad n_i=L^{a_i},
\]

where the integer \(L\ge2\) will be chosen sufficiently large. These are positive integer exponents, and the part sizes decrease rapidly. Take disjoint vertex parts \(V_i\) of sizes \(n_i\). Independently, for each vertex \(v\in V_i\) and each \(j>i\), choose one uniformly random vertex of \(V_j\), and join it to \(v\). There are no other edges. Order the parts by increasing index and orient every edge forward. Every vertex has at most \(C-1=d\) outgoing edges.

Let \(N=\sum_i n_i\). Since successive sizes decrease by at least a factor two,

\[
N\le2n_0,\qquad \sum_{j>i}n_j\le2n_{i+1}\quad(i<C-1).
\tag{1}
\]

### 1a. The chromatic number is large with probability tending to one

Give each vertex in \(V_i\) weight \(1/n_i\). The total vertex weight is \(C\). For a set \(I\), write

\[
\alpha_i=\frac{|I\cap V_i|}{n_i},\qquad
W(I)=\sum_i\alpha_i.
\]

Suppose \(W(I)\ge C/Q\), and let \(i\) be the first index with \(\alpha_i\ge1/(2Q)\). Such an index exists. Because all earlier densities are smaller than \(1/(2Q)\), and \(\alpha_i\le1\),

\[
\sum_{j>i}\alpha_j
>\frac{C}{2Q}-1
\ge\frac{C}{4Q}.
\tag{2}
\]

For a fixed candidate set on the parts \(i,i+1,\ldots,C-1\), independence requires every vertex in \(I\cap V_i\) to avoid the prescribed selected vertices in every later part. These choices are independent. Thus its probability of being independent is at most

\[
\prod_{j>i}(1-\alpha_j)^{|I\cap V_i|}
\le\exp\!\left(-|I\cap V_i|\sum_{j>i}\alpha_j\right)
\le\exp\!\left(-\frac{C n_i}{8Q^2}\right)
=e^{-4n_i}.
\tag{3}
\]

For each \(i\), there are at most \(2^{\sum_{j\ge i}n_j}\le2^{2n_i}\) candidate sets on these parts. A union bound therefore bounds the probability of any independent set of weight at least \(C/Q\) by

\[
\sum_{i=0}^{C-1}\exp\bigl(-(4-2\log2)n_i\bigr)
\le C e^{-2n_{C-1}}\longrightarrow0.
\tag{4}
\]

Every coloring with \(Q\) colors would have a color class of weight at least \(C/Q\). Consequently, with probability tending to one, \(\chi(F)>Q\).

### 1b. Small sets in earlier parts are sparse with probability tending to one

We claim that, simultaneously for every \(1\le i<C\),

\[
X\subseteq\bigcup_{j<i}V_j,\quad |X|\le A n_i
\quad\Longrightarrow\quad
e_F(X)\le(1+\eta)|X|
\tag{5}
\]

holds with probability tending to one.

Fix \(i\), write \(h=n_{i-1}\), and fix a set \(X\) of size \(x\ge1\) in these earlier parts. Every prescribed set of \(m\) edges within \(X\) has probability at most \(h^{-m}\) of appearing: all target parts have at least \(h\) vertices, and the required choices either are independent or conflict, in which case the probability is zero.

Let \(m=\lfloor(1+\eta)x\rfloor+1\). If \(m>\binom x2\), a violation is impossible. Otherwise, using \(\binom uv\le(eu/v)^v\), the probability that some violating \(X\) of size \(x\) exists is at most

\[
\binom Nx\binom{\binom x2}{m}h^{-m}
\le \left(\frac{eN}{x}\right)^x
       \left(\frac{ex}{h}\right)^m.
\tag{6}
\]

For sufficiently large \(L\), \(eA n_i/h\le1\). Since \(m>(1+\eta)x\), expression (6) is then at most

\[
\left[\frac{e^{2+\eta}N x^\eta}{h^{1+\eta}}\right]^x
\le b_i(L)^x,
\qquad
b_i(L)=2e^{2+\eta}A^\eta
 L^{a_0+\eta a_i-(1+\eta)a_{i-1}}.
\tag{7}
\]

The exponent in (7) is strictly negative. Indeed, our explicit parameter choices give

\[
a_0+\eta a_i-(1+\eta)a_{i-1}
=-1+R^{i-1}(1+\eta-\eta R)
=-1-\eta R^{i-1}<0.
\tag{8}
\]

Thus \(b_i(L)\to0\). Summing (7) over \(1\le x\le A n_i\) gives at most \(b_i(L)/(1-b_i(L))\) once \(b_i(L)<1\). There are only \(C-1\) indices. Their total failure probability tends to zero, proving (5).

By (4) and (5), for a sufficiently large finite integer \(L\) there is a realization \(F\) satisfying both properties. Fix one such realization.

### 1c. Every bounded-degree subgraph is four-colorable

Let \(J\subseteq F\) have maximum degree at most \(K\). We show that every nonempty induced subgraph of \(J\) has a vertex of degree at most three. This implies four-colorability by repeatedly deleting such a vertex and coloring in reverse order.

Suppose instead that \(J[S]\) has minimum degree at least four, for some nonempty set \(S\) of size \(s\). Choose the largest index \(i\) such that \(s\le A n_i\). This index exists by (1). Partition

\[
X=S\cap\bigcup_{j<i}V_j,\qquad Y=S\cap V_i,\qquad
Z=S\cap\bigcup_{j>i}V_j,
\]

and write their sizes as \(x,y,z\). If \(i=C-1\), then \(z=0\); otherwise maximality and (1) give

\[
z\le2n_{i+1}<\frac{2s}{A}
=\frac{s}{8K(K+1)}.
\tag{9}
\]

The same strict final bound holds when \(z=0\). By (5), including the vacuous case \(i=0\), \(e_F(X)\le(1+\eta)x\). The part \(Y\) is independent. Each vertex of \(X\) has at most one neighbor in \(Y\), while every vertex of \(Y\) has degree at most \(K\) in \(J\). Hence, for \(f=e_J(X,Y)\),

\[
f\le x,\qquad f\le Ky,
\qquad
f\le\frac{K(x+y)}{K+1}\le\frac{Ks}{K+1}.
\tag{10}
\]

All edges touching \(Z\) number at most \(Kz\). Combining (9), (10), and \(\eta=1/(2(K+1))\), we obtain

\[
\begin{aligned}
e_J(S)
&\le e_F(X)+f+Kz\\
&<(1+\eta)s+\frac{Ks}{K+1}+\frac{s}{8(K+1)}\\
&=\left(2-\frac{3}{8(K+1)}\right)s<2s.
\end{aligned}
\tag{11}
\]

But minimum degree at least four requires \(e_J(S)\ge2s\), a contradiction. This proves property 3 of the base graph.

## 2. Turn base edges into vertices

Let \(G\) have one vertex for each forward-oriented edge \((u,v)\) of \(F\). Two such vertices are adjacent precisely when the edges concatenate: \((u,v)\) is adjacent to \((v,w)\). This is the arc graph of the ordered base graph.

If \(G\) had a proper coloring with at most \(t\) colors, assign each base vertex \(v\) the set of colors of its outgoing arcs. For each base edge \(u\to v\), its color belongs to the set at \(u\), but cannot belong to the set at \(v\), since it is adjacent to every outgoing arc of \(v\). Adjacent base vertices therefore receive different sets. There are at most \(2^t\) such sets, contradicting \(\chi(F)>2^t\). Consequently,

\[
\chi(G)>t.
\tag{12}
\]

## 3. Four-cycle-free subgraphs need only six colors

Take any four-cycle-free subgraph \(H\subseteq G\). Deleted vertices can be restored as isolated vertices, so it suffices to consider spanning subgraphs.

Call an arc \((u,v)\) branching if, in \(H\), it has at least two neighbors of the form \((v,w)\). Let \(B\) be the branching arcs, and let \(J_B\subseteq F\) consist of their underlying base edges.

Fix a base vertex \(v\). There are at most \(d\) outgoing base arcs at \(v\). Each branching incoming arc \((u,v)\) has a pair of distinct outgoing neighbors in \(H\). Choose one such unordered pair for each incoming branching arc. No two incoming branching arcs can choose the same pair: together with those two outgoing arcs they would make a four-cycle in \(H\). All four vertices are distinct because incoming and outgoing arcs at \(v\) cannot coincide. Therefore there are at most \(\binom d2\) incoming branching arcs at \(v\). It follows that

\[
\Delta(J_B)\le d+\binom d2=K.
\tag{13}
\]

By property 3, \(J_B\) has a proper four-coloring. Color each branching arc \((u,v)\) by the color of its tail \(u\). If branching arcs \((u,v)\) and \((v,w)\) are adjacent, then \(uv\) is an edge of \(J_B\), so their assigned colors differ. This properly colors \(H[B]\) with four colors.

For the remaining arcs, orient adjacency by concatenation,

\[
(u,v)\longrightarrow(v,w).
\]

Every nonbranching arc has at most one outgoing neighbor. This orientation is acyclic: along a directed walk, the indices of the base parts strictly increase. The underlying graph on nonbranching arcs is a forest. Indeed, an undirected cycle would have as many edges as vertices; outdegree at most one would force every vertex on that cycle to have outdegree exactly one along it, creating a directed cycle. Thus the nonbranching arcs admit a two-coloring.

Use disjoint palettes for the two classes. This gives

\[
\chi(H)\le4+2=6.
\tag{14}
\]

Equations (12) and (14) prove the theorem.

## 4. Resolution of the original quantified question

Suppose a finite threshold \(f(7,5)\) existed. Apply the theorem with an integer \(t\ge\max\{1,f(7,5)\}\). The resulting \(G\) exceeds that threshold, but every subgraph of girth at least five contains no four-cycle and hence is six-colorable. None can have chromatic number at least seven. This contradiction proves that the required threshold does not exist. **Erdős 108 has a negative answer.**

The proof covers every proposed finite threshold and arbitrary vertex and edge deletions. It uses no unproved graph-existence input, finite computational search, or Lean verification. Its conclusion is already known; no new breakthrough or priority is claimed.
