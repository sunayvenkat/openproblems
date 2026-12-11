# A lower bound on both products

Let $m,n$ be the products of the two prime sets in a witness. **Both exceed $10^{61}$.** The proof uses Bonfioli's exclusion through 60 primes, an exhaustive calculation at 61 and 62, and a primorial bound at every larger size. It allows every partition of the union. [Bonfioli, “Level 60 is empty”](https://github.com/ElVec1o/erdos307/blob/main/paper/erdos307.tex) · [Integer certificate](../code/WitnessHeight.cs)

## Reducing to two cardinalities

Put $R=mn$, $k=\omega(R)$, $\Pi_k=\prod_{i=1}^k p_i$, and $H_k=\sum_{i=1}^k1/p_i$ for the primes in increasing order. Assume $m<n$. The two identities give

$$
  2<\frac nm+\frac mn=\sum_{p\mid R}\frac1p\le H_k,\qquad
  m^2>\frac R{H_k}\ge\frac{\Pi_k}{H_k}.
$$

The ratio $\Pi_k/H_k$ increases with $k$, since $(p_{k+1}-1)H_k>1/p_{k+1}$. At $k=63$ it exceeds $10^{122}$. At $k=61$, $H_{61}<10/9+9/10$, so $n/m<10/9$. At $k=62$, $H_{62}<9/8+8/9$, so $n/m<9/8$. Hence if $m\le10^{61}$ the union has mass greater than 2 and product at most

$$
  L_{61}=\left\lfloor10^{122}\frac{10}9\right\rfloor
  \quad\text{or}\quad
  L_{62}=\left\lfloor10^{122}\frac98\right\rfloor .
$$

At every odd prime $p\mid R$, the two witness identities imply a further exact test. The product rule gives $R'=m^2+n^2$. Modulo $p$, the derivative equals $R/p$ and exactly one of $m,n$ vanishes. Thus $R/p$ must be a nonzero square modulo $p$. [Local square condition](odd-support-certificates.md#a-residue-class-count-at-every-size)

## Enumerating the unions

Start with the first $k$ primes. Every union is obtained by omitting some set $A$ from this list and inserting a set $B$ of the same size above $t=p_k$. Every prime in $B$ is at most $L_k/\Pi_{k-1}$. The exact losses in reciprocal mass and the increases in log product are

$$
\begin{aligned}
 H_k-\sum_{p\mid R}\frac1p
 &=\sum_{p\in A}(1/p-1/t)+\sum_{q\in B}(1/t-1/q),\\
 \log_2(R/\Pi_k)
 &=\sum_{p\in A}\log_2(t/p)+\sum_{q\in B}\log_2(q/t).
\end{aligned}
$$

The budgets are $H_k-2$ and $\log_2(L_k/\Pi_k)$. The program rounds each cost down in units of $2^{-27}$ and $1/128$, respectively. It also rounds each budget down. Sums of floored costs cannot exceed the floor of the exact sum, so every eligible union is retained. To evaluate $\lfloor128\log_2(a/b)\rfloor$ for $a\ge b$, it counts the bits of $\lfloor a^{128}/b^{128}\rfloor$. Each partial choice is extended only if the least possible costs for the remaining primes fit both budgets.

For a baseline odd prime $p$, encode the quadratic character of every other prime $q$ by a bit, with 1 for a nonsquare. Assign bit 0 to $q=p$ because the local test omits the prime itself. Exclusive-or gives the character of the product. The omission side starts with the bits of the full baseline product. The insertion side must agree in every baseline row whose prime was retained. Grouping omissions by rows guaranteed by the mass bound, then testing the remaining rows, finds all compatible pairs. The implementation rechecks the product, the reciprocal sum, and the square condition at **every** odd prime, including insertions.

| Union size | Maximum number of swaps | Omission sets examined | Insertion sets examined | Unions passing all tests |
|---:|---:|---:|---:|---:|
| 61 | 11 | 640,983 | 165,494,610,831 | 0 |
| 62 | 13 | 6,063,213 | 8,373,873,021 | 0 |

The two middle counts concern the respective sets before pairing them. Exactly one pair at each size passed all retained baseline rows. Direct multiplication and modular squaring give the following independent checks.

| Size | Omitted primes | Inserted primes | Failed conditions |
|---:|---|---|---|
| 61 | 193, 199, 223, 241, 257, 263, 271, 283 | 293, 307, 317, 331, 337, 419, 463, 171029 | Mass below 2. Nonsquares at 293 and 419. |
| 62 | 197, 199, 211, 223, 233, 239, 257, 281, 293 | 307, 311, 313, 349, 367, 373, 479, 673, 797 | Product above $L_{62}$ and mass below 2. Nonsquares at 307, 313, 349, 373, 479 and 797. |

A direct enumeration of small examples with three through eight primes also checked every surviving product. With four primes, mass greater than 1 and product at most 1,200, both methods give exactly 570, 714 and 858.

