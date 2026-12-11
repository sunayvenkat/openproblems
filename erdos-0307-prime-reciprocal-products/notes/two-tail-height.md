# Recovering the two largest primes from a split of the remaining primes

Every 61-prime witness has union product **$R<10^{275}$**. Since the larger member squared is less than $(10/9)R$, each member is smaller than $10^{138}/3$. The later subset-sum certificate gives $R<10^{262}$ and $q<10^{40}$ at every split. [Stronger height bounds](size61-mass-lattice.md) The construction at the end applies to bases of arbitrary cardinality. [Exact certificate](../code/size61_tail_lattice.py) · [Earlier height calculation and tail equations](size61-height.md)

## The 59 smaller primes

Write $x\ge y$ for the two largest primes, $D$ for the product of the other 59, $A=D'$, $t$ for the largest prime of $D$, and $H_i,\Pi_i$ for the reciprocal sum and product of the first $i$ primes. The union mass exceeds 2. Thus $277\le t\le\lfloor3/(2-H_{58})\rfloor=2381$ and $\sigma(D)>2-2/t$.

There is a useful bound on $D$ even when $y$ is small. For $q\ge p$, $\log(q/p)\le\sqrt{pq}(1/p-1/q)$, by $2\sinh(v/2)\ge v$ at $v=\log(q/p)$. Pair the ordered primes of $D$ with the first 59 primes. This gives

$$
 \log(D/\Pi_{59})\le \sqrt{277t}\,(H_{59}-2+2/t)<8/3 .
$$

For the second inequality the right side is convex in $\sqrt t$. The script squares and checks both endpoints at 277 and 2400. Hence $D<15\Pi_{59}$. If $y\le10^9$, the forward identity gives $x<Dy$ and $R<(15\Pi_{59}10^9)^2<10^{247}$.

Otherwise $\sigma(D)>2-2/10^9$, which leaves **49,961** bases. Each has $G=A^2-4D^2>0$. If $x,y$ are on the same side, the opposite member $b$ divides $D$ and $R=bb'<2D^2<10^{275}$. The ratio of the two members, in either order, is less than $10/9$ because $H_{61}<10/9+9/10$. [Enumeration of the bases and the ratio bound](size61-height.md#removing-the-two-largest-primes)

## Opposite sides

Let $D=ab$, $a\le b$. Attach one prime to each of $a,b$ and put $K=D-a'b'>0$. The two tail equations imply $aK\sqrt R\le(19/9)D^2$. Put $T=ba'$. Then

$$
 T(T-A)+D^2=DK,\qquad b\mid T,\qquad a\mid T-A,\qquad \gcd(T,D)=b .
$$

The two real roots of the quadratic on the left are $(A\pm\sqrt G)/2$. The distance from $T$ to the nearer root is at most $DK/\sqrt G$, since $T$ is outside the interval between them. The continued-fraction test on $a'/a$ from the earlier height proof checks 1,741 splits directly. All other splits have $a^2K\ge\sqrt G/4$. [Derivation and convergent check](size61-height.md#when-the-largest-primes-belong-to-different-members)

Suppose $R\ge L=10^{275}$. Then $a\ge9\sqrt{LG}/(76D^2)$. Round each root to $z=\lfloor(A\pm\lfloor\sqrt G\rfloor)/2\rfloor$. At one of these integers, $h=T-z$ satisfies

$$
 a|h|\le C,\qquad
 C=\left\lfloor\frac{19D^3}{9\lfloor\sqrt{LG}\rfloor}\right\rfloor
       +2(\lfloor\sqrt D\rfloor+1).
$$

Split the possible integer $a$ into intervals $l\le a\le v$. In each interval the following calculation finds every possible offset $h$ without enumerating the divisors $a$.

Choose integers $r\ge s\ge0$ and a dimension $n\ge r+s$. For degree $j<n$, let $e_j$ be the least nonnegative integer for which
$\max(r-e_j,0)+\max(s-e_j,0)\le j$. Set $i=\max(r-e_j,0)$ and $k=\max(s-e_j,0)$. Use the polynomial

$$
 D^{e_j}(X+z)^i(X+z-A)^k X^{j-i-k}.
$$

At a genuine $h$ every such polynomial is divisible by $b^r a^s$. The constant terms of the linear factors can be reduced modulo $D$. This leaves the divisibility unchanged. Multiply coefficient column $j$ of the basis by the positive integer

$$
 W_j=\begin{cases}
 C^j v^{r-s-j},&j\le r-s,\\
 \lceil C^j/l^{j-r+s}\rceil,&j>r-s.
 \end{cases}
$$

