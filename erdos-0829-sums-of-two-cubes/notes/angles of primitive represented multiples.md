# Angles of primitive cube sums with a prescribed Eisenstein norm

Let \(P\) be a square-free product of \(h\) primes congruent to \(1\bmod3\). For every such sequence with \(h\sim\log P/\log\log P\), every fixed \(A>0\), and uniformly for \(1\le u\le2\),
\[
\begin{split}
 2^{-h}\#\{(a,b):\;&a>b>0,\ a^2-ab+b^2=P,\\[-2pt]
                   &a^3+b^3\le uP^{3/2}\}
   =1-\frac3\pi\arccos(u/2)+O_A(h^{-A}).                     \tag{1}
\end{split}
\]
Each pair is primitive, and the integers \(a^3+b^3\) counted in (1) are distinct. In particular at least \(c_A2^h/h^A\) distinct primitively represented multiples lie between \(P^{3/2}\) and \((1+h^{-A})P^{3/2}\). The same lower count holds between \((2-h^{-2A})P^{3/2}\) and \(2P^{3/2}\). The exponent \(3/2\) for the worst-case first primitive multiple, allowing any assignment of the primes of \(P\) to the factors of the form, is established in the [prescribed prime divisor argument](completing%20dense%20split%20cores.md).

**Passing from ideals to integers.** Write \(\omega=(-1+i\sqrt3)/2\). For each prime \(p\mid P\) choose \(\pi_p\in\mathbb Z[\omega]\) of norm \(p\). A norm-\(P\) ideal is specified by independently choosing \(\pi_p\) or its conjugate, yielding \(2^h\) ideals. Each has exactly one generator \(a+\omega b\) with \(0<\theta=\arg(a+\omega b)<\pi/3\). The bounding rays would force the norm to be a square, and multiplication by the six units rotates the rays by multiples of \(\pi/3\). In this sector \(a>b>0\), and the formula for real and imaginary parts gives
\[
 \frac{a+b}{\sqrt P}=\cos\theta+\sqrt3\sin\theta
                     =2\cos(\pi/3-\theta).
\]
This is strictly increasing. Equal angles for two generators of the same norm imply equal generators. Square-freeness rules out any common divisor of \(a,b\), and \(a^3+b^3=P(a+b)\).

**A discrepancy estimate for every prescribed product.** On the circle of circumference \(\pi/3\), let \(\mu\) be the uniform probability measure on these angles, and let \(D\) be its supremum discrepancy on arcs against normalized length. Its Fourier coefficients at positive integral frequencies satisfy
\[
 |\widehat\mu(j)|=\prod_{p\mid P}|\cos(6j\arg\pi_p)|.
\]
The product identity is already classical in the study of angles on norm circles. Marmon obtained discrepancy results for almost all represented hexagonal norms. Here the condition on the number of prime factors gives a deterministic estimate on each indicated circle. [Marmon, *Hexagonal lattice points on circles*](https://people.kth.se/~kurlberg/eprints/marmon.pdf)

Fix an integer \(k\ge1\). Suppose \(M\) of the primes of \(P\) are at most \(Y\), and \(M\ge4k\). For constants \(c_k,C_k>0\) depending only on \(k\),
\[
 D\le C_k\left[M^{-k}+\log(2M)
            \exp\{-c_k M(M/Y)^{2k}\}\right].                       \tag{2}
\]
To prove this, fix \(1\le j\le c_k M^k\), and set \(\delta=c'_k(M/Y)^k\). If at least \(M/2\) of the small prime angles satisfy \(\operatorname{dist}(6j\arg\pi_p,\pi\mathbb Z)<\delta\), each product of \(k\) distinct such prime elements has its phase within \(k\delta\) of \(\pi\mathbb Z\). There are at least \(\binom{\lceil M/2\rceil}{k}\gg_k M^k\) different directions of these products modulo units. Indeed their distinct square-free norms have different prime supports. Collinear lattice elements have rational quotient after rotating by a unit, which would make the quotient of the norms a rational square.

The folded product angles have separation at least \(c/Y^k\) on the circle. Rotate two such elements by units to minimize the angular difference. The absolute determinant of two noncollinear Eisenstein lattice vectors is at least \(\sqrt3/2\), while their lengths have product at most \(Y^k\). The bad phases occupy \(O(j)\) arcs of total length \(O(k\delta)\), so they contain at most \(C(j+k\delta Y^k)\) separated directions. Taking \(c_k,c'_k\) sufficiently small contradicts the preceding lower bound. Therefore at least \(M/2\) factors have absolute cosine at most \(\exp(-c\delta^2)\). This bounds \(|\widehat\mu(j)|\) by the exponential in (2). The Erdős–Turán inequality with cutoff \(\lfloor c_k M^k\rfloor\) proves (2), enlarging \(C_k\) for bounded \(M\). [Erdős and Turán, *On a problem in the theory of uniform distribution*, I](https://users.renyi.hu/~p_erdos/1948-02.pdf) · [Vaughan, Theorem 5.1](https://personal.science.psu.edu/rcv4/677C05.pdf)

Under the hypothesis of (1), \(\log P\sim h\log h\). For each fixed \(\eta>0\), all but \(o(h)\) of the prime factors are at most \(h^{1+\eta}\). In fact if \(l\) primes exceed this threshold, the product of the rest is at least \((h-l)!\), giving \(\log P\ge(h+\eta l)\log h-O(h)\) uniformly in \(l\). Take \(Y=h^{1+1/(4k)}\) and \(M\ge h/2\). Then \(M(M/Y)^{2k}\gg_k\sqrt h\), so (2) gives \(D\ll_k h^{-k}\). Choosing \(k>A\) proves (1) and lets its error be made smaller than the two endpoint interval masses. For the upper endpoint use \(1-\cos t\asymp t^2\) near zero.

The counts in (1) concern different integers with the same prescribed quadratic factor. A single integer in #829 can arise from many different quadratic factors.
