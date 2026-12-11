# Bado’s equation with prescribed partner divisors

Let $d,e>1$ be coprime and squarefree, let $u=d'$, and let $x=(e-d)/u$. Bado’s reduction requires $e=d+ux$ and $e'=dx$, with $x$ prime and larger than every prime factor of $de$. The equality $ue'=d(e-d)$ implies that $x=e'/d$ is integral because $\gcd(d,u)=1$. If the primality and largest-factor requirements hold, the two prime supports are those of $dx$ and $e$. [Bado, Theorem 3.1](https://www.researchgate.net/publication/413848342_PRIME_RECIPROCAL_SUMS_AND_ARITHMETIC-DERIVATIVE_TWO-CYCLES)

## Both identities at a fixed set of primes

Fix a squarefree $f>1$ coprime to $du$, to be included in $e=fv$. Modulo $f$, the forward identity requires $x\equiv-du^{-1}$. The reverse identity gives the stronger condition

$$
uf'v\equiv-d^2\pmod f.
$$

This follows by expanding $u(f'v+fv')=d(fv-d)$. Since $f'$ is coprime to $f$, the cofactor has a unique residue $c=-d^2(uf')^{-1}\pmod f$ and $c$ is a unit. Consequently both requirements on the prescribed factors give

$$
x\equiv b=(fc-d)u^{-1}\pmod{f^2}.
$$

The inverse in this last expression is taken modulo $f^2$. At an individual $r\mid f$ the same condition reads $u^2x+ud+rd^2\equiv0\pmod{r^2}$, since $e'\equiv e/r\pmod r$. Combining those prime-square congruences gives the same $b$. The [size-61 ledger](../results/size61-progressions.jsonl) records both the forward residue modulo $D$ and this lift modulo $D^2$ for all 335 choices.

## What the fixed congruences can enforce

For each such $d,f$ with $f>u$, **infinitely many prime values of $x$** satisfy these fixed-factor congruences with $e=d+ux$ squarefree, coprime to $d$, and $x$ the largest prime in $dxe$. This assertion permits arbitrary numbers of prime factors in $e$.

