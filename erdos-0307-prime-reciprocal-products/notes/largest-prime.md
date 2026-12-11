# Bounds on the two largest primes

In any Erdős #307 witness the largest prime is at least **487**, and the second-largest is at least **313**. Both statements allow any number of primes on either side.

## Largest prime

Let $m,n$ be the two products, $R=mn$, and let $U$ be the union of their prime factors. The exact identities imply

$$
\sum_{p\in U}\frac1p=\frac mn+\frac nm>2,\qquad
R'=m^2+n^2,\qquad (R/p\mid p)=1\quad(2<p\in U).
$$

The last condition follows because $R'\equiv R/p\bmod p$ and the product on the opposite side of $p$ is a unit. No subset of the 92 primes through 479 satisfies both the mass bound and all these Legendre-symbol conditions. Thus a largest prime through 479 is impossible, and the next prime is 487. [Exact finite verifier](../code/bounded_largest_prime.py)

For the enumeration, index the pool by $i$. Write $s_i=1$ for a selected prime. Set $A_{ij}=1$ when $p_j$ is a quadratic nonresidue at the odd prime $p_i$, with zero diagonal and zero row for 2. A subset passes exactly when $(As)_i=0$ at every selected index, with arithmetic modulo 2.

Put $H=2^{40}$, $w_i=\lfloor H/p_i\rfloor$, and $B=\sum_i\lceil H/p_i\rceil-2H$. Every support of mass above 2 has total omitted weight at most $B$. Primes with $w_i>B$ are forced. Divide the remaining primes in increasing order into two halves. Either the omitted weight in the first half is at most $\lfloor0.76B\rfloor$, or the omitted weight in the second is at most $B-\lfloor0.76B\rfloor$. The search examines both possibilities. Overlap between passes is harmless.

In each pass call the forced primes and the half with a weight limit the low indices. Gaussian elimination on the columns of the other indices gives pivot rows among the low indices. For each low support, prescribe zero error at each selected pivot. At an omitted pivot both error values are allowed. Solving those pivot equations and adding every vector in the kernel lists every high support consistent with them. Test the other selected rows directly. The implementation tabulates the final eight low indices together and uses bitsets for these checks. Rounded reciprocal sums always bound the exact mass from above. Any support surviving that upper bound is checked with rational arithmetic.

| Pass | Prefixes checked | Supports passing the square rows within the low weight limit | Also of mass above 2 |
|---|---:|---:|---:|
| First half | 112,467,095 | 1,572 | 0 |
| Second half | 526,760,667 | 3,142 | 0 |

Run from the problem folder with Python 3.8 or later. The verifier first compares its complete returned sets against direct enumeration on eleven small primes at three mass thresholds. Those checks include surviving supports.

~~~~sh
python code/bounded_largest_prime.py 479
~~~~

## Second-largest prime

Suppose at most one prime in the union exceeds 283. There are 61 primes through 283, exactly 28 of them $1\bmod4$. Bonfioli's exclusion through level 60 gives $|U|\ge61$. At least 60 of the first 61 primes must therefore occur, and $|U|\le62$. The all-odd lower bound of 1,414 forces $2\in U$. [Bonfioli, Proposition “Level 60 is empty”](https://github.com/ElVec1o/erdos307/blob/main/paper/erdos307.tex) · [All-odd lower bound and even-union congruence](odd-support-certificates.md)

Dropping at most one prime from the initial 61 and adding at most one prime leaves between 27 and 29 primes $1\bmod4$. An even union must have $2\bmod4$ such primes. None of 27, 28, or 29 qualifies. Hence at least two primes exceed 283, regardless of how large the largest one is.

## Closing the last possibility at 293

Now suppose that only the largest prime $x$ exceeds 293. The largest-prime bound gives $x>479$. Write $D$ for the product of the other primes and $A=D'$. By the 61-prime lower bound, $D$ contains at least 60 of the 62 primes through 293. There are exactly $1+62+\binom{62}{2}=1954$ bases to decide. The table gives disjoint counts.

