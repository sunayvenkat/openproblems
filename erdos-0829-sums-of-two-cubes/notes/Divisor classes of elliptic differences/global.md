# From one binary cube fiber to many squarefree ternary fibers

## How many ternary fibers inherit one binary multiplicity?

### Takeaway

Let \(U(n)\) count unordered positive pairs of cubes and \(r_3(k)\) count unordered positive triples of cubes. There is an absolute \(\eta>0\) such that, for any fixed \(\epsilon>0\), any represented \(n\) and all sufficiently large \(X\ge n^{2+\epsilon}\), at least
\[
          \gg_\epsilon \frac{X^{2/3}}{n^{1/3}(\log X)^2}                    \tag{1}
\]
distinct squarefree \(k\in[X/8,X]\) have \(P^-(k)>X^\eta\) and \(r_3(k)\ge U(n)\). In particular their numbers of prime factors are absolutely bounded. Their ternary rows are primitive automatically. If one requires three distinct coordinates the multiplicity lower bound is \(U(n)-1\).

### Cited Findings

- A lower combinatorial sieve of fixed dimension \(\kappa\) gives a positive multiple of its expected product when the ratio of the logarithms of the sieve level and sifting limit is a sufficiently large constant. [Iwaniec, *Rosser's sieve*, Theorem 4](https://www.impan.pl/shop/publication/transaction/download/product/102606?download.pdf=#page=4) · [Statement of the fundamental lemma, Lemma 10.2.2](https://pub.math.leidenuniv.nl/~evertsejh/Fundamental%20Lemma.pdf#page=3)
- The fixed progression prime number theorem and partial summation give the Mertens product estimates in dimension two used below. [Selberg](https://doi.org/10.4153/CJM-1950-007-5)

### Inferences

Take \(T=X^{1/3}\), \(\theta=\sqrt[3]n\), \(V=T/\theta\), \(T/2\le t\le3T/4,\ V/8\le u\le V/4\), with \(t,u\) integral. Set \(k=t^3+nu^3\). For each pair \(A^3+B^3=n\), the triple \(t,uA,uB\) represents \(k\), with \(t\) strictly the largest coordinate. Thus the map on unordered pairs for each fixed \(t,u\) is injective. Fermat's theorem in exponent three implies that \(n\) is not a cube, so \(\theta\) has degree three.

For fixed \(u\), sieve the variable \(t\) to remove factors \(p\le z=T^{\eta_0}\) of \(k\), where \(\eta_0>0\) is a sufficiently small absolute number. The root counts \(\nu(p)\) are at most one for \(p\equiv2\bmod3\), at most three for \(p\equiv1\bmod3\), and one at 3. When \(p\mid nu\), the only root is zero. Thus no prime has local density one, the sieve dimension is at most two uniformly in \(u,n\), and the product of the surviving local densities is \(\gg(\log T)^{-2}\). For squarefree sieve moduli \(a\) the counting remainder is \(O(\nu(a))\). Summed up to \(T^{1/2}\), this costs \(O(T^{1/2}(\log T)^{O(1)})\), since \(\nu(a)\le3^{\omega(a)}\). The lower sieve gives \(\gg TV/(\log T)^2\) pairs after summing over \(u\).

Remove the pairs with a common prime factor \(p>z\), costing \(O(TV/z)\) by summing \(\lfloor T/p\rfloor\lfloor V/p\rfloor\). Remove also the pairs where \(p>z\) divides both \(t\) and \(n\), costing \(O(TV\omega(n)/z)\). Among the rest, if \(p^2\mid k\), then \(p\nmid3nu,\ p>z\), and \(t\equiv \xi u\bmod p^2\) for one of at most three cubic roots of \(-n\bmod p^2\). For each root the vectors \((t,\theta u)\) form a lattice of determinant \(\theta p^2\). Every nonzero vector of this lattice has Euclidean length \(\gg p^{2/3}\), since \(t^3+nu^3\) is a nonzero integer multiple of \(p^2\) of absolute value \(O(\|(t,\theta u)\|^3)\). In particular this holds with negative \(t,u\).

For a planar lattice of shortest length \(\lambda\) and determinant \(D\), an \(O(T)\)-square contains \(O(1+T/\lambda+T^2/D)\) points. Indeed the lines parallel to a shortest vector are \(D/\lambda\) apart and their point spacing is \(\lambda\). If \(\lambda\) exceeds the diameter there is at most one point. Summing the bound for \(p\le X^{1/2}=T^{3/2}\) costs
\[
             O(TV/z+T^{3/2}).
\]
Together the removals are \(o(TV/(\log T)^2)\), uniformly for \(X\ge n^{2+\epsilon}\). These pairs give squarefree \(k\) with \(P^-(k)>X^{\eta_0/3}\).

For completeness the number of positive solutions \(t^3+nu^3=k\) is at most \(\tau_3(k)\), with \(\tau_3\) the ordered triple divisor function. In \(K=\mathbb Q(\theta)\) the integer \(\alpha=t+u\theta\) has norm \(k\), and \(k^{1/3}<\alpha\le4^{1/3}k^{1/3}\) at the real embedding. There are at most \(\tau_3(k)\) integral ideals of norm \(k\), by local ideal factorization in a degree-three field. Distinct positive \(\alpha\)'s cannot generate the same ideal. Their larger-to-smaller ratio would be a norm-one unit \(1<r<4^{1/3}\). For its monic polynomial \(x^3-ax^2+bx-1\), the nonreal conjugates have modulus \(r^{-1/2}\), so \(a\in\{0,1,2,3\}\), and \(b=ar-r^2+r^{-1}\). This decreases strictly on \(1<r<4^{1/3}\). Its endpoints are \(a\) and \(a4^{1/3}-3/4^{1/3}\), leaving only \((a,b)=(0,-1),(1,0)\). Their discriminants \(-23,-31\) have the wrong square class. Indeed \(\operatorname{disc}(x^3-n)=-27n^2\) implies that the discriminant of every cubic generator has square class \(-3\). The rational unit case gives only one. This proves the multiplicity bound. For the sifted \(k\) it is \(O_\eta(1)\), proving (1).

### Gaps

The sieve does not force \(k\) itself to be prime. Formula (1) is unconditional, and its application to a pointwise binary upper bound needs an upper bound on exceptional ternary fibers.

## What quantitative upper tail would solve all the binary inputs?

### Takeaway

For the absolute \(\eta\) in (1), a single estimate on the upper tail of the ternary representation count suffices. It may allow nearly \(X^{2/3}\) exceptional squarefree rough targets. It imposes no bound on the ranks of cubic twists.

### Cited Findings

- Heath-Brown's prediction for a fixed admissible cube-free target \(k\ge3\) concerns signed triples as the coordinate box grows. Browning–Wilsch treat fixed log-K3 surfaces, and their conjecture excludes images of polynomial parametric curves. Neither supplies the uniform moving-target tail below. [Browning–Wilsch, Conjecture 1.1, §§5–6](https://doi.org/10.1007/s00029-025-01074-1) · [Booker–Sutherland, §2](https://research-information.bris.ac.uk/files/268996955/e2022377118.full.pdf#page=5)
- The von Känel–Matschke genus-one \(S\)-integral conjecture permits a prefactor depending on the curve and an exponent depending on its rank. The distinct conjecture about the largest prime predicts exponent \(r/2\). [Original quantifiers, §11.11.3](https://arxiv.org/pdf/1605.06079#page=151)

### Inferences

Write \(\mathcal A_\eta(X)=\{X/8\le k\le X:k\text{ squarefree},\ P^-(k)>X^\eta\}\). Suppose that for some \(a,\delta,C>0\), all sufficiently large \(X\) satisfy
\[
 \#\{k\in\mathcal A_\eta(X): r_3(k)>(\log X)^C\}
                   \ll X^{2/3}\exp\{-a(\log X)^\delta\}.                  \tag{2}
\]
For arbitrary represented \(n\), put \(H=\log(2n)\), \(X=\exp(H^L)\), \(L>\max(1,1/\delta)\). The loss \(n^{1/3}(\log X)^2\) in (1) is smaller than the saving in (2). Consequently at least one amplified \(k\) has \(r_3(k)\le(\log X)^C\). Thus \(U(n)\ll H^{LC}\) everywhere. The ordered nonnegative version differs from \(2U(n)\) by at most two. A fixed power saving \(O(X^{2/3-\delta})\) in (2) even preserves the logarithmic exponent \(C\), by using \(X=n^A\), \(A>\max(2,1/(3\delta))\).

One independent analytic target is a high moment of ternary multiplicities restricted to \(\mathcal A_\eta(X)\). For \(j=\lfloor c\log X/\log\log X\rfloor\), a bound \(\sum_{k\in\mathcal A_\eta(X)} r_3(k)^j\le X^A(C_0j)^{Bj}\) with fixed positive \(A,B,C_0,c\) yields (2) with a power saving by Markov's inequality and any sufficiently large threshold exponent. A moment estimate only for each fixed \(j\), with an unspecified dependence on \(j\), does not imply this.

There is a direct special-family consequence of the actual published fixed-target conjecture. For fixed admissible cube-free \(k\ge3\), its logarithmic upper bound implies \(\sum_{1\le t\le T}U(t^3+k)\ll_k\log(2T)\): append \(-t\) to each positive pair to obtain a signed triple of height \(O_k(T)\). The implied constant depends on \(k\). Passing to all binary inputs by first scaling to a fixed finite menu of these shifts cannot work. Fix a noncube represented \(d\), for instance \(d=9\). For each nonzero shift \(k\), the irreducible cubic Thue equation \(d v^3-t^3=k\) has only finitely many integral solutions. Thus only finitely many \(m\) can satisfy \(dm^3\lambda^3=t^3+k\) with integral \(\lambda\ge1\), across any fixed finite menu. [Thue finiteness and its precise setting](https://arxiv.org/pdf/1605.06079#page=66)

### Gaps

I found no published conjecture asserting (2) with the required uniformity. It is a proposed high-tail estimate for a different representation function, and the implication is a conditional reduction, not a solution under Heath-Brown's stated conjecture. The amplifier's sparsity quantifies why an unquantified density-one or fixed-target assertion cannot suffice by this argument.

## How large is this ternary exceptional set in actual arithmetic?

### Takeaway

For every \(\epsilon>0\) and every sufficiently large \(X\), at least \(X^{2/3-\epsilon}\) elements of \(\mathcal A_\eta(X)\) have \(\gg_\epsilon(\log X)^{11/13}\) distinct primitive positive ternary representations. More generally, any fixed cube-sum twist with \(r\) independent rational points gives exponent \(r/(r+2)\). This rules out a \(2/3\)-power saving at arbitrarily low polylogarithmic thresholds.

### Cited Findings

- Elkies and Rogers exhibit eleven independent points on the curve 3-isogenous to the cube-sum curve with \(d=13293998056584952174157235\). In particular the latter has at least eleven independent rational points. [Elkies–Rogers, §5](https://arxiv.org/pdf/math/0403116#page=10)
- The canonical height is quadratic, and on a fixed elliptic curve the plane-coordinate height from the flex embedding is \(O(1+\widehat h)\). The real locus of a smooth plane Fermat cubic is a connected circle. [Silverman, Chapters VI and VIII](https://doi.org/10.1007/978-0-387-09494-6)

### Inferences

Take independent \(P_1,\ldots,P_r\) on one fixed \(F_d\). Among the \(\sum_i j_iP_i\) with \(1\le j_i\le J\), a positive proportion lie on any fixed open positive arc disjoint from its inverse, by irrational rotation in the first coordinate and equidistribution (uniformly in the translated starting point). The points are distinct even up to sign. Every height is \(O(J^2)\). The lcm \(m_J\) of their reduced denominators therefore has logarithm \(O(J^{r+2})\). At \(n_J=dm_J^3\) there are \(\gg J^r\) unordered positive cube pairs.

Given any \(\epsilon>0\), choose \(J\) a sufficiently small fixed multiple of \((\log X)^{1/(r+2)}\). Then \(n_J\le X^{c\epsilon}\), with \(c\) chosen small enough for (1). The \(\log^2 X\) factor is absorbed into \(X^\epsilon\). This proves the stated \(X^{2/3-\epsilon}\) lower bound, including at \(r=11\). A finer tradeoff follows by taking \(J\asymp(\log X)^{\gamma/(r+2)}\), \(0<\gamma<1\). At least \(X^{2/3}\exp(-O_{d,\gamma}((\log X)^\gamma))\) squarefree rough targets have \(r_3(k)\gg_{d,\gamma}(\log X)^{\gamma r/(r+2)}\). The input \(n_J\) may be selected for every large \(X\).

### Gaps

The lower multiplicity threshold has exponent below one. It does not contradict (2) with a sufficiently large exponent \(C\), and it does not assert an unrestricted lower bound on ranks.
