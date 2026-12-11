# Size 61 with five primes against 56

Fix four primes on the five-prime side, consisting of 2 and three odd primes at most 73. Of the 1,140 such choices, 805 are impossible for **every** fifth prime. The other 335 pass this divisibility test.

## Why primes through 73 are required

Write $M(S)=\prod_{p\in S}p$, $A(S)=\sum_{p\in S}M(S)/p$, and $s(S)=A(S)/M(S)$. For $p\in S$, we have $A(S)\equiv M(S)/p\not\equiv0\pmod p$, so the fraction is reduced. The witness equation $s(P)s(Q)=1$ therefore gives $A(P)=M(Q)$, $A(Q)=M(P)$, and $P\cap Q=\varnothing$.

Let $H_k$ be the sum of the reciprocals of the first $k$ primes. At union size 61, the total reciprocal sum lies between $2$ and $H_{61}$, since it equals $s(P)+1/s(P)$. If a prime $r\le73$ were missing, the largest possible total would be $H_{62}-1/r\le H_{62}-1/73<2$. The last quantity is about $1.999157$. This forces all 21 primes through 73 into the union.

## Why each side needs at least five primes

Take a side $S$ with at most five primes. If they were all at most 73, then $A(S)\le5\cdot73^4<2^{56}$, whereas the other side has at least 56 primes and product at least $2^{56}$. Thus the largest prime $x$ in $S$ is at least 79.

Suppose $|S|\le4$. Remove $x$. Unless the remainder is one of the four triples $\{2,3,t\}$ with $t\in\{5,7,11,13\}$, its reciprocal sum is at most $1/2+1/3+1/17$. Omitting either 2 or 3 reduces even the maximum triple sum below this value. Hence in this case,

$$
s(S)\le B=\frac12+\frac13+\frac1{17}+\frac1{79}=\frac{7291}{8058}<1.
$$

Exact rational arithmetic gives $H_{61}<201/100<B+1/B$. Since $s+1/s$ decreases on $(0,1]$, this would force the total above $H_{61}$.

For each remaining triple $\{2,3,t\}$, the number $r=5t+6$ is respectively $31,41,61,71$. It is a required prime on the other side. But $A(S)=rx+6t$ is nonzero modulo $r$, contradicting $A(S)=M(\text{other side})$. This rules out every side of size at most four.

## The divisibility count

Let $R$ be the primes through 73 and fix $C=\{2,a,b,c\}\subset R$. There are $\binom{20}{3}=1140$ choices. Write $P=C\cup\{x\}$, $m=M(C)$, and $u=A(C)$. The all-small bound above rules out $x\le73$. For every larger prime $x$, all primes in $R\setminus C$ must belong to $Q$. Hence their product $D$ must divide

$$
A(P)=ux+m.
$$

If a prime $r\mid D$ divides $u$, then $ux+m\equiv m\ne0\pmod r$, since $r\notin C$. One such divisor excludes the choice of $C$ for every $x$. For example, $C=\{2,3,5,37\}$ gives $m=1110$ and $u=1177$. The required prime 11 divides $1177$, but $1177x+1110\equiv10\pmod{11}$ for every integer $x$.

| Prime divisors of $\gcd(u,D)$ per choice | 0 | 1 | 2 | 3 | 4 | 5 |
|---|---:|---:|---:|---:|---:|---:|
| Four-prime choices | 335 | 464 | 229 | 89 | 22 | 1 |

The positive columns total $464+229+89+22+1=805$. For the 335 choices with $\gcd(u,D)=1$, the condition selects the residue class $x\equiv -mu^{-1}\pmod D$. Checking the partner equation excludes all 335 classes. [Exhaustion of the remaining progressions](size61-progressions.md)

## Reproduction

From the Erdős #307 folder, run the [enumeration](../code/size61_five_against_56.py) with Python 3.8 or later.

```sh
python code/size61_five_against_56.py
```

The script checks the rational bounds exactly and counts the blocking primes for each four-prime choice.
