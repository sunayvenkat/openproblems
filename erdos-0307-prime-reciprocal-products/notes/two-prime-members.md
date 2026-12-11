# A member with two odd prime factors

Suppose a witness has one member $pq$ for primes $3\le p<q$. Its other member $e$ is $p+q$. If $p=3$, then $e$ has at least **114,916,198 distinct prime factors** and $q>10^{10^9}$. If $p\ge5$, then $e$ has more than **$2.88\cdot10^{58}$ distinct prime factors** and $q>10^{10^{60}}$. These bounds allow every choice and number of partner primes.

Indeed, $(pq)'=p+q=e$ and $e'=pq$. The even squarefree integer $e$ is composite, and every factor is at most $e/2<q$. Thus $q$ really is the largest prime and this covers every odd prime core $d=p$ in Bado's reduction. Put $\sigma(n)=n'/n$ for squarefree $n$. Then

$$
\sigma(e)=\frac{pq}{p+q}=p-\frac{p^2}{e}.
$$

The first 58 prime reciprocals sum to less than 2, whereas the union of a witness has mass above 2. Hence $e$ has at least 57 factors and $e\ge2^{57}$. Moreover $e>p^2$ for every odd prime core. For $p=3$ the last bound suffices. For $p\ge5$, the contrary would give $p/2<\sigma(e)\le\omega(e)/2\le\log_2(e)/2\le\log_2 p<p/2$. Consequently the smaller prime is uniquely determined by $e$ as $p=\lceil\sigma(e)\rceil$.

## The prime 3

Order all primes other than 3 increasingly. Let $s_j$ be the sum of the first $j$ reciprocals. For $j=114916197$ the next eligible prime is $z=2358926351$. With $H=2^{90}$, summing $\lfloor H/r\rfloor$ over the first $j$ primes gives $L$ such that

$$
3H-(L+j)=474980906502419281,\qquad
L+\lfloor H/z\rfloor-3H=49808703181457377 .
$$

In particular $s_j\le(L+j)/H<3-9/2^{57}\le\sigma(e)$, whereas $s_{j+1}>3$. Thus even the largest possible mass of $j$ eligible primes is insufficient. The partner needs at least $j+1$ primes and its largest factor is at least $z$.

An independent check sums the reciprocals without listing all the primes. Put $N=z-1$ and initialize $G(v)=H_v-1$, where $H_v=\sum_{i=1}^v1/i$. For each prime $p\le\sqrt N$ in ascending order, visit the distinct quotients $v=\lfloor N/i\rfloor\ge p^2$ in decreasing order and subtract $(G(\lfloor v/p\rfloor)-G(p-1))/p$ from $G(v)$. This removes exactly the composites of least prime factor $p$. Computing the initial sums and each update with outward-rounded intervals verifies $G(N)-1/3<3-9/2^{57}$ and $G(N)-1/3+1/z>3$. Counting primes at the two endpoints gives $\pi(z-1)=114916198$ and $\pi(z)=114916199$.

The product of the first $j+1$ eligible primes is a lower bound on $e$. In each sieve block starting at $b$, each prime contributes at least $\lfloor\log_2(b^8)\rfloor/8$ to the binary logarithm of the product. Summing gives $\log_2(e)\ge27115032587/8>(10/3)10^9+2$. Since $10^3<2^{10}$, this gives $e>4\cdot10^{10^9}$ and $q=e-3>10^{10^9}$. [Segmented sieve and exact bounds](../code/two_prime_members.py)

## Every larger prime core

For $p\ge5$ define

$$
z_p=\exp\!\left(\exp\!\left(p+\frac1p-0.26153-\frac1{p^6}\right)\right).
$$

We claim $\omega(e)\ge\pi(z_p)$ and $\log q>0.98z_p$, with natural logarithms. For the error term in $\sigma(e)$, the inequalities $\sigma(e)>p-1$ and $\sigma(e)\le\log_2(e)/2$ give $e>4^{p-1}$. In particular $e>2p^8$: use $e\ge2^{57}$ through $p=17$, and $4^{p-1}>2p^8$ for $p\ge19$ (the ratio increases). Thus $p^2/e<1/(2p^6)$.

Write $S(y)=\sum_{\ell\le y,\ \ell\ {\rm prime}}1/\ell$. Dusart's Theorem 5.6 bounds $|S(y)-\log\log y-M|$ by $0.2/\log^3 y$ for $y\ge2278383$, where $M$ is the prime reciprocal constant. Even the loose bound $M<0.26153$ follows from the preceding sieve: $S(z)<3+1/3+1/z$, so $M<3+1/3+1/z-\log\log z+0.2/\log^3z<0.26153$. Since $0.2/\log^3z_p<1/(2p^6)$ for $p\ge5$, we have

$$
S(z_p)<p+\frac1p-\frac1{2p^6}<\sigma(e)+\frac1p .
$$

The latter sum uses $\omega(e)+1$ distinct primes, since $p\nmid e$. It exceeds the maximum achievable with $\pi(z_p)$ primes. Hence $\omega(e)\ge\pi(z_p)$ and $pe$ exceeds the product of all primes up to $z_p$. Dusart's Theorem 4.2 gives $\vartheta(z_p)>0.99z_p$. As $q>e/2$ and $\log(2p)<0.01z_p$, this proves the height claim. The function $z_p$ increases with $p$, and $z_5>4\cdot10^{60}$. Dusart's Corollary 5.3 gives $\pi(y)\ge y/(\log y-1)$ here, proving the stated numerical bounds. [Dusart, *Explicit estimates of some functions over primes*, Theorems 4.2, 5.6 and Corollary 5.3](https://doi.org/10.1007/s11139-016-9839-4)

## A congruence for the two primes and the partner cardinality

For all odd $p$ the primes $p,q$ are equal modulo 4 because $p+q$ is twice an odd integer. In fact their residues determine $\omega(e)$ modulo 8:

$$
\omega(e)\equiv\frac{p+q-2}{4}+(-1)^{(p-1)/2}\pmod8.
$$

Write $v=e/2$. Then $2v'=(2p-1)v-p^2$, so the Jacobi symbol $(v'\mid v)=(-2\mid v)$ since $p$ is coprime to $v$. Substitute this derivative and symbol into the odd factor-count formula and add one for the prime 2. Reduction at the eight odd classes of $v\bmod16$ gives $(v-1)/2+(-1)^{(p-1)/2}$. This calculation also works if $v=1$ with the usual Jacobi convention. At $p=3$ it gives $q\equiv4\omega(e)+3\bmod32$. [Odd factor-count formula](bado-fixed-divisors.md#a-factor-count-test-at-every-size)

Run the certificate from the problem folder with Python 3.8 or later.

~~~~sh
python code/two_prime_members.py
~~~~
