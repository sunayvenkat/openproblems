# A prime-counting bound for the unrestricted equation

Fix any squarefree integer $d>1$, set $u=d'$, and let $N_d(X)$ count primes $x\le X$ for which $e=d+ux$ is squarefree and $e'=dx$. This count includes every possible [Bado witness](bado-fixed-divisors.md) with this $d$ and $x\le X$, including when the partner has arbitrarily many prime factors.

For an absolute implied constant and all sufficiently large $X$,

$$
N_d(X)\ \ll\ \left(\frac{du}{\varphi(du)}\right)^2\frac{X}{(\log X)^2}.
$$

In particular, for each fixed $d$ the candidates have relative density zero among primes. The upper bound grows with $X$ and leaves the existence of individual witnesses unresolved.

Using the full equality and its consequences for the spacing of divisors gives a stronger bound when $d$ is fixed. It also counts composite values of $x$ and applies in short intervals. [Divisor-spacing bound](#a-stronger-bound-from-the-exact-equality)

## Forbidden residues

Let $p$ be a prime coprime to $du$. For a candidate $x>p$, exclude the $p$ multiples of $p$ modulo $p^2$. There is also a nonzero residue $x\equiv-d/u\pmod p$ in which $p\mid e$. Of its $p$ lifts modulo $p^2$, only one is possible. Indeed, $e'\equiv e/p\pmod p$ for squarefree $e$, so $ue'=d(e-d)$ requires

$$
u^2x+ud+pd^2\equiv0\pmod{p^2}.
$$

The two groups of excluded residues are disjoint. Their union $B_p$ has $2p-1$ elements. Its proportion is $g(p)=(2p-1)/p^2$, giving $1-g(p)=(1-1/p)^2$.

## Upper-bound sieve

Here are the Selberg upper-bound weights explicitly. Set $Z=\lfloor X^{1/10}\rfloor$ and $P=\prod_{p\le Z,\,p\nmid du}p$. Extend $g$ multiplicatively to divisors of $P$. The Chinese remainder theorem shows that the number of $n\le X$ hitting $B_p$ for **every** $p\mid m$ is $Xg(m)+O(m^2)$ for each $m\mid P$. This follows by counting the specified classes modulo $m^2$.

In the sums over individual weights, the indices belong to $\mathcal D=\{m\mid P:m\le Z\}$. Define $h(p)=g(p)/(1-g(p))$, extend $h$ multiplicatively, and put $G=\sum_{m\in\mathcal D}h(m)$. Choose real weights $\lambda_m$ by the finite system

$$
\sum_{\substack{m\in\mathcal D\\\ell\mid m}}g(m)\lambda_m
   =\mu(\ell)h(\ell)/G\qquad(\ell\in\mathcal D).
$$

Möbius inversion gives $\lambda_1=1$ and

$$
|\lambda_m|=\frac{\prod_{p\mid m}(1+h(p))}{G}
\sum_{\substack{j\mid P,\ j\le Z/m\\(j,m)=1}}h(j)\le1.
$$

For the inequality, expand the product. Each resulting $h(aj)$ with $a\mid m$ corresponds to a distinct divisor $aj\in\mathcal D$.

For an integer $n$, let $B(n)$ be the product of the primes $p\mid P$ for which $n$ hits $B_p$. If $n$ avoids all forbidden classes then $\sum_{m\in\mathcal D,\,m\mid B(n)}\lambda_m=1$. Summing the square of this expression over $1\le n\le X$ therefore bounds the count of survivors. The main term divided by $X$ is

$$
\sum_{m,j\in\mathcal D}\lambda_m\lambda_j\,g(\operatorname{lcm}(m,j))
=\sum_{\ell\in\mathcal D}\frac1{h(\ell)}
 \left(\sum_{\substack{m\in\mathcal D\\\ell\mid m}}g(m)\lambda_m\right)^2
=\frac1G.
$$

The first equality uses $1/g(c)=\sum_{\ell\mid c}1/h(\ell)$ for squarefree $c$. The total counting error is $O(Z^6)$ because there are at most $Z^2$ pairs, their least common multiples are at most $Z^2$, and the weights have absolute value at most one. Adding back primes $x\le Z$ gives $N_d(X)\le Z+X/G+O(Z^6)$.

## Size of the denominator

Take $Y=Z^{1/8}$. On the divisors of the product of eligible primes through $Y$ (here eligible means $p\nmid du$), put probability proportional to $h(m)$. The probability of including $p$ is $h(p)/(1+h(p))=g(p)$. Thus

$$
\mathbb E\log m\le2\sum_{p\le Y}\frac{\log p}{p}\le4\log Y=\tfrac12\log Z.
$$

For the second inequality, put $N=\lfloor Y\rfloor$. Then $\lfloor N/p\rfloor\ge N/(2p)$ and $\sum_{p\le N}\lfloor N/p\rfloor\log p\le\log(N!)\le N\log N$. At least half of the divisor weight therefore has $m\le Z$ and contributes to $G$.

The full weight is $\prod_{p\le Y,\,p\nmid du}(1+h(p))=\prod_{p\le Y,\,p\nmid du}(1-1/p)^{-2}$. The unrestricted Euler product $\prod_{p\le Y}(1-1/p)^{-1}$ contains every term $1/n$ for $1\le n\le Y$ and is at least $\log Y$. Removing primes dividing $du$ reduces it by a factor no smaller than $\varphi(du)/(du)$. Hence $G\gg(\varphi(du)/(du))^2(\log X)^2$. This gives the claimed bound, since $Z^6\le X^{3/5}$.

## A stronger bound from the exact equality

Let $d>1$ be squarefree and $u=d'$. For positive integers $H\le X$, count **all** integers $X-H<x\le X$ such that $e=d+ux$ is squarefree and $e'=dx$. Set $Y=d+uX$, let $k(Y)$ be the largest number of distinct primes whose product can be at most $Y$, and put $T=d^2+u k(Y)$. The count is at most

$$
4\sqrt{HT}.
$$

This includes every possible largest prime in Bado’s reduction, with no bound on the number of partner primes. Since $k(Y)!\le Y$, we have $k(Y)\ll \log Y/\log\log Y$ as $Y\to\infty$ (use $k!\ge(k/2)^{k/2}$ for $k\ge2$). Taking $H=X$ gives

$$
N_d(X)\ll_d \sqrt{\frac{X\log X}{\log\log X}}.
$$

In particular, for each fixed $d$ the sum of $1/x$ over all its possible largest primes converges, by summing over dyadic intervals.

**Why a suitable divisor exists.** Order the primes of $e$ increasingly. Let $F$ be the product of an initial segment, possibly empty, with $1'=0$. If the remaining product $v=e/F$ has $n\ge1$ primes and its least prime is $p$, then $u e'=d(e-d)$ gives

$$
1\le dF-uF'=uF\frac{v'}v+\frac{d^2}v
\le \frac{uFn+d^2}{p}.
$$

