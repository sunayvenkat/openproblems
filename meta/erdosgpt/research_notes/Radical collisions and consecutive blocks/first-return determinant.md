# The least larger divisible product of consecutive integers

Fix an integer \(k\ge2\) and write \(A(u,k)=\prod_{i=1}^k(u+i)\). Let \(f(n,k)\) be the least \(m>n\) with \(A(n,k)\mid A(m,k)\). The following determinant argument gives, for every fixed \(k\ge2\) and \(q\ge2\),
\[
 \#\{N\le n<2N:A(m,k)=qA(n,k)\text{ for some integer }m>n\}
 \ll_k\log(2q) \qquad(N\ge1).
\tag{1}
\]
Consequently, for every \(C>1/k\), almost all \(n\) satisfy
\[
 f(n,k)>\frac{n^{1+1/k}}{(\log n)^C}.
\tag{2}
\]
This proves the density-one form of the superlinear lower bound asked for in 1977, for every \(0<\delta<1/k\). The constants in (1) may depend on \(k\). [Erdős and Straus, question on p. 64](https://www.renyi.hu/~p_erdos/1977-18.pdf#page=2)

Write \(B(u)=A(u,k)\), \(t=q^{1/k}\), and \(w(u)=B(u)^{1/k}\) on the positive axis. The unique positive solution \(v=g_t(u)\) of \(w(v)=tw(u)\) has a Laurent expansion
\[
 g_t(u)=tu\sum_{j\ge0}a_j(t)u^{-j},\qquad |a_j(t)|\le L^{j+1},
\tag{3}
\]
for \(u\) sufficiently large, with \(L\ge2\) depending only on \(k\). Indeed \(w(u)=u\phi(1/u)\) with \(\phi(z)=\prod_{i=1}^k(1+iz)^{1/k}\) holomorphic near zero and \(\phi(0)=1\). The holomorphic inverse function theorem applied to \(z/\phi(z)\) gives \(w^{-1}(s)=s\psi(1/s)\) on this branch near positive infinity. Thus the factor \(g_t(u)/(tu)\) equals \(\phi(z)\psi(z/(t\phi(z)))\) at \(z=1/u\). For \(t\ge1\) these functions are uniformly bounded on a fixed disk about zero. Cauchy's estimates give (3). Enlarge \(L\) so that the series holds for all \(u\ge4L\).

The real determinant method gives a particularly short count here because the branch in (3) is nearly linear. Work on \(u\in[N,2N]\), \(N\ge4L\). Fix an integer \(D\ge1\), write \(M=2D+1\), \(S=D(D+1)/2\), \(E=D(2D+1)\), and take the \(M\) monomials
\[
 1,u,\ldots,u^D,\quad v,uv,\ldots,u^{D-1}v .
\]
Evaluate them at \(M\) distinct integer points of our graph from an interval of length \(h\). From the column \(u^{i-1}v\) for \(1\le i\le D\), subtract its polynomial part in (3), an available linear combination of the first \(D+1\) columns. The remaining terms have the form \(t a_{i+j}(t)u^{-j}\), \(j\ge1\). In the multilinear expansion of the determinant \(\Delta\), only tuples \(j_1,\ldots,j_D\) with distinct indices contribute. Thus \(J=\sum_i j_i\ge S\). Rescaling \(u=Nx\) leaves a factor \(N^{S-J}\). [Bombieri and Pila's real determinant method](https://people.maths.ox.ac.uk/pila/Ovals.pdf)

For completeness, the determinant of the rescaled monomials at \(x_r\in[1,2]\) has absolute value at most
\[
 M!\,2^E(5/2)^S 2^J(h/N)^E .
\tag{4}
\]
Pass from evaluation rows to the rows of Newton divided differences at the first \(s+1\) nodes, \(0\le s<M\). This factors out the Vandermonde in the \(M\) nodes, of absolute value at most \((h/N)^E\). For a monomial \(x^e\), its divided difference of order \(s\) is bounded by the maximum of its \(s\)-th derivative divided by \(s!\). On complex circles of radius \(1/2\) about points of \([1,2]\), Cauchy's estimate bounds this by \(2^s(5/2)^e\) for \(e\ge0\), and by \(2^s2^{|e|}\) for \(e<0\). Expanding the remaining \(M\)-row determinant gives (4).

The coefficients contribute at most \(t^D L^{S+D+J}\). Since \(N\ge4L\) and \(J\ge S\), \(N^{S-J}(2L)^J\le(4L)^S2^{-J}\). Summation is absolute and \(\sum_{j_1,\ldots,j_D\ge1}2^{-J}=1\). The resulting bound, uniformly for every integer \(D\), is
\[
 |\Delta|\le t^D(K_kh/N)^E
\tag{5}
\]
for a constant \(K_k\ge1\) depending only on \(k\). In fact all the fixed factors from (4) and the coefficient bounds are at most \(K_k^E\), since \(M!^{1/E}\) is bounded independently of \(D\) and \(S,D\le E\).

Take \(D=\lceil\log(2t)\rceil\) and \(h=N/(3K_k)\). Then \(t^{D/E}=t^{1/(2D+1)}\le e^{1/2}<3\), so every such integral determinant vanishes. If there are fewer than \(M\) points on this short interval, their number is \(O(D)\). Otherwise every \(M\)-row minor vanishes and one nonzero polynomial \(P(u)+Q(u)v\) of degree at most \(D\) contains all its points. This polynomial has no common component with \(B(v)-q B(u)\). A vertical line does not divide the latter since \(B(v)\) is monic. Any other common component would give an identity \(B(R(u))=q B(u)\) for a rational function \(R=-P/Q\). A finite pole of \(R\) would be a pole of the left-hand side. Thus \(R\) is polynomial and comparison of degrees makes it affine. Its permutation of \(\{-1,\ldots,-k\}\) has real slope \(1\) or \(-1\), by the diameter of that finite set, and the leading coefficients then force \(|q|=1\). Bézout bounds the number of points by \(kD\). The \(O_k(1)\) intervals completing \([N,2N]\) prove (1). For \(N<4L\) the trivial bound on the number of starting integers suffices. [Bézout and the integral-point determinant argument](https://people.maths.ox.ac.uk/pila/alcurves.pdf)

If \(N\le n<2N\) and \(n<m\le Y\), then \(q\ll_k(Y/N)^k\). Summing (1) over \(q\) gives \(O_k((Y/N)^k\log(2Y/N))\) starting integers, for \(Y\ge2N\). For \(Y=(2N)^{1+1/k}/(\log N)^C\) this is \(O_k(N(\log N)^{1-kC})=o(N)\) when \(C>1/k\). Summing over dyadic intervals proves (2). The same argument works with any divisor \((\log n)^{1/k}L(n)\) for a function \(L(n)\to\infty\), by taking the infimum of \(L\) in each sufficiently large dyadic interval.

Estimate (1) holds for every real ratio \(q>1\), with a nonzero count only when \(q\) is rational. The density deduction uses integer ratios. The original question asks for a positive exponent for each fixed length. The optimal exponent and historical priority of (1) remain open to verification. [Original problem, p. 64](https://www.renyi.hu/~p_erdos/1977-18.pdf#page=2)

