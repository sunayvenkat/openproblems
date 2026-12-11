# Ten primes against 51

**There is no size-61 witness with ten primes on one side.** Write $P$ for that side, $x>y$ for its two largest primes, and $Q$ for the 51-prime partner. At total size 61 the union contains 2 and the odd member has an even number of factors, so $P$ is odd. Put $\sigma(S)=\sum_{p\in S}1/p$, and write $d'=d\sigma(d)$ for squarefree $d$. [Parity argument](size61-short-sides.md) · [Exact certificate](../code/size61_ten.py)

Since $10x^9\ge M(P)'=M(Q)\ge\Pi_{51}>10(10^{10})^9$, one has $x>10^{10}$. Removing $x$ gives $\sigma(P)+1/\sigma(P)\le H_{60}+10^{-10}$, where $H_j$ is the mass of the first $j$ primes. This forces $0.926<\sigma(P)<1.08$. Omitting any of 3, 5 or 7 leaves the first nine eligible odd primes plus $1/x$ below 0.926. Thus $3,5,7\in P$. Also at most one prime besides $x$ exceeds 1,587, since $2<H_{58}+2/r+10^{-10}$ for the second-largest prime $r$ after deleting $x$.

## Ninth prime above 1,587

Here $x,y$ are the largest in the union. Write $a$ for the product of the other eight primes in $P$ and $b=M(Q)$. Since $a\le105\cdot1587^5$ and $M(P)>(9/10)b$, the product of the first 51 primes outside $\{3,5,7\}$ gives $x^2>10^{80}$. The remaining 59 primes have product $D=ab$ and mass exceeding $T=2-1/1587-10^{-40}$. Every prime in $D$ is at most $\lfloor1/(T-H_{58})\rfloor$.

Write $a=105v$. Enumerate all products $v$ of five primes above 7 with $\sigma(105v)>0.926-1/1587-10^{-40}$. Index them by $\sigma(v)\bmod105^2$. For a base containing 105 the necessary congruence $\sigma(b)\equiv105/71\bmod105^2$ retrieves precisely the residue $\sigma(D/105)-105/71$. Check $a\mid D$ and then the original consequence $b'=axy$. There are 3,053 eight-prime cores, 296,169 candidate bases and 27,997 compatible splits. **Every split fails $a\mid b'$.** [Derivation of the congruence](local-witness-tests.md#after-the-forward-identity-in-bados-reduction)

## Ninth prime at most 1,587

Let $d=M(P)/x$, $u=d'$ and $e=M(Q)$. The two identities give $e=d+ux$ and $e'=dx$, hence $\gcd(e,du)=1$ and $\sigma(e)=(d/u)(1-d/e)$. The core consists of $3,5,7$ and six further primes at most 1,587, and satisfies $u/d>0.926-10^{-10}$. Every prime through 103 is forced into the union by $H_{61}-1/p+10^{-10}\le2$. A forced divisor of $u$ is impossible. Among the other cores, compare the first 51 primes coprime to $du$ against the required mass. The verifier rounds each reciprocal up at scale $2^{55}$ and the target down to $\lfloor2^{55}d/u\rfloor-1$. This is outward because $2^{55}(105\cdot1587^6)^2<\Pi_{51}\le e$.

| Stage | Count |
|---|---:|
| Nine-prime cores | 453,591 |
| Excluded by a forced divisor | 147,929 |
| Excluded by partner mass | 233,937 |
| Sent to partner enumeration | 71,725 |
| Partner prefixes excluded by the product congruence | 105,180 |
| Final divisions | 561,795 |
| Admissible integer completions | 0 |

The partner enumeration covers both sides of the split point 100,000 for its largest prime $q$, with no upper cutoff on $q$. For an increasing prefix with product $f$ write $K=df-uf'$, $T_f=uf$ and $w=e/f$. Any completion needs $K>0$ and $Kw-T_fw'=d^2$. This puts $w$ in one residue class modulo $T_f$. With the last two primes $z<q$ remaining, test $q=(T_fz+d^2)/(Kz-T_f)$ by integer division. The rank bound gives $z\le1587$. The search uses the exact intervals and reciprocal upper bounds already checked for the seven-prime split, with 51 partner slots. [Partner recursion and final-prime intervals](size61-seven.md#covering-the-largest-partner-prime)

Run from the problem directory with Python assertions enabled.

~~~sh
python code/size61_ten.py
~~~
