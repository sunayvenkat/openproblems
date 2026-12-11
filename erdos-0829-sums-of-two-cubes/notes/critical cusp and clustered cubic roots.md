# Small lifts of cube roots and primitive cube pairs

Let \(P(N)\) count unordered positive coprime pairs with \(a^3+b^3=N\). A primitive pair determines the cube root \(r=-a/b\bmod N\). Its lattice contains the short vector \((a,b)\). At exactly the height of interest the short-vector count has an explicit second contribution. There are also many genuinely represented square-free integers for which the relevant cube roots have highly nonuniform additive distribution.

## An exact count at the critical height

Let \(N>8\), \(H=N^{1/3}\), \(T_N=\{r\bmod N:r^3=1\}\), and \(\Lambda_r=\{(x,y)\in\mathbb Z^2:x+ry\equiv0\bmod N\}\). The lattice \(N^{-1/2}\Lambda_r\) has determinant one. Form a collection \(\mathcal B_N\) containing \(p^e\) for every \(p^e\parallel N\) with \(p\equiv1\bmod3\), and also the number \(3\) when \(9\mid N\). Write \(h=|\mathcal B_N|\). If \(\lambda_\infty\) denotes the least sup norm of a nonzero vector, then

$$
 \#\{r\in T_N:\lambda_\infty(N^{-1/2}\Lambda_r)\le N^{-1/6}\}
 =2P(N)+\sum_{\substack{I\subseteq\mathcal B_N\\\prod_{b\in I}b\le H}}2^{|I|}.
 \tag{1}
$$

Indeed \(N\mid x^3+y^3\) on \(\Lambda_r\). No nonzero point on a coordinate axis has norm at most \(H\). With opposite signs the strict inequality \(|x^3+y^3|<N\) forces \(y=-x\). With equal signs the only possible absolute value is \(N\), apart from \(2N\) when \(N=H^3\) with \(H\) integral and \(|x|=|y|=H\). That endpoint would imply \(r\equiv-1\bmod H^2\), hence \(H^2\mid2\), impossible. At a point representing \(N\), any common divisor \(g=\gcd(x,y)\) has \(g^3\mid N\). Dividing the lattice congruence by \(g\) and cubing implies that \(N/g\) divides \(N/g^3\), forcing \(g=1\). Conversely, each ordered positive primitive pair gives exactly one root since \(\gcd(y,N)=1\). Two independent vectors in the short box have determinant at most \(2H^2<N\), while \(N\) divides the determinant of any two vectors of \(\Lambda_r\). This makes the two contributions disjoint and each positive ordered pair gives a distinct root.

On \(y=-x\) the shortest vector has norm \(b(r)=N/\gcd(r-1,N)\). At a split prime power its factor is \(1\) or \(p^e\), with one or two local choices. At \(3^e\) with \(e\ge2\) the roots are \(1\) and \(1\pm3^{e-1}\), giving factors \(1\) and \(3\). All other prime powers have just the root \(1\). This proves (1). For a genuine primitive pair,

$$
 b(r)=N/(a+b)=a^2-ab+b^2 .
$$

This determines \(a+b\), hence \(ab=((a+b)^3-N)/(3(a+b))\), hence the unordered pair. In particular \(P(N)\le2^h\).

Put \(\alpha=\log3-\tfrac13\log2=0.86756322848\ldots\). The second summand in (1) is at least \(\exp((\alpha-o(1))h)\), uniformly as \(h\to\infty\). For \(0<\delta<1/3\) a random subset of \(\lfloor\delta h\rfloor\) blocks has expected log product at most \(\delta\log N\). Markov's inequality admits a proportion at least \(1-3\delta\). Its contribution has exponential rate at least \(-\delta\log\delta-(1-\delta)\log(1-\delta)+\delta\log2\). Let \(\delta\uparrow1/3\). When \(h\sim\log N/\log\log N\) this is also the upper exponential rate, because a product of \(j\) different blocks is at least \(j!\), so \(j\le(1/3+o(1))h\) in the sum. For arbitrary \(N\) the fraction of all critical short-lattice hits supplied by positive primitive pairs is at most \(\exp(-(\alpha-\log2-o(1))h)\).

