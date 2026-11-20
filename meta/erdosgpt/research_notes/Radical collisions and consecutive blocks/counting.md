# How many pairs of consecutive products have equal radicals?

## What does the 1980 question ask, and what is known unconditionally?

### Takeaway

Let \(B_h(n)=\prod_{j=0}^{h-1}(n+j)\), and let \(F_{k,\ell}(X)\) count the pairs of positive integers \(x<y\le X\) with \(\operatorname{rad}B_k(x)=\operatorname{rad}B_\ell(y)\). For the counting problem Erdős published in 1980, an explicit quadratic–cubic polynomial family gives

\[
  F_{2,2}(X)\ \ge\ \frac{\sqrt[3]{4}}3 X^{1/3}-O(1).
\tag{1}
\]

Under Vojta's conjecture with a truncated counting function on \(\mathbb P^1\times\mathbb P^1\), this family supplies the entire leading term. The proof appears below. [Erdős's 1980 paper, pp. 391–392](https://www.renyi.hu/~p_erdos/1980-11.pdf) · [Vojta, Conjecture 22.5(b)](https://math.berkeley.edu/~vojta/cime/cime.pdf#page=77)

### Cited findings

- Erdős uses the strict cutoffs \(1<n<m<X\). He exhibits infinitely many solutions of \(2n(n+1)=m(m+1)\) by the Pell equation and asks for an estimate of the number with equal prime supports. His counting question imposes no disjointness condition. For the asymptotics below either convention for the upper endpoint gives the same conclusion by replacing \(X\) with the appropriate integer. The endpoint \(x=1\) yields no further pair, because two consecutive positive powers of two must be \(1,2\). [Erdős, 1980, p. 392](https://www.renyi.hu/~p_erdos/1980-11.pdf)
- Lebowitz-Lockard's Theorems 5 and 10 bound \(F_{k,\ell}(X)\) by \(X^{1+o(1)}\) for fixed \(k,\ell>1\); §4 explicitly asks about a power saving. The workspace paper proves the unconditional upper bound \(F_{k,\ell}(X)\ll_{k,\ell,\epsilon}X^{2/3+\epsilon}\). The ordered catalog problem \(\#931\) requires both lengths to be at least three. [Lebowitz-Lockard, §4](https://arxiv.org/html/2507.09899v1#S4) · [Workspace counting proof](../../reports/Erdos%20931%20-%20counting%20pairs%20with%20equal%20radicals.md) · [Erdős Problems AI entry](https://erdosproblems.ai/wiki/problems/diophantine_problems/E0931)

### Inferences

Set
\[
 x_u=\frac{u^2-4}{3},\qquad y_u=\frac{u^3-3u-2}{4}.
\tag{2}
\]
The factorizations are
\[
 x_u+1=\frac{u^2-1}{3},\qquad
 y_u=\frac{(u-2)(u+1)^2}{4},\qquad
 y_u+1=\frac{(u+2)(u-1)^2}{4}.
\tag{3}
\]
Hence every prime other than \(2,3\) divides both products or neither. For positive integral starts both products are even. The first start is integral exactly when \(3\nmid u\), and the second is integral exactly when \(4\nmid u\). For \(3\nmid u\), both \(u^2-1\) and \(u^2-4\) are divisible by three, so \(3\mid B_2(y_u)\). The first product contains a three after division by nine exactly when \(u^2\equiv1,4\bmod9\). Consequently the full integral conditions for large positive \(u\) are
\[
 u\equiv1,2,3\bmod4,\qquad u\equiv1,2,7,8\bmod9 .
\tag{4}
\]
They give 12 residue classes modulo 36. For all sufficiently large positive \(u\), \(x_u<y_u\), even with disjoint blocks. The largest admissible cutoff from \(y_u\le X\) is \((4X)^{1/3}+O(1)\). Each \(u\) gives a different \(x_u\). Equations (2)–(4) therefore give (1). For example \(u=7\) gives \((15,80)\) with radical \(30\), and \(u=10\) gives \((32,242)\) with radical \(66\). The key polynomial in (2) is the standard cubic Chebyshev polynomial after rescaling. Its role in the uniqueness proof is explained below. [Definitions of the counting problem](https://arxiv.org/html/2507.09899v1#S4)

The superficially similar substitution \(z=4x(x+1)\) gives \(B_2(z)=4B_2(x)(2x+1)^2\). Since \(\gcd(2x+1,x(x+1))=1\), every \(x\ge1\) introduces at least one new prime. In (3), both extra linear factors already divide \(B_2(x_u)\) outside the explicitly checked primes. [Erdős's equal-support condition](https://www.renyi.hu/~p_erdos/1980-11.pdf)

### Gaps

I found no previous publication stating (1), the family (2) for this counting question, or the asymptotic below. Searches included the 1980 original, Lebowitz-Lockard's cited literature, equal-radical product queries and several numerical members of (2). The polynomial identities themselves are classical Chebyshev identities. The presently established unconditional bounds leave a gap between exponents \(1/3\) and \(2/3\). [Lebowitz-Lockard](https://arxiv.org/abs/2507.09899) · [Prior power-saving estimate](../../reports/Erdos%20931%20-%20counting%20pairs%20with%20equal%20radicals.md)

## Does a standard conjecture give the sharp asymptotic for all pairs?

### Takeaway

**Theorem.** Assume Vojta's Conjecture 22.5(b) for rational points of \(\mathbb P^1\times\mathbb P^1\) and the marked fibres corresponding to the two blocks. For each \(\epsilon>0\),
\[
 F_{2,2}(X)=\frac{\sqrt[3]4}{3}\,X^{1/3}
               +O_\epsilon(X^{1/4+\epsilon}).
\tag{5}
\]
The following argument counts all positive pairs, including every exceptional curve and every permitted starting position. [Vojta, Definition 22.4 and Conjecture 22.5(b)](https://math.berkeley.edu/~vojta/cime/cime.pdf#page=77)

### Cited findings

- With \(k+1\) marked vertical fibres and \(\ell+1\) marked horizontal fibres, including both fibres at infinity, the divisor \(K+D\) has bidegree \((k-1,\ell-1)\). At positive integral \((x,y)\) with equal radical \(R\), each finite prime dividing \(R\) contributes once to the truncated counting function, even when the reduction belongs to both a vertical and a horizontal fibre. Thus \(N^{(1)}=\log R+O(1)\). [Vojta's conjecture](https://math.berkeley.edu/~vojta/cime/cime.pdf#page=77) · [Detailed surface calculation](../../reports/Erdos%20931%20-%20polynomial%20graphs%20and%20conics.md)
- Pila bounds integer points in a box of side \(O(X)\) on an absolutely irreducible plane curve of degree \(d\ge2\) by \(O_{d,\epsilon}(X^{1/d+\epsilon})\). Siegel's theorem makes integral points finite unless the normalization has genus zero and at most two geometric points at infinity. [Pila, theorem on p. 1](https://people.maths.ox.ac.uk/pila/alcurves.pdf) · [Alvanos, Bilu and Poulakis, §1](https://arxiv.org/abs/0907.2097)
- If complex polynomials \(f,g\) of the same positive degree have identical inverse images of \(\{-1,1\}\) as sets, then \(g=\pm f\). In Pakovich's Theorem 1 the common preimage needs at least \(\operatorname{lcm}(\deg f,\deg g)\) elements. For degree \(d\), two marked fibres have at least \(2d-(d-1)=d+1\) distinct points, since \(f'\) has degree \(d-1\). The theorem gives an affine change in the values, and an affine map permuting \(\{-1,1\}\) is multiplication by \(1\) or \(-1\). [Pakovich, introduction and Theorem 1](https://arxiv.org/pdf/math/0603452)

### Inferences

**1. Points outside a fixed algebraic set.** For any fixed \(\delta>0\), Vojta gives, outside a proper closed set and with constants depending on \(\delta\),
\[
 \log R\ge(1-\delta)(\log x+\log y)-O_\delta(1).
\tag{6}
\]
Put \(H=\log x+\log y\). Since \(R\le x(x+1)\le 2x^2\), (6) gives \(y/x\ll_\delta e^{\delta H}\). Thus both positive integers
\[
 E_x=\frac{x(x+1)}R,\qquad E_y=\frac{y(y+1)}R
\]
are \(O_\delta(e^{2\delta H})=O_\delta(X^{4\delta})\). Write \(a/b=E_x/E_y\) in lowest terms. Then \(a<b\), \(a,b\le T\) with \(T=O_\delta(X^{4\delta})\).

For each such ratio put \(U=2x+1,\ V=2y+1,\ \theta=\sqrt{a/b}\). The equation \(b(U^2-1)=a(V^2-1)\) gives
\[
 0<U/V-\theta=\frac{1-a/b}{V^2(U/V+\theta)}
                     \le\frac1{\theta V^2}.
\tag{7}
\]
In \(Q\le V<2Q\), distinct slopes are separated by at least \(1/(4Q^2)\), so there are \(O(1+\theta^{-1})\) slopes. Each slope \(r/s\) in lowest terms contributes at most one positive pair, since \(U=rw,V=sw\) implies \((br^2-as^2)w^2=b-a>0\). Summing over dyadic \(Q\) and using \(\sum_{1\le a<b\le T}\sqrt{b/a}\ll T^2\) bounds all such pairs by \(O_\delta(X^{8\delta}\log(2X))\). Take, for example, \(\delta=1/64\). [Earlier ratio-counting argument](../../reports/Erdos%20931%20-%20counting%20pairs%20with%20equal%20radicals.md)

**2. Points on exceptional curves.** The closed exceptional set has finitely many irreducible components. A component which is distinct from a Galois conjugate contributes only finitely many rational points, by Bézout. Every component of degree at least four contributes \(O_\epsilon(X^{1/4+\epsilon})\) by Pila. It remains to consider fixed affine curves of degree at most three. Constant-coordinate curves have only finitely many pairs by the fixed-support \(S\)-unit equation for two consecutive integers. [Pila](https://people.maths.ox.ac.uk/pila/alcurves.pdf) · [Siegel and integral points](https://arxiv.org/abs/0907.2097)

For any such curve with infinitely many pairs, Siegel and the existence of a nonsingular rational point identify the smooth completion with \(\mathbb P^1_{\mathbb Q}\); at most two geometric points are poles of the coordinates. A two-pole curve contributes \(O((\log X)^{c_C})\) for some fixed \(c_C\). Here are the integrality details. Over a fixed number field \(K\) splitting the poles, choose a linear fractional coordinate \(w\) taking them to \(0,\infty\). Outside finitely many places \(S\), homogeneous numerator–denominator pairs for \(x(t),y(t)\) have good reduction and coprime reductions. Normalize each rational parameter \(t\) primitively at such a place. Integrality of \(x,y\) forces their denominators to be units, and thus both pole-defining linear forms to be units. After enlarging \(S\) to absorb fixed coefficients, \(w(t)\) is an \(S\)-unit. Moreover \(h(w(t))\ll\log(2X)\): for a nonconstant rational coordinate function of degree \(d\), \(h(x(t))=d h(t)+O_C(1)\). The logarithms of the absolute values of \(S\)-units form a fixed finite-rank lattice modulo torsion, giving the asserted polylogarithmic bound. [Alvanos, Bilu and Poulakis, arithmetic classification of the two-pole case](https://arxiv.org/abs/0907.2097)

If there is one pole, it is rational; send it to infinity. Write \(x=f(t),y=g(t)\) with \(f,g\in\mathbb Q[t]\). The larger polynomial degree equals the plane degree, by intersecting the birational parametrization with a generic affine line. All rational \(t\) producing integral \(x,y\) have bounded denominators: if \(A(t)=cf(t)\in\mathbb Z[t]\), \(t=a/b\) in lowest terms, reduction of \(b^{\deg A}A(a/b)\) modulo \(b\) shows \(b\) divides the leading coefficient of \(A\). A fixed multiple \(z\) of \(t\) is therefore integral. [One-pole parametrization](https://arxiv.org/abs/0907.2097)

If \(f(f+1)\) and \(g(g+1)\) have different sets of complex zeros, one of their rational irreducible factors is absent from the other product. After the fixed parameter rescaling and clearing constants, let that irreducible polynomial be \(J(z)\in\mathbb Z[z]\). Outside finitely many primes dividing those constants or its nonzero resultant with the other product, a prime of \(J(z)\) would occur on only one side. Thus \(J(z)\) has all prime factors in a fixed finite set, apart from finitely many zeros. Since \(|J(z)|\le X^{O_C(1)}\), it has only \(O_C((\log(2X))^{c_C})\) possible values, each with at most \(\deg J\) parameters. [Resultant argument for mismatched factors](../../reports/Erdos%20931%20-%20polynomial%20graphs%20and%20conics.md)

**3. Classifying exact equality of the zero sets through degree three.** Center the values, putting \(F=2f+1,G=2g+1\). Then \(F^{-1}(\{-1,1\})=G^{-1}(\{-1,1\})\). If both degrees are equal, Pakovich's result gives \(G=\pm F\), incompatible with distinct ordered positive starts. A linear polynomial has only two marked preimages, while a polynomial of degree \(d\ge2\) has at least \(d+1\). This leaves degrees two and three. In an infinite sequence of positive integer pairs with \(x<y\), the cubic must come later, since \(|t|\) tends to infinity. [Pakovich, Theorem 1](https://arxiv.org/pdf/math/0603452)

The common preimage set must have exactly four elements. Both finite critical points of the cubic are therefore above the marked values, counted with multiplicity. A cubic with a triple point in one marked fibre has preimage set consisting of a center and the vertices of an equilateral triangle. This set cannot be symmetric about any point: its only possible symmetry center is its centroid, and negation about the centroid fails to preserve the three vertices. The quadratic's preimage set is centrally symmetric by completing its square. Hence the cubic has two distinct critical points, one in each marked fibre. A single degree-three fibre cannot contain two double roots.

Choose an affine parameter \(t'\) putting those two critical points at \(-1/2,1/2\). Integration of the derivative, with the two critical values prescribed, gives \(G=\pm(4{t'}^3-3t')\). Its four marked preimages are precisely \(\{-1,-1/2,1/2,1\}\). Their symmetry center is zero, forcing \(F\) to be even. Its values on the two pairs must be different, which gives \(F=\pm(8{t'}^2-5)/3\). Write \(u=2t'\). If the original coordinates are rational, these formulas make \(u^2\) and \(u(u^2-3)\) rational, so \(u\in\mathbb Q\) except for the fixed case \(u^2=3\). Since \(F\) is an odd integer, \(u^2\) is an integer (explicitly, \((3(\pm F)+5)/2\)); a rational number whose square is integral is integral. For \(|u|\) sufficiently large the earlier positive coordinate forces \(F=(2u^2-5)/3\). Absorb the sign of \(G\) into \(u\), and positivity then chooses \(u>0\). Consequently every large integral point with exact marking is in (2). [Target and degree conventions](https://arxiv.org/html/2507.09899v1#S4)

The number of members of (2) equals \(\sqrt[3]4\,X^{1/3}/3+O(1)\) by (4). All pairs outside this family have already been counted with error \(O_\epsilon(X^{1/4+\epsilon})\). This proves (5).

### Gaps

The truncation in (6) is essential because the same prime divides both block products. Ordinary \(abc\) applied to each coordinate separately gives no such inequality with a single copy of the common radical and the sum of both heights. No unconditional proof of (5) was found. [Vojta, original truncated-counting formulation](https://arxiv.org/abs/math/9806171)

## How does the same argument apply to other published block-length variants?

### Takeaway

The variants with an earlier triple or quadruple and a later pair have exact conditional leading terms
\[
 F_{3,2}(X)=X^{1/2}+O_\epsilon(X^{1/3+\epsilon}),\qquad
 F_{4,2}(X)=\sqrt{2}\,X^{1/2}+O_\epsilon(X^{1/3+\epsilon}).
\tag{8}
\]
Both leading terms come from universal polynomial factorizations giving the displayed lower bounds unconditionally up to an \(O(1)\) endpoint error. [Lebowitz-Lockard, Theorem 10 and Conjecture 11](https://arxiv.org/html/2507.09899v1#S4)

### Cited findings

- Lebowitz-Lockard's Conjecture 11 states finiteness for every fixed pair of lengths greater than one other than \((2,2)\), with the earlier start smaller. Erdős and Straus already recorded the elementary triple and quadruple factorizations used below on page 64 of their 1977 paper. Both supply counterexamples to Conjecture 11, and the triple–pair example also appears in the workspace paper. The modern ordered \(\#931\) requires the smaller length to be at least three. [Erdős and Straus, p. 64](https://www.renyi.hu/~p_erdos/1977-18.pdf#page=2) · [Conjecture 11](https://arxiv.org/html/2507.09899v1#S4) · [Earlier triple–pair example](../../reports/Erdos%20931%20-%20equal%20prime%20factors%20in%20disjoint%20intervals.md) · [Ordered catalog entry](https://erdosproblems.ai/wiki/problems/diophantine_problems/E0931)

### Inferences

For \(k=3\) set \(y=x(x+2)\), so \(y+1=(x+1)^2\). Then \(B_2(y)=(x+1)B_3(x)\), with equal prime support for every positive \(x\). For \(k=4\) set
\[
 y=x(x+3)/2,\qquad y+1=(x+1)(x+2)/2.
\]
These are consecutive integers, and \(4B_2(y)=B_4(x)\). The prime two divides \(B_2(y)\) outright, giving exact radical equality for all \(x\). Counting \(y\le X\) gives the main terms of (8).

Erdős and Straus also proposed on the same page that \(A(n,k)=t A(m,\ell)\), with \(A(n,k)=B_k(n+1)\) and \(m\ge n+k\), should have finitely many solutions for each rational \(t\) if both lengths exceed one and at least one exceeds two. Their quadruple factorization gives \(A(n,4)=4A((n^2+5n+2)/2,2)\) for every \(n\ge2\), in this exact order. This simple counterexample uses their published identity. [Erdős and Straus, p. 64](https://www.renyi.hu/~p_erdos/1977-18.pdf#page=2)

For full upper asymptotics, Vojta outside its exceptional closed set gives
\[
 (k-1)\log x+(\ell-1)\log y\le \log R+
   \delta(\log x+\log y)+O_\delta(1),
\qquad
\log R\le\min(k\log x,\ell\log y)+O_{k,\ell}(1).
\tag{9}
\]
If \((k-1)(\ell-1)>1\), only finitely many points lie outside the exceptional set for sufficiently small fixed \(\delta\). To see this, normalize \(\log x,\log y\) by their sum. On the compact unit segment the two limiting inequalities \((\ell-1)\log y\le\log x\) and \((k-1)\log x\le\log y\) cannot hold together. The positive separation persists for all sufficiently small \(\delta\). [Vojta, Conjecture 22.5(b)](https://math.berkeley.edu/~vojta/cime/cime.pdf#page=77)

All components of degree at least three now cost \(O_\epsilon(X^{1/3+\epsilon})\) by Pila. The previous two-pole and mismatched-factor arguments cover those cases on lines and conics. In the one-pole exactly marked case both degrees cannot be two, since \(k\ge3\) marks on a quadratic produce at least \(2k-1\ge5\) distinct preimages and the later two marks produce at most four. Two linear coordinates give different numbers of marked points. A quadratic earlier and linear later cannot have \(x<y\) for arbitrarily large parameters. Thus the earlier coordinate is linear, and the later coordinate is a quadratic polynomial in it. Its full preimage of \(\{0,-1\}\) consists of the \(k\) earlier marked values \(0,-1,\ldots,-k+1\). Reflection about their center exchanges endpoints. For \(k=3\) the endpoint pair must be one fibre and the middle point the other. For \(k=4\) the outer and inner pairs are the fibres. Interpolation gives precisely the displayed quadratics or their negative complements. Only the displayed orientation is positive for large \(x\). This completes (8). [Pila's uniform curve bound](https://people.maths.ox.ac.uk/pila/alcurves.pdf)

**A uniform divisor-ratio count for the separate 1977 density question.** Let \(f(n,k)\) be the least \(m>n\) with \(A(n,k)\mid A(m,k)\). The following determinant argument gives, for every fixed \(k\ge2\) and \(q\ge2\),
\[
 \#\{N\le n<2N:A(m,k)=qA(n,k)\text{ for some integer }m>n\}
 \ll_k\log(2q) \qquad(N\ge1).
\tag{10}
\]
Consequently, for every \(C>1/k\), almost all \(n\) satisfy
\[
 f(n,k)>\frac{n^{1+1/k}}{(\log n)^C}.
\tag{11}
\]
This proves the density-one form of the superlinear lower bound asked for in 1977, for every \(0<\delta<1/k\). The constants in (10) may depend on \(k\). [Erdős and Straus, question on p. 64](https://www.renyi.hu/~p_erdos/1977-18.pdf#page=2)

Write \(B(u)=A(u,k)\), \(t=q^{1/k}\), and \(w(u)=B(u)^{1/k}\) on the positive axis. The unique positive solution \(v=g_t(u)\) of \(w(v)=tw(u)\) has a Laurent expansion
\[
 g_t(u)=tu\sum_{j\ge0}a_j(t)u^{-j},\qquad |a_j(t)|\le L^{j+1},
\tag{12}
\]
for \(u\) sufficiently large, with \(L\ge2\) depending only on \(k\). Indeed \(w(u)=u\phi(1/u)\) with \(\phi(z)=\prod_{i=1}^k(1+iz)^{1/k}\) holomorphic near zero and \(\phi(0)=1\). The holomorphic inverse function theorem applied to \(z/\phi(z)\) gives \(w^{-1}(s)=s\psi(1/s)\) on this branch near positive infinity. Thus the factor \(g_t(u)/(tu)\) equals \(\phi(z)\psi(z/(t\phi(z)))\) at \(z=1/u\). For \(t\ge1\) these functions are uniformly bounded on a fixed disk about zero. Cauchy's estimates give (12). Enlarge \(L\) so that the series holds for all \(u\ge4L\).

The real determinant method gives a particularly short count here because the branch in (12) is nearly linear. Work on \(u\in[N,2N]\), \(N\ge4L\). Fix an integer \(D\ge1\), write \(M=2D+1\), \(S=D(D+1)/2\), \(E=D(2D+1)\), and take the \(M\) monomials
\[
 1,u,\ldots,u^D,\quad v,uv,\ldots,u^{D-1}v .
\]
Evaluate them at \(M\) distinct integer points of our graph from an interval of length \(h\). From the column \(u^{i-1}v\) for \(1\le i\le D\), subtract its polynomial part in (12), an available linear combination of the first \(D+1\) columns. The remaining terms have the form \(t a_{i+j}(t)u^{-j}\), \(j\ge1\). In the multilinear expansion of the determinant \(\Delta\), only tuples \(j_1,\ldots,j_D\) with distinct indices contribute. Thus \(J=\sum_i j_i\ge S\). Rescaling \(u=Nx\) leaves a factor \(N^{S-J}\). [Bombieri and Pila's real determinant method](https://people.maths.ox.ac.uk/pila/Ovals.pdf)

For completeness, the determinant of the rescaled monomials at \(x_r\in[1,2]\) has absolute value at most
\[
 M!\,2^E(5/2)^S 2^J(h/N)^E .
\tag{13}
\]
Pass from evaluation rows to the rows of Newton divided differences at the first \(s+1\) nodes, \(0\le s<M\). This factors out the Vandermonde in the \(M\) nodes, of absolute value at most \((h/N)^E\). For a monomial \(x^e\), its divided difference of order \(s\) is bounded by the maximum of its \(s\)-th derivative divided by \(s!\). On complex circles of radius \(1/2\) about points of \([1,2]\), Cauchy's estimate bounds this by \(2^s(5/2)^e\) for \(e\ge0\), and by \(2^s2^{|e|}\) for \(e<0\). Expanding the remaining \(M\)-row determinant gives (13).

The coefficients contribute at most \(t^D L^{S+D+J}\). Since \(N\ge4L\) and \(J\ge S\), \(N^{S-J}(2L)^J\le(4L)^S2^{-J}\). Summation is absolute and \(\sum_{j_1,\ldots,j_D\ge1}2^{-J}=1\). The resulting bound, uniformly for every integer \(D\), is
\[
 |\Delta|\le t^D(K_kh/N)^E
\tag{14}
\]
for a constant \(K_k\ge1\) depending only on \(k\). In fact all the fixed factors from (13) and the coefficient bounds are at most \(K_k^E\), since \(M!^{1/E}\) is bounded independently of \(D\) and \(S,D\le E\).

Take \(D=\lceil\log(2t)\rceil\) and \(h=N/(3K_k)\). Then \(t^{D/E}=t^{1/(2D+1)}\le e^{1/2}<3\), so every such integral determinant vanishes. If there are fewer than \(M\) points on this short interval, their number is \(O(D)\). Otherwise every \(M\)-row minor vanishes and one nonzero polynomial \(P(u)+Q(u)v\) of degree at most \(D\) contains all its points. This polynomial has no common component with \(B(v)-q B(u)\). A vertical line does not divide the latter since \(B(v)\) is monic. Any other common component would give an identity \(B(R(u))=q B(u)\) for a rational function \(R=-P/Q\). A finite pole of \(R\) would be a pole of the left-hand side. Thus \(R\) is polynomial and comparison of degrees makes it affine. Its permutation of \(\{-1,\ldots,-k\}\) has real slope \(1\) or \(-1\), by the diameter of that finite set, and the leading coefficients then force \(|q|=1\). Bézout bounds the number of points by \(kD\). The \(O_k(1)\) intervals completing \([N,2N]\) prove (10). For \(N<4L\) the trivial bound on the number of starting integers suffices. [Bézout and the integral-point determinant argument](https://people.maths.ox.ac.uk/pila/alcurves.pdf)

If \(N\le n<2N\) and \(n<m\le Y\), then \(q\ll_k(Y/N)^k\). Summing (10) over \(q\) gives \(O_k((Y/N)^k\log(2Y/N))\) starting integers, for \(Y\ge2N\). For \(Y=(2N)^{1+1/k}/(\log N)^C\) this is \(O_k(N(\log N)^{1-kC})=o(N)\) when \(C>1/k\). Summing over dyadic intervals proves (11). The same argument works with any divisor \((\log n)^{1/k}L(n)\) for a function \(L(n)\to\infty\), by taking the infimum of \(L\) in each sufficiently large dyadic interval.

**Independent norm and Thue counts at small lengths.** At lengths two to four, low-degree identities give the density-one exponents \(0<\delta<1/k\) directly. [Erdős and Straus, p. 64](https://www.renyi.hu/~p_erdos/1977-18.pdf#page=2)

Indeed \(q=A(m,k)/A(n,k)\) is an integer at least two, and for \(n\le X\), \(m\le n^{1+\delta}\), we have \(q\ll_{k,\delta} X^{k\delta}\). At lengths two and four use
\[
 4A(n,2)+1=(2n+3)^2,\qquad A(n,4)+1=(n^2+5n+5)^2 .
\]
This gives \(V^2-qU^2=1-q\), where \(U,V\) are strictly increasing polynomial functions of the corresponding starts. If \(q=a^2d\) with squarefree \(d>1\), the algebraic integer \(V+aU\sqrt d\) generates an ideal of norm \(q-1\) in the quadratic field. The number of ideals of that norm is at most \(\tau(q-1)\), since at a split rational prime of exponent \(e\) there are \(e+1\) possibilities and ramification or inertia gives at most that many. Two positive generators in a given ideal differ by a unit. Distinct positive real units, in increasing order, differ by a factor of at least \((1+\sqrt5)/2\). This follows from their integral trace and norm \(\pm1\). Our generators lie between 1 and \(X^{O_{k,\delta}(1)}\). Thus at most \(O_{k,\delta}(\tau(q-1)\log(2X))\) are possible. For square \(q\), factoring \((V-\sqrt qU)(V+\sqrt qU)=1-q\) gives \(O(\tau(q-1))\). The sum up to \(Q\) is \(O_{k,\delta}(Q\log(2Q)\log(2X))\). This also proves that \(f(n,k)>n^{1+1/k}/(\log n)^C\) for almost all \(n\), for \(k=2,4\) and any \(C>2/k\), by summing the resulting estimates on dyadic starting intervals. [Erdős and Straus's Pell reduction for triangular numbers](https://www.renyi.hu/~p_erdos/1977-18.pdf#page=1)

For \(k=3\), \(A(n,3)=(n+2)^3-(n+2)\). Put \(n+2=ha,m+2=hb\) with \(a,b\) coprime positive integers. Then \(d=b^3-qa^3\) satisfies \(h^2d=b-qa\). If \(d=0\), the latter identity implies \(q^3=q\), impossible. Since \(d\mid b-qa\), reduction of \(b^3-qa^3\) modulo \(d\) gives \(d\mid(q^3-q)a^3\). The equality \(\gcd(d,a)=1\) therefore gives \(d\mid q(q^2-1)\). For noncube \(q\) the binary cubic \(b^3-qa^3\) is irreducible. The Bombieri–Schmidt bound for primitive solutions of a Thue equation gives \(O(3^{1+\omega(|d|)})\) possibilities for \((a,b)\), uniformly in \(q\). When \(q=w^3\), use \(d=(b-wa)(b^2+wab+w^2a^2)\); each possible divisor \(b-wa\) of \(d\) leaves a quadratic equation in \(a\), hence \(O(\tau(|d|))\) solutions. Each pair determines \(h\). Summing over signed divisors of \(q(q^2-1)\) gives \(O_\eta(q^\eta)\) solutions for each \(q\) and every \(\eta>0\), even with no height bound. The exceptional set up to \(X\) has size \(O_{\delta,\eta}(X^{3\delta+\eta})\). [Bombieri and Schmidt, *On Thue's equation*](https://doi.org/10.1007/BF01405092) · [Published correction](https://doi.org/10.1007/BF01389050)

### Gaps

The positive square-root contributions in (8) are unconditional, whereas the stated remainders depend on Vojta. The corresponding leading asymptotics outside the three length pairs treated here require a separate classification of exceptional curves. [Published formulation](https://arxiv.org/html/2507.09899v1#S4)
