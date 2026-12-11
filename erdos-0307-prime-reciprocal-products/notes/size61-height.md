# A height bound for every size-61 partition

The later certificate lowers the union product bound to $10^{275}$. The square-spacing proof below supplies the tail equations and the independent $10^{307}$ bound. [Stronger bound for the two largest primes](two-tail-height.md)

If a witness uses 61 primes in total, the product $R$ of all its primes satisfies $R<10^{307}$. Each of its two members is consequently smaller than $4\cdot10^{153}$. Bonfioli's two-tail formulas and mass bounds gave $R<10^{567}$. The improvement uses the denominator of a reciprocal sum and the spacing of squares. [Bonfioli, “An explicit height at the first open level”](https://github.com/ElVec1o/erdos307/blob/main/paper/erdos307.tex) · [Exact certificate](../code/size61_height.py)

## Removing the two largest primes

Write $H_i$ for the sum of the first $i$ prime reciprocals, with $H_0=0$. Use $\sigma(n)=n'/n$ for a squarefree product and $\sigma(1)=0$. If the members are $m,n$, then $\sigma(m)=n/m$, $\sigma(n)=m/n$ and $2<\sigma(m)+\sigma(n)\le H_{61}$. Since $H_{61}<10/9+9/10$, each member's mass is below $10/9$.

Let $D$ be the product of the 59 smallest primes of the support, and $A=D'$. The $i$-th prime $p_i$ in increasing order satisfies $2<H_{i-1}+(62-i)/p_i$. Multiplying the resulting 59 integer upper bounds gives $D<10^{135}$. If the second-largest prime $y$ is at most $T=10^9$, put $N=Dy$. Removing the largest prime $x$ from its member gives products $d,e$ with $de=N$ and $e=d+d'x$. Here $d>1$ because a one-prime member has derivative 1. Thus $x<N$ and $R<N^2<10^{288}$.

If both largest primes exceed $T$, then $A/D>2-2/T$. The largest prime of $D$ is at most $\lfloor(2-2/T-H_{58})^{-1}\rfloor=793$. Enumerating the 59-element subsets of the primes through 793 with mass at least $2-2/T$ gives 49,961 bases. Every one has $A>2D$ and $2D^2<10^{307}$. The enumeration drops a prefix only when even its smallest possible remaining primes miss the threshold. When both largest primes belong to the same member, the other member $b$ divides $D$ and $R=bb'=b^2\sigma(b)<2D^2$.

## When the largest primes belong to different members

Write $D=ab$, ordering the base products so $a\le b$. Let $x,y$ be the primes appended to $a,b$, respectively. Put $s=a'/a$, $t=b'/b$, $S=A/D=s+t$ and $K=D-a'b'$. The full masses multiply to 1, so $K>0$. Solving $a+a'x=by$ and $b+b'y=ax$ gives

$$
Kx=ab'+b^2,\qquad Ky=ba'+a^2.
$$

It follows that $Kax=D(b+at)$ and $Kby=D(a+bs)$. Since $s,t<10/9$ and $a\le b$, both expressions are at most $(19/9)Db$. In particular

$$
aK\sqrt R\le (19/9)D^2 .
$$

Put $G=A^2-4D^2>0$ and $\delta=\sqrt G/D$. The roots of $z^2-Sz+1$ are $r_\pm=(A\pm\sqrt G)/(2D)$, separated by $\delta$. At $s$ the polynomial takes the positive value $K/D$. Thus $s$ is outside the interval between the roots and its distance to the nearer root $r$ is at most $K/(D\delta)$. Replace the two roots by the rationals

$$
u_\pm=\frac{2A\pm\lfloor2\sqrt G\rfloor}{4D}.
$$

