# Recovering the last prime modulo 8 or 32 at every size

Let $P,Q$ be witness sets, let $k=|P|$, $l=|Q|$, and let $S(P)=\sum_{p\in P}p$. The following three congruences use only the prime lists and their cardinalities.

| Location of 2 | Necessary congruence |
|---|---|
| Neither side | $S(P)\equiv k+l-1\pmod8$, and the same for $S(Q)$. |
| $2\in P$ | $S(P\setminus\{2\})\equiv l-2h^2-3h-2\pmod8$, where $h=k-1$ and $l$ is even. |
| $2\in Q$ | $S(P)-4j\equiv4l+2k-6\pmod{32}$, where $j$ counts the primes of $P$ congruent to $3\bmod4$ and $k$ is even. |

Consequently, if $P$ consists of a fixed core and one unknown odd prime $x$, fixing $l\bmod8$ gives a **single residue for $x$**. Use modulus 8 when the partner product is odd and modulus 32 when it is even. In the last row the weight $p\mapsto p-4\mathbf 1_{p\equiv3\bmod4}$ permutes the odd classes modulo 32. The location of 2 in the partner follows from the parity of the cofactor sum of $P$. These are necessary conditions for Bado's equation and allow arbitrarily many partner primes. [Residue calculation and independent Jacobi checks](../code/cardinality_congruences.py)

## The congruences modulo 8

Write $m=\prod P$, $n=\prod Q$, with $m'=n$ and $n'=m$. For any odd squarefree product $b$, the self-inverse property of odd residues gives $S(b)\equiv bb'\bmod8$, where $S(b)$ sums its prime factors. If $mn$ is odd, the union satisfies $k+l\equiv mn+1\bmod8$. This proves the first row. [Odd union factor-count formula](bado-fixed-divisors.md#a-factor-count-test-at-every-size)

Suppose $m=2v$. Write $V=vn$, $h=k-1$, and let $j_0$ count the prime factors of $V$ congruent to $3\bmod4$. The quadratic-residue conditions on the union give $V\equiv1-2j_0\bmod8$, and its count of $1\bmod4$ primes is $2\bmod4$. Thus $j_0\equiv h+l\equiv h\bmod2$, since $n'=m$ forces $l$ even. Expanding the product of $1+(p-1)$ gives

$$
S(V)\equiv h+l-2j_0-4\binom{j_0}{2}
       = h+l-2j_0^2\equiv h+l-2h^2\pmod8 .
$$

