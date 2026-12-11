# Bounding the two largest primes at size 61

Every hypothetical size-61 witness has second-largest prime $q<10^{40}$ and largest prime $x<10^{111}$. The product on each side is below $10^{131}$ and the product of the union is below $10^{262}$. These bounds apply to every partition of the 61 primes.

Write $x>q$ for the two largest primes and $D$ for the product of the other 59, called the ordinary primes. For a squarefree product $b$ write $\sigma(b)=\sum_{p\mid b}1/p$ and $b'=b\sigma(b)$. Write $\Pi_j,H_j$ for the product and reciprocal sum of the first $j$ primes. The two members of a witness have reciprocal masses $y$ and $1/y$. If $q>10^6$, then $y+1/y\le H_{59}+2/10^6<21/20+20/21$, so both masses lie strictly between $20/21$ and $21/20$. [Base enumeration and mass bounds](size61-tail-placements.md#when-deleting-the-largest-prime-leaves-mass-below-two)

## The ordinary subset to recover

Suppose $q\ge Q=10^{40}$. Write $A=D'$. Since $(1-y)^2/y\ge0$, the ordinary primes have total mass $A/D>2-2/Q$. The 59th prime is bounded by $1/(2-2/Q-H_{58})$. The exact enumeration gives 49,961 choices of $D$, all with $A>2D$. The same list already arises at $q>10^9$. [Earlier base enumeration](two-tail-height.md#the-59-smaller-primes)

Partition $D=ab$, with ordinary masses $s=a'/a$ and $t=b'/b$. Let $\alpha,\beta$ be the contributions from $x,q$ to the two sides, allowing either to be zero. Then $(s+\alpha)(t+\beta)=1$. The positive integer $K=D-a'b'$ satisfies

$$
 0<K/D=1-st=(s+\alpha)\beta+t\alpha
       <\frac{21}{20}(\alpha+\beta)<\frac{21}{10Q}.
$$

Choose $s$ to be the larger ordinary mass. With $T=Ds$, $G=A^2-4D^2>0$ and $K_0=\lfloor21D/(10Q)\rfloor$, we have

$$
 2T-A=\sqrt{G+4DK},\qquad
 L=\left\lfloor\frac{A+\lfloor\sqrt G\rfloor}{2}\right\rfloor+1
 \ \le T\le\
 H=\left\lfloor\frac{A+\lfloor\sqrt{G+4DK_0}\rfloor}{2}\right\rfloor .
$$

Both endpoints are integers. Checking only this positive square root covers every unordered partition, since the complementary ordinary side has numerator $A-T$.

## Exact search for subsets of the 59 primes

Let $U=8Q$. For the $i$th ordinary prime $p_i$ set $w_i=\lfloor U/p_i+1/2\rfloor$ and $e_i=Dw_i-U(D/p_i)$. For a true subset with $L\le T\le H$, the integer sum $W$ of its $w_i$ belongs to the closed interval

$$
 l=\left\lceil\frac{UL+\sum_i\min(0,e_i)}D\right\rceil
 \ \le W\le\
 h=\left\lfloor\frac{UH+\sum_i\max(0,e_i)}D\right\rfloor .
$$

If $h<l$, the interval is empty. Otherwise put $m=\lfloor(l+h)/2\rfloor$, $r=h-m$ and $z=2\max(1,r)$. Use the 59 integer rows $(z\mathbf e_i,w_i)$, where $\mathbf e_i$ is the $i$th unit vector. Every binary subset with $l\le W\le h$ is a lattice point within squared distance $R_0^2=59(z/2)^2+r^2$ of the center $(z/2,\ldots,z/2,m)$.

