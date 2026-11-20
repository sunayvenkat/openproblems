# Equal prime factors in disjoint blocks of three and four integers

The products $34\cdot35\cdot36$ and $48\cdot49\cdot50\cdot51$ have exactly the same five prime divisors $2,3,5,7,17$. They are the first pair in an infinite family that disproves a conjecture of Erdős from 1976 and Conjecture 11 of Lebowitz-Lockard from 2025. The modern Erdős problem #931 imposes a further condition on which block comes first. It remains open. [Erdős, 1976, p. 29](https://users.renyi.hu/~p_erdos/1976-39.pdf#page=5) · [Lebowitz-Lockard, §4](https://arxiv.org/html/2507.09899v1#S4) · [Erdős Problems status](https://erdosproblems.ai/wiki/problems/diophantine_problems/E0931)

## Which finiteness assertions does the construction settle?

Write $P_k(n)=\prod_{i=1}^k(n+i)$ and $\operatorname{rad}(a)=\prod_{p\mid a}p$, the product over distinct prime divisors. On page 29 of his 1976 paper, Erdős conjectured that $P_{k_1}(n_1)$ and $P_{k_2}(n_2)$ could have equal radicals only finitely often when $\min(k_1,k_2)\ge3$ and $n_2\ge n_1+k_1$. He also suggested that equality might imply $n_2>2(n_1+k_1)$. His printed display (10) permits the shorter block to come first. [Erdős, display (10) and the following paragraph](https://users.renyi.hu/~p_erdos/1976-39.pdf#page=5)

The catalog asks whether, for each fixed $k_1\ge k_2\ge3$, there are finitely many pairs $(n_1,n_2)$ with $n_2\ge n_1+k_1$ and equal radicals. Thus it requires the earlier block to be at least as long as the later one. In 1980 Erdős also proposed finiteness for two blocks of the same fixed length $k>2$, using least common multiples, which have the same prime divisors as the products. Both questions remain open. [Conjectures.io statement](https://conjectures.io/problems/erdos931-erdos-931) · [Status and historical references](https://erdosproblems.ai/wiki/problems/diophantine_problems/E0931) · [Erdős, 1980, pp. 391–392](https://users.renyi.hu/~p_erdos/1980-11.pdf)

Lebowitz-Lockard’s Conjecture 11 predicts finiteness for fixed lengths $k,\ell>1$ other than $(2,2)$, with starting values $m<n$. When a two-term block is allowed, the earlier triple $v-1,v,v+1$ and the later pair $v^2-1,v^2$ already give a counterexample for every integer $v\ge3$. Their products differ by a factor of $v$. The Pell construction gives infinitely many pairs with both lengths at least three, as required by Erdős in 1976. [Lebowitz-Lockard, Conjecture 11](https://arxiv.org/html/2507.09899v1#S4)

## The Pell construction

For four consecutive integers centered at $U/2$, the inner pair has product $(U^2-1)/4$ and the outer pair has product $(U^2-9)/4$. The difference is two. The two numbers $2v^2$ and $2(v-1)(v+1)$ also differ by two, and together they contain exactly the primes in the three-term block centered at $v$. Equating the inner product with $2v^2$ gives the Pell equation $U^2-8v^2=1$ and automatically matches the outer product as well.

**Theorem.** For every $j\ge3$, write $(3+\sqrt8)^j=U_j+v_j\sqrt8$. Put $v=v_j$ and $U=U_j$. The earlier block $[v-1,v+1]$ and the later block $[(U-3)/2,(U+3)/2]$ are disjoint integer intervals whose products have the same radical. In Erdős’s notation their positions satisfy

$$\frac{n_2}{n_1+k_1}=\frac{U-5}{2(v+1)}<2,\qquad \lim_{j\to\infty}\frac{n_2}{n_1+k_1}=\sqrt2.$$

**Proof.** Multiplication by $3+\sqrt8$ sends $(U,v)$ to $(3U+8v,U+3v)$. Starting at $(1,0)$ gives positive, strictly increasing $U_j,v_j$ for $j\ge1$, with every $U_j$ odd. Taking norms gives $U^2-8v^2=1$. Since $v\ge v_3=35$, we have $U>\sqrt8\,v>2v+5$, so the later block starts beyond $v+1$.

Pair the two outer terms of the four-term block and the two inner terms. Its product is

$$\frac{(U^2-9)(U^2-1)}{16}=4v^2(v^2-1)=4v\,(v-1)v(v+1).$$

The multiplier $4v$ contributes only primes already in the earlier block. Every prime dividing $v$ occurs there, and one of three consecutive integers is even. This proves the radical equality. The choices $n_1=v-2$, $k_1=3$, $n_2=(U-5)/2$, $k_2=4$ give the stated ratio. From $U^2=8v^2+1$ we have $U<3v$ and $U/v\to\sqrt8$. The separation inequality therefore fails for infinitely many distinct pairs, even if one allows finitely many exceptions. $\square$

| $j$ | $(U_j,v_j)$ | Earlier block | Later block | Later product / earlier product |
|---:|---:|---:|---:|---:|
| 3 | $(99,35)$ | $34,35,36$ | $48,49,50,51$ | $140$ |
| 4 | $(577,204)$ | $203,204,205$ | $287,288,289,290$ | $816$ |
| 5 | $(3363,1189)$ | $1188,1189,1190$ | $1680,1681,1682,1683$ | $4756$ |

The construction also gives a lower bound for Lebowitz-Lockard’s counting function $F_{3,4}(X)$, which counts pairs whose later starting value is at most $X$. Put $\eta=3+\sqrt8$. Taking conjugates gives $U_j=(\eta^j+\eta^{-j})/2$, so the later block starts at $\eta^j/4+O(1)$. Consequently this family alone contributes $(\log X)/(\log\eta)+O(1)$ distinct pairs as $X\to\infty$. [Definition of $F_{k,\ell}$](https://arxiv.org/html/2507.09899v1#S4)

## Can the four-term block be trimmed to three?

At $j=3$, dropping $48$ preserves all five primes. For every $j\ge4$, **each endpoint has a prime divisor greater than three**. Such a prime divides no other term of the block, so dropping either endpoint loses it.

To see this, the recurrence above gives $v_h\equiv h\pmod2$. Advancing by two steps multiplies $U_h+v_h\sqrt8$ by $17+6\sqrt8$, so $(U_{h+2},v_{h+2})\equiv-(U_h,v_h)\pmod3$. Thus $U_h$ is coprime to $6$ for even $h$, and $v_h$ is coprime to $6$ for odd $h$.

For $j=2m\ge4$, the endpoints are $U_m^2-2$ and $U_m^2+1$, since $U_{2m}=2U_m^2-1$. Neither is divisible by three. The first is odd and greater than one. The second is $2\pmod8$ and greater than two. For $j=2m+1\ge5$, multiplication of the powers with exponents $m+1$ and $\pm m$ gives $(U_j-3)/2=8v_mv_{m+1}$ and $(U_j+3)/2=U_mU_{m+1}$. Among $m,m+1$, the odd index $h\ge3$ contributes $v_h>1$ coprime to $6$ to the first product, and the even index $h\ge2$ contributes $U_h>1$ coprime to $6$ to the second. This proves the endpoint claim. The historical priority of the Pell family has not been established.

## Results for the catalog's length order

For any fixed lengths $k,\ell\ge2$ and every $\varepsilon>0$, the number of equal-radical pairs with starts $1\le x<y\le X$ is $O_{k,\ell,\varepsilon}(X^{2/3+\varepsilon})$. This gives the power saving sought in the discussion at the end of the 2025 preprint. The estimate counts all admissible pairs in the catalog's order, including those on any exceptional curves. [Counting proof](Erdos%20931%20-%20counting%20pairs%20with%20equal%20radicals.md) · [Lebowitz-Lockard, §4](https://arxiv.org/html/2507.09899v1#S4)

For fixed $k_1\ge k_2\ge3$, every fixed affine conic and every fixed polynomial graph contains only finitely many catalog pairs. Assuming Vojta's conjecture with multiplicity truncated at one, all but finitely many such pairs lie on finitely many algebraic curves. A higher-degree rational curve can still survive this reduction, and the global finiteness question remains open. [Geometric proof](Erdos%20931%20-%20polynomial%20graphs%20and%20conics.md)