The certificate uses the C# compiler and the standard library's arbitrary-precision integers. From the problem folder on Windows, run

~~~powershell
$checker = Join-Path $env:TEMP 'Erdos307WitnessHeight.exe'
& "$env:WINDIR\Microsoft.NET\Framework64\v4.0.30319\csc.exe" /nologo /optimize+ /r:System.Numerics.dll "/out:$checker" code/WitnessHeight.cs
if ($LASTEXITCODE -eq 0) { & $checker }
~~~

## Separation between the two member products at size 61

Every size-61 witness with member products $m,n$ satisfies

$$ \frac{|m-n|}{\sqrt{mn}}>10^{-12},\qquad |m-n|>10^{49}. $$

Write $x>q$ for the largest two primes and $D$ for the product of the other 59. With $R=Dqx=mn$, the two identities give $R'=m^2+n^2$ and hence $(m-n)^2/R=\sigma(R)-2$, where $\sigma(R)=R'/R$. Both member products exceed $10^{61}$ by the preceding result. It suffices to exclude $0<\sigma(R)-2\le1/L$ with $L=10^{24}$.

The largest prime $t$ of $D$ is at most 1,597, every prime through 127 divides $D$, and $qx>190{,}000{,}000$. Put $z=\max(311,t)$. The two final primes contribute at most $1/z+z/190{,}000{,}000$. Fixing $t$ and the primes through 127, enumerate the other factors with the required reciprocal sum using exact integers. This gives **18,358,233** ordinary bases, including every partition that could yield a witness. For the 49,961 with $D'>2D$, the verifier checks $(D'-2D)L>D$. [Bounds for the ordinary primes](size61-tail-placements.md#bounding-the-product-of-the-59-smaller-primes) · [Forced primes](size61-tail-placements.md#every-prime-through-127-is-forced)

For the other bases let $C=2D-D'>0$ and $y=D/C$. The verifier checks $C>1$ and $y$ is nonintegral. When $q\le\lfloor y\rfloor$, the excess is greater than $1/\lfloor y\rfloor-C/D$, which already exceeds $1/L$ whenever that range contains a possible $q$. Otherwise $y<q<2y$ and positivity requires

$$ x<\frac{Dq}{Cq-D},\qquad qx<\frac{Dq^2}{Cq-D}. $$

Both upper bounds decrease on this interval. Let $W$ be the floor of the second bound at the first possible integer $q$. If no rational of denominator at most $W$ lies within $1/L$ of $C/D$, this excludes every later $q$, since the candidate fraction is $(q+x)/(qx)$.

To certify that separation, take the last continued-fraction convergent $a/b$ of $C/D$ with $b\le W$ and put $e=|Cb-Da|$. If the exact fraction has been reached, keep the base for refinement. Otherwise any integers $1\le v\le W,u$ satisfy $|Cv-Du|\ge e$. Indeed the last convergent and the next form an integer basis. In a representation of $(v,u)$ using both, the coefficients have opposite signs because $v$ is positive and smaller than the next denominator. The signed errors of the two convergents also have opposite signs. This gives the stated lower bound, including when the second coefficient is zero. Thus $eL>DW$ suffices. A small exhaustive test compares the certificate against every allowed denominator. [Verifier](../code/size61_member_gap.py) · [Independent small tests](../code/test_size61_member_gap.py)

This first exclusion, including empty $q$ intervals, covers 18,262,221 bases below two. For each of the other 46,051, move the start of the interval outward in doubling steps until this exclusion holds or $q$ reaches $2y$. For each earlier prime $q$, set $B=Dq$, $h=Cq-D>0$. Exact integer division gives the entire interval

$$ \max\!\left(q+1,\left\lceil\frac{BL}{hL+B}\right\rceil\right)\le x\le\left\lfloor\frac{B-1}{h}\right\rfloor. $$

There were 63,969,872 prime choices for $q$ and 2,958 nonempty intervals, containing 5,224,383 integers $x$. The difference of the member products is odd, so $B-hx$ must be $1\bmod8$. All **653,060** remaining integers failed the exact square test on $B-hx=(m-n)^2$. Run `python code/size61_member_gap.py` from the problem folder. [Certificate](../code/size61_member_gap.py)

### When removing the largest prime leaves mass below two

If $\sigma(Dq)<2$, one necessarily has $q>y$. At the least allowed integer $q\ge\max(311,t+1,\lfloor y\rfloor+1)$ apply both decreasing bounds above. Nine bases required substituting the least allowed **prime** instead. Across all splits this gives $x<1.64\cdot10^{15}$ and $qx<1.15\cdot10^{23}$. Since $D<5.77\Pi_{59}$ and the ratio of the members is below $10/9$, both member products are below $2.6\cdot10^{68}$ in this branch. The same verifier checks these endpoints. [Base product and member ratio](size61-tail-placements.md#bounding-the-product-of-the-59-smaller-primes)
