# The 335 size-61 progressions

All 335 progressions left by the [four-prime divisibility test](size61-five-against-56.md) are excluded. A reciprocal-sum bound eliminates 307. The remaining 28 admit no 56-prime partner, even when both the fifth prime and the largest partner prime have no prescribed upper bound. Together with the earlier 805 exclusions, this covers all 1,140 choices of 2 and three odd primes through 73 on the five-prime side.

## The progressions and the partner equation

Let $C$ be the four fixed primes, $d=\prod C$, and $u=d'=\sum_{p\in C}d/p$. Primes have arithmetic derivative 1, and the derivative obeys the product rule. Write $x$ for the fifth prime and $e$ for the product of the 56 primes on the other side. The two witness identities give

$$
e=d+ux,\qquad e'=dx,\qquad ue'=d(e-d).
$$

Eliminating $x$ here uses the same equation as Bado’s largest-prime reduction. In the forward direction the displayed equalities hold for the specified fifth prime regardless of its rank. [Bado, Theorem 3.1](https://www.researchgate.net/publication/413848342_PRIME_RECIPROCAL_SUMS_AND_ARITHMETIC-DERIVATIVE_TWO-CYCLES)

The 17 primes through 73 outside $C$ must divide $e$. Write $D$ for their product. On the surviving cases $\gcd(u,D)=1$, so the 17 conditions $ux\equiv-d\pmod r$ give the single progression $x\equiv-du^{-1}\pmod D$. For example, $C=\{2,3,7,41\}$ gives

$$
x\equiv16953506511302149313488861\pmod{23652543902002917625215635}.
$$

Each record gives the least nonnegative residue, its modulus, the stronger residues modulo $D^2$ and $8D^2$, and the reason for exclusion. The lift to $8D^2$ uses the cardinality of the partner. [All 335 progressions](../results/size61-progressions.jsonl) · [Cardinality lift](cardinality-residues.md#the-335-progressions)

## The 307 reciprocal-sum exclusions

A partner prime must be coprime to $du$. The supports are disjoint, and $e\equiv d\pmod u$ with $\gcd(d,u)=1$. Let $E_0$ be the product of the 56 smallest eligible primes and let $S_0$ be their reciprocal sum. Writing $\sigma(e)=e'/e$, any partner must satisfy

$$
S_0\ \ge\ \sigma(e)=\frac d u\left(1-\frac d e\right)
\ \ge\ L=\frac d u\left(1-\frac d{E_0}\right).
$$

The exact comparison $S_0<L$ holds for 307 cores.

## Exhaustion of the other 28

Let $y$ be the second-largest prime in the partner, and $H_{58}$ the reciprocal sum of the first 58 primes. Removing the two largest partner primes leaves 54 partner primes, disjoint from the four in $C$. Thus $L+u/d\le H_{58}+2/y$. The gap $L+u/d-H_{58}$ is positive in all 28 cases, giving $y\le\lfloor2/(L+u/d-H_{58})\rfloor$. The largest of the 28 bounds is 1,586.

Enumerate partner primes in increasing order. For the product $f$ of the primes already chosen, write $e=fv$ and set $K=df-uf'$, $T=uf$. The exact condition on the remaining product is

$$
Kv-Tv'=d^2.
$$

It requires $K>0$. Appending a prime $p$ replaces $(K,T)$ by $(pK-T,pT)$. Also $\gcd(K,T)=1$, since $f$ is squarefree and its primes are coprime to $du$. Consequently $v\equiv d^2K^{-1}\pmod T$.

The following bounds explain every discarded branch in the [enumerator](../code/size61_progressions.py).

- If $n$ primes remain, taking the $n$ smallest eligible primes still available maximizes the additional reciprocal sum. A branch ends if even that choice leaves the total below $L$.
- More precisely, let $S_j$ be the sum for the next $j$ eligible primes, and let $a=f'/f$. The $j$-th largest remaining prime $z_j$ satisfies $L\le a+S_{n-j}+j/z_j$. When $L>a+S_{n-1}$, all $n$ denominators $L-a-S_{n-j}$ are positive. Multiplying the integer upper bounds $\lfloor j/(L-a-S_{n-j})\rfloor$ gives an upper bound for $v$. A least positive residue for $v$ above that bound rules out every completion.
- With one prime $r$ left, the equation reads $Kr=T+d^2$. This determines $r$ exactly, including values above the table of primes. The enumeration made 2,448,693 such divisions. None produced an integer at least as large as the next eligible prime.

The main enumeration uses exact integers throughout, with a common denominator for reciprocal sums. It records the second-largest bound, the number of branches excluded by the product congruence, and the number of last-prime checks for each of the 28 cores.

## Independent check

A separate implementation reconstructs each progression by combining the 17 local residues one prime at a time. It verifies the exclusions with an independently generated prime table and the weaker bound $e\ge2^{56}$. [Independent verifier](../code/test_size61_progressions.py)

For this check, $x=(e-d)/u>10^9$ follows from $d\le73^4$ and $u\le4\cdot73^3$. The exact inequality $H_{58}+2/1600+10^{-9}<2$ bounds the second-largest partner prime below 1,600. The verifier splits the largest partner prime $r$ into $r\le10000$ and $r>10000$. In the first range it uses $v\le10000\cdot1600^{n-1}$ and $v\equiv-d^2(uf')^{-1}\pmod f$ for $f>1$. In the second range it bounds the last reciprocal by $1/10000$ and solves the terminal equation without an upper limit. Its reciprocal estimates round outward. Both ranges are empty.

Run from the Erdős #307 folder with Python 3.8 or later.

```sh
python code/size61_progressions.py
python -m unittest discover -s code -v
```

To regenerate the saved rows, append `--ledger results/size61-progressions.jsonl` to the first command.

## Completing the five-against-56 split

Write the five primes in increasing order, with $y$ fourth and $x$ fifth. No upper bound on either is assumed. The 56-prime product equals $A(P)\le5x^4$. The product of the first 56 primes exceeds $5(10^9)^4$, so $x>10^9$. Removing $x$ from the union gives

$$
s(P)+1/s(P)\le H_{60}+1/x.
$$

Put $B=1/2+1/3+1/13+1/79+10^{-9}$. Exact rational comparison gives $B<1$ and $H_{60}+10^{-9}<B+1/B$. Since $s+1/s$ decreases up to $s=1$, we must have $s(P)>B$. A five-prime side without 2 has reciprocal sum at most $1/3+1/5+1/7+1/11+1/13<B$. Thus the 1,140 earlier cases cover every possibility with $y\le73$.

For $y>73$, we have $y\ge79$. Unless the first three primes are $\{2,3,t\}$ with $t=5,7,11$, their reciprocal sum is at most $1/2+1/3+1/13$, forcing $s(P)<B$. Only these three triples need to be checked. Write $b=6t$ and $a=b'=5t+6$.

**Fourth prime from 79 through 1,600.** There are 230 choices of $y$ for each $t$. Here $d=by$, $u=ay+b$, and the 18 primes through 73 outside $\{2,3,t\}$ must divide $e$. The necessary divisibility test, the lower bound $L$ on $e'/e$, and the last-prime equation above apply to these cores as well. All three tests allow $x$ to grow without limit.

| Third prime $t$ | Required divisor excludes | Reciprocal sum excludes | Partner equation excludes |
|---:|---:|---:|---:|
| 5 | 124 | 18 | 88 |
| 7 | 143 | 14 | 73 |
| 11 | 151 | 64 | 15 |
| **Total** | **418** | **96** | **176** |

**Fourth prime above 1,600.** Every prime of the partner $Q$ is then at most 1,600. Otherwise, removing one such prime together with $y$ and $x$ bounds the total reciprocal sum by $H_{58}+2/1600+10^{-9}<2$. Enumerate the 56-element subsets of the primes through 1,600 outside $\{2,3,t\}$ for which

$$
\frac{e'}e\ \ge\ \frac{1}{a/b+1/1600+10^{-9}}.
$$

This follows from $e'/e=1/s(P)$. The search discards a prefix if even the smallest available primes cannot reach this bound. For each retained $e$, the original two identities $e=a xy+b(x+y)$ and $e'=bxy$ determine

$$
U=xy=e'/b,\qquad V=x+y=(e-aU)/b.
$$

Both must be positive integers, and $V^2-4U=(x-y)^2$ must be a square.

| Third prime $t$ | Partner sets reaching the bound | Positive integers $U,V$ | Square discriminants among them |
|---:|---:|---:|---:|
| 5 | 10,936 | 3 | 0 |
| 7 | 62,276 | 60 | 0 |
| 11 | 0 | 0 | 0 |
| **Total** | **73,212** | **63** | **0** |

An independent check selects the combined 59-prime support before assigning the triple. For its product $R$ and derivative $R'$, it recovers $e=R/b$ and $e'=(R'-ae)/b$. It rejects every eligible set using the necessary square $(be-ae')^2-4b^3e'=b^4(x-y)^2$. In the finite range of $y$ it independently checks all 690 cores using the two ranges for the final partner prime described above. Run `python code/size61_large_fourth.py` and `python -m unittest discover -s code -v` from the problem folder. [Enumeration](../code/size61_large_fourth.py) · [Independent verifier](../code/test_size61_progressions.py)

**The six-against-55 split also fails.** The product of the side containing 2 is even, so the derivative of the opposite odd product must be even. Each term in that derivative is odd. Therefore the side omitting 2 has even cardinality and, in this split, must be the six-prime side. Its mass is at most $S=1/3+1/5+1/7+1/11+1/13+1/17<1$. The exact comparison $S+1/S>H_{61}$ contradicts the upper bound on the total. Further calculations exclude seven against 54 and eight against 53. The remaining smaller-side sizes are 9 through 30. [Seven-against-54 certificate](size61-seven.md) · [Eight-prime certificate](size61-short-sides.md)

## The unrestricted question

For the same four-prime cores with all 17 original congruences imposed, a continued-fraction test reconstructs partners sharing sufficiently many primes with a reference set. The proof allows arbitrary cardinality and gives an explicit search height for every recorded row. [Reconstruction theorem and case bounds](partner-reconstruction.md)

For general coprime squarefree $d,e>1$, Bado’s target still requires showing that $e'/d$ cannot be prime above every prime divisor of $de$ when $d'e'=d(e-d)$. The [unrestricted calculation](bado-fixed-divisors.md) explains which parts of the search extend to arbitrary cardinality and why fixing finitely many partner divisors still permits prime values of $x$.
