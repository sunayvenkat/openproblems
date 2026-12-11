# Recovering a largest prime from the other primes

Fix the product $D$ of all primes except the largest prime $x$, with its squarefree factorization given. Write the two members as $dx$ and $e$, so $D=de$. Put $A=D'$ and use $n'=\sum_{p\mid n} n/p$ for a squarefree $n$. Bado's equations for the split are

$$
e=d+d'x,\qquad e'=dx,\qquad 1<d<e.
$$

The arguments below allow any positive integer $x$ satisfying these two equations. Each reported split can then be checked directly, including the primality and rank of $x$ when a witness is sought. [Bado's reduction](https://www.researchgate.net/publication/413848342_PRIME_RECIPROCAL_SUMS_AND_ARITHMETIC-DERIVATIVE_TWO-CYCLES) · [Exact witness checker](../code/check_witness.py)

## Excluding 307 as the second-largest prime

Every witness has at least 61 primes and largest prime $x>479$. If its second-largest prime is exactly 307, its base contains 307 and at least 59 of the 62 smaller primes. Therefore there are $\sum_{j=0}^3\binom{62}{j}=39{,}774$ bases. The exclusions in the following table are disjoint. [Size and largest-prime bounds](largest-prime.md)

| Exclusion | Bases |
|---|---:|
| $A/D+1/479\le2$ | 33,784 |
| Wrong count of primes congruent to 1 modulo 4 after determining $x\bmod8$ | 4,583 |
| $A<2D$ and both square conditions tested up to the mass bound | 481 |
| Nonsquare modulo an explicit odd divisor of $A+2D$ or $A-2D$ | 761 |
| All square roots tested using a complete factorization of one slope | 93 |
| All splits tested using the cubic congruence below | 72 |
| **Remaining** | **0** |

For the first five rows the verifier uses the tests already used through 293. The two required squares are $D+(A\pm2D)x=(e\pm dx)^2$. The 93 factored slopes give 4,944 square-root lifts in the allowed range and the other square fails in every case. The records contain the actual nonsquare divisors or prime factorizations so the discovery of the factors need not be repeated. [Proof of the first five tests](largest-prime.md#closing-the-last-possibility-at-293) · [All 926 residual-base records](../results/second-largest-307.jsonl)

For each of the final 72 bases the discriminant below is positive. The calculation assigns the seven largest base primes to their two possible sides, then covers all remaining divisors $d$ up to $\min(\lfloor\sqrt{A/480}\rfloor,\lfloor\sqrt{D-1}\rfloor)$ by continued fractions and the certified polynomial test below. It verifies 161,612 lattice transformations and finds no integral completion $x\ge480$. A second calculation for six of these bases used a different group of eight assigned primes and changed the divisor intervals, with the same result. Together with the exclusions through 293, the second-largest prime in any witness is at least **311**.

Run the verifier from this problem folder with Python and python-flint. [Verifier](../code/second_largest_307.py)

~~~sh
python code/second_largest_307.py
~~~

## Excluding 311 as the second-largest prime

When 311 is second-largest, the base $D$ contains 311 and a subset of the 63 smaller primes. The 61-prime lower bound allows at most four omissions. This gives exactly **637,393 bases** of total witness sizes 61 through 65. Even with an unrestricted largest prime, none works. Together with the preceding exclusions, this puts the second-largest prime at **313 or above at every cardinality**.

An all-odd witness needs at least 1,414 primes. For an even base put $A=D'$. The largest prime $x$ satisfies $x\ge487$, $Dx>10^{122}$ and $x<D/2$. At exactly 61 primes we also have $10^6<x<9.18\cdot10^{63}$ since the second-largest is 311. Intersect these bounds with $D+(A-2D)x>0$. The even-union test fixes $x\bmod8$ and checks the number of primes congruent to $1\bmod4$. Both expressions $D+(A\pm2D)x$ must be squares. [All-odd and parity bounds](odd-support-certificates.md) · [Member product bound](member-height.md) · [Lower bound on $x$ at size 61](size61-tail-placements.md#the-largest-prime-exceeds-one-million-at-every-split) · [Upper bound at size 61](size61-core-interval.md)

| Smaller primes omitted | All odd | Mass or height | Modulo 8 | Nonsquare divisor | Bounded square tests | Complete square roots | Cubic reconstruction | Bases |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 0 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 1 |
| 1 | 1 | 13 | 23 | 21 | 0 | 3 | 2 | 63 |
| 2 | 62 | 923 | 705 | 190 | 5 | 20 | 48 | 1,953 |
| 3 | 1,891 | 30,562 | 5,563 | 1,225 | 16 | 204 | 250 | 39,711 |
| 4 | 37,820 | 541,839 | 10,763 | 3,887 | 1 | 633 | 722 | 595,665 |

The columns are disjoint. Bounded square testing examined 196,558 integers, complete root enumeration examined 5,073 lifts, and the final 1,022 bases required 2,214,624 lattice transformations. The cubic calculation covers all divisors as proved below. Every row returned zero witnesses and its counts sum to the binomial coefficient $\binom{63}{j}$ for that row. Reproduce the result from the problem folder with Python and python-flint. [Exact verifier](../code/second_largest_311.py)

~~~sh
python code/second_largest_311.py --workers 6
~~~

## A congruence modulo the cube of one member

Set $E=de'=d^2 x$. The product rule gives $A-E=ed'$, so

$$
E(E-A)+D^2=Dd^2,\qquad \gcd(E,D)=d,\qquad d^2x\le A.
$$

Indeed, $d'e'=d(e-d)$ gives the first equality, and $\gcd(e,e')=1$ gives the second. Also $\gcd(A,D)=1$. Choose an integer $I$ with $AI\equiv1\bmod D$ and put $Z=D^2 I$. Reducing the displayed equality modulo $d^3$ gives $AE\equiv D^2\bmod d^3$, since $d^4\mid E^2$ and $d^3\mid Dd^2$. As $AZ\equiv D^2\bmod D^3$, every solution satisfies

$$
 E\equiv Z\pmod{d^3},\qquad E\equiv A\pmod e .
$$

Both congruences include the prime 2. For any candidate $E$ recover $d=\gcd(E,D)$ and $e=D/d$. Compute $x=(e-d)/d'$ and check integrality and $e'=dx$. These checks remove extraneous congruence roots.

Two valid splits of the same base also constrain each other. Write $d_1=gr$, $d_2=gs$ with $g=\gcd(d_1,d_2)$ and $D=grsf$. Then $e_1=sf$, $e_2=rf$, and the product rule gives $E_1-E_2=gf(rs'-sr')$. The cubic congruences give $g^3f\mid E_1-E_2$, so $g^2\mid rs'-sr'$. In particular, moving one prime from one side to the other cannot give a second completion, since one of $r,s$ would be prime and the other 1, while the smaller $d$ is $g>1$. Exchanging two primes $r,s$ between the sides requires $g^2\mid r-s$.

Put $G=A^2-4D^2$. When $G>0$, write $c_\pm=(A\pm\sqrt G)/2$. The quadratic identity puts $E$ outside $[c_-,c_+]$. For the nearer endpoint $c$,

$$
 |E-c|\,(\sqrt G+|E-c|)=Dd^2,\qquad
 |E-c|\le\min\{Dd^2/\sqrt G,\sqrt D\,d\}.
$$

When $G\le0$, completing the square gives $|E-A/2|\le\sqrt D\,d$. Thus every split lies in one or two short real intervals and satisfies two exact congruences there.

## Certifying the divisor intervals

First consider $G>0$ and $4d^4\le\lfloor\sqrt G\rfloor$. The reduced fraction $d'/d=(A-E)/D$ lies within $d^2/\sqrt G$ of one of $c_\pm/D$. Replacing these endpoints by $(2A\pm\lfloor2\sqrt G\rfloor)/(4D)$ costs less than $1/(4D)$. Since $d^2<D$, the total error is strictly less than $1/(2d^2)$. By Legendre's continued-fraction criterion $d$ occurs as a convergent denominator of one of these two rational numbers. The verifier tests each such denominator.

For larger $d$, assign a few base primes to their two possible sides. Let $a\mid d$ and $b\mid e$ be the products assigned to the two sides, $P=ab$, $D_0=D/P$, $d=av$ and $e=bw$. We know $E$ modulo $M=a^3b$. For each possible real center, choose an integer $C$ in that residue class immediately below its rounded center. The unknown integer $h=(E-C)/M$ satisfies

$$
 h\equiv R_3=(Z-C)M^{-1}\pmod{v^3},\qquad
 h\equiv R_1=(A-C)M^{-1}\pmod w .
$$

The inverse can be taken modulo $D_0^3$. On an interval $L\le v\le H$, round the real centers down using $\lfloor\sqrt G\rfloor$ as in the code. The distance between the chosen $C$ and its real center is less than $2M$. If $G>0$ this gives $|h|\le Qv^2$ with $Q=D/(P\lfloor\sqrt G\rfloor)+2/L^2$. For $G\le0$ use $|h|\le Qv$ with $Q=(\lfloor\sqrt D\rfloor+1)/(Pa)+2/L$.

To certify an entire interval, let $k\in\{1,2\}$ be the order in $|h|\le Qv^k$, and choose nonnegative multiplicities $r,s$. In each degree $0\le j<n$ take the least $t\ge0$ such that $i=\lceil(r-t)_+/3\rceil$ and $z=(s-t)_+$ satisfy $i+z\le j$. Here $u_+=\max(u,0)$. Use the polynomial

$$
 D_0^t (X-R_3)^i(X-R_1)^z X^{j-i-z}.
$$

At a true $h$, every row is divisible by $v^r w^s=D_0^s v^{r-s}$. Write $y=r-s$ and $m=\max(y,0)$. Multiply column $j$ of the coefficient matrix by the positive weight

$$
 W_j=\left\lceil Q^j L^{\min(kj,m)} H^{\max(kj-y,0)}\right\rceil .
$$

For $L\le v\le H$ this satisfies $L^m |h|^j/v^y\le W_j$. Hence any integer linear combination $f=\sum c_j X^j$ of the rows with $\sum |c_j|W_j<D_0^s L^m$ vanishes at $h$ over the integers. The implementation checks the lattice transformation by exact multiplication, then takes the polynomial gcd and tests its integer roots. Floating-point estimates only select dimensions and multiplicities. A missing short polynomial raises an error. Small offset intervals and isolated divisors can be enumerated directly. [Implementation](../code/single_tail.py) · [Positive controls and comparison with direct enumeration](../code/test_single_tail.py)

## How many completions can one base have?

For $G>0$ put $\delta=\sqrt G/D$. The number of integral Bado completions of $D$ is

$$
 O\big((1+\delta^{-1})(1+\log D)^2\big).
$$

To see this, divide $d$ into intervals $L\le d<2L$ with $L$ a power of two. The possible $E$ near each root lie on one side of it in an interval of length at most $4L^2/\delta$. Split this into $O(1+1/\delta)$ intervals of length at most $L^2/2$. Consider $b$ distinct completions in one such interval. Distinct completions have different $E$, because $\gcd(E,D)$ recovers the split and the split determines $x$. For $i\ne j$,

$$
 \gcd(d_i,d_j)^3\gcd(e_i,e_j)\mid E_i-E_j,\qquad
 0<|E_i-E_j|\le L^2/2.
$$

Put $\beta(t)=3t^2+(1-t)^2$ and $\bar\alpha=b^{-1}\sum_i\log_D d_i$. For each prime $p\mid D$, let $t_p$ be the fraction of the $b$ completions putting $p$ in $d$. Over all ordered pairs including the diagonal, the average logarithm of the common divisor on the left is $\sum_{p\mid D}\beta(t_p)\log p\ge\beta(\bar\alpha)\log D$ by convexity. The diagonal average is $(1+2\bar\alpha)\log D$. Off the diagonal the logarithm is at most $2\log L-\log 2\le2\bar\alpha\log D-\log 2$. Using $\beta(\bar\alpha)-2\bar\alpha=(1-2\bar\alpha)^2\ge0$ gives $(b-1)\log2\le\log D$. Summing over the intervals proves the bound.

## Running time at arbitrary cardinality

Given the factorization of $D$, all its integral Bado completions can be listed in deterministic time

$$
 2^{(\gamma+\epsilon)\omega(D)}(\log D)^{O_\epsilon(1)},\qquad
 \gamma=\frac{2-\sqrt3}{4}=0.0669872981\ldots
$$

for every fixed $\epsilon>0$. Here $\omega(D)$ is the number of prime factors of $D$. The following argument specifies an asymptotic choice of bases and assigned primes. The finite verifier above chooses its parameters from the actual intervals.

**Decoding a residual base.** For $D_0=vw>1$ let $\alpha_0=\log_{D_0}v$. Fix $\eta>0$. In polynomial time in $\log D$ one can list every integer $h$ satisfying the two residual congruences and $|h|\le D_0^{\beta(\alpha_0)-\eta}$. To prove this, use the degree-$j$ rows above with column weights $B^j$ for a positive integer radius $B$. Take $r=3\lfloor n\alpha_0\rfloor$, $s=\lfloor n(1-\alpha_0)\rfloor$. We have $\lceil r/3\rceil+s\le n$. Summing the diagonal powers $t_j$ by levels gives

$$
 \sum_{j=0}^{n-1} t_j
 =\sum_{\ell=1}^{r}\lceil\ell/3\rceil+s(s+1)/2
 =(r^2/3+s^2)/2+O(n).
$$

The triangular coefficient matrix has determinant $D_0^{\sum t_j} B^{n(n-1)/2}$. LLL returns a row of coefficient sum at most $\sqrt n\,2^{(n-1)/4}$ times the $n$th root of this determinant. In base-$D_0$ logarithms the determinant contribution is at most $n\beta(\alpha_0)-n\eta/2+O(1)$ for $B\le D_0^{\beta(\alpha_0)-\eta}$. The divisibility target $v^r w^s$ has logarithm $n\beta(\alpha_0)+O(1)$. Choose $n$ sufficiently large depending only on $\eta$, then $D_0$ sufficiently large to absorb the LLL constant. The nonzero row vanishes at every candidate. Its integer roots can be listed in polynomial time. For unknown $\alpha_0$ cover $[0,1]$ by a fixed rational grid of mesh sufficiently small compared with $\eta$. Use the maximum radius on each grid interval and the minimum divisibility target there. Continuity of $\beta$ and the linear dependence of the logarithmic target on $\alpha_0$ preserve a positive margin. Bounded $D_0$ can be handled directly. This is a two-congruence application of CRT list decoding. [Boneh, CRT list decoding](https://crypto.stanford.edu/~dabo/pubs/abstracts/CRTdecode.html) · [Lenstra, Lenstra and Lovász, lattice reduction and polynomial factorization](https://ir.cwi.nl/pub/9304)

**Choosing the assigned primes.** Write $\alpha=\log_D d<1/2$ and $F(u,v)=(3u^2+v^2)/(u+v)$, with $F(0,0)=0$. This function is convex because it is the perspective of $\beta$. The supporting plane at $(\log d,\log e)$ gives

$$
 \log M+F(\log(d/a),\log(e/b))
 \ge \beta(\alpha)\log D+
   4(1-\alpha)^2\log a+4\alpha^2\log b .
$$

Choose any cyclic ordering of the $k=\omega(D)$ primes. Enumerate each consecutive window of $t=\min(k,\lceil(\gamma+\epsilon)k\rceil)$ primes and all assignments of those $t$ primes. Each prime lies in $t$ of the $k$ windows. For a true split, the mean of the last two terms over the windows is $4(t/k)\alpha(1-\alpha)\log D$. The unscaled real width of the possible $E$ is at most $\sqrt D\,d=D^{1/2+\alpha}$. Elementary maximization gives

$$
 \max_{0<\alpha\le1/2}
 \frac{1/2+\alpha-\beta(\alpha)}{4\alpha(1-\alpha)}
 =\frac{2-\sqrt3}{4},
 \qquad \alpha_{\rm max}=(\sqrt3-1)/2 .
$$

If $t<k$, one window therefore has capacity larger than the logarithm of the real width by at least a fixed positive multiple of $\log D$. The margin is uniform on $[0,1/2]$, including $\alpha=0$ where the difference divided by $\log D$ is $1/2$. Dividing by $M$ puts the offset inside the decoding radius of that window, with a fixed $\eta>0$. Test a constant number of offsets directly when the rounding error dominates. If $t=k$, the full split is known and can be checked directly. Running the residual decoder for every window and assignment proves the running time.

When $G>0$ and $\delta=\sqrt G/D\ge D^{-o(1)}$, the width is at most $d^2/\delta$. For a window proportion $\theta=t/k$, the normalized margin before the $o(1)$ loss is
$(1-\theta)(1-2\alpha)^2+\theta$. Thus any fixed $\theta>0$ suffices in this family, giving $2^{\epsilon\omega(D)}(\log D)^{O_\epsilon(1)}$ time.

Large tails can be tested in polynomial time without assigning any primes. Indeed $d^2x\le A$ and $A/D\le\omega(D)/2=O(\log D)$. For fixed $\tau>0$, the condition $x\ge D^{1/2+\tau}$ gives $\alpha\le1/4-\tau/2+o(1)$, where $\beta(\alpha)-(1/2+\alpha)=(1/2-\alpha)(1-4\alpha)$ is bounded away from zero. In the separated family $\delta\ge D^{-o(1)}$, the weaker threshold $x\ge D^\tau$ suffices because $\beta(\alpha)-2\alpha=(1-2\alpha)^2$. Both conclusions follow from the residual decoder with $D_0=D$. The set of possible bases across all cardinalities is still infinite.