| Exclusion | Bases |
|---|---:|
| $A/D+1/479\le2$ | 1,292 |
| Wrong number of $1\bmod4$ primes | 484 |
| Finite range from $A<2D$ | 37 |
| Certified nonsquare modulo a divisor of $A+2D$ or $A-2D$ | 127 |
| Every square root tested through the upper bound on $x$ | 14 |
| **Remaining** | **0** |

Every base passing the mass check is even and $A$ is odd. Thus $(Dx)'=D+Ax\equiv5\bmod8$ fixes $x\equiv(5-D)A\bmod8$. This determines whether $x$ contributes to the count of $1\bmod4$ primes. When $A<2D$, the strict mass bound gives $x<D/(2D-A)$. For those 37 bases the verifier checks every integer in the remaining interval against the two squares $D+(A\pm2D)x$.

For each of 127 bases the certificate supplies an odd divisor $h$ of one slope $A\pm2D$ with Jacobi symbol $(D\mid h)=-1$. The associated square would reduce to $D\bmod h$ for **every** $x$. For example, when 127 and 239 are omitted the positive slope has the certified divisor $1365498614298753864034411$. No primality assumption on $h$ is needed. [All divisor and factorization certificates](../results/second-largest-293.jsonl)

For each of the last 14 bases the record gives a complete factorization of a positive slope $B=A\pm2D$. The verifier proves the primality of each factor, checks their product, and combines both square roots of $D$ at each odd prime power by CRT. Each possible nonnegative square root $y$ of $D+Bx$ lies in one of these classes. Write the two members as $dx,e$ with $D=de$. The first identity $d+d'x=e$ implies $d>1$ and $x=(D-d^2)/(dd')<D/2$. Thus $y\le\lfloor\sqrt{D+B\lfloor(D-1)/2\rfloor}\rfloor$. Across those 14 bases only 339 lifts give an integer $x\ge480$ within the bound. In every case the other square fails. The verifier also recovers the relaxed example $D=30$, $x=1$ as a positive control. The local divisor test and the root method follow Bonfioli's single-tail argument. [Bonfioli, single-tail factorization and root bound](https://github.com/ElVec1o/erdos307/blob/main/paper/erdos307.tex)

