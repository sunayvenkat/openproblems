# An unconditional height range for first powers in a block

Let \(L\) be the length of a block of consecutive integers with last term \(N\). For \(0<\beta\le 1/4\) fixed, put \(c=\beta/100\) and \(B=\log L\). Uniformly in the range
\[
 L^5\le N\le\exp\!\left(c\,\frac{B^2}{\log B}\right),
\tag{1}
\]
all but \(o_\beta(L^{1-\beta}/\log L)\) of the primes
\(L<p\le L+L^{1-\beta}\) divide \(P=N(N-1)\cdots(N-L+1)\) to precisely the first power. In particular \(s_L(N-L)\ge (1-o_\beta(1))L^{1-\beta}/\log L\) throughout (1).

The method applies a lattice-point estimate for a smooth curve twice. The application to \(N/u\) follows van Doorn and Tang's proof about prime factors of blocks. The second application to \(N/u^2\) bounds the primes that could divide the block to a higher power. [Konyagin, Theorem 2](https://doi.org/10.1112/S0025579300007555) · [Van Doorn and Tang, §§4–6](https://arxiv.org/html/2606.19863v1)

## The estimate being used

For \(r\ge2\), suppose \(f\) is \(C^{r+1}\) on \([0,h]\), with
\[
D/2\le f^{(r)}(x)\le D,\qquad |f^{(r+1)}(x)|\le E.
\]
Let \(\|t\|\) denote the distance from \(t\) to the nearest integer. A special case of Konyagin's Theorem 2 is, for every \(\delta>0\) and real \(\lambda\ge1\),
\[
\#\{x\in[0,h]\cap\mathbb Z:\|f(x)\|<\delta\}
\ll h\!\left[
(D\lambda^r)^{1/(2r-1)}
+\left(\frac{\delta}{D\lambda^r}\right)^{1/(r-1)}
+\left(\frac{E\lambda}{D}\right)^{1/(2r)}
\right]+2r\lambda.
\tag{2}
\]
Its constant is absolute, which is essential since \(r\) grows with \(L\). The general theorem allows approximation by rationals of denominator at most \(W\). Use denominator one. Taking \(W=2\) also works if the convention demands \(W>1\), and the three extra powers of 4 are uniformly bounded. The authors’ accompanying source gives the complete general inequality as \(\mathtt{konyagin\_thm}\) and explicitly defines its constant. In the version asking for a globally smooth function one may multiply the local function below by a smooth cutoff equal to one on a neighborhood of \([0,h]\) and zero near its pole. [Konyagin’s paper](https://doi.org/10.1112/S0025579300007555) · [Inequality and full proof in the accompanying source, lines 3258–3293](https://github.com/Woett/ChatGPT-s-note-on-Erdos451/blob/main/ErdosProblem451.lean#L3258-L3293) · [Numerical constant, lines 2357–2362](https://github.com/Woett/ChatGPT-s-note-on-Erdos451/blob/main/ErdosProblem451.lean#L2357-L2362)

## Two applications of the derivative estimate

Put \(h=L^{1-\beta}\) and \(\delta=2L^{-\beta}\). We apply (2) separately for \(d=1\) and \(d=2\). Write \((d)_j=d(d+1)\cdots(d+j-1)\) and
\[
D_j=\frac{N(d)_j}{L^{d+j}} .
\]
Let \(r\) be the first integer \(j\ge2\) for which \(D_j\le L^{-\beta/2}\). The lower bound \(N\ge L^5\) implies \(D_2\ge L\) for both \(d\). To see that \(r\) exists, let \(R=\lceil2cB/\log B\rceil\). Then \(\log((d)_R)=O(R\log(R+2))=O_\beta(B)\). By (1),
\[
\log D_R\le cB^2/\log B-(d+R)B+O_\beta(B)
\le -cB^2/\log B+O_\beta(B)<-\tfrac{\beta}{2}B
\]
for sufficiently large \(L\). In particular
\[
3\le r\le R\le 3cB/\log B,\qquad
D_r=\frac{d+r-1}{L}D_{r-1}>L^{-1-\beta/2}.
\tag{3}
\]

Take \(f(x)=(-1)^rN/(L+x)^d\), \(D=D_r\) and \(E=D_r(d+r)/L\). On \([0,h]\) the \(r\)th derivative is positive and lies between \(D(1+L^{-\beta})^{-(d+r)}\) and \(D\). By (3), the lower endpoint is at least \(D/2\) once \(L\) is large. The next derivative has absolute value at most \(E\). Set
\[
\lambda=(L^{-\beta/2}/D_r)^{1/r}.
\]
The choice of \(r\) and (3) give \(1\le\lambda<L^{1/r}\). We can now bound each contribution in (2). The first is
\[
\exp\!\left[-\frac{\beta B}{2(2r-1)}\right]
\le B^{-\beta/(12c)} .
\]
The second is \((2L^{-\beta/2})^{1/(r-1)}\le 2 B^{-\beta/(6c)}\). For the third, \(\log(r+d)\le B/6\) for large \(L\), and \(1/r\le1/3\), so
\[
\left(\frac{(d+r)\lambda}{L}\right)^{1/(2r)}
\le \exp[-B/(4r)]\le B^{-1/(12c)}.
\]
With \(c=\beta/100\), all three bounds are \(O(B^{-2})\). The additive term \(2r\lambda\ll_\beta BL^{1/3}=o(h/B^2)\) since \(h\ge L^{3/4}\). Thus for each \(d\) one has, uniformly under (1),
\[
\#\left\{u\in(L,L+h]\cap\mathbb Z:
          \left\|\frac N{u^d}\right\|<\delta\right\}
\ll_\beta h/B^2 .
\tag{4}
\]

## Recovering primes with exponent one

The prime number theorem in short intervals gives \(\pi(L+h)-\pi(L)=(1+o_\beta(1))h/B\) in our range \(h=L^{1-\beta}\ge L^{3/4}\). The exponent \(3/4\) is within the classical Ingham range. Subtracting the two exceptional sets (4) removes \(o_\beta(h/B)\) primes. [Ingham, *On the difference between consecutive primes*](https://www.dustri.org/b/files/On_the_difference_between_consecutive_primes_-_A.E.Ingham.pdf)

For each surviving \(p\), write \(r_1=N\bmod p\) and \(r_2=N\bmod p^2\). The two lower bounds on the distances to the nearest integer imply
\[
r_1\le p(1-\delta)\le (L+h)(1-2L^{-\beta})<L,
\qquad
r_2\ge p^2\delta>L.
\]
Thus the last multiple of \(p\) at or below \(N\) is in \((N-L,N]\), while the last multiple of \(p^2\) is below it. Since \(p>L\), only one term can be divisible by \(p\). This proves the claim.

For \(L\le N\le L^5\), the bounded-height minimum in the companion note is \((1+o(1))L/(2\log L)\). Combining the two ranges gives the unconditional bound \(\gg_\beta L^{1-\beta}/\log L\) for the total number of singleton primes whenever \(L\le N\le\exp(cB^2/\log B)\). Thus for any sequence with \(\log N=o(B^2/\log B)\), one has \(s_L(N-L)\ge L^{1-o(1)}\). The wider range proves the qualitative catalog conclusion at these heights. Equation (4) only counts candidates in a short interval around \(L\), so its main term is below the scale of the Ramanujan minimum.