On square-free integers all of whose primes split, this fraction is at most \(\exp(-(0.55514-o(1))h)\). The joint ternary and sphere projection estimate (4) has a prefactor uniform in the prime sizes. Since the rank is at most \(2h+2\), it gives \(\log\max(1,P(N))\le(0.312418+o(1))h\). Subtract this number from \(\alpha\). [Projection proof, inequality (4)](ternary%20projections%20for%20primitive%20cube%20pairs.md#prime-weights-and-the-real-height)

A direct enumeration of all roots and all short vectors verified (1) for every \(9\le N\le500\). For \(N=1729\) there are 27 roots, seven short lattices, three anti-diagonal hits and two unordered primitive pairs. For \(N=4104\) there are nine roots and three short lattices, all on the anti-diagonal. Its positive pairs have common factors.

## A pointwise Fourier estimate

For square-free \(N\) supported on split primes let \(\mu_N\) give equal mass to the points \(r/N\bmod1\), \(r\in T_N\). By the Chinese remainder theorem their distribution is the sum of independent three-point distributions at \(c_p r_p/p\bmod1\), with \(c_p=(N/p)^{-1}\bmod p\) and \(r_p^3=1\bmod p\). For every nonzero integer \(k\) and an absolute \(c>0\),

$$
 |\widehat\mu_N(k)|\le\exp\!\left(-c\sum_{\substack{p\mid N\\p\nmid k}}\frac1p\right).
 \tag{2}
$$

For a primitive cube root \(\rho\bmod p\) and \(a=kc_p\not\equiv0\bmod p\), take the least signed residues \(u=a(\rho-1)\), \(v=a(\rho^2-1)\). Since \(v/u=\rho+1\bmod p\), \(p\mid u^2-uv+v^2\). The positive integer on the right is at least \(p\). Thus one circular difference between two phases is at least \(1/\sqrt{3p}\). The squared absolute value of their three-phase average is \(1-\frac29\sum_{i<j}(1-\cos(2\pi(\theta_i-\theta_j)))\le1-c/p\). Multiplication proves (2). In particular \(\sum_{p\mid N}1/p\to\infty\) implies weak equidistribution along that sequence. The argument gives no discrepancy at the shrinking lattice scale in (1).

## Exceptional moduli with one primitive pair

**Theorem.** Fix \(0<\eta<1/9\). For every sufficiently large \(X\) there are

$$
 \gg_\eta \frac{X^{2/3-2\eta}}{(\log X)^2}
 \tag{3}
$$

distinct square-free \(N\in[X/32,X]\), supported on primes congruent to \(1\bmod3\), with exactly one unordered positive representation. They have a set of \(h_0=(\eta/2+o(1))\log X/\log\log X\) prime factors, and at most seven additional primes. The measures \(\mu_N\) place \(1-o(1)\) of their mass in at most \(3^7\) intervals of length \(o(1)\). Fix the labels at the additional primes to those of either ordering of the unique positive pair. In that conditional distribution its root is isolated from every other root by circular distance \(\gg1/h_0\). For any \(\epsilon>0\) an interval of fixed radius \(c_\epsilon>0\) about the actual root has conditional mass at most \(\exp(-(\log3-\epsilon)h_0)\) for sufficiently large \(X\). All constants may depend on \(\eta\).

**Choosing the local coefficients.** Put \(Y=C(\eta\log X/\log\log X)^2\) with \(C\) a sufficiently large fixed constant. By the prime number theorem in the fixed progression \(13\bmod24\), we can choose a product \(P\) of primes \(p\in[Y,2Y]\) in that progression satisfying \(X^\eta/(2Y)<P\le X^\eta\). Take the longest initial segment whose product is at most \(X^\eta\). The supply has total log product asymptotic to \(Y/8\), and the stated formula for \(h_0=\omega(P)\) follows. Put \(L=X^{1/3}/(2P)\). For each prime \(\ell\equiv1\bmod3\) in \([L,2L]\), set \(s=P\ell\).

At each \(p\mid P\) choose three lifts of \(c_p\{1,\rho,\rho^2\}/p\) in a common real interval of length \(O(1/\sqrt p)\). Such a coefficient exists because the determinant-\(p\) lattice \(v=(\rho+1)u\bmod p\) has a nonzero point with \(\max(|u|,|v|)\le2\sqrt p\), by the pigeonhole principle. Its \(u\) is invertible, and \(c=u/(\rho-1)\bmod p\) works. Use \(c\) or \(2c\) so that \((3\ell(P/p)c)^{-1}\bmod p\) is a square. This is possible since \(p\equiv5\bmod8\). The resulting triple has diameter between positive constant multiples of \(1/\sqrt p\), by the same positive quadratic norm as in (2). Reflect the lifts if necessary so that the larger of their two successive gaps is the upper gap, then multiply the coefficient by a power of \(\rho\) so that the neutral label \(1\) is the largest lift. Both changes preserve the required quadratic class since \(-1\) and \(\rho\) are squares modulo \(p\). Each nonneutral label now falls below the neutral one by an amount between \(c_1/\sqrt Y\) and \(c_2/\sqrt Y\), for absolute constants \(c_1,c_2>0\).

Choose \(x_0\bmod P\) from the congruences \(x_0^2=(3\ell(P/p)c_p)^{-1}\bmod p\). Use integers \(x=x_0+Pz\) in \(s/4<x<s/3\) and put \(y=s-x\). Then

$$
 Q=x^2-xy+y^2=3x^2-3sx+s^2,\qquad N=sQ=x^3+y^3.
$$

These \(N\) are in \([X/32,X]\), and \((N/p)^{-1}\equiv c_p\bmod p\) at every prescribed prime. The root of each ordered positive pair is \(1\bmod p\) there.

**Square-free values and uniqueness.** The interval for \(z\) has length \(\asymp L\). Outside \(6P\ell\) the congruence \(Q(z)=0\bmod p\) has \(\rho(p)=2\) simple roots for \(p\equiv1\bmod3\) and none for \(p\equiv2\bmod3\), by its discriminant \(-3s^2P^2\). The primes of \(6P\) have no roots. The level \(D=L^{0.95}\) dimension-one lower linear sieve with sifting limit \(z_0=L^{0.46}\) leaves \(\gg L/\log L\) values, uniformly in \(P,\ell,x_0\). Indeed the main progression count for square-free \(d\) has error \(O(\rho(d))\), and \(\sum_{d\le D}\rho(d)\le\sum_{d\le D}\tau(d)\ll D\log D\). The dimension bound follows from Mertens' formula for \(1\bmod3\). Removing primes dividing \(P\) only decreases the inverse sieve product over any subinterval. In particular the density product is \(\gg1/\log z_0\) and \(0.95/0.46>2\). Discard the \(O(1)\) values with \(\ell\mid x\). Then \(\gcd(x,y)=1\) and \(\gcd(s,Q)=1\). [Iwaniec, *Rosser’s sieve*](https://www.impan.pl/en/publishing-house/journals-and-series/acta-arithmetica/all/36/2/102606/rosser-s-sieve) · [Williams, Theorem 1](https://people.math.carleton.ca/~williams/papers/pdf/057.pdf#page=4)

Write \(\gamma=2/(1-3\eta)<3\). We have \(Q\ll L^\gamma\). Thus survivors have at most six prime factors with multiplicity, as \(7(0.46)>3\). For \(\sigma=(3-\gamma)/4>0\), squares of primes \(z_0<p\le L^{1-\sigma}\) exclude \(O(L/z_0+L^{1-\sigma})\) values by counting the two simple lifts modulo \(p^2\). A larger square gives \(Q=Mp^2\), \(M\ll L^{(\gamma-1)/2}\), and

$$
 (2Mp)^2-3M(2x-s)^2=Ms^2 .
$$

For fixed \(M\) this costs \(L^{o(1)}\) solutions uniformly. In the nonsquare case the totally positive algebraic integer \(2Mp+(2x-s)\sqrt{3M}\) generates one of at most \(\tau(Ms^2)\) integral ideals of norm \(Ms^2\) in a real quadratic field. Its two conjugates lie between \(L^{-O(1)}\) and \(L^{O(1)}\). Distinct totally positive unit multiples are spaced by at least \(\log((3+\sqrt5)/2)\) in the logarithm of an embedding, since a nontrivial totally positive unit of norm one has integral trace at least three. When \(3M\) is square the two ordinary integer factors give the same bound. These exclusions total \(o(L/\log L)\). Every leftover prime of \(Q\) splits by the preceding root criterion. [Related square-factor calculation](represented-large-selmer.md)

There are \(\gg L/\log L\) choices of \(\ell\). The resulting \(\gg L^2/(\log L)^2\) unordered pairs are distinct since their sums give \(\ell\) and \(x<y\). Heath-Brown's bound for points off the lines on the Fermat cubic surface removes at most \(O_\nu(X^{4/9+\nu})\) candidate pairs that have a second positive representation. Indeed each such pair gives a distinct nontrivial ordered collision of height \(O(X^{1/3})\). Since \(2/3-2\eta>4/9\), the remaining distinct integers give (3). At \(\eta=1/12\) there are at most five primes in \(Q\), so at most six auxiliary primes suffice. [Heath-Brown, Theorem 1 and its corollary](https://www.impan.pl/en/publishing-house/journals-and-series/acta-arithmetica/all/79/1/109531/the-density-of-rational-points-on-cubic-surfaces)

**Where the primitive roots lie.** Condition on the labels at the primes of \(\ell Q\). The prescribed coordinates are independent. Their summed lifts have variance \(O(h_0/Y)=O(1/h_0)\), so in each conditional distribution \(1-O(h_0^{-1/2})\) of the mass lies in an interval of length \(O(h_0^{-1/4})\) by Chebyshev. This proves the unconditional assertion by taking at most \(3^7\) translates, and leaves an interval of length bounded below on which \(\mu_N=o(1)\).

For either genuine root all prescribed labels are neutral. Switching \(j\) of them decreases the sum of the chosen real lifts by an amount in \([c_1j/\sqrt Y,c_2j/\sqrt Y]\). The choice of \(C\) ensures \(c_2h_0/\sqrt Y<1/4\), so this is also the circular distance. In particular a changed word has distance at least \(c_1/\sqrt Y\gg1/h_0\). An interval of radius \(t\) about the genuine root has conditional mass at most

$$
 3^{-h_0}\sum_{0\le j\le t\sqrt Y/c_1}\binom{h_0}{j}2^j .
$$

Since \(\sqrt Y/h_0\) is bounded, the entropy bound for this sum gives the assertion on taking \(t=c_\epsilon\) sufficiently small. Conditioning is essential to this last estimate since the locations of the other translates depend on the auxiliary primes.

Kowalski and Soundararajan's Theorems 1.2 and 1.6 bound discrepancy averaged over moduli. Bourgain, Konyagin and Shparlinski bound small rational lifts in a subgroup modulo a prime. Their rational-product injection uses products of order at most \(\lfloor\log(p/2)/(2\log H)\rfloor\), which is only one at \(H=p^{1/3}\). Neither estimate gives a pointwise bound for these composite moduli at the critical height. Equation (1) identifies the remaining issue precisely as the number of short root lattices after subtracting their rational anti-diagonal contribution. The constructed exceptional integers themselves have \(P(N)=1\). [Kowalski and Soundararajan, Theorems 1.2 and 1.6](https://arxiv.org/pdf/2003.12965#page=2) · [Bourgain, Konyagin and Shparlinski, §2](https://arxiv.org/pdf/1103.0567#page=3)