On the odd side $S(n)\equiv nm=2v(v+2v')\equiv2+4h\bmod8$. Subtracting gives the second row. [Quadratic reciprocity and the two union congruences](odd-support-certificates.md#a-residue-class-count-at-every-size)

## The congruence modulo 32

Now suppose $m$ is odd and $n=2v$ with $v$ odd. Write $j$ for the count of $3\bmod4$ primes in $m$. We have $v'=(m-v)/2$ and $(v'\mid v)=(2m\mid v)$ in Jacobi notation. At the prime divisors of $m$, pairing the symbols contributed by different primes shows $(m'\mid m)=(-1)^{\binom j2}$. Since $m'=2v$, quadratic reciprocity gives

$$
(v'\mid v)=(2\mid v)(2\mid m)
  (-1)^{(m-1)(v-1)/4+\binom j2}.
$$

Apply the odd factor-count formula to $v$ and add one for 2. Using $(2\mid a)=(-1)^{(a^2-1)/8}$ gives

$$
l\equiv F(m,v,j)
=2+\frac{m^2+3mv}{2}-m-2v+4\binom j2\pmod8 .
$$

To simplify $F$, treat the entries of $P$ as odd integers in its product and cofactor sum. Replace one entry $x$ by $x+4$, writing $d$ and $u$ for the product and cofactor sum of the other $k-1$ entries. Both are odd, $m=dx$ and $2v=d+ux$. The changes in $m,v$ are $4d,2u$ and $j$ stays fixed. Substitution in $F$ gives an increment $3mu+6dv=3d^2+6dux\bmod8$. Since $d+ux\equiv2\bmod4$, one has $dux\equiv1\bmod4$. The increment is therefore 1. This calculation is polynomial and also holds for intermediate lists of signed integers.

Start each $1\bmod4$ entry at $+1$ and each $3\bmod4$ entry at $-1$. Put $t=k/2-j$ and $b=(-1)^j$. The starting product is $b$ and half the starting cofactor sum is $bt$. Here $t$ is odd because $S(P)\equiv mm'\equiv2\bmod4$. Reaching the actual entries takes $(S(P)-2t)/4$ increments. Therefore

$$
l\equiv \frac{S(P)-2}{4}+3+t-b(1+2t)+2j(j-1)
\equiv \frac{S(P)-2}{4}+2-\frac k2-j\pmod8 .
$$

For even $j$ the last reduction uses $2j^2\equiv0\bmod8$. For odd $j$ it uses $2j^2\equiv2\bmod8$ and $4(1+t)\equiv0\bmod8$. Multiplication by 4 gives the last row. At $P=\{p,q\}$ this recovers the two-odd-prime congruence. [Two-prime case](two-prime-members.md#a-congruence-for-the-two-primes-and-the-partner-cardinality)

## Recovering the deviation after both union square tests

Let a squarefree union with product $R$ pass both square tests $R'\pm2R=\square$. The two square roots give the unique pair of factors through their half-sum and half-difference. Suppose both factors exceed 1 and the even factor is $n=2v$. Write $m$ for the odd factor. Then $R'=m^2+n^2$ and $\gcd(m,n)=1$, so there is an integer $b$ with
$$
m'=n+bm,\qquad n'=m-bn.
$$
The factors form a witness precisely at $b=0$. The bound $|b|<\max(m/n,n/m)$ follows from positivity of the two derivatives. These are Bonfioli’s split discriminant and deviation formulas, with the sign oriented by the odd side. [Bonfioli, “The deviation ladder” and “Split discriminant”](https://github.com/ElVec1o/erdos307/blob/main/paper/erdos307.tex)

The last row of the cardinality table detects **exactly $32\mid b$** for such a pair. In detail, write $k=\omega(m)$, $l=\omega(n)$, and $j=\#\{p\mid m:p\equiv3\bmod4\}$. If $k$ is odd, both $b$ and $S(m)$ are odd, so the congruence fails. For even $k$, $S(m)\equiv mm'\equiv 2+b\bmod4$. Thus its reduction modulo 4 already detects $4\mid b$.

Suppose $b=4a$ and put $v_0=m'/2$. Then $v=v_0-2am$, and $v_0,v$ are odd. The Jacobi computation in the proof of the table still applies because $2v\equiv m'\bmod m$ and $2v'\equiv m\bmod v$. The new value $v'=(m-v)/2-bv$ adds $-b$ modulo 8 to the factor-count calculation. Therefore
$$
l\equiv F(m,v,j)-b\equiv F(m,v_0,j)-3a\pmod8.
$$
The second equality follows by subtracting the two displayed polynomials for $F$ above, using $m^2\equiv1\bmod8$ and $4(m-1)\equiv0\bmod8$. The earlier simplification of $F(m,v_0,j)$ used only the odd entries of $m$ and their cofactor sum. It gives
$$
3b\equiv S(m)-4j-(4l+2k-6)\pmod{32}.
$$
As 3 is a unit, the claimed criterion follows. In particular, if $R'/R\le32+1/32$, the larger of $m/n,n/m$ is at most 32, so the two square tests and this one cardinality congruence suffice to certify a witness. Above this threshold they still determine divisibility of the deviation by 32.

## The 335 progressions

For $P=\{2,a,b,c,x\}$ and a 56-prime partner the second row gives $x\equiv2-a-b-c\bmod8$. For each recorded progression its partner modulus $D$ is odd. If $r$ is the recorded lift modulo $D^2$ and $s$ the required class modulo 8, then $r+D^2((s-r)(D^2)^{-1}\bmod8)$ gives the least class modulo $8D^2$. Each of the 335 records contains this lift and its earlier exclusion. [Complete ledger](../results/size61-progressions.jsonl)

The congruences extend to a single distinguished odd composite entry, or the entry 1, if it is counted once and assigned cofactor derivative 1. The proofs use pairwise coprimality, quadratic reciprocity for odd denominators, and the two cofactor identities. The exact relaxed pairs with distinguished entry 1 in the verifier give positive controls.

## An obstruction with arbitrarily large reciprocal sum

Fix a split with an odd product on $k\equiv10\bmod32$ primes and an even product on $h+1$ primes with $h\equiv0\bmod8$. Suppose every odd prime in the union is $1\bmod32$. The mod-8 conditions above hold, including the mod-8 reduction of the last row. But the full last row would require $k+4h\equiv2\bmod32$, while $k+4h\equiv10\bmod32$. This excludes every assignment of the primes to sides of these sizes.

There are supports of arbitrarily large reciprocal sum of this form on which the selected-prime square tests also pass. Choose $k+h-1$ primes $1\bmod32$ with product $V$. Complete the support with 2 and another prime $z$, choosing $z\equiv1\bmod32$ and $z\equiv (2V/p)^{-1}\bmod p$ for every $p\mid V$. The Chinese remainder theorem and Dirichlet's theorem give primes $z$ above every chosen prime. Each existing odd prime $p$ has union cofactor $2Vz/p\equiv1\bmod p$. At the final prime,
$$
(2V\mid z)=\prod_{p\mid V}(z\mid p)
=\prod_{p\mid V}(2V/p\mid p)=1.
$$
Here $(2\mid z)=(2\mid p)=1$, and the symbols for each pair of old primes multiply to 1 by quadratic reciprocity. At 2, writing $R=2Vz$ gives $R'\equiv1+2(k+h)\equiv5\bmod8$ and $R'\pm2R\equiv1\bmod8$. Thus both expressions are squares locally at every prime of the support. We can take $h=8$ and increase $k$ along its progression. The reciprocals of primes $1\bmod32$ diverge, so even the initial choices can exceed any prescribed mass. This construction excludes the stated cardinality splits. [Dirichlet density of primes in arithmetic progressions, MIT lecture 18](https://ocw.mit.edu/courses/18-785-number-theory-i-fall-2021/mit18_785f21_lec18.pdf)