Run the certificate verifier with Python and the python-flint package. Its primality routine proves primality for the large factors. [Certificate verifier](../code/second_largest_prime.py) · [FLINT primality routine](https://flintlib.org/doc/fmpz/fmpz_is_prime.html)

~~~~sh
python code/second_largest_prime.py
~~~~

## The 39,774 bases with second-largest prime 307

The prime 307 must occur in such a base, and at most three of the 62 smaller primes may be omitted. Mass, congruence and square tests exclude 39,702 bases. A congruence modulo the cube of one divisor excludes the other 72 for every possible largest prime. This excludes 307 for all cardinalities. [Proof, counts and verifier](single-tail-decoding.md#excluding-307-as-the-second-largest-prime)

## The 637,393 bases with second-largest prime 311

At most four of the 63 primes smaller than 311 may be omitted. The mass, parity and square tests cover 636,371 bases, and exact cubic reconstruction covers the remaining 1,022. All have zero completions to a witness, yielding the bound 313. [Disjoint counts and verifier](single-tail-decoding.md#excluding-311-as-the-second-largest-prime)

## Two large primes on the side opposite the largest

Let $x$ be the largest prime in a witness, and write the two members as $dx$ and $Fq$, with $q$ the largest prime in the opposite member. This member has at least two primes, since the derivative of a single prime is 1. Its second-largest prime $t$ satisfies **$t\ge157$** at every cardinality. As $x\to\infty$, it also satisfies **$t\ge(1/2-o(1))\log x$**.

Write $u=d'$ and $K=dF-uF'$. The two original identities give

$$
 Fq=d+ux,\qquad dx=F+F'q,\qquad
 Kq=uF+d^2,\qquad Kx=F^2+dF'.
$$

In particular $K$ is a positive integer. Since $x>q$, one has $d<F'+F/q$. With $\sigma(F)=F'/F$ this gives

$$
 x<F^2\bigl(1+\sigma(F)(\sigma(F)+1/q)\bigr).
$$

For even $d$ this improves to $x<5F^2$, since $\sigma(F)+1/q=\sigma(Fq)<d/u\le2$. In general $\log F\le\vartheta(t)\sim t$ and $\sigma(F)\le\sum_{n\le t}1/n\le1+\log t$. Thus $\log x\le(2+o(1))t$ uniformly over the cores. [Dusart, Theorem 5.2](https://arxiv.org/pdf/1002.0442)

For the numerical bound, suppose $t\le151$ and put $J=\prod_{p\le151}p$ and $M=J/F$. The 61-prime lower bound gives $dF\ge\Pi_{59}$, the product of the first 59 primes. With $H=\sum_{p\le151}1/p$ the inequality for $d$ gives

$$
 M^2<\frac{J^2(H+1/2)}{\Pi_{59}},\qquad M\le1176.
$$

For each such $M\mid J$ let $a=\gcd(d,J)$, so $a\mid M$. The identity $dx=F+F'q$ gives $\gcd(d,F')=1$. For $a>1$, the reciprocal sum of $Fq$ equals $a/a'$ modulo $a^2$. Indeed $\sigma(dx)=a'/a+s$ for a rational $s$ whose denominator is coprime to $a$. Taking its inverse gives the claimed congruence. Consequently $q$ lies in the following class, which imposes no restriction for $a=1$.

$$
 q\equiv F a'(aF-a'F')^{-1}\pmod{a^2}.
$$

Let $Q$ be the first integer in this class above the largest factor of $F$. Starting at 157, multiply the smallest possible further primes of $d$ coprime to $F'$. Stop before their product times $a$ reaches $F'+F/Q$. This bounds both their count and their reciprocal sum. Retain only cases in which $dF$ can have at least 59 primes and the upper bound for $\sigma(dx)\sigma(Fq)$ reaches 1, using $1/Q$ for each of $1/q$ and $1/x$. Exactly ten possibilities survive. Each has $M=a$, three factors in $a$, and exactly 23 further primes in $d$ above 151. The ten values of $a$ are $66,70,102,174,246,282,318,354,426,498$.

For each possibility, $a\cdot157^2\cdot501^{21}>F'+F/Q$. At least three of the 23 further primes are therefore at most 500. Each forces a residue of $q$ modulo $p^2$ by the same formula with $a=p$ and $a'=1$. Combining these with the class modulo $a^2$ shows that every $q\le10^9$ satisfies at most one of the three required conditions.

For $q>10^9$, the 59-prime base $dF$ has reciprocal mass greater than $2-2/10^9$, since the total mass is greater than 2 and $x>q$. Its largest prime is at most 793 by subtracting the reciprocal sum of the first 58 primes. All 36 primes through 151 occur in the base. Exactly 49,961 sets of 23 further primes meet the remaining mass bound. For each set and each of the ten splits, the two formulas for $Kq$ and $Kx$ give zero pairs of positive integral tails. This excludes the full range of $q$. [61-prime lower bound](https://github.com/ElVec1o/erdos307/blob/main/paper/erdos307.tex) · [Exact calculation](../code/penultimate_partner_prime.py)

An independent check recovered the ten splits using the residues for the individual prime factors of $a$. It visited all 619,309 integers in their progressions through $10^9$. Of those, 694 passed at least three of the first-power divisibility tests, and none passed three square-modulus tests. Above $10^9$, put $v=d/a$ and $C=10^9$. Exactness would require

$$
 \frac{1}{\sigma(F)+1/C}-\sigma(a)-1/C<\sigma(v)<\frac{1}{\sigma(F)}-\sigma(a).
$$

Enumerating the 23 primes in reverse order with outward-rounded reciprocal bounds found zero masses in any of the ten intervals.

~~~~sh
python code/penultimate_partner_prime.py
~~~~
