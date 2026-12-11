# The quadratic residue graph of one primitive cube-sum fiber

Assume that every rational prime dividing the fixed integer \(N>1\) is \(1\bmod12\). Arbitrary valuations are permitted. Choose \(\omega^2+\omega+1=0\). For each \(p\mid N\) write \(p=\pi_p\bar\pi_p\) in \(\mathbb Z[\omega]\), with \(\pi_p\equiv1\bmod4\). This is always possible. First multiply a generator by a unit to make it \(1\bmod2\), since the three cubic roots of unity represent \(\mathbb F_4^\times\). Modulo four it is \(1+2a\), where \(\operatorname{N}(\pi_p)=p\equiv1\bmod4\) implies \(\operatorname{Tr}_{\mathbb F_4/\mathbb F_2}(a)=0\). Thus \(a=0\) or \(1\), and changing the sign if needed gives the normalization. The conjugate generator also satisfies it.

Make an undirected graph \(G\) on all \(2\omega(N)\) generators, with an edge \(v w\) between distinct vertices precisely when \(w\bmod v\) is a quadratic nonresidue. The predicate is symmetric by quadratic reciprocity in the Eisenstein field. In detail the global product formula for the Hilbert symbol of the two generators has possible contributions only at their two odd places and the unique place above two. At two, adjoining the square root of a unit \(1+4a\) is unramified or trivial: the polynomial \(T^2+T-a\) is separable modulo two and its roots give \((\sqrt{1+4a}-1)/2\). An unramified quadratic character is trivial on units. The complex place contributes one. The two remaining symbols thus agree, and conjugation is a graph automorphism. [Hilbert’s product formula](https://wwwf.imperial.ac.uk/~anskor/arith_geom_files/TCCnotes.pdf)

## Which branches do the bridges determine?

For a primitive positive solution put \(s=x+y,\ \alpha=x+\omega y\). The three integral elements
\[
        U=s,\qquad V=\omega\alpha,\qquad W=\omega^2\bar\alpha
\]
sum to zero and multiply to \(N\). At every vertex \(v\) exactly one factor vanishes: otherwise the pairwise determinants of the three linear forms give a divisor of \(3xy\), impossible for a prime of \(N\) by primitivity and \(3\nmid N\). Give \(v\) the color of that one factor. Conjugation fixes \(U\) and interchanges \(V,W\). Write \(e_v=v_p(N)\), where \(v\mid p\). At \(v\) the product of the two factors of other colors is a square unit since their ratio is \(-1\) and \(p\equiv1\bmod4\). Every Eisenstein unit is a square modulo \(v\) because \(p\equiv1\bmod12\). Consequently, with \(a_{vw}\) the edge indicator,
\[
       \sum_{w:\operatorname{color}(w)\ne\operatorname{color}(v)}
               e_w a_{vw}=0\quad\text{in }\mathbb F_2.                    \tag{1}
\]

On the subgraph \(G_o\) induced by vertices of odd valuation, the edges joining unlike colors therefore form a graph of even degree at every vertex. Every edge of such a subgraph belongs to a cycle. In particular **both endpoints of every bridge of \(G_o\) have the same color**. Consider the connected components of the spanning graph having only its bridges as edges; isolated vertices count as components. A conjugation-stable component is forced to have color \(U\). Each pair of components exchanged by conjugation gives just two choices for its neutral support, according as both are \(U\) or neither is. If all valuations are odd and \(b\) denotes the number of pairs of exchanged components, then
\[
                      R_*(N)\le 2^{b+1}.                                 \tag{2}
\]
Indeed the set of neutral rational primes determines \(s\), as each contributes its entire valuation. Then \((x-y)^2=(4N/s-s^2)/3\) fixes at most one unordered pair. Thus \(b=O(\log\log N)\) is a polylogarithmic criterion regardless of the rank or the number of prime factors. For example when \(G_o=G\) is a connected tree, every vertex is neutral, so \(s=N\); the positive inequality \(s^3\le4N\) rules this out for \(N>2\).

For even-valued primes, first fix any conjugation-equivariant odd-vertex coloring satisfying (1). For an even vertex \(v\), let \(b_U,b_V,b_W\) be the parities of its edges to odd vertices of the three respective colors. Equation (1) permits a candidate color \(j\) exactly when \(b_j=b_U+b_V+b_W\). When the three bits differ, only one color occurs once and it is that uniquely permitted color. When all three equal, every color passes. Conjugate vertices give equivalent tests. If \(h_{\rm free}\) rational even-valued primes have constant signatures, this odd coloring contributes at most \(2^{1+h_{\rm free}}\) ordered pairs. Summing over odd colorings is valid even when distinct colorings give the same candidate \(s\). There are at most \(3^b\) possible odd colorings after the bridge constraints. In (2) one uses the sharper count \(2^b\) directly when there are no even-valued vertices.

## What test remains after specifying a candidate divisor?

Suppose all the valuations are odd. Use the rational prime indices \(i,j\) and define, over \(\mathbb F_2\),
\[
 A_{ij}=a_{\pi_i,\pi_j},\qquad B_{ij}=a_{\pi_i,\bar\pi_j},
 \qquad L_{ij}=A_{ij}+B_{ij}\ (i\ne j),\qquad L_{ii}=0 .
\]
Both \(A\) and \(B\) are symmetric by reciprocity and conjugation. The off-diagonal \(L_{ij}\) is the ordinary quadratic nonresidue bit of \(p_j\bmod p_i\). Put \(S=\{i:p_i\mid s\}\), \(T=S^c\). The neutral equations are \(\sum_{j\in T}L_{ij}=0\) for each \(i\in S\), the usual discriminant square test at the rational support primes. On \(T\), denote by \(\eta_i\in\mathbb F_2\) which orientation has \(V\) at \(\pi_i\). The two conjugate versions of (1) are equivalent, and give the linear system
\[
 \sum_{\substack{j\in T\\ j\ne i}}L_{ij}(\eta_i+\eta_j)
      =\sum_{j\in S}L_{ij}+\sum_{j\in T} B_{ij},\qquad i\in T .     \tag{3}
\]
At a different nonneutral \(j\) the edges to its unlike-colored vertex contribute \(B_{ij}\) for equal orientations, \(A_{ij}\) for opposite orientations. At \(j=i\) the conjugate vertex contributes \(B_{ii}\). This proves (3). Thus each proposed divisor can be tested by solving a graph Laplacian system over \(\mathbb F_2\), retaining just those whose right side is orthogonal to its kernel. One can run this on the actual prime factors of \(N\) alongside the [cubic-residue linear system](cubic-residue-matrix.md). In particular, the bridge relations on the ternary cubic words are linear equations \(w_i=\pm w_j\) or \(w_i=0\), so they may also be imposed before applying that code bound.

Summing (3) over \(T\) cancels the Laplacian and all off-diagonal \(B\) terms. Symmetry and the neutral equations cancel the \(S,T\) cut. Therefore \(\sum_{i\in T}B_{ii}=0\). The diagonal spin is explicit:
\[
 (-1)^{B_{ii}}=\left(\frac{-3}{p_i}\right)_4 ,
 \qquad \prod_{i\in T}\left(\frac{-3}{p_i}\right)_4=+1.              \tag{4}
\]
Here the quartic symbol at a quadratic residue is \(+1\) for a fourth power, \(-1\) otherwise. To verify it let \(\pi=a+b\omega\equiv1\bmod4\). Modulo \(\pi\), \(\bar\pi=-b(\omega-\bar\omega)\) and \((\omega-\bar\omega)^2=-3\). Since \(p\equiv1\bmod4\), it remains to show \((b/p)=1\). Any odd \(\ell\mid b\) has \(p\equiv a^2\bmod\ell\), with \(\ell\nmid a\). Quadratic reciprocity makes \((\ell/p)=1\). For the factor two, \(4\mid b\) and \(p=a^2-ab+b^2\): if \(v_2(b)>2\), then \(p\equiv1\bmod8\), whereas \(v_2(b)=2\) is already even. The sign of \(b\) has no effect. This proves (4). In particular when \(A_{ij}=B_{ij}=0\) off the diagonal, every prime with \((-3/p_i)_4=-1\) is forced into \(s\), even though all rational cross-prime square tests pass.

## Does the joint test eliminate any divisors of an actual represented integer?

Take \(N=48{,}802{,}741=13\cdot37\cdot241\cdot421\). The only divisors in \([N^{1/3},(4N)^{1/3}]\) are \(421\) and \(481=13\cdot37\). Both pass all rational support-prime discriminant tests and the scalar quartic product (4). Choose the normalized generators in the displayed prime order with coefficient pairs \((-3,-4),(-7,-4),(-15,-16),(1,-20)\). The two relevant matrices are
\[
 B=\begin{pmatrix}1&1&1&1\\1&0&0&1\\1&0&1&0\\1&1&0&1\end{pmatrix},
 \qquad
 L=\begin{pmatrix}0&1&1&1\\1&0&1&1\\1&1&0&0\\1&1&0&0\end{pmatrix}.
\]
For candidate \(481\), the nonneutral set is \(T=\{241,421\}\). Its Laplacian is zero and the right side of (3) is \((1,1)\), so no orientations work. Candidate \(421\) gives the unique unordered positive pair \(\{56,365\}\). Direct modular exponentiation on all eight Eisenstein vertices and enumeration of the \(3^4\) possible prime labels gave exactly the two mutually conjugate feasible words in the real interval. This proves \(R_*(48{,}802{,}741)=2\) and illustrates a loss invisible to separate rational square tests and their single quartic parity product.

For general all-split input many edges of \(G_o\) can lie on cycles. Equation (1) allows all cycle-edge sets compatible with a three-coloring, and (3) only filters specified neutral sets. Neither gives a uniform bound on their number for arbitrary \(N\).