The rounding error is less than $1/(4D)$. The fraction $a'/a$ is reduced by squarefreeness. Legendre's theorem says that a reduced fraction within $1/(2a^2)$ of $u_\pm$ is a continued-fraction convergent. Enumerate both lists of convergents through denominator $\sqrt D$. A proposed denominator $a>1$ must divide $D$ and its numerator must be the cofactor sum of $a$. Across the 49,961 bases, 1,741 convergent entries give actual splits. None yields two integers $x,y>T$ in the tail equations. [Legendre’s theorem, formal statement](https://leanprover-community.github.io/mathlib4_docs/Mathlib/NumberTheory/DiophantineApproximation/Basic.html)

For any other split, the triangle inequality and $a^2\le D$ give

$$
\frac1{2a^2}\le |s-u_\pm|
   \le \frac K{D\delta}+\frac1{4D},
\qquad a^2K\ge D\delta/4,
$$

where the sign is that of the nearer root. Divide the squared bound on $aK\sqrt R$ by this lower bound for $a^2K$. Since $4(19/9)^2<18$, a witness with $R\ge L=10^{307}$ must satisfy

$$
1\le K\le B=\left\lfloor\frac{18D^4}{L\sqrt G}\right\rfloor,
\qquad G+4DK=(a'b-ab')^2 .
$$

## Checking the full interval of defects

The following integer calculation decides whether $G+4DK$ is a square anywhere in the interval. Set $s_0=\lfloor\sqrt G\rfloor$ and $E=G-s_0^2$. If the square root is $s_0+j$, then $2s_0j=E+4DK-j^2$ and $0\le j\le W=\lfloor(E+4DB)/(2s_0)\rfloor$.

Take a positive rational $h/b_0$ approximating $2D/s_0$ and put $c=2Db_0-s_0h$. The integer $v=b_0 j-hK$ satisfies

$$
b_0(E-W^2)+\min(0,2cB)\le 2s_0v\le b_0E+\max(0,2cB).
$$

For each integer $v$ in this interval, substituting $b_0j=hK+v$ gives the necessary square

$$
J=c^2+h^2E-4hDv=\left(\frac{h^2K+hv-b_0c}{b_0}\right)^2.
$$

An integer that is a rational square is an integer square. If $J$ is square, the only possible defects are $(b_0(c\pm\sqrt J)-hv)/h^2$. The choice of approximation affects only the length of the interval. The verifier takes the last convergent with denominator at most $\max(1,\lfloor\sqrt{2s_0B}\rfloor/\max(1,W))$, rounding the bound down.

Over all bases this checks 1,962,047 integers $v$ and returns no admissible $K$. Small instances with square hits are cross-checked against direct enumeration. This proves $R<10^{307}$ in the remaining case. The bound on each member follows from $m^2,n^2<(10/9)R$.

A separate implementation generated the prime pool by Eratosthenes' sieve, rounded reciprocal upper bounds up in units of $2^{-76}$, and checked its final sets with exact fractions. It recovered the same 49,961 bases and 1,741 convergent splits using root approximations with denominator $6D$. For the square test it enlarged $B$ to $\lceil18D^4/(L\lfloor\sqrt G\rfloor)\rceil$ and expanded at the other endpoint. With $s_1=\lfloor\sqrt{G+4DB}\rfloor+1$, $E_1=s_1^2-G-4DB$, $u=B-K$ and $w=s_1-\sqrt{G+4DK}$, the identity is $2s_1w=E_1+4Du+w^2$. The corresponding 4,488,706 integer lines again yielded zero defects in $1\le K\le B$.

Run the certificate from the problem folder with Python 3.8 or later.

~~~~sh
python code/size61_height.py
~~~~

## A lower bound at every size

An exhaustive check at sizes 61 and 62 raises the lower bound below to $10^{61}$ for both members. [All-size proof and exact counts](member-height.md)

Both members of any witness exceed $1.096\cdot10^{59}$. At size 61 the ordered support dominates the list $U_0$ consisting of the first 59 primes, 307 and 487, by the bounds on the two largest primes. Write $c=1.0915$. The reciprocal mass of $U_0$ is less than $c+1/c$, so $\max(m/n,n/m)<c$. Exact multiplication gives $\prod U_0>c(1.096\cdot10^{59})^2$. [Bounds on the two largest primes](largest-prime.md)

For $k\ge62$ the square of the smaller member exceeds $R/(\sigma(m)+\sigma(n))\ge\Pi_k/H_k$, where $\Pi_k$ is the product of the first $k$ primes. The ratio $\Pi_k/H_k$ increases for $k\ge62$ and $\Pi_{62}/H_{62}>10^{120}$. Thus both members exceed $10^{60}$ at those sizes. Sizes through 60 were excluded by Bonfioli. [Bonfioli, “Level 60 is empty”](https://github.com/ElVec1o/erdos307/blob/main/paper/erdos307.tex)
