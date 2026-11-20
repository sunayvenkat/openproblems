# Two diagonal factors in equal-length interval products

For \(k\ge3\), let \(V=\{j-(k-1)/2:0\le j<k\}\) and put \(P(X)=\prod_{v\in V}(X-v)\). Thus \(V=-V\), and \(P(x)\) is the product of the length-\(k\) block centered at \(x\). Fix positive integers \(a,b,c,d\) and \(\lambda\in\mathbb Q^\times\). The curve
\[
 P(x)^a=\lambda P(y)^b(y-x)^c(y+x)^d                                      \tag{1}
\]
contains only finitely many pairs \(x,y\) that are centers of disjoint positive integer blocks, with \(y\) the later center. The theorem counts every such pair on the curve, including pairs in Erdős problem 931.

Suppose an irreducible component has infinitely many such points. On its smooth projective normalization let \(f=x,\ g=y\) have degrees \(D,E\). Both coordinates are unbounded on a subsequence, since (1) has only finitely many \(y\) for fixed \(x\). Siegel's theorem and the classification of affine rational curves with infinitely many integral points give genus zero and one rational pole or two real conjugate poles. The poles are common to both functions, since each function is unbounded on that subsequence and the poles form a single Galois orbit. Write \(s\le2\) for their number. The ordering implies \(D\le E\). At a finite parameter, (1) gives \(f\in V\) if and only if \(g\in V\), including on either diagonal. Let \(N\) be the number of these marked parameters. Equal degrees are already excluded by the polynomial common-composite criterion at one pole and the fibre-averaging criterion at two poles. Both produce fixed positive multiplicities on the terms of the two blocks. The fixed-multiplicity finiteness theorem applies after the rational affine change from centers to endpoints. [Integral points and poles](https://arxiv.org/abs/0907.2097) · [Common composites, fibre averages and fixed multiplicities](../../reports/Erdos%20931%20-%20fixed%20multiplicities.md)

Assume \(D<E\). At each pole \(g\) dominates \(f\), since their respective local pole orders are \(E/s,D/s\). Both diagonals \(g-f,g+f\) have degree \(E\). Comparing pole orders in (1) gives \(kaD=(kb+c+d)E\), in particular \(a>b\). For \(t\) marked, write \(u_t=e_f(t),v_t=e_g(t)\). Away from the two diagonals \(au_t=bv_t\), so \(v_t\) is divisible by \(m=a/\gcd(a,b)\ge2\). There are at most \(2E\) marked parameters on the diagonals. Riemann–Hurwitz for \(g\), followed by counting its \(k\) marked fibres with multiplicities, gives
\[
 (k-1)E+2-s\le N\le 2E+(k-2)E/m.
\]
This excludes \(k\ge5\).

For \(k=4\), equality forces \(m=2,\ a=2b\), and each diagonal has \(E\) distinct simple zeros, all with \(v_t=1\). At a zero of the first diagonal, \(2bu_t=b+c\), so \(c/b\) is a positive odd integer. The analogous statement holds for \(d/b\). The pole identity gives \((c+d)/b<4\), hence \(c=d=b\). Rescale the grid to \(\{-3,-1,1,3\}\) and put \(X=(x^2-5)/4,\ Y=(y^2-5)/4\). The component covers
\[
 (X^2-1)^2=\mu(Y^2-1)(Y-X).
\]
Evaluation at a nonzero rational solution gives \(\mu\in\mathbb Q^\times\). The weighted highest part \(X^4-\mu Y^3\) is irreducible, so the curve is irreducible. The coprime exponents give one point at infinity, with \(X\) of pole order three. Equivalently, the degrees of \(X,Y\) are \(3,4\) and their local pole orders have ratio \(3:4\). At \(X=-5/4\), the cubic \((Y^2-1)(Y+5/4)\) has critical points \((-5\pm\sqrt{73})/12\). Their critical values are distinct quadratic conjugates, so the rational nonzero level has three simple points. Adjoining \(x=\sqrt{4X+5}\) gives a double cover ramified at these three points and infinity. Riemann–Hurwitz gives positive genus, a contradiction.

## The cubic and its logarithmic differential

