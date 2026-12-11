# When congruences rule out every largest prime for a fixed base

Put $D=de$, $A=D'$, and $B_\pm=A\pm2D$. If $x=e'/d$ is a witness prime, the two members are $m=dx$ and $n=e$. The two squares on the right follow from $(Dx)'=D+Ax=m^2+n^2$:

$$
D+B_+x=(m+n)^2,\qquad D+B_-x=(m-n)^2.
$$

For arbitrary squarefree $D>1$, there is a modulus that excludes **every unit value of $x$** from these two square tests if and only if at least one of the following holds:

1. $A$ is even.
2. Some odd prime $\ell\mid B_+B_-$ has $(D\mid\ell)=-1$.
3. For $\ell=3$ or $5$, one has $\ell\mid A$ and $(D\mid\ell)=1$.

The first case excludes odd $x$. The second excludes every integer $x$, even a multiple of $\ell$. The third forces $\ell\mid x$, which excludes any prime $x>5$. These give exclusions with no upper bound on the proposed largest prime. When none holds, for **each fixed modulus** there are infinitely many primes $x$ passing the two square tests modulo it. The actual integer equations also impose a size bound on $x$ for each $D$.

Bonfioli gives the inert-prime obstruction in item 2 and proves local completeness for the 59-prime bases in his level-60 search. Those bases all contain 3 and 5. The calculation here allows an arbitrary base, requires a unit tail, and includes higher prime powers. [Bonfioli, Propositions “The tail kill” and “Local completeness of the reciprocity sieve”](https://github.com/ElVec1o/erdos307/blob/main/paper/erdos307.tex)

## Odd primes

Squarefreeness gives $\gcd(D,A)=1$. If $\ell\mid D$, both expressions reduce to $Ax$, which can be made a nonzero square by a unit $x$. If $\ell\mid B_+B_-$, exactly one slope vanishes. Its constant $D$ decides item 2. If $D$ is a square unit modulo $\ell$, the other linear expression can be made a square at a nonzero $x$, since it takes all values and there are at least two squares including zero.

In the remaining case both slopes and $D$ are units. Write $\chi$ for the Legendre symbol modulo $\ell$ (zero at zero). Let $N_\ell$ count **nonzero** residues $x$ making both expressions squares, with zero allowed as a square. Then

$$
4N_\ell=\ell+2-\chi(B_+B_-)+\chi(B_+)+\chi(-B_-)-4\,{\bf1}_{\chi(D)=1}.
$$

Indeed, the indicator of a square is $(1+\chi(y)+{\bf1}_{y=0})/2$. The linear character sums vanish. The product of the two characters sums to $-\chi(B_+B_-)$ because the roots are distinct: after removing the leading coefficient this is the sum of $\chi(t(t-h))$ with $h\ne0$, and $t\mapsto 1-h/t$ on nonzero $t$ ranges over every residue except 1. At a zero of the first or second expression the other value is $4D^2/B_+$ or $-4D^2/B_-$, respectively. Subtracting the contribution of $x=0$ gives the formula.

Thus $4N_\ell\ge\ell-5$ and there is a unit solution for every $\ell\ge7$ in this case. At $\ell=3$ the nonzero slopes force $A=0\bmod3$, and no unit works exactly when $D$ is a square. At $\ell=5$ the count can vanish only when $D$ is square and both slopes are nonsquares. The nonsquares are 2 and 3 and the slopes differ by $4D$, so this occurs precisely at $A=0\bmod5$ with $D$ square.

If both values are nonzero squares, either root lifts to every higher power by Hensel's lemma. If one value vanishes, its slope is a unit and we can set $x=-D/B_\pm$ in the $\ell$-adic integers. The other expression is then a square unit and lifts as well. Hence higher odd prime powers introduce no further obstruction.

## The prime 2 and simultaneous congruences

If $A$ is even, $D$ is odd. For odd $x$ the two expressions are odd and differ by $4\bmod8$, whereas odd squares equal $1\bmod8$. If $A$ is odd, the polynomial $X^2-AX+D^2-D$ has the simple root $1\bmod2$. Its odd $2$-adic lift $x$ satisfies $D+Ax=x^2+D^2$, so the two values are $(x+D)^2$ and $(x-D)^2$.

When all the conditions pass, combine one unit solution at each prime power dividing a given modulus by the Chinese remainder theorem. Dirichlet's theorem gives infinitely many primes in the resulting reduced residue class. Both quantifiers matter: the residue class may change with the modulus. [Direct checks of the residue counts and prime-power cases](../code/prime_tail_congruences.py)

## An unbounded family excluded at 5

Take any $k\equiv25\bmod120$ primes $p\equiv1\bmod120$ with product $D$. Then $D\equiv1\bmod5$ and $A\equiv k\equiv0\bmod5$. Item 3 excludes every prime $x>\max_{p\mid D}p$, for every such choice of the factors. These bases can have reciprocal mass above 2, since the sum of reciprocals of primes $1\bmod120$ diverges. After crossing 2, enough further eligible primes can always be appended to give the required count.

The selected-prime quadratic tests still admit infinitely many prime tails on each such base. Prescribe $x\equiv1\bmod24$ and $x\equiv(D/p)^{-1}\bmod p$ at every base prime, and take $x$ above the base by Dirichlet's theorem. Then $Dx/p\equiv1\bmod p$. At $x$, quadratic reciprocity gives $(D\mid x)=\prod_{p\mid D}(x\mid p)=1$, because every unordered pair of old primes contributes $+1$ to the product of the two reciprocal symbols. Also $(Dx)'\equiv2\bmod8$ and $(Dx)'\equiv2\bmod3$. Modulo 5 the two required squares would be $1+2x$ and $1-2x$. For each of the four unit residues at least one is a nonsquare. Thus the whole base is excluded, including every tail outside that particular progression.

## A single partition must work at different primes

Let $R$ be the full union product. At any prime $p\mid R$, the equations require $R/p$ to be the square of the **opposite member** modulo $p$. Assign a bit $b_q$ to each prime, indicating its side. At $p\equiv1\bmod4$ raise the equality to $(p-1)/4$. Write $L_{pq}=1$ for a quadratic nonresidue $q\bmod p$, with zero diagonal. If the usual local square test passes, the row sum of $L$ is even. Thus

$$
(-1)^{\sum_q L_{pq}b_q}
=(-1)^{\sum_q L_{pq}(b_q+b_p)}
= (R/p)^{(p-1)/4}\pmod p.
$$

All the rows must admit the same bits. For a fixed base $D$ and variable last prime $x$ put $b_x=0$ by labeling its side. Suppose $s$ primes of $D$ are $1\bmod4$ and the corresponding $s$ rows restricted to the columns of $D$ have binary rank $r$. Among reduced residues modulo $D$ satisfying the base-prime quadratic tests, exactly a fraction $2^{r-s}$ admits a solution to these binary equations. At each of the $s$ primes the quadratic sign of $x$ is already fixed, and within that coset the two fourth-power signs occur equally often. CRT makes these choices independent. There are $2^r$ compatible sign vectors. In particular, if $D$ has an odd number of prime factors all $1\bmod4$, the matrix is symmetric by reciprocity and has zero diagonal. Its rank is even, so at least half of the classes fail.

For an explicit exclusion take $\{5,29,37,b\}$, with either $b=2$ or $b=17$, and add any primes $1\bmod145$. At 5 and 29 the only nonsquare columns are $37$ and $b$. The fourth-power signs are respectively $+1$ and $-1$: $29\cdot37b\equiv1\bmod5$ and $(5\cdot37b)^7\equiv-1\bmod29$. The first row puts $37$ and $b$ on the same side and the second puts them on opposite sides. This excludes every partition at every size in both families.

Even with all the individual square tests imposed, these families can have arbitrarily large reciprocal mass. For example, take $b=17$ and append primes $1\bmod(8\cdot5\cdot17\cdot29\cdot37)$ until the desired mass is exceeded, choosing their count $1\bmod8$. Let $D$ be the product so far. Append a prime $x>\max_{p\mid D}p$ with $x\equiv1\bmod(8\cdot145)$ and $x\equiv(D/p)^{-1}\bmod p$ at all base primes except 5 and 29. CRT and Dirichlet give such primes. At 5 and 29 the cofactors are squares, and at every other base prime the cofactor is 1. At $x$, the same reciprocity product as above is $+1$. The union has count $6\bmod8$, product $5\bmod8$, and derivative $2\bmod8$, as required for an odd witness. Yet the incompatible rows at 5 and 29 exclude it. [Direct check of both rows and both choices of $b$](../code/prime_tail_congruences.py)