Then $a^{r-s}|h|^j\le W_j$. Reduce the integer matrix by LLL and verify the returned integer transformation by exact matrix multiplication. For any resulting polynomial $P=\sum c_jX^j$ with $\sum_j|c_j|W_j<D^r$, one has $a^{r-s}|P(h)|<D^r$. The divisibility already proved forces $P(h)=0$. The common polynomial roots give the remaining integer offsets. A recovered $T$ determines $b=\gcd(T,D)$ and $a=D/b$, and the tail equations check the proposed split. The determinant estimates used to choose a basis and interval affect running time. The verifier requires a qualifying polynomial for every interval and covers the entire divisor range.

The calculation verified **302,704 integer lattice transformations** and found **zero integer offsets** in the required ranges after imposing $D\mid T(T-A)$. This excludes $R\ge10^{275}$. A positive control moves the interval to contain a known split and recovers its prescribed nonzero offset.

An independent calculation used ordinary powers of the offset limit as column weights, narrower divisor intervals and shifted centers. It checked 168 of the 49,961 bases across 6,058 intervals and also found zero offsets. The full calculation uses Python with `python-flint`.

~~~sh
python code/size61_tail_lattice.py
~~~

## Large tails at arbitrary cardinality

More generally, suppose the prime factors of a squarefree $D$ are given. Write $S=D'/D$ and fix $\epsilon>0$. All possible pairs of integer tails belonging to witnesses in either of the following ranges can be listed in time polynomial in $\log D$ for fixed $\epsilon$.

- For every $D$, the range is $R>(1+S)^2D^{25/8+\epsilon}$.
- If $S>2$, writing $\delta=\sqrt{S^2-4}$, the range also includes $R>(1+S)^2D^{9/4+\epsilon}/\delta^2$.

Here $R$ is the union product including the two free primes. The two tail equations make each recovered base split determine the tails exactly. This result gives an effective search for large tails and leaves the possibility of individual witnesses open.

If the two tails are on the same side, $R=bb'\le SD^2$ for the opposite member $b\mid D$. This is below the first threshold, and also below the second for all sufficiently large $D$ since $S=O(\log D)$ and $\delta\le S$. For opposite sides the preceding calculation gives $aK\sqrt R\le(1+S)D^2$, using $\sigma(a),\sigma(b)\le S$. If $G>0$ the distance in the integer numerator $T$ to a real root is at most both $K/\delta$ and $\sqrt{DK}$. If $G\le0$ use the single center $A/2$, for which $(T-A/2)^2=DK+G/4\le DK$.

Here is the small-root bound used in either case. Write $a=D^\alpha$ with $0\le\alpha\le1/2$. For any fixed $\eta>0$, offsets $|h|\le B=D^{(1-\alpha)^2+\alpha^2-\eta}$ are recoverable in polynomial time. In the preceding basis use ordinary column weights $B^j$, rounded up if necessary, and $r=\lfloor n(1-\alpha)\rfloor$, $s=\lfloor n\alpha\rfloor$. The sum of the $e_j$ is $[r(r+1)+s(s+1)]/2$. This follows by counting the indices at which $e_j$ exceeds each integer. The coefficient matrix is triangular before reduction. Thus its determinant has absolute value $D^{\sum e_j}B^{n(n-1)/2}$ if $B$ is integral. LLL produces a nonzero row whose sum of absolute coefficients after scaling is at most a constant depending on $n$ times the $n$-th root of the determinant. For large fixed $n$ in terms of $\eta$, this is strictly below $D^{r(1-\alpha)+s\alpha}=b^r a^s$. The resulting polynomial vanishes at every required offset. Its degree is bounded in terms of $\eta$, so its integer roots can be found in polynomial time. Use a finite grid of intervals for $\alpha$ with mesh sufficiently small compared to $\eta$. The strict exponent gap absorbs rounding the endpoints, so the unknown divisor is covered. The proof uses the small-root lattice construction and the short-vector bound from the original LLL theorem. [Boneh, *Finding smooth integers in short intervals using CRT decoding*](https://crypto.stanford.edu/~dabo/pubs/abstracts/CRTdecode.html) · [Lenstra, Lenstra and Lovász, *Factoring polynomials with rational coefficients*](https://ir.cwi.nl/pub/9304)

For the $S>2$ threshold, $K/\delta<D^{7/8-\alpha-\epsilon/2}$ and

$$
 (1-\alpha)^2+\alpha^2+\alpha=7/8+2(\alpha-1/4)^2 .
$$

For the uniform threshold, $\sqrt{DK}<D^{23/32-\alpha/2-\epsilon/4}$ and

$$
 (1-\alpha)^2+\alpha^2+\alpha/2=23/32+2(\alpha-3/8)^2 .
$$

An integer center costs at most two units in the offset. Each bound therefore has the required positive exponent gap for sufficiently large $D$. The finitely many smaller bases can be examined directly.
