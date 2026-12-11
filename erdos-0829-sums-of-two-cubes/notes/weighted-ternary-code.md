# A weighted ternary code for sums of two cubes

Let \(R(n)\) count ordered nonnegative pairs \(a^3+b^3=n\), let \(R_*(N)\) count the primitive pairs among them, and let \(h\) count the distinct prime factors \(p\equiv1\bmod3\) of \(N\). A primitive pair with a zero coordinate has \(N=1\), where \(R_*(1)=2\). Write \(H(t)=-t\log t-(1-t)\log(1-t)\). The projective determinant and a weighted version of the first coding-theory linear programming bound give, for every \(\epsilon>0\),
\[
 R_*(N)\ll_\epsilon \exp((c+\epsilon)h),\qquad
 \limsup_{n\to\infty}\frac{\log\max(1,R(n))\log\log n}{\log n}
 \le c=H(1/9)+\frac{\log2}{9}=0.42584844923858\ldots .
\]
The Fourier argument below proves the needed weighted version directly. For the equal-weight first linear programming bound, see [Chailloux and Debris-Alazard, Theorem 4](https://arxiv.org/html/2405.07666v2#S4.SS1). The spectral method for Hamming balls also appears in [Navon and Samorodnitsky](https://arxiv.org/abs/math/0702425).

## Primitive pairs and weighted separation

For \(p^e\parallel N\), both coordinates of a primitive pair are units modulo \(p\). If \(p\ne3\), the roots of \(z^3=-1\bmod p\) are simple and lift uniquely modulo \(p^e\). There is one common direction for \(p\equiv2\bmod3\) and three possible directions for \(p\equiv1\bmod3\). At \(3\mid N\), the lifting-the-exponent identity gives \(v_3(a+b)=e-1\). In particular \(e\ge2\).

Label the three roots independently at each split prime by \(0,1,2\), giving a word in \(G=(\mathbb Z/3)^h\). Give its \(p\)-coordinate weight \(w_p=e\log p\) and put \(W=\sum w_p\). For distinct pairs \((a,b)\) and \((u,v)\), \(av-bu\ne0\) because the slope determines a point in this positive real slice. Its absolute value is at most \(N^{2/3}\). At every agreement the determinant is divisible by \(p^e\), losing only one factor of \(3\) at the ramified prime. Therefore
\[
 d_w(x,y)=\sum_{p:x_p\ne y_p}w_p\ge\tfrac13\log N-\log3\ge W/3-\log3 .
\]
For \(N>27\) the encoding is injective. For bounded \(h\), the crude bound \(3^h\) suffices.

## The Fourier bound with arbitrary positive coordinate weights

For \(x\in G\) write \(d_w(x)=\sum_{i:x_i\ne0}w_i\). Define a symmetric operator on functions on \(G\) by
\[
 (Af)(u)=\sum_i w_i\bigl(f(u+e_i)+f(u-e_i)\bigr).
\]
On the character indexed by \(x\), its eigenvalue is \(a(x)=2W-3d_w(x)\). If a code \(C\) has minimum weighted distance at least \(D>0\), put \(\sigma=2W-3D\). For any subset \(B\subset G\), let \(\lambda\) be the largest eigenvalue of \(A\) restricted to \(B\) with zero boundary values. If \(\lambda>\sigma\), then
\[
 |C|\le\frac{2W-\sigma}{\lambda-\sigma}|B|. \tag{1}
\]
To verify this, take a nonnegative Perron eigenvector \(f\) on \(B\) and extend by zero. Then \(Af-\sigma f\ge0\) pointwise. Use the Fourier transform \(\widehat f(x)=\sum_u f(u)\chi_x(u)\). The function \(g(x)=(a(x)-\sigma)|\widehat f(x)|^2\) has nonnegative Fourier coefficients since they are the coefficients of \((Af-\sigma f)*\widetilde f\), where \(\widetilde f(u)=f(-u)\). Its constant coefficient is \((\lambda-\sigma)\sum_u f(u)^2\). The sum \(\sum_{x,y\in C} g(x-y)\) is at most \(|C|g(0)\) by the separation, and is at least the constant coefficient times \(|C|^2\) by positivity of the other Fourier coefficients. Now apply \((\sum f)^2\le |B|\sum f^2\).

Take \(B\) to be the ordinary ternary Hamming ball of radius \(\lfloor\beta h\rfloor\). The Rayleigh quotient of any radially symmetric function for \(A\) is \(W/h\) times its quotient for the unweighted Hamming adjacency, because all coordinates make the same contribution. In the normalized shell-indicator basis the latter adjacency has diagonal \(j\) and consecutive off-diagonal entries \(\sqrt{2(j+1)(h-j)}\). Use the sum of the last \(\lfloor\sqrt h\rfloor\) shell indicators in this normalized basis, with equal coefficients. Their Rayleigh quotient gives
\[
 \frac{\lambda}{W}\ge\beta+2\sqrt{2\beta(1-\beta)}-o(1).
\]
The error depends only on \(h\) and fixed \(\beta\), uniformly in the weights. The expression is \(1\) at \(\beta=1/9\) and is strictly increasing there. In the arithmetic application take \(D=W/3-\log3\), whence \(\sigma=W+3\log3\). As \(W\ge h\log7\), for any fixed \(\beta\in(1/9,2/3)\) sufficiently large \(h\) gives \(\lambda-\sigma\gg_\beta W\). Equation (1), Stirling's formula for \(|B|=\sum_{j\le\beta h}2^j\binom hj\), and then \(\beta\downarrow1/9\) prove the primitive estimate.

A finite unequal-weight certificate illustrates the signs and normalizations in (1). Take \(h=3\), weights \((1,2,4)\), and \(D=3\), so \(\sigma=5\). On the radius-one ball, assign \(f(0)=21\) and \(f(\pm e_i)=3,7,21\) respectively. Directly \(Af(0)=202\) and \(Af(\pm e_i)=8 f(\pm e_i)\). Thus \(Af-5f\) is pointwise nonnegative. The Fourier multiplier \(g\) above has \(g(0)=62{,}001\) and mean \(5{,}031\). All 27 Fourier coefficients were checked by exact integer arithmetic against \((Af-5f)*\widetilde f\), the least being \(529\). It gives \(|C|\le 62{,}001/5{,}031<13\); the example \(C=\{(a,a,b): a,b\in\mathbb F_3\}\) has size nine and minimum weighted distance three. A second exact check used weights \((1,2,3,5)\), \(D=6\), and a radius-two ball. All 81 Fourier coefficients were nonnegative, and the ratio bound was less than \(31.092\).

The [exact verifier](../code/check_829_code.mjs) evaluates the 27-coefficient example and checks all 28 pairs of words in the manuscript's eight-representation example.

## Reintroducing a common gcd

For \(z=e^{c+\epsilon}\), the identity \(R(n)=\sum_{g^3\mid n}R_*(n/g^3)\) majorizes \(R(n)\) by a constant times a multiplicative function \(F\). A split prime power \(p^\nu\) has factor
\[
 F(p^\nu)=\sum_{j=0}^{\lfloor\nu/3\rfloor}z^{[\nu-3j>0]} .
\]
Other primes have the smaller factor \(1+\lfloor\nu/3\rfloor\). For a split prime the sequence satisfies \(F(p^{\nu+3})=F(p^\nu)+z\), with initial values \(1,z,z\). Since \(z^3\ge 1+z\), induction gives \(F(p^\nu)\le z^\nu\). For any fixed \(\eta>0\), primes below \((\log n)^{1-\eta}\) contribute at most \(O((\log n)^{1-\eta}\log\log n)=o(\log n/\log\log n)\) to \(\log F(n)\), since every individual factor is \(O_\epsilon(1+\log n)\). The sum of the exponents at larger primes is at most \(\log n/((1-\eta)\log\log n)\). Taking \(\eta,\epsilon\downarrow0\) gives the claimed global bound.

## How many words can pass both the distance and divisor tests?

For a primitive pair and a square-free \(N\) supported on split primes, give \(-1\) label zero and label the two inverse roots by \(1,-1\). The product of the primes at the zero coordinates is exactly \(s=x+y\). It satisfies \(N^{1/3}\le s\le(4N)^{1/3}\). The values of \(s,N\) determine the unordered pair, since \(xy=(s^3-N)/(3s)\). Exchanging \(x,y\) negates the word.

There are infinitely many square-free \(N\) with \(R(N)=0\) admitting **abstract words** that meet the distance, divisor-window, sign-reversal, and zero-set uniqueness requirements in sets of size at least
\[
\exp\!\left(\left(\frac{\log 2}{3}-o(1)\right)\frac{\log N}{\log\log N}\right).
\]
The words specify actual local cube roots. The requirement that one small rational number realize those roots simultaneously carries additional information.

Take \(h=3k\) large and \(Y=Ch\log h\) for a sufficiently large absolute \(C\). In \([Y,1.1Y]\) choose \(h-1\) primes congruent to one modulo nine and one congruent to four modulo nine. The prime number theorem in fixed arithmetic progressions supplies these choices. Their product \(N\equiv4\bmod9\) has no two-cube representation since the cube residues are \(0,1,-1\). Write \(W=\log N\) and \(\Delta=\log(1.1)\). One has \(h\sim\log N/\log\log N\).

At least a fraction \(1/[6(k+1)]\) of the \(k\)-element supports have log-product in \([W/3,W/3+\Delta]\). For a proof, permute the primes uniformly and partition them into three ordered blocks of size \(k\). One block has log-product at most the mean \(W/3\), and another at least that mean. For every ordered pair of distinct blocks take the \(k+1\) supports obtained by successively replacing the first block's entries by the corresponding entries of the second. Consecutive log-products change by at most \(\Delta\). At least one of these \(6(k+1)\) supports lies in the stated interval. Each support at a specified step has the uniform distribution on \(k\)-subsets by permutation symmetry. The union bound gives the fraction claimed. Every resulting product lies between \(N^{1/3}\) and \(1.1N^{1/3}<(4N)^{1/3}\).

Start with all words having one of these subsets as their exact zero set. They number at least \(\binom{h}{h/3}2^{2h/3}/[6(k+1)]=\exp((\log3-o(1))h)\). Select one word \(v\) and its negative, and remove every remaining word in either ordinary Hamming ball of radius \(r=\lceil W/(3\log Y)\rceil=h/3+O(h/\log h)\) about them or with the same zero set. Repeat until the set is exhausted. Each selection removes at most
\[
2\sum_{j\le r}\binom hj2^j+2^{2h/3}
=\exp\!\left(\left(H(1/3)+\tfrac13\log2+o(1)\right)h\right).
\]
The resulting number of selected sign pairs has the claimed lower bound by Stirling's formula and \(\log3-H(1/3)-(\log2)/3=(\log2)/3\). Only one sign pair uses each selected zero set. The words within a sign pair differ on \(2h/3\) coordinates, and words from different sign pairs differ on at least \(r+1\). For large \(h\) both differing-prime products exceed \(N^{1/3}\). Each word specifies a modular root of \(T^3+1\) by the Chinese remainder theorem.

One can also satisfy the local square tests in the [divisor-discriminant construction](pure-cubic.md). Take the nonrepresented product \(N\) from its proof with \(h=3k\) factors in \([X,1.1X]\), all in one residue class modulo \(72\prod_{p\le y}p\) and all having the same pairwise Legendre symbol. The proof there shows that **every** product \(s\) of \(k\) factors satisfies the finite-prime conditions for \(D_s=(4N/s-s^2)/3\). The block-interchange argument above gives the required real interval for at least \(1/[6(k+1)]\) of these supports. The same greedy choice, now with \(Y=X\), produces \(\exp(((\log2)/3-o(1))h)\) sign pairs meeting the weighted distance requirement. Each selected word has local coordinates \((s+t)/2,(s-t)/2\) with \(t^2=D_s\) at every \(p\mid N\) and every \(p\le y\), and positive real coordinates. At a support prime the ratio reduces to \(-1\). At a prime dividing \(N/s\), the two unit square roots of \(-s^2/3\bmod p\) give the two distinct inverse nontrivial directions, so either prescribed label can be realized locally. At two the odd square root gives integral coordinates. Taking \(y=e^{\sqrt h}\) as in the linked proof gives more words than every fixed power of \(\log N\), with all primes up to \(c\log N/(\log\log N)^2\) checked. Taking \(y=C'h\) for a sufficiently large absolute \(C'\) still gives the clique count used there: \(L\ge X^{0.90}\) for the prime pool, while \(h\log4\le0.1\log X\) since \(\log X\asymp y\). Here \(\log N\asymp h^2\), giving at least \(\exp(c'\sqrt{\log N})\) sign pairs with all primes up to \(c''\sqrt{\log N}\) checked. Both constructions have \(R(N)=0\).

A lift of a word with coprime positive coordinates \(x,y\le N^{1/3}\) and ratio defined at every \(p\mid N\) would have \(N\mid x^3+y^3\). For these square-free noncubes its sum is strictly between zero and \(2N\), hence would equal \(N\). Obtaining such small global lifts for the words would already give genuine representations.

In the 85-digit, twelve-prime example from the divisor-discriminant proof, all 240 divisors in the allowed real interval pass the square test at \(2,3,5\) and at every prime of \(N\). An exhaustive integer square-root check gives \(R(N)=0\). Greedily choosing signs on these divisors produced 146 distinct supports and their 292 oriented words. Every one of their 42,486 pairwise distances satisfies \(d_w\ge (\log N)/3\). [Reproduce the finite examples](../code/check_829_code.mjs)

## Checking the mixed-branch determinant

Independently, consider a determinant on \(3b\) primitive rows evaluated on a basis of degree \(\le b\) on \(X^3+Y^3=N\). Fix a simple root \(\zeta\) and let \(k\) rows lie on \(X-\zeta Y\equiv0\bmod p^e\). The branch-adapted basis has \(b+1\) columns of vanishing order zero, two of every order \(1,\ldots,b-1\), and one of order \(b\). The exact sum of its \(k\) smallest orders is \(\lfloor (k-b)_+^2/4\rfloor\). Hence the determinant has valuation at least \(e\lfloor(k-b)_+^2/4\rfloor\) at a simple root.

At \(p=3\), every row satisfies \(v_3(X+Y)=e-1\). On the associated homogeneous graded quotient set \(t=(X+Y)/Y\). Its relation is \(t(t^2-3t+3)=0\). In homogeneous degree \(j\ge2\), the block transition from \(1,t,t^2\) to \(1,t^{j-1},t^j\) has determinant \(3^{j-2}\), since multiplication by \(t\) on the span of \(t,t^2\) has determinant \(3\). Translation from \(X/Y\) to \(t\) is unimodular. The whole change of filtered basis thus has valuation \((b-1)(b-2)/2\), and the valuation of the original determinant is at least \((e-1)b^2-(b-1)(b-2)/2\).

The executable check in the same folder now includes seven split-prime occupancy profiles and three ramified cases. For example \(p=31,e=3,b=4\) gives valuations \(12\) for \(8,3,1\) rows and \(27\) for \(1,1,10\) rows, attaining the bounds. At \(p=3\) the test gives \(12,36,100\) against the lower bounds \(4,17,61\). All valuations were computed from full integer determinants on modular lifts at precision greater than the reported valuation.