Indeed, $b$ is a unit modulo $f^2$ and $\gcd(uf^2,ub+d)=f$, since $ub+d\equiv fc\pmod{f^2}$ and $\gcd(u,d)=1$. Apply the theorem of Clary and Fabrykowski to the linear form $ux+d$ at primes $x\equiv b\pmod{f^2}$. The common divisor just computed is squarefree, and the exceptional case in which both coefficients are $2\bmod4$ is impossible. Their density constant is therefore positive. [Clary and Fabrykowski, §4, theorem and remark](https://dml.cz/bitstream/handle/10338.dmlcz/127940/CzechMathJ_54-2004-4_8.pdf)

For all sufficiently large such $x$, $\gcd(d,e)=\gcd(d,x)=1$. Also $e/f=(d+ux)/f<x$ once $x>d/(f-u)$. All prime factors of the fixed $df$ and of the remaining cofactor are then smaller than $x$. The congruence ensures $e'\equiv dx\pmod f$.

There are even guaranteed false positives for any prescribed finite set of eligible prime divisors. Enlarge their product to a squarefree $f>u$ using other primes coprime to $du$ until $f'/f\ge d/u$. This is possible because deleting finitely many primes leaves the reciprocal-prime sum divergent. Every squarefree $e$ constructed above then has $e'/e\ge f'/f\ge d/u$, whereas exact equality requires $e'/e=(d/u)(1-d/e)<d/u$. The candidate $x=(e-d)/u$ is prime and largest and passes the fixed-divisor congruences, yet differs from $e'/d$. A small example of the congruence gap uses $d=2$, $f=3$, $x=13$, and $e=15$. Here $e'=8\equiv26=dx\pmod3$, while $8\ne26$.

## Finiteness at fixed factor count

For a general solution, take a product $f$ of already selected partner primes, allowing $f=1$ with $f'=0$. Let the remaining $v=e/f$ have $n\ge1$ prime factors, with smallest factor $p$. Set $K=df-uf'$ and $T=uf$. The exact equation gives

$$
K=T\frac{v'}v+\frac{d^2}v>0,\qquad
K\le\frac{nT+d^2}{p}.
$$

Thus for fixed $d,n$ the next prime is bounded by $\lfloor(nT+d^2)/K\rfloor$. Appending it replaces $(K,T)$ by $(pK-T,pT)$. With one prime left the only possible value is $(T+d^2)/K$. This gives a finite search for each fixed $d$ and partner cardinality.

## A search with no prescribed partner cardinality

Keep the same 335 four-prime cores $d$, and allow the partner to have **any number of primes**. Impose one shape condition. In increasing order, all but the last two partner primes must form an initial segment of the primes coprime to $du$. The empty initial segment is allowed. No upper bound is imposed on either of the last two primes. A one-prime partner is already impossible since $e'=1<d$.

Take each possible initial product $f$ in turn. Once $K\le0$, every longer initial segment also fails because the next value is $pK-T<0$. The reciprocal sum of the eligible primes diverges, so this stopping condition occurs for every fixed $d$. For a positive $K$, write the two remaining primes as $y<z$. The exact equation becomes

$$
(Ky-T)z=Ty+d^2.
$$

Hence $y>T/K$ and $Ky^2-2Ty-d^2\le0$. If $p$ is the first eligible prime after the prefix, it suffices to check every integer in the interval

$$
\max(p,\lfloor T/K\rfloor+1)\ \le y\le\
\left\lfloor\frac{T+\sqrt{T^2+Kd^2}}{K}\right\rfloor.
$$

Across all 335 cores, 60,347 prefixes had $K>0$. The intervals contained 2,134,838 integers in total. None gave an integer $z>y$. As positive controls on the division test, it recovers tails $(2,3)$ and $(3,7)$ for Bado’s relaxed solutions $(d,e)=(5,6)$ and $(41,42)$, both of which have $x=1$. Run `python code/bado_two_free_primes.py` from the problem folder. [Reproduction script](../code/bado_two_free_primes.py)

The same 335 cores have since been checked with up to two arbitrary omissions before three unrestricted final primes. Every such partner is excluded. Across unrestricted supports a prime-square sieve bounds the candidate count by $O_d(X/(\log X)^2)$ for $x\le X$. A witness or an exclusion for all coprime squarefree $d,e$ remains unresolved. [Omission certificate](bado-partner-support.md#two-omissions-and-three-unrestricted-primes) · [Unrestricted counting bound](bado-prime-sieve.md)

## A branch with a composite largest prime

Bado’s Proposition 6.10 gives two alternatives for the inner defect $c=1$. In the one with defect sequence $(4,3,2,1)$, an odd integer $N\equiv-1\pmod3$ and three exterior primes satisfy

$$
t_3=N+2,\qquad 2t_2=Nt_3+3,\qquad 3t_1=Nt_2t_3+4.
$$

The proposed largest prime is $x=Nt_1t_2t_3-2>3$. These are the recurrence equations in the proof of Proposition 6.10. [Bado, Proposition 6.10 and Corollary 6.25](https://www.researchgate.net/publication/413848342_PRIME_RECIPROCAL_SUMS_AND_ARITHMETIC-DERIVATIVE_TWO-CYCLES)

Now $Nt_3=(N+1)^2-1\equiv-1\pmod9$. Hence $2t_2\equiv2\pmod9$, so $t_2\equiv1\pmod9$. Write $F=Nt_2t_3=9L-1$. The last recurrence gives $t_1=3L+1$, whence

$$
x=(9L-1)(3L+1)-2=3(9L^2+2L-1).
$$

Thus the required largest prime is composite for **every** inner block in this branch. Of the seven defect sequences in Bado’s Corollary 6.25, the six still unresolved here are $(4,1)$, $(4,1,2)$, $(4,3,2)$, $(4,3)$, $(4)$ and $(4,1,4)$.

The same obstruction gives a test for arbitrary $d$. Let $K(f)=df-uf'$ with $u=d'$. Suppose the final three appended primes $t_3,t_2,t_1$ take $K$ from $1$ to $2$, then $3$, then $d^2$. Write $N=e/(t_1t_2t_3)$, $z=uN$, and $W=z t_3t_2$. Since $K(fp)=pK(f)-uf$, one has

$$
t_3=z+2,\qquad 2t_2=z(z+2)+3,\qquad 3t_1=W+d^2,\qquad u^2x=Wt_1-ud.
$$

For a witness $t_1>3$ when the primes are appended in increasing order, and $x>t_1$. We must have $3\nmid du$. If $3\mid u$ the third equality contradicts $\gcd(d,u)=1$. If $3\mid d$ it contradicts $\gcd(d,ue)=1$. Then $W\equiv-d^2\not\equiv0\pmod3$ forces $z\equiv-1\pmod3$, since $W$ contains $z(z+2)$. As above $W\equiv-1\pmod9$, so $t_1\equiv(d^2-1)/3\pmod3$. The primality of $t_1$ and $x$ excludes $t_1\equiv0,-ud\pmod3$, leaving $t_1\equiv ud\pmod3$. The sequence can therefore occur only if

$$
3\nmid du,\qquad d^2-1\equiv 3ud\pmod9.
$$

For $d=2$, $u=1$, the two sides of the last congruence are 3 and 6.

## A factor-count test at every size

For any odd squarefree $v>1$, its value and its arithmetic derivative determine its number of prime factors modulo 8. With the parentheses denoting the Jacobi symbol, the formula is

$$
\omega(v)\equiv 1+v(v'-1)+2\left(1-\left(\frac{v'}{v}\right)\right)\pmod8.
$$

Indeed, if $h$ of its prime divisors are $3\bmod4$, expanding $\prod_{p\mid v}(1+(p-1))$ gives $v\equiv1+\sum_{p\mid v}(p-1)+4\binom h2\pmod8$. Each odd prime is its own inverse modulo 8, so $\sum_{p\mid v}p\equiv vv'\pmod8$. Finally $v'\equiv v/p\pmod p$ for each $p\mid v$. Pairing the symbols $(q/p)(p/q)$ over distinct prime divisors and applying quadratic reciprocity gives $(v'/v)=(-1)^{\binom h2}$. Combining the three identities proves the formula.

In Bado’s equation both $e=d+ux$ and $e'=dx$ are known from $d,x$. For even $e$ take $v=e/2$ and $v'=(dx-v)/2$, and add one to $\omega(v)$. For odd $e$ take $v=e$. In particular, when $d=2$, we have $e=x+2$ odd and $e'=2e-4$. The symbol is $(-4/e)=(-1)^{(e-1)/2}$, so the formula reduces to

$$
\omega(e)\equiv e-3=x-1\pmod8.
$$

There is also a restriction on every witness whose union omits 2. Let $R$ be its union product and $m,n$ its two side products. Then $R'=m^2+n^2\equiv2\pmod8$. At every prime divisor of $R$, this is a nonzero square modulo that prime, so $(R'/R)=1$. The union must therefore have $\omega(R)\equiv R+1\pmod8$.