For \(k=3\) rescale to \(P(x)=x^3-x\). The finite grid lines, both diagonals and the line at infinity form the nine projective lines of the \(B_3\) reflection arrangement. Blow up their points of multiplicity at least three, obtaining a smooth projective surface \(S\) and a simple normal crossing boundary \(B\), the reduced total transform. The rational function
\[
 \Phi=\frac{P(x)^a}{P(y)^b(y-x)^c(y+x)^d}
\]
has logarithmic differential \(\theta=d\Phi/\Phi\), a section of the rank-two bundle \(\Omega_S^1(\log B)\).

Its zero scheme is finite. The line residues are nonzero, including the residue at infinity, since \(T=3a-3b-c-d>0\). An exceptional line with zero residue has nonconstant restriction of \(\Phi\), as the distinct incident directions have nonzero weights. Thus no boundary component lies in the zero scheme. At a critical point off the lines, applying \(x\partial_x+y\partial_y\) to \(\log\Phi\) gives
\[
 T+2a/(x^2-1)-2b/(y^2-1)=0.
\]
A critical curve could not be vertical. On a branch where \(x\) tends to infinity this identity gives \(y^2\to1+2b/T>1\). But \(\partial_y\log\Phi\) then tends to \(-b(3y^2-1)/(y(y^2-1))\ne0\).

