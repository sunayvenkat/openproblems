# Split products at every prime

Let $U$ be a proposed union of distinct primes and $R=\prod U$. Give each prime a sign $\epsilon_q\in\{1,-1\}$ according to its side. At every $p\in U$, a witness must satisfy
$$
\prod_{q\in U,\ q\ne p}q^{\epsilon_q}\equiv1\pmod p. \tag{1}
$$
Indeed the cofactor sum of the side containing $p$ reduces modulo $p$ to the product of that side with $p$ removed. Its equality to the opposite product gives (1). Negative exponents denote inverses of units. The same signs must work at every prime. The quadratic and fourth-power conditions were recorded previously. [Quadratic signs and the coupled rows at 5 and 29](prime-tail-congruences.md#a-single-partition-must-work-at-different-primes)

## All base-prime conditions in one class

Fix the product $D$ of the primes other than the proposed largest prime $x$. Let $d\mid D$ be the product of the base primes on the side of $x$. For every $q\mid D$ let $h_q$ be the unit modulo $D$ equal to 1 modulo $q$ and to $q$ modulo $D/q$. Then **every condition (1) at a prime dividing $D$ holds exactly when**
$$
x\equiv D'\left(\prod_{q\mid d}h_q\right)^{-2}\pmod D.
$$
To verify this at $p\mid D$, the product of all the other base primes is $D/p\equiv D'\bmod p$. Dividing it by the square of the product of the base primes on $x$'s side, with $p$ omitted, gives precisely the required value of $x$. The Chinese remainder theorem gives the equivalence. The additional condition at $x$ itself is $x\mid D/d-d$.

Thus across **all** partitions at most $2^{\omega(D)}$ of the $\varphi(D)$ reduced classes pass the full base-prime conditions. The classes for $d\le D^{1/4}$ are all distinct. Indeed if two cores $d_1<d_2$ collide, then every $p\mid C=D/\operatorname{lcm}(d_1,d_2)$ gives $d_1^2\equiv d_2^2\bmod p$. Hence $C\mid d_2^2-d_1^2$. If both cores are at most $D^{1/4}$, then $C\ge\sqrt D>d_2^2-d_1^2>0$, which is impossible. These statements concern congruences at the base primes. The cofactor identities still have to hold over the integers.

## A cubic-character test on the union

For each $p\in U$ with $p\equiv1\bmod3$, choose either nontrivial cube root $\zeta_p$ of 1 modulo $p$. Define a row $E_{pq}\in\mathbb F_3$ by
$$
q^{(p-1)/3}\equiv\zeta_p^{E_{pq}}\pmod p\quad(q\ne p),\qquad E_{pp}=0.
$$
Equation (1) implies $E\epsilon=0$. Conversely, the assignments passing every cubic-character test on the union are **exactly the vectors in $\ker E$ with no zero coordinate**. Each nonzero element of $\mathbb F_3$ represents one side. Interchanging the choice of $\zeta_p$ negates its row and preserves the kernel. The number of signed assignments passing is
$$
\sum_{S\subseteq U}(-1)^{|U|-|S|}\,3^{\,|S|-\operatorname{rank}(E_S)},
$$
where $E_S$ retains the columns indexed by $S$. This follows by inclusion-exclusion on the zero coordinates. A count of zero rules out every partition.

For example, put $\{2,19,487,1051\}\subseteq U$ and take every other prime of $U$ to be $1\bmod (19\cdot487)$. **No such support can give a witness**, for any number or size of the added primes.

| Row prime $p$ | Cubic character of 2 | Cubic character of 1051 | Cubic character of the other row prime | Consequence |
|---|---:|---:|---:|---|
| 19 | 7 | 11 | 1 | The two signs agree because $7\cdot11\equiv1\bmod19$. |
| 487 | 232 | 232 | 1 | The two signs differ because 232 has order 3. |

Both local product equations are individually soluble even before taking characters. At 19 one has $2\cdot1051\equiv487\bmod19$. At 487 one has $19\cdot1051\equiv2\bmod487$. The signs they require for 2 and 1051 contradict each other.

### The obstruction survives the earlier tests

These supports can have arbitrarily large total reciprocal sum, pass the quadratic tests at every selected prime, and admit a common assignment for every character of power-of-two order in (1). The same assignment can satisfy the earlier modulo-8 and modulo-32 cardinality laws.

Start with the four displayed primes. Choose two more primes $1\bmod32$ and $n$ primes $-1\bmod32$, all $1\bmod(19\cdot487)$, with $n$ a multiple of 32. The reciprocal sum in the latter progression diverges. Give the odd side $Q$ the primes 19 and 487 and a multiple of 32 of these $n$ primes. Put every other base prime on $P$ and append a final prime $z$ to $P$. Both side sizes may be taken arbitrarily large. [Dirichlet density of primes in arithmetic progressions, MIT lecture 18](https://ocw.mit.edu/courses/18-785-number-theory-i-fall-2021/mit18_785f21_lec18.pdf)

Prescribe $z\equiv-1\bmod32$ and $z\equiv1\bmod(19\cdot487)$. At every other old odd prime $w$ prescribe the unique nonzero residue of $z$ that makes (1) hold for this assignment. The Chinese remainder theorem and Dirichlet's theorem supply primes $z$ above the base. At 19 and 487 the only power-of-two character condition is quadratic, since both primes are $3\bmod4$. Their cofactors are squares by the two displayed individual solutions.

Write $2C$ for the old base product and let $h=n+3$ count its odd primes $3\bmod4$. At every $w\mid C$, the prescribed value satisfies $(z\mid w)=(2C/w\mid w)$ in Legendre notation. Quadratic reciprocity therefore gives
$$
(2C\mid z)=(2\mid z)(2\mid C)(-1)^{h+\binom h2}=1.
$$
Indeed $z\equiv7\bmod8$, $C\equiv7\bmod8$, and $h\equiv3\bmod4$. This settles the only power-of-two condition at $z$ as well. The full odd part $Cz$ is $1\bmod8$ and the sum of its primes is $6\bmod8$, so $R'\pm2R\equiv1\bmod8$. The odd side has $k\equiv2\bmod32$ primes and weighted sum $19+487-8\equiv18\bmod32$. The other side has $l=n+7-k\equiv5\bmod32$, giving $4l+2k-6\equiv18\bmod32$ as required. The odd entries on the even side sum to $4\bmod8$, also the required value. [Cardinality formulas](cardinality-residues.md)

For a finite check at $n=0$, use $Q=\{19,487\}$ and $P=\{2,1051,4441441,10363361,267396326909778446860703\}$. The verifier proves the primality of the last entry by certifying that 5 has multiplicative order $z-1$, then checks every power-of-two condition directly. The unbounded-mass statement uses the progression construction above.

## Which cubic systems can occur

**Every finite matrix $E$ over $\mathbb F_3$ can be realized**, up to additional zero columns, by cubic-character tests on rational primes. Choose one row prime $p_i\equiv1\bmod3$ per row such that distinct row primes are cubes modulo each other. These exist inductively. Choose the next prime splitting completely in the splitting field generated by the $(3\prod p_i)$-th roots of unity and the cube roots of the previous row primes. It is 1 modulo each previous row prime and each previous prime has a cube root modulo it. The identity case of Chebotarev’s theorem supplies infinitely many choices. [Chebotarev density theorem, MIT lecture 28](https://math.mit.edu/classes/18.785/2021fa/LectureNotes28.pdf)

For each column choose a distinct prime $q_j\equiv2\bmod3$. Prescribe its residue at each $p_i$ to have cubic character $\zeta_{p_i}^{E_{ij}}$. Each value occurs, and the Chinese remainder theorem and Dirichlet's theorem give such primes. Now the row-prime columns are zero and the $q_j$ introduce no additional cubic rows. Further primes $2\bmod3$ and $1\bmod\prod p_i$ add only zero columns. Their reciprocal sum can exceed any given bound.

Two consequences illustrate what the simultaneous tests decide.

- **There is no fixed bound on how many rows can be needed to detect a contradiction.** For a cycle of $r\ge3$ variables impose $\epsilon_i=\epsilon_{i+1}$ on $r-1$ edges and $\epsilon_r=-\epsilon_1$ on the last. Every proper subsystem admits nonzero signs. The complete system does not. The construction realizes each cycle with arbitrarily large reciprocal mass.
- **An arbitrary list of requirements that exactly one of three variables be positive can occur.** Add a common anchor column, choose its sign positive by swapping sides, and give each row coefficient 1 on its three columns and the anchor. Four signs sum to zero in $\mathbb F_3$ exactly when two are positive. Satisfying all the rows is therefore equivalent to satisfying the given list of requirements.

This character test supplies whole families excluded at every size. For sets that pass it, the original integer identities remain the criterion for a witness. [Exact arithmetic checks](../code/prime_tail_congruences.py)