The verifier reduces the rows using FLINT, checks the integer change of basis and verifies its determinant is $\pm1$. It enumerates the lattice vectors in descending Gram–Schmidt order with the bounds below. [Exact search implementation](../code/size61_mass_lattice.py) · [FLINT matrix operations](https://python-flint.readthedocs.io/en/latest/fmpz_mat.html#flint.fmpz_mat.fflu)

1. Form the Gram matrix of the reduced rows followed by the center. Fraction-free elimination without row swaps gives leading Gram determinants $g_i>0$ for the basis rows and upper entries $u_{ij}$. Write $g_{-1}=1$. The squared orthogonal length in row $i$ is $g_i/g_{i-1}$. The projections of later rows and of the center onto that direction have coefficients $u_{ij}/g_i$. Subtract an integer combination of the basis from the center to reduce its coefficients. Add this combination back when recovering a lattice point.
2. Set $P=2^{22}$. Round the center coefficients and row projections to nearest multiples of $1/P$. After choosing later coefficients $c_j$, the stored scaled center $v$ at row $i$ differs from the true scaled coefficient by at most $E=1+\sum_{j>i}|c_j|$. This follows by adding the individual rounding errors. Choose an integer $M\ge64$ large enough that every $b_i=\lfloor Mg_i/g_{i-1}\rfloor$ is positive.
3. Start with budget $B=MR_0^2$. For a true point, its next integer coefficient must satisfy $|Pc_i-v|\le\lfloor\sqrt{BP^2/b_i}\rfloor+E$. Charge $\lfloor b_i\max(0,|Pc_i-v|-E)^2/P^2\rfloor$ to the budget before continuing. This charge rounds down a lower bound for the actual contribution to $M$ times the squared distance. The perpendicular component of the center also has nonnegative cost. Thus these bounds retain every point in the sphere.
4. At each leaf undo the basis change, require every original coefficient to be 0 or 1, and check both $l\le W\le h$ and $L\le T\le H$ exactly. An exact partition is tested with one prime on each side and with both primes on either side. The two tail equations determine the proposed primes in each placement. A candidate must pass the original witness checker and an independent rational product. [Tail equations](size61-height.md) · [Witness checker](../code/check_witness.py)

Across **49,961 bases** the enumeration visited **6,712,497,369 nodes**. Zero binary subsets passed even the rounded integer interval $l\le W\le h$, so zero exact partitions survived. This proves **$q<10^{40}$** for every size-61 witness.

The tests recover a prescribed subset of the first 59 primes at its exact reciprocal sum. They also compare all returned subsets against direct enumeration in small dimensions, including repeated weights, integer endpoints and weights larger than $10^{40}$. [Regression tests](../code/test_size61_mass_lattice.py)

An independent check enumerated the sphere with exact integer Gram determinants. Write $g_n$ for the determinant after appending the center. Start with $B=g_{n-1}R_0^2-g_n$. At row $i$ put $h_i=u_{i,n}-\sum_{j>i}c_j u_{ij}$. Keep every integer $c_i$ with $(g_i c_i-h_i)^2\le B g_{i-1}$ and pass the quotient

$$ B_{\rm next}=\frac{B g_{i-1}-(g_i c_i-h_i)^2}{g_i}. $$

This is the squared distance budget after the orthogonal projection, multiplied by $g_{i-1}$. Every division in the check had remainder zero. On bases at zero-based indices 0, 34, 10,066 and 23,000 in the verifier's enumeration, the exact recurrence found zero subsets in the target intervals. Centering a second interval of radius one on the sum of every third weight, starting with the first, recovered exactly that planted subset on all four bases.

## From the second-largest prime to the union product

Assume $q<Q$ and $q>10^6$. Every admissible ordinary product satisfies $D<3\Pi_{59}$ and its prime factors are at most 794. Suppose the two largest primes are on opposite sides, with products $ax$ and $bq$. Write $J=36\cdot10^{16}$. If $q/a\ge J$, the ordinary product $a$ on the side of $x$ has $a\le C=\lfloor Q/J\rfloor$, and $q>10^9$. Again there are 49,961 possible bases. [Ordinary product and factor bounds](size61-tail-placements.md)

For an increasing prefix $F$ of the ordinary primes of $a$, let $f=\prod F$ and $j$ be the number of ordinary factors still to choose. The remaining mass is below $v=21/20-\sigma(f)$. If $v\le0$ the prefix is impossible. Otherwise two lower bounds for $a$ are $f(j/v)^j$ by AM–GM and $f$ times the product of the next $j$ primes after $\max F$ by ordering. The verifier rounds their maximum down to an integer $a_0$.

- The side of $x$ has at least fifteen primes and cannot have sixteen. If it has seventeen, it contains 2 by parity. Every possible second prime after 2 gives $a_0>C$ for its sixteen ordinary factors. With eighteen primes the side is odd, so $a\ge\Pi_{18}/2>C$. With at least nineteen primes $a\ge\Pi_{18}>C$. [Short-side exclusions](size61-fifteen-sixteen.md) · [Parity](size61-short-sides.md)
- At fifteen, the ratio calculation uses the larger list of triples $(2,3,u)$ through $u=37$, or $(2,5,7),(2,5,11)$. It includes $(2,3,7)$, $(2,3,31)$ and $(2,3,37)$ independently of the full-height exclusions. Extending each triple by every possible fourth prime gives $a_0>10^{20}$ throughout. Only 47 four-prime prefixes have $a_0\le C$. [Triple exclusions](size61-fifteen-sixteen.md#the-third-prime-on-the-fifteen-prime-side)

For each remaining prefix, $q\ge Ja_0$. From $qK=a^2+D\sigma(a)$ we obtain $0<K\le\lfloor(C^2+\lfloor21D/20\rfloor)/(Ja_0)\rfloor$. The identity $(2D\sigma(a)-A)^2=G+4DK$ gives two closed intervals with integer-rounded endpoints for $\sigma(a)$. Subtract $\sigma(f)$ from each. The resulting fraction is the reciprocal sum of the remaining ordinary primes, so its reduced denominator is **exactly** $a/f\le\lfloor C/f\rfloor$. The verifier visits every fraction in the intervals up to this denominator, in Farey order. It tests divisibility by the recovered denominator and can reconstruct both tails from any compatible ordinary core. [Interval enumeration](../code/size61_prefix_interval.py) · [Ratio verifier](../code/size61_tail_ratio.py)

Across the 49,961 bases and 47 prefixes the search visited **28,130,948 fractions**. Zero recovered products $a=f\cdot\operatorname{denominator}$ divided $D$. This excludes $q/a\ge J$ whenever $q<Q$.

For opposite tails with $q/a<J$, use $x=\sigma(bq)Dq/a^2$ and $R=Dqx=\sigma(bq)(Dq/a)^2$. The preceding size and prefix bounds give $a>10^{20}$. Thus

$$
 x<\frac{21(3\Pi_{59})J}{20\cdot10^{20}}<10^{111},\qquad
 R<\tfrac{21}{20}(3\Pi_{59}J)^2<10^{262}.
$$

Also $bq= Dq/a<3\Pi_{59}J$ and $ax=\sigma(bq)bq<(21/20)3\Pi_{59}J<10^{131}$. With both tails on one side, write its product as $axq$ and the opposite product as $b$. Then $a\ge\Pi_{13}$, $x=\sigma(b)D/(a^2q)$, $R=\sigma(b)(D/a)^2$ and $b=D/a$. These give the same bounds. For $q\le10^6$, use $x<9.18\cdot10^{63}$, $D<15\Pi_{59}$ and the member ratio below $10/9$. [Small-$q$ certificate](size61-core-interval.md) · [Uniform bound on $D$ and member ratio](two-tail-height.md#the-59-smaller-primes)

## Both largest primes on the same side

At every remaining size-61 split, if $x>q$ lie on the same side, then $q<10^{34}$ and $x<3\cdot10^{65}$. Each member product is below $3\cdot10^{92}$ and the union product is below $10^{185}$.

For $q>10^6$ let $a$ be the ordinary product on the side of $x,q$ and $b=D/a$ the complete opposite member. Write $s=a'/a$. The size-15 same-side exclusion and the size-16 exclusion leave at least 15 primes in $a$. All are at most 794. The side containing 2 has odd cardinality, so the ordinary factor count is odd exactly when $2\mid a$. The mass bound gives $s<21/20$. Since $axq=b'$,

$ a^2q^2<\sigma(b)D<(21/20)3\Pi_{59}. $

If $q\ge Q=10^{34}$ this bounds $a$ by $52{,}564{,}451{,}349{,}830{,}618{,}667{,}748$. The product of the first 19 primes already exceeds this bound. Enumerate the four ordinary factor counts from 15 to 18. After a prefix of product $f$ with cofactor sum $f'$, $j$ further primes give product at least that of the next $j$ primes, and at least $(20jf/(21f-20f'))^j$ by AM–GM. Discard a prefix once either bound makes the final product too large, or its mass reaches $21/20$. [Same-side exclusion at fifteen](size61-fifteen-sixteen.md#the-third-prime-on-the-fifteen-prime-side) · [Parity](size61-short-sides.md)

For a witness, with $\alpha=1/x+1/q$ and $S=\sigma(D)$, one has $S=s+1/(s+\alpha)$ and hence $0<s+1/s-S=\alpha/[s(s+\alpha)]<3/Q$. Here $s>20/21-2/Q>0.95$. Multiply by $2^{80}$. The integer $\lfloor2^{80}S\rfloor$ must be either $\lfloor2^{80}(s+1/s)\rfloor$ or one less. The enumeration retained 27,075,565 ordinary products of 15 primes, 12,642 of 16 primes, and zero at 17 and 18. **None of the 27,088,207 ordinary products matched any of the 49,961 base masses.** This excludes $q\ge Q$. [Verifier](../code/size61_tail_ratio.py) · [Independent small-pool enumeration](../code/test_size61_mass_lattice.py)

Every enumerated product also exceeds $10^{21}$. This gives $a>10^{21}$ throughout $q>10^6$, since the cap and the enumeration of products use just ranks, parity and the mass upper bound. For a product larger than the cap the same inequality holds immediately. Now $b=D/a$, $axq=\sigma(b)b$, $R=\sigma(b)b^2$ and $x=\sigma(b)D/(a^2q)$ give the claimed bounds. For $q\le10^6$, use $x<9.18\cdot10^{63}$, $D<6\Pi_{59}$ and $\max(M(P),M(Q))^2<(10/9)R$. [Small-$q$ certificate](size61-core-interval.md) · [Bound for $D$](size61-tail-placements.md#bounding-the-product-of-the-59-smaller-primes)

## Reproduction

Run from the problem folder with Python and python-flint. The worker count affects only runtime.

~~~sh
python code/size61_mass_lattice.py --workers 12
python code/size61_tail_ratio.py --workers 6
python code/size61_tail_ratio.py --same-side
python -m unittest discover -s code
~~~