The local colengths of the zero scheme sum to \(c_2(\Omega_S^1(\log B))=\chi(S\setminus B)=8\). Indeed the complement is the square of \(\mathbb C\setminus\{-1,0,1\}\) with two disjoint copies of that punctured line removed. This gives \((-2)^2-2(-2)=8\). [Aluffi, logarithmic Chern classes and the Euler characteristic](https://www.math.fsu.edu/~aluffi/papers/1999DfwlpaCSMcosv.pdf)

Let \(\nu:C\to S\) normalize the chosen component and \(\Delta=\nu^{-1}(B)_{\rm red}\). Its degree is \(N+s\). At each branch put \(z_t\) equal to the minimum of the vanishing orders of the two coefficients of \(\nu^*\theta\) in a local logarithmic frame. The section generates the line \(\mathcal O_C(\sum z_t[t])\) after saturation. The pullback map to \(\Omega^1_C(\log\Delta)\) kills this line, since \(\Phi\) is constant on \(C\), and is nonzero on the quotient. Taking determinants gives
\[
 \deg\nu^*(K_S+B)\le N+s-2+\sum_t z_t.                                  \tag{2}
\]
The surface maps to \(\mathbb P^1_x\times\mathbb P^1_y\), since the two centers resolving the projection \([x:y:z]\mapsto([x:z],[y:z])\) were blown up. The pullback of the logarithmic two-forms for the four marked vertical and four marked horizontal fibres, including infinity, maps to \(\mathcal O_S(K_S+B)\). The divisor of this map is supported on \(B\). Consequently the left side of (2) is at least \(2D+2E\).

We show \(\sum z_t\le16\). At a zero of \(\theta\) all incident residues vanish, so \(\Phi\) is locally a unit and \(F=\log(\Phi/\Phi(p))\) is holomorphic. Its level \(F=0\) is reduced and has no boundary component, since either exception would give a divisorial logarithmic zero. In local coordinates \(X,Y\), write \(\mu=i(F_X,F_Y)\) and \(h=\operatorname{mult}_p F\). The polar formula \(i(F,F_Y)=\mu+i(F,X)-1\) follows by differentiating on each branch of \(F_Y=0\), where \(dF=F_X\,dX\), and using \(i(X,F_Y)=i(X,F)-1\). Away from the boundary, use a generic direction to obtain total branch order \(\mu+h-1\) for the gradient ideal. This is at most \(2\mu\), since the derivatives belong to the \((h-1)\)-st power of the maximal ideal. At a boundary axis \(X=0\) the ideal is \((XF_X,F_Y)\). Along every branch its minimum order is \(\operatorname{ord}_t F_Y\), by differentiating \(F=0\). Summing gives \(i(F,F_Y)=\mu+i(F,X)-1\), the colength of that same ideal. At two boundary axes the orders of \(XF_X,YF_Y\) agree branchwise. Their total is \(i(F,XF_X)=\mu+i(F,X)+i(F,Y)-1\), again the logarithmic colength. Summing over the branches of our component only decreases these bounds. [Teissier's polar formula, equation (2.3)](https://ssmr.ro/bulletin/pdf/54-3/Raza.pdf)

It follows that \(N\ge2D+2E-16\). Together with \(2E\le N\le3D\), this gives \(2E-D\le16\). Only 28 positive degree pairs \(D<E\) satisfy these inequalities.

## The finite valuation check

For \(i,j\in\{-1,0,1\}\) let \(L_{ij}=\sum u_t,\ M_{ij}=\sum v_t\) over the branches with \((f(t),g(t))=(i,j)\). The row sums of \(L\) are \(D\), the column sums of \(M\) are \(E\), and their supports agree. The trace of \(f^h\) over \(\mathbb C(g)\) is polynomial of degree at most \(\lfloor hD/E\rfloor\), by its growth at the common poles. For \(h=1,2\), the column first moments of \(M\) are constant and the second moments are affine in \(j\). Thus, for integers \(l,r,z,w\),
\[
 M_{-,j}=l+wj,\quad M_{+,j}=r+wj,\quad M_{0,j}=z-2wj,\qquad l+r+z=E .
\]
The reverse trace of \(g\) is affine in \(f\), since \(E/D\le3/2\). Hence \(L_{i,+}-L_{i,-}\) is affine in \(i\).

Write \(a/b=A/B_0\) in lowest terms. The four off-diagonal cells \((0,\pm1),(\pm1,0)\) have \(AL_{ij}=B_0M_{ij}\). At least one is occupied. Otherwise all \(N\) points would be on the two diagonals, and at least one above \(f=0\) would be counted twice, giving \(N<2E\). Thus \(A\) divides the nonzero gcd of the four \(M_{ij}\). Given \(M,A,B_0\), the four off-diagonal entries of \(L\), its row sums and its first-moment progression determine \(L\) after one corner entry is chosen.

At a marked branch let \(w,z\) be the vanishing orders of \(g-f,g+f\), with order zero for a nonvanishing diagonal. Then
\[
 au=bv+cw+dz,\qquad \sum w=\sum z=E.
\]
On an incident diagonal its order is \(\min(u,v)\) when \(u\ne v\), and lies between \(u\) and \(E\) when \(u=v\). At the center at most one of \(w,z\) exceeds that minimum. Some noncentral diagonal cell is occupied, since otherwise every preimage of \(g=\pm1\) would lie above \(f=0\). These two fibres have at least \(E+2-s>D\) distinct preimages. With \(a,b\) scaled to \(A,B_0\), any branch in such a corner fixes one diagonal weight as \((Au-B_0v)/w\) or \((Au-B_0v)/z\). The pole identity fixes their sum. Negating one coordinate allows \(c\le d\) in these geometric tests.

The verifier enumerates the displayed \(M,L\) tables, the possible corner weights, and the branch allocations for each cell. For each pair of cumulative diagonal contacts it retains the maximum possible count of marked parameters. It tests contacts \((E,E)\) and \(N\ge\max(2E,2D+2E-16)\). The sole result, with exponents divided by their joint gcd, is
\[
 (D,E;a,b,c,d)=(5,6;2,1,1,1).
\]
The surviving matrices have every entry of \(M\) equal to two and rows of \(L\) equal to \((2,1,2),(1,3,1),(2,1,2)\). The check uses integer and rational arithmetic throughout. [Reproduce the 28 cases](verify_diagonal_arrangement.py)

For the remaining equation put \(X=x^2\). Its quotient is
\[
 X(X-1)^2=\lambda' y(y^2-1)(y^2-X).
\]
The weighted highest part \(X^3-\lambda'y^5\) is irreducible. There is a single point at infinity with \(X\) of pole order five, by the coprime pole orders as above. At \(X=0\) the two points \(y=\pm1\) give simple zeros. At \(y=0\) the derivative in \(X\) is one, and the equation gives a zero of order three. Thus \(x^2=X\) ramifies at these three points and infinity. Its normalization has positive genus, excluding the last case.
