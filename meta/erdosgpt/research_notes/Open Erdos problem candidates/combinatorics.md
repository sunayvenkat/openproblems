# Equal gcds and sunflower growth

## Which assertion does the catalog ask for?

### Takeaway

Fix an integer $r\ge3$. Write $f_r(N)$ for the largest size of a set of integers in $[1,N]$ containing no $r$ distinct members with all pairwise greatest common divisors equal. The published challenge asks whether $\log f_r(N)=O_r(\log N/\log\log N)$. The answer below is conditional on the ordinary fixed-$r$ sunflower conjecture. The exact equivalence and extended-real limit below are unconditional. [Conjectures.io challenge](https://conjectures.io/problems/erdos535-erdos-535) · [Erdős Problems status and sources](https://erdosproblems.ai/wiki/problems/integer_sequences/E0535)

### Cited Findings

- Erdős predicted the arithmetic limit in display (8). His original $f_r$ is the first size forcing an equal-gcd tuple, one more than the modern extremal function. He described the implication from the sunflower conjecture to his upper bound in (7), and used a fixed finite family on disjoint prime blocks in a lower bound. [Erdős, 1964, pp. 644–646](https://combinatorica.hu/~p_erdos/1964-10.pdf)
- Abbott proved the general reverse amplification, with an arbitrary fixed uniform family on disjoint prime blocks, in display (7), pp. 159–160. It already implies the lower bound for the normalized liminf stated here. The 1970 Abbott–Hanson paper's first page gives its main theorems as upper bounds for fixed and growing petal count. [Abbott, 1966](https://doi.org/10.4153/CMB-1966-019-1) · [Abbott and Hanson, 1970, public first-page preview](https://academic.oup.com/blms/article-abstract/2/3/324/349003)
- Sunder, Kumrawat and Cheri give the arithmetic identity $S(a)\cap S(b)=S(\gcd(a,b))$ for the set $S(a)$ of prime-power divisibility layers. Their unconditional upper bound uses the sunflower estimate of Bell, Chueluecha and Warnke and has an additional $\log\log\log N$ factor in its exponent. Bloom credits the underlying argument to Erdős. [Authors' account and curator's comments](https://www.erdosproblems.com/forum/thread/535) · [Bell, Chueluecha and Warnke](https://par.nsf.gov/servlets/purl/10224759)
- The independent tracker records an unaccepted claim by Junichiro Fukuyama for the ordinary exponential sunflower conjecture. The official arXiv chronology lists v1 on December 27, 2022, v2 on April 27, 2026 and v3 on June 22, 2026. It lists no later revision. Bucić, He and Lee's October 2026 result is a different theorem with a bound in terms of the total ground-set size. [Problem 20 standing](https://erdosproblems.ai/problems/20) · [Fukuyama's submission history](https://arxiv.org/abs/2212.13609) · [Bucić, He and Lee](https://arxiv.org/abs/2610.26686)

### Inferences

Abbott's arbitrary-family embedding gives the lower estimate for the *sharp asymptotic constants*. A cutoff just below $\log N$ gives the matching upper estimate. The following proof supplies both directions.

### Gaps

The research did not verify the manuscript claiming the sunflower conjecture. Its standing is material because finiteness of the constant below is exactly the catalog claim.

## What extremal quantity gives the exact limit?

### Takeaway

Let $M_r(w)$ denote the largest number of distinct $w$-element sets in a family without an $r$-sunflower. The ground set is arbitrary. Use natural logarithms and define $\Lambda_r=\sup_{w\ge1}w^{-1}\log M_r(w)$, allowing $+\infty$. Then

$$\lim_{N\to\infty}\frac{\log f_r(N)\log\log N}{\log N}=\Lambda_r.$$

### Cited Findings

- The ordinary sunflower lemma ensures $M_r(w)$ is finite for each $w$. The disjoint-support product for uniform sunflower-free families is standard. [Erdős and Rado](https://doi.org/10.1112/jlms/s1-35.1.85) · [Axante et al., §2.4](https://arxiv.org/html/2609.06175v1)

### Inferences

**Lower bound, following Abbott (1966), display (7).** Fix $w\ge1$ and any sunflower-free $w$-uniform family $\mathcal F$ on $m$ points. Take $t$ disjoint copies of its ground set. Assign to their $mt$ labels the first $mt$ distinct primes. For each tuple $(F_1,\ldots,F_t)\in\mathcal F^t$, multiply the $wt$ primes that its component sets select. Unique prime factorization distinguishes all $|\mathcal F|^t$ products. Each is at most $p_{mt}^{wt}$, where $p_j$ is the $j$th prime. [Abbott](https://doi.org/10.4153/CMB-1966-019-1)

If $r$ distinct products have all pairwise gcds equal, then in every block the $r$ chosen sets have all pairwise intersections equal. If two of the chosen sets agree, that intersection is the entire repeated set. It is contained in every other set, so equal cardinality makes every set in the block identical. If no two agree, the block contains an $r$-sunflower, impossible. Thus all blocks are constant across the $r$ tuples. Their products would coincide, a contradiction.

Put $L=\log N$, fix $0<\delta<1$, and take $t=\lfloor(1-\delta)L/(w\log L)\rfloor$. For fixed $w,m$, the prime number theorem yields $\log p_{mt}/\log L\to1$. Hence $wt\log p_{mt}\le L$ for every sufficiently large $N$. Consequently

$$\liminf_{N\to\infty}\frac{\log f_r(N)\log L}{L}\ge (1-\delta)\frac{\log |\mathcal F|}{w}.$$

Let $\delta\downarrow0$, maximize over $\mathcal F$, and take the supremum over fixed $w$. If $\Lambda_r=+\infty$, this already proves that the normalized logarithm tends to $+\infty$ along all $N$.

**Upper bound when $\Lambda_r<\infty$.** Put $y=L/(\log L)^3$ and factor $a=uv$, separating prime divisors at $y$. The smooth part $u$ uses primes at most $y$. Each exponent belongs to $[0,L/\log 2]$, so the logarithm of the total number of smooth parts is at most

$$y\log(1+L/\log 2)=O(L/(\log L)^2)=o(L/\log L).$$

For fixed $u$ let $v$ run over rough parts in an admissible family. Distinct $v$'s are distinct integers. Encode $v$ as $S(v)=\{(p,j):1\le j\le v_p(v)\}$. Equal pairwise intersections would give equal gcds of the $v$'s and, after multiplying by $u$, equal gcds of the corresponding elements $a$. The family of encodings is therefore sunflower-free. Each size satisfies

$$|S(v)|=\Omega(v)\le W:=\lfloor L/\log y\rfloor=(1+o(1))L/\log L.$$

In the size-$w$ layer there are at most $M_r(w)\le e^{w\Lambda_r}$ encodings. Size zero contributes at most one. All the layers together have size at most $(W+1)e^{W\Lambda_r}$. Multiplication by the smooth-part count, followed by logarithms, yields

$$\limsup_{N\to\infty}\frac{\log f_r(N)\log L}{L}\le\Lambda_r.$$

This proves the identity for finite $\Lambda_r$ and completes both cases. The sunflower constants themselves also converge, since the same uniform product proves $M_r(w+v)\ge M_r(w)M_r(v)$ and Fekete's lemma applies.

A small arithmetic check used the six edges of two disjoint triangles as a width-two family. Its two-fold product on the first twelve primes gave 36 distinct integers with largest value 164021. Checking all 7140 triples found zero with equal pairwise gcds. Separately, on all 82160 triples of distinct integers in $[1,80]$, the cumulative-label test agreed with direct gcd comparison on every triple (29564 successes). The exact-exponent augmentation in the last section likewise agreed with the direct gcd and coprime-quotient test (26120 successes).

### Gaps

This identifies an extended-real limit. It leaves the finiteness of that limit open. If “exists” in Erdős's display (8) means an ordinary real limit, finiteness is a necessary additional step.

## What can be concluded about the original problem and priority?

### Takeaway

For each fixed $r$, the catalog upper bound holds if and only if the exponential Erdős–Rado sunflower conjecture holds for $r$ petals. Squarefree integers alone already witness the reverse implication, since the tensor construction is squarefree. The squarefree and unrestricted versions have identical extended-real asymptotic constants.

### Cited Findings

- In 1964 Erdős wrote down the sunflower growth limit and predicted the arithmetic limit separately. In 1973 he reported Abbott's concern over deriving the arithmetic assertion from the ordinary sunflower conjecture. The modern prime-power encoding establishes the forward implication. [Erdős 1964, displays (3), (7), (8)](https://combinatorica.hu/~p_erdos/1964-10.pdf) · [Erdős 1973, §4](https://users.renyi.hu/~p_erdos/1973-21.pdf) · [Modern discussion](https://www.erdosproblems.com/forum/thread/535)
- Abbott, Hanson and Sauer's sunflower construction gives $\sup_w M_3(w)^{1/w}\ge\sqrt{10}$. The arithmetic limit formula consequently gives a lower coefficient at least $(\log 10)/2$ for the three-integer problem. [Abbott, Hanson and Sauer](https://doi.org/10.1016/0097-3165(72)90103-3) · [Axante et al., discussion after Corollary 3.6](https://arxiv.org/html/2609.06175v1)

### Inferences

The equivalence implies that any unconditional affirmative solution of #535 for $r=3$ would settle the three-petal sunflower conjecture. Conversely, an arbitrarily large lower coefficient from sunflower-free families would disprove #535. An upper bound along any unbounded sequence of $N$ with one fixed coefficient already implies the bound for all sufficiently large $N$, allowing any fixed larger coefficient.

**Search for a larger three-petal coefficient.** Write $C=\sqrt{10}$. On $\mathbb Z_5\cup\{\infty\}$ take the ten triples $A_i=\{i,i+1,\infty\}$, $D_i=\{i,i+1,i+3\}$, with $i$ counted modulo five. They meet pairwise. Two $A_i$ contain $\infty$ and two $D_i$ are triples on five points. The complement of an $A_i$ consists of three consecutive finite points, while every $D_j$ contains only one consecutive pair. Each pair of points lies in exactly two triples. The pair $\{i,\infty\}$ lies in $A_i,A_{i-1}$, the pair $\{i,i+1\}$ in $A_i,D_i$, and the pair $\{i,i+2\}$ in $D_{i+2},D_{i-1}$. An empty sunflower core is excluded by intersection, a two-point core by this pair count, and a one-point core would require six distinct petal points among the five remaining points. Thus no three triples form a sunflower. A separate enumeration verified the same assertion on all 120 triples of faces. [Abbott, Hanson and Sauer](https://doi.org/10.1016/0097-3165(72)90103-3) · [Naslund's explicit construction](https://mathoverflow.net/questions/163689/what-is-the-best-lower-bound-for-3-sunflowers/420288)

Each time a face is selected, substitute an independently selected member of a fixed intersecting, sunflower-free family for each of its points, using disjoint underlying label sets for distinct points. A sunflower among the resulting sets would project to a sunflower of distinct outer supports, or project to three identical supports. In the latter case its three inner choices at each point must agree, provided both outer and inner families are antichains. Intersectingness ensures that any point selected by two of the supports remains visible in their expanded intersection. The construction also preserves the antichain and intersection properties. Starting with the ten faces and iterating $j-1$ further times gives rank $3^j$ and size $10^{(3^j-1)/2}$, proving $B_3\ge C$.

For an intersecting sunflower-free antichain $H$ of minimum set size two, write $P(z)=\sum_{S\in H}z^{|S|}$. Substitution iterates this polynomial. If $P(1/C)>1/C$, there is some $0<z<1/C$ with $P(z)>z$. The iterates diverge there because $P(t)/t$ is strictly increasing for $t>0$. If $B_3\le C$, the weight at $z$ of every iterated family would be bounded by $\sum_{w\ge0}(Cz)^w$, a contradiction. This yields a sufficient finite criterion for improvement. A search from the ten-face family or its substitution at just one of the six points tested more than 115 million local proposals on ground sets of sizes 7, 8, 9, 10, 11, 13, 15 and 18. The best examples had $P(1/C)=1/C$. The mixed-rank equality example has five triples and fifty five-sets. This experiment gives no upper bound for the optimum. The recent 54-set construction in uniform rank four has $54^{1/4}<C$. The three-petal bound of Naslund and Sawin applies to an upper estimate with the size of the entire ground set as parameter. [Axante et al., §3.3](https://arxiv.org/html/2609.06175v1) · [Naslund and Sawin](https://arxiv.org/abs/1606.09575)

**Coprime quotients in the 1973 formulation.** There is also an elementary reduction of Erdős's auxiliary conjecture (4.3) to the ordinary sunflower conjecture. Suppose $a$ has exactly $w$ prime factors counted with multiplicity. In addition to the cumulative labels $(p,j)$ for $1\le j\le v_p(a)$, give $a$ one separately tagged exact-exponent label for each $p\mid a$, containing $p$ and $v_p(a)$. These encodings have size at most $2w$. A sunflower forces any prime appearing in at least two members to appear in all, since all pairs have the same membership in the label $(p,1)$. For such a prime let $e$ be the smallest exponent. At most one member has an exponent exceeding $e$, since two such members share $(p,e+1)$ which a pair including a minimum-exponent member lacks. At least $r-1\ge2$ members thus share the exact-exponent label for $e$. All pairs have the same intersection, so every member has that exact-exponent label. It follows that each prime has equal exponents on all members or occurs in just one. The common gcd $d$ is therefore coprime to each quotient $a_i/d$. Applying an ordinary exponential sunflower bound after grouping the encodings by their sizes gives at most $(2w+1)e^{2w\Lambda_r}$ integers in a family avoiding this configuration. Conversely, represent any $w$-uniform sunflower-free family by squarefree products of $w$ label primes. This shows that the stronger-looking auxiliary conjecture is also equivalent for each fixed $r$. [Erdős, 1973, display (4.3)](https://users.renyi.hu/~p_erdos/1973-21.pdf)

**The exact rate of the auxiliary conjecture.** Write $B=\exp(\Lambda_r)$ and let $G_r(k)$ be the maximum size of an equal-$\Omega$ family as in (4.3) with common value $\Omega=k$ and with no such tuple having coprime quotients. This is finite for each $k$ by the marked encoding and the ordinary finite sunflower lemma. Then

$$\lim_{k\to\infty}G_r(k)^{1/k}=1+B.$$

For the lower bound fix $1\le a\le k$. Realize any maximum $a$-uniform ordinary sunflower-free family by prime supports. Above each support put all assignments of $a$ positive exponents summing to $k$. This gives $M_r(a)\binom{k-1}{a-1}$ integers. In a forbidden tuple the supports have equal pairwise intersections. If all $r$ supports were distinct, the original family would have a sunflower. If any two coincide, equal support sizes make every support the same. Coprimality of each quotient with the common gcd then forces all its exponents to equal those of the gcd, contradicting distinctness. Thus each of the stated lower bounds holds. For finite $b$ strictly below $B$, Fekete's lemma gives $M_r(a)\ge b^a$ for every sufficiently large $a$. The binomial sum $\sum_{a=1}^k b^a\binom{k-1}{a-1}=b(1+b)^{k-1}$ has only polynomial total contribution from bounded $a$, so the maximum of the retained summands has $k$th-root liminf at least $1+b$. Taking $b\uparrow B$ proves the lower estimate, including $B=+\infty$.

For finite $B$, give each prime an independent positive exponent $E_p$, distributed by $\Pr(E_p=e)=B/(B+1)^e$ for $e\ge1$. The geometric series sums to one. Keep an integer if every prime in its support has its assigned exponent. A member of a fixed family with total exponent sum $k$ and support size $a$ survives with probability $B^a/(B+1)^k$. For fixed assignments, different surviving members have different supports and any ordinary sunflower among surviving supports of size $a$ would lift to a forbidden tuple with coprime quotients. Therefore at most $M_r(a)\le B^a$ members of support size $a$ survive. By expectation the original family contains at most $(B+1)^k$ such members for each $a$. Summing over $a\le k$ yields $G_r(k)\le k(B+1)^k$. This establishes the claimed formula. Its derivation here uses only finite sunflower bounds and does not require deciding whether $B$ is finite.

Writing $G_r(k,a)$ for families in the fixed support-size layer gives an explicit finite comparison as well. For $1\le a<k$, set $q=a/k$ and take $\Pr(E_p=e)=q(1-q)^{e-1}$. Every integer in that layer survives with probability $q^a(1-q)^{k-a}$. The probability of exactly $a$ successes in $k$ trials of bias $q$ is maximal among the $k+1$ possible counts, hence is at least $1/(k+1)$. It follows that

$$M_r(a)\binom{k-1}{a-1}\ \le\ G_r(k,a)\ \le\ (k+1)\binom{k}{a}M_r(a).$$

For $a=k$ all members are squarefree and $G_r(k,k)=M_r(k)$. Thus the support-plus-compositions construction gives the correct exponential rate even after the support density has been prescribed.

For the same coprime-quotients requirement on integers bounded by $N$, denote the extremal size by $F_r^*(N)$. Then, in the extended reals,

$$\lim_{N\to\infty}\frac{\log F_r^*(N)\log\log N}{\log N}=\log(1+B).$$

For finite $B$, freeze the small-prime part $u$ as in the ordinary bound. A forbidden tuple among the rough factors lifts because their quotients are coprime to $u$. The rough part has $\Omega\le W$, so for each $u$ there are at most $1+\sum_{k=1}^W k(B+1)^k\le (W+1)^2(B+1)^W$ possible rough factors. This gives the required limsup. For the lower bound, represent any fixed strong-free family of integers with $\Omega=k$ on disjoint blocks of primes and take its $t$-fold product. In each block an equal-gcd tuple with coprime quotients would have $r$ distinct components or have two identical components. The first case violates strong-freeness. In the second, every component is a multiple of the repeated component and has the same $\Omega$, so all components are identical. The product therefore remains strong-free, and its largest member is at most $p_{mt}^{kt}$ when the seed uses $m$ primes. Applying the same choice of $t$ gives a normalized liminf at least $(\log G_r(k))/k$ for every $k$. The equal-$\Omega$ limit gives $\log(1+B)$, also covering $B=+\infty$.

### Gaps

A search of the original 1964 paper, Abbott's 1966 paper, the 1973 survey, the modern tracker, the April 2026 authors' discussion, and indexed literature did not establish priority for either exact formula. Abbott's 1966 paper already proves the full lower transfer. The first page of the primary 1970 paper by Abbott and Hanson specifies its main theorem, and the other two pages were unavailable. The coefficient $\log\sqrt{10}$ follows by combining published results and cannot support a new-record claim. [Abbott and Hanson, publisher's preview](https://academic.oup.com/blms/article-abstract/2/3/324/349003)
