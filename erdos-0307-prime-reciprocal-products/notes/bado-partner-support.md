# The primes in Bado’s partner

A five-prime side with four primes at most 73 requires **at least 60 partner primes**, or **65 primes in total**. For the 335 recorded cores there is also a restriction at every cardinality. Before the fourth-largest partner prime there must be **at least three omitted eligible primes**. Across all 1,140 small even cores there must also be an omission below the fifth-largest partner prime. A prime is eligible if it divides neither the core product $d$ nor its cofactor sum $u=d'$.

The last section gives bounds on omitted primes and the next partner factor for **every** fixed squarefree core, with no restriction on either cardinality. None of the results supplies a witness or excludes every partner. [The 335 original cases](../results/size61-progressions.jsonl) · [Bado’s reduction](bado-fixed-divisors.md)

## Partner cardinalities for the small cores

Write $e=d+ux$ for the partner product, with $e'=dx$. Thus $\gcd(e,du)=1$ and

$$
 \sigma(e)=\frac{e'}e=\frac d u-\frac{d^2}{ue}.
$$

A witness has at least 61 primes, so a five-prime side requires $k=\omega(e)\ge56$. If the five-prime side is odd, its derivative is odd and both sides are odd. The first 64 odd primes have reciprocal sum less than 2, so this already rules out a total below 65. Otherwise the five-prime side contains 2. Its partner is odd with even derivative and hence has even cardinality. [Bonfioli’s exclusion through size 60](https://github.com/ElVec1o/erdos307/blob/main/paper/erdos307.tex)

With four primes through 73, write the core as $\{2,a,b,c\}$ and distinguish the fifth prime. Let $S_j$ be the reciprocal sum of the first $j$ eligible primes and let $\Pi_{56}$ be the product of the first 56 primes overall. For every one of these 1,140 cores the certificate checks $2^{70}d^2<u\Pi_{56}$. Thus $\sigma(e)>d/u-2^{-70}$. On the 805 cores outside the original ledger, even $S_{58}$ falls below this lower bound.

For each recorded core let $k_0$ be the first even $k$ with $S_k>d/u$. Exact outward bounds give $S_{k_0-2}<d/u-2^{-70}$, so every smaller count is excluded. The partner equation excludes $k_0$ on **all 335 cores**. The values of $k_0$ range from 56 to 530. For example, the core $\{2,59,61,71\}$ needs at least **532** partner primes. All 28 cores with $k_0=56$ were checked again at 58. For the 19 with $k_0=58$ the first check already covers 58. Thus every recorded core needs at least $\max(60,k_0+2)$ partner primes. [Bounds for each core](../results/core-partner-bounds.csv) · [Exact cardinality calculation](../code/bado_partner_counts.py)

### How the last primes are bounded

For an increasing selected prefix with product $f$, put $K=df-uf'$, $T=uf$ and $v=e/f$. Then

$$
 Kv-Tv'=d^2,\qquad K>0,\qquad v\equiv d^2K^{-1}\pmod T .
$$

Here $\gcd(K,T)=1$ since $f$ is squarefree and coprime to $du$. Appending $p$ updates $(K,T)$ to $(pK-T,pT)$. [Derivation of the recurrence](bado-fixed-divisors.md#finiteness-at-fixed-factor-count)

Classify the partners by the number $b$ of primes above $B=10^6$. Their total reciprocal contribution is at most $b/(B+1)$. The largest possible mass for the other slots comes from the smallest eligible primes after the prefix. This bounds $b$, discards inadequate prefixes, and forces a prime whenever skipping it makes the maximum too small. For the remaining primes at most $B$, deleting the $j$ largest gives a rank bound. If the required mass exceeds the maximum with these deleted by $g>0$, the $j$-th largest is at most $j/g$. Multiplying the rank bounds gives a product cap $W$ for the bounded primes.

Now take the outside primes in increasing order. If $r$ remain and the earlier part of $v$ is $w$, the next prime $p$ satisfies

$$
 0<\frac KT-\frac{w'}w \le \frac{r+d^2/T}{p}.
$$

Given $w\le W<T$, the distance from $K/T$ to the closest fraction of denominator at most $W$ is a positive lower bound for the left side. For an empty earlier part use $K/T$ itself. For a single earlier prime $y$, use $K/T-1/y_0$ with $y_0$ the least permitted integer strictly greater than $T/K$. This bounds $p$ and updates $W$. A bound at most $B$ excludes the outside case. A complete product cap smaller than the least positive residue of $d^2/K\bmod T$ excludes every completion. If the bound is too loose the program selects another bounded prime.

With one prime left, exact division gives $(T+d^2)/K$. With two primes $y<z$, their product and sum satisfy $yz\equiv d^2/K\bmod T$ and $y+z=(Kyz-d^2)/T$. The product $y(Ty+d^2)/(Ky-T)$ decreases on the allowed interval $T/K<y<z$, giving a finite list of candidate products and discriminants. The cardinality certificate visited **2,297,598 prefixes** and found no integral completion. At no point is an upper limit imposed on the largest partner prime. [Two-prime product calculation](../code/bado_42_66.py) · [Positive controls with the largest-prime requirement relaxed](../code/test_bado_ppn_sectors.py)

Repeating the calculation with $B=300007$, reciprocal units $2^{-57}$ and the smaller modulus $f$ visited **2,427,540 prefixes** and gave the same exclusions. In that check the required residue was $-d^2(uf')^{-1}\bmod f$. A further run with $B=10^{12}$ checked every first even count using the fact that at most one prime can exceed that cutoff there.

## Two omissions and three unrestricted primes

Fix any of the 335 cores. Suppose the partner consists of all eligible primes up to an endpoint with zero, one or two omissions, followed by three arbitrary larger primes $y<z<w$. Write $F$ for the selected initial product and $D=d/u-\sigma(F)=K/T$, with $T=uF$. The equation requires

$$
 D=\frac1y+\frac1z+\frac1w+\frac{d^2}{Tyzw}.
$$

The initial interval can be bounded without assuming the partner size. The sum of all eligible prime reciprocals diverges. After removing the two smallest eligible primes it still eventually exceeds $d/u$, so no initial product can extend beyond that point. For any given omission, the primes strictly before it already present must have mass below $d/u$. Binary search in cumulative reciprocal sums bounds the available indices for each omission.

Suppose the endpoint is the $j$-th eligible prime. Its selected mass is less than $d/u$. Adding the next three eligible reciprocals must raise it above $d/u-2^{-128}$, since $2^{128}d^2<u\Pi_{56}$. Also $j$ minus the number of omissions plus 3 is even and at least 56. These tests leave **14,410,531** prefixes across the 335 cores. The certificate rounds each reciprocal down in units of $1/S$, $S=2^{400}$, and allows one unit of error per term. In particular it obtains $l/S\le D\le h/S$.

For every retained prefix, $d^2<T$. If $p$ is the next eligible prime and $y_0=\max(p,\lfloor S/h\rfloor+1)$, then

$$
 y\le Y=\lfloor4S/l\rfloor,\qquad
 z\le Z=\left\lfloor\frac{3Sy_0}{l y_0-S}\right\rfloor .
$$

Indeed $y>1/D$, and subtracting $1/y$ from $D$ leaves less than $3/z$. Let $a/b$ be the closest fraction to $l/S$ with denominator at most $YZ$. For $1/y+1/z$ the denominator is at most $YZ$. Its distance to $D$ is therefore at least

$$
 \frac{|lb-Sa|-(h-l)b}{Sb}=\frac{\delta}{Sb}.
$$

The program verifies $\delta>0$ on every prefix. Since the remaining contribution is less than $2/w$, the full product is at most $YZ\lfloor2Sb/\delta\rfloor$.

For a selected initial divisor $A\mid F$, the exact equation modulo $A$ gives

$$
 yzw\equiv -d^2\bigl(u A'(F/A)\bigr)^{-1}\pmod A.
$$

Choose $A$ from at most the first 120 eligible primes, removing the prescribed omissions within that block. The least positive residue exceeds the product cap in **every case**. There were 505 prefixes with no omissions, 89,390 with one and 14,320,636 with two. Thus a partner at any size must omit at least three eligible primes below its fourth-largest prime. [Exact omission and product certificate](../code/bado_omitted_primes.py)

An independent check sampled 3,050 prefixes across all 335 cores, through endpoint rank 101,759. It bracketed the reciprocal sum with adjacent Farey fractions and reconstructed the product residue one prime at a time. Every sampled product bound fell below its residue.

## One change of residue classes

Work on one of the 335 progressions, so the 17 primes through 73 outside the core divide $e$. Let $73\le h\le t$ be arbitrary cutoffs. Include all eligible primes through $h$. Between $h$ and $t$, include exactly the eligible primes whose residues belong to $R$. Append three arbitrary larger primes $y<z<w$. The following choices are excluded for **every** $h,t$ and every value of the final three primes.

- Modulo 3, $R$ can be either single nonzero class.
- Modulo 8, $R$ can be any two, three or four of the odd classes.

The number of omissions between the cutoffs is unrestricted. The proof checks **275,940 choices of the first cutoff and 555,688 candidate prefixes**, summed across the 335 cores and 13 residue selections. Different selections can represent the same prefix. The largest candidate endpoint is 6,199,429. [Exact calculation](../code/bado_periodic_partners.py)

To see that the search is finite, denote the selected prefix by $F$ and set $D=d/u-\sigma(F)$. As above, the three final primes require $0<D<4/(t+1)$ because $d^2<uF$ and $y,z,w\ge t+1$. Choose $h$ to be the last included prime outside $R$ above 73, or 73 if none occurs. Choose $t$ as the last included prime above $h$, or $h$ if none occurs. Excluding eligible primes above the cutoffs from the prefix leaves the final three primes free.

Using the first 700 primes after 73, the calculation verifies that including all eligible primes through the end of this block already exceeds $d/u$, for every core. Thus $h$ lies within the block. For each core and residue selection, the eligible primes in $R$ alone through 6,500,000, together with the obligatory 17 primes, already exceed $d/u$. This independently bounds $t$ in the canonical representation. Both numerical caps are checked by reciprocal sums.

Floor each reciprocal in units of $2^{-400}$. For a chosen $h$, the prefix consists of the fixed primes, the complementary eligible primes through $h$, and an initial segment of primes in $R$ with divisors of $u$ removed. Binary search in the cumulative sums first applies $D>0$. Since increasing the endpoint decreases $4/(t+1)$, a lower bound for the endpoint can then sharpen the lower bound for the required reciprocal mass. Allow one unit of outward rounding per term. Keep prefixes of odd length because their partners have even cardinality. For every retained interval $[l/2^{400},h_1/2^{400}]$ containing $D$, the three-prime bound from the preceding section caps $yzw$.

Choose a divisor $A\mid F$ containing the 17 obligatory primes and up to 100 primes from the start of the residue selection, skipping divisors of $u$. At each endpoint the least positive residue of $-d^2(uA'(F/A))^{-1}\bmod A$ exceeds the cap on $yzw$. This proves the exclusions without bounding the cardinality in advance.

An independent check examined 240 switch points on four cores, including the two extremes of the recorded reciprocal gap. It bounded endpoint indices in dyadic intervals, rounded reciprocals upward in units of $2^{-367}$, and recovered each product residue one prime at a time. Farey neighbors gave product bounds for all 364 retained prefixes, including the endpoint 6,199,429. Each bound lay below its residue.

## Greedy prefixes with one or two final primes

Start with the 17 obligatory primes in the partner. After a prefix of product $F$, append the least eligible prime $p$ greater than the previous prime and satisfying $1/p<D=d/u-\sigma(F)$. At **every** such greedy prefix with $D\ge10^{-65}$ the computation rules out one or two unrestricted final primes, whichever makes the partner size even. Summed over the 335 cores there are 28,109 one-prime endings and 27,940 two-prime endings. Any completion obtained by continuing this same greedy construction to a smaller positive deficit must use a next prime above $10^{65}$. [Greedy calculation](../code/bado_progression_mass.py)

At each step the integer recurrence for $K/T=D$ gives the next eligible prime exactly. One final prime must equal $(T+d^2)/K$. For two final primes, take $y_0=\max(t+1,\lfloor T/K\rfloor+1)$ where $t$ is the previous prime. Evaluate the decreasing product bound at $y_0$. If this leaves $N$ products in the required class modulo $T$, directly divide $(Ty+d^2)$ by $(Ky-T)$ at the first $\lfloor\sqrt N\rfloor$ values of $y$. Apply the decreasing product bound again at the next value of $y$ and check the remaining candidate products using the discriminant of $y+z=(Kyz-d^2)/T$. The computation made 441,050 direct divisions in the two-prime case and checked 256,998 discriminants. The common 62-prime prefix of the two explicit near matches already fails the product bound alone. [Examples and exact bounds](progression-mass.md#two-finite-examples)

## Four unrestricted primes after a consecutive prefix

For every even core $d=2abc$ with distinct odd primes $a,b,c\le73$, a witness with five primes on this side must omit an eligible prime below the **fifth-largest** partner prime. This covers all 1,140 cores, all partner cardinalities and all heights of the four largest partner primes. The 335-core result above gives a separate count of omissions below the fourth-largest prime.

Suppose the partner contains the first $n$ eligible primes, of product $F$, followed by four larger primes with product $V$. Write $S_j$ for the reciprocal sum of the first $j$ eligible primes. Every such partner has even cardinality at least 56 and $d/u-2^{-128}<\sigma(e)<d/u$, since $2^{128}d^2<u\Pi_{56}$ on every core. The verifier sums $\lfloor 2^{1024}/p\rfloor$ and bounds the discarded error by one unit per prime. It locates $N$ with $S_{N-1}<d/u-2^{-128}<d/u<S_N$. Since $S_n\le\sigma(e)\le S_{n+4}$, only $N-4\le n<N$ can occur.

Take $B$ to be the product of the first $\min(200,N-4)$ eligible primes. Modulo $B$, the equation $(dF-uF')V-uFV'=d^2$ fixes the least positive residue of $V$ as $-d^2[uB'(F/B)]^{-1}\bmod B$. Let $[L,U]$ enclose $d/u-S_n$. After choosing $j$ of the four primes with reciprocal sum $s_j$ and product at most $W$, the positive remaining deficit is at most $(5-j)/p$ for the next prime $p$, since $uF>d^2$. A lower bound for that deficit therefore gives an upper bound for $p$ and updates $W$. If the first prime is at least $y$, then $L-j/y$ is a lower bound. A second bound is the distance from $L$ to the nearest rational of denominator at most $W$, minus $U-L$. For the first prime take $y\ge\lfloor1/U\rfloor+1$.

Across 2,280 possible prefix lengths the resulting product bound was below the required residue in 2,275. In each of the other five, enumerate the first of the four primes using $p\le5/L$, then apply the three-prime bound to the remaining deficit. All 33,328 choices were excluded. The prime table through 16 million locates every crossing and contains every enumerated first prime. The other three primes have no sieve cutoff. [Verifier](../code/bado_four_final_primes.py) · [Positive controls for the product bound](../code/test_bado_ppn_sectors.py)

## Rough partners and omitted primes for arbitrary cores

These bounds apply to all coprime squarefree $d,e>1$ satisfying $u e'=d(e-d)$, including composite $x=e'/d$. Fix $d$ and a squarefree divisor $F$ prescribed in $e$, allowing $F=1$. Put $\alpha=d/u-\sigma(F)>0$, $v=e/F$ and $y=\min_{p\mid v}p$ when $v>1$. As $y\to\infty$,

$$
 \log v\ge(1-o(1))\,y^{\exp(\alpha)},\qquad
 \omega(v)\ge(1-o(1))\,\frac{y^{\exp(\alpha)}}{\exp(\alpha)\log y}.
$$

In particular, for the whole partner and fixed $d$, its smallest factor is at most $(1+o(1))(\log x)^{\exp(-d/u)}$ as $x\to\infty$.

The largest factor $q$ of $e$ also has an upper bound, valid for every coprime squarefree solution and every rank of $x$. Write $e=Fq$. Then $(dF-uF')q=uF+d^2$, so $q^2\le d^2q+u(d+ux)$. For fixed $d$ this gives $q\le u\sqrt{x}+O_d(1)$. In particular, **$x>d^2+u^2$ makes $x$ larger than every prime factor of $de$ automatically**. Indeed $q\ge x$ would give $q\le d^2+u^2+du/x<d^2+u^2+1$.

For any prime value of $x$, the factors of $d$ together with $x$, and the factors of $e$, already give a witness. Coprimality of $d,e$ and $e=d+ux$ imply $\gcd(x,de)=1$, so the lists are disjoint. Their cofactor sums are $d+ux=e$ and $e'=dx$. Choosing the largest prime of this witness as the distinguished prime gives Bado's stated ordering. For fixed $d$ and unbounded $x$, the second-largest partner prime divided by the smallest is at least $(1/2-o(1))(\log x)^{1-\exp(-d/u)}$ for prime witnesses. [Lower bound for the second-largest partner prime](largest-prime.md#two-large-primes-on-the-side-opposite-the-largest)

To prove the bounds, write $H(t)=\sum_{p\le t}1/p$ and $\vartheta(t)=\sum_{p\le t}\log p$. The estimates $H(t)=\log\log t+B_1+O(1/\log^2t)$ and $\vartheta(t)\sim t$ suffice. Choose $C$ sufficiently large in terms of $\alpha$ and set $z=y^{\exp(\alpha)}\exp(-C/\log y)$. Then

$$
 H(z)-H(y^-)
 \le \alpha-\frac{C/\exp(\alpha)-O(1)}{\log^2 y}
 < \alpha-\frac{d^2}{ue}=\sigma(v).
$$

The possible endpoint term is at most $1/y$, and $e\ge y$. Even all the primes in $[y,z]$ give too little mass. Therefore $v$ has more factors than their count, and its product exceeds their product. The prime number theorem and $\vartheta(z)-\vartheta(y^-)\sim z$ give the claims. [Dusart, Theorems 5.2 and 6.10](https://arxiv.org/pdf/1002.0442)

There is a converse bound on omissions. Among primes through $z$ coprime to $duF$, let $m$ count those missing from $e$. Uniformly over these partners, as $z\to\infty$,

$$
 m\ge(1-o(1))\frac{z^\beta}{\beta\log z},\qquad \beta=\exp(-\alpha).
$$

Indeed, the largest mass one can omit with $m$ primes comes from the first $m$ eligible primes. If $t$ is the last of these, all the eligible primes in $(t,z]$ together have mass at most $\sigma(v)<\alpha$. Divergence forces $t\to\infty$, so eventually the finite exclusions $duF$ are below $t$. The prime sum estimate first gives $\log t\gg_{d,F}\log z$, then $\log t\ge\beta\log z-O_{d,F}(1/\log z)$. Counting the primes through $t$ proves the bound.

For fixed $d$, this makes an unbounded-cardinality family finite. Let $j=\lceil\omega(e)/2\rceil$ and consider the $j$-th partner prime. For any fixed $\gamma<\exp(-d/u)$, there are only finitely many partners with at most $j^\gamma$ eligible omissions below this prime. Indeed it is at least the $j$-th prime, asymptotic to $j\log j$. The omission bound with $F=1$ rules out all sufficiently large $j$. At bounded cardinality, the positive integer prefix defect bounds the next prime and gives a finite search. The entire upper half of the partner support is unrestricted. [Fixed-count finiteness](bado-fixed-divisors.md#finiteness-at-fixed-factor-count)

For a numerical example, let $d=2$ and suppose every factor of $e=x+2$ is at least $10^6$. Take $z=1.1\cdot10^{44}$. Dusart’s explicit errors give $H(z)-H((10^6)^-)<1.996$, while $\sigma(e)=2-4/e>1.99999$. The partner therefore has **more than $10^{42}$ factors** and $\log x>10^{44}$. Indeed $\vartheta(z)>0.99z$, $\vartheta(10^6)<2\cdot10^6$ and $\log z<102$. [Dusart, Proposition 5.1 and Theorems 5.2 and 6.10](https://arxiv.org/pdf/1002.0442)

### Finiteness with the even core also allowed to vary

Across **all even squarefree cores together**, only finitely many witnesses can have at most $j^{1/8}$ ordinary missing primes below the penultimate partner prime, where $j=\omega(e)-1$. Here ordinary missing primes include primes dividing $du$. Both largest primes and the number of factors of $d$ are unrestricted.

Indeed $\sigma(d)\ge1/2$, hence $\sigma(e)<d/u\le2$. If $m\le j^{1/8}$ primes are missing through the $j$-th partner prime, its first $j$ factors have mass at least $H(p_{j+m})-H(p_m)$, where $p_i$ is the $i$-th ordinary prime and $H(p_0)=0$. As $j\to\infty$ this is at least $\log 8-o(1)>2$: use $p_{j+m}\ge p_j\sim j\log j$ and $p_m\le p_{\lfloor j^{1/8}\rfloor}$. Thus $j$ and the penultimate partner prime are bounded absolutely.

Write $e=Fq$ with $q$ its largest prime. The product $F$ now lies in a finite set. From $dx=e'=F+F'q$ and $x>q$ one obtains $d<F'+F/q\le F'+F/2$. Once $d,F$ are fixed, $K=dF-uF'>0$ and the only possible largest primes satisfy

$$
 Kq=uF+d^2,\qquad Kx=F^2+dF'.
$$

This proves finiteness over varying $d$. The same proof works with any exponent $\gamma<e^{-2}$ in place of $1/8$, using $\log(1/\gamma)>2$ for $0<\gamma<e^{-2}$. With just the prime 2 missing, the first 1,412 odd prime reciprocals already exceed 2, so $F$ has at most 1,411 factors. [Exact odd-prime mass threshold](odd-support-certificates.md#all-odd-unions-of-1412-primes)

Run the finite certificates from the problem folder. The last command uses python-flint for proven primality of large integers and interval arithmetic.

~~~sh
python code/bado_partner_counts.py
python code/bado_omitted_primes.py
python code/bado_four_final_primes.py
python code/bado_periodic_partners.py
python code/bado_progression_mass.py
~~~