The lower bound follows because the middle expression is a positive integer. Consequently $p\le TF$ for each prefix. This implies that for every real $1\le z\le e$ there is a divisor $f\mid e$ with $z/T\le f\le z$. To see this by induction, append $p$ to $F$. For $z\le F$ use the divisors of $F$. For $F<z<p$ use $F$ itself, since $p\le TF$. For $z>F$ and $p\le z\le pF$, apply the induction hypothesis at $z/p$ and multiply the chosen divisor by $p$. The base case is $F=1$. This is the elementary prime-factor criterion for dense divisors. [Weingartner, *The number of prime factors of integers with dense divisors*](https://arxiv.org/abs/2101.11585)

**Counting the candidates.** It suffices to take $H>T$, since otherwise there are at most $H\le\sqrt{HT}$ integers in the interval. Put $A=\sqrt{H/T}$ and $Z=\sqrt{HT}$. At most $Z$ candidates have $e<Z$, because $e=d+ux$ is injective in $x$. Every larger $e$ has a divisor $A\le f\le Z$ by the preceding paragraph. For each such squarefree $f$, we have $\gcd(f,u)=1$ because $e\equiv d\pmod u$ and $\gcd(d,u)=1$. Write $e=fw$. Reducing $ue'=d(e-d)$ modulo $f$ gives

$$
uf'w\equiv-d^2\pmod f.
$$

Since $f'$ is a unit modulo $f$, this fixes $w\bmod f$, hence $e\bmod f^2$ and $x\bmod f^2$. Thus at most $1+H/f^2$ values of $x$ occur for this $f$. Allowing every integer $f$ in the interval gives

$$
\#\{x\}\ \le\ Z+\sum_{A\le f\le Z}(1+H/f^2)
\ \le\ 2Z+2H/A=4\sqrt{HT},
$$

using $\sum_{n\ge\lceil A\rceil}n^{-2}\le 2/A$. This argument still allows isolated prime solutions. A proof that every such solution is impossible remains open here.
