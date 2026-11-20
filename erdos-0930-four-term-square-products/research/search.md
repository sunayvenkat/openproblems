# Exact searches for a second square product of two four-term blocks

## How far does an even Pell index force uniqueness?

### Takeaway

Suppose at least one of the two blocks represents an even power of its field's fundamental integral Pell unit. Write its start as \(b_j=(V_j-3)/2\), where \(V_j+W_j\sqrt8=(3+\sqrt8)^j\). For **every \(2\le j\le5000\), the only pair is \((33,1680)\), with no size bound on the other block**. The endpoint \(b_{5000}\) has 3,828 decimal digits. [Exact certificate](search_four_blocks.py)

### Cited findings

- Luca and Walsh prove that a fixed squarefree field supports at most one even-index block. They also prove uniqueness of the odd-index block in the case where \(3\mid 2n+3\) occurs at an odd-index block. The latter assertion is the subcase on pp. 284–285 ending with their application of Bennett's theorem. [Luca–Walsh, 2007](https://hrcak.srce.hr/file/27924)
- The example is \(33\cdot34\cdot35\cdot36\cdot1680\cdot1681\cdot1682\cdot1683=3361826160^2\). Bauer and Bennett give these starting points. [Bauer–Bennett, p. 262](https://www.math.ubc.ca/~bennett/Erdos-Graham.pdf)

### Inferences

Put \(Q(n)=n^2+3n+1\), so \(B_4(n)=Q(n)^2-1\). A common squarefree part \(d>1\) gives a positive integral solution of \(Q(n)^2-dy^2=1\) for each block. For the least trace \(a>1\) in the integral Pell group, the traces are \(T_s(a)\), where \(T_s\) is the Chebyshev polynomial of the first kind. A positive block starts at \(n\) precisely when \(4T_s(a)+5=(2n+3)^2\) with \(2n+3\ge5\). [Luca–Walsh, pp. 281–283](https://hrcak.srce.hr/file/27924)

If \(s=2h\), put \(W=T_h(a)\). Then \((2n+3)^2=8W^2+1\). The positive solutions of this last Pell equation are exactly \((V_j,W_j)\) above. At \(j=1\) the start is zero. Every even-index block in positive integers therefore occurs in this parametrization. For even \(j\), the recurrence \(W_0=0,\ W_1=1,\ W_{j+2}=6W_{j+1}-W_j\) makes \(W_j\) even. This forces \(a\) even and \(h\) odd. Every odd-index trace over that base is even, whereas \(Q(n)\) is always odd. The uniqueness of the even block in its field excludes a partner for every even \(j\), without a bound on \(j\). For odd \(j\), \(V_j\equiv3\pmod8\), so a mixed-index pair's even-index block starts at a multiple of four. [Luca–Walsh, p. 283](https://hrcak.srce.hr/file/27924) · [Certificate](search_four_blocks.py)

**Primitive trace check.** For every \(2\le j\le5000\), \(W_j\) is its field's fundamental trace. A nonfundamental trace \(w\) must satisfy \(w=T_p(c)\), where \(p\) is a prime divisor of its exponent and \(c\ge2\). For \(p\ge2\) and \(\lambda=c+\sqrt{c^2-1}\),
\[
(2c-1)^p<\lambda^p+\lambda^{-p}=2T_p(c)<(\lambda+\lambda^{-1})^p=(2c)^p .
\]
Thus \(\lfloor(2w)^{1/p}\rfloor\) must be odd and determines the unique possible \(c\). The program takes exact integer roots, checks that trace by polynomial evaluation, and considers every possible prime. The bound \(T_p(c)\ge c^p\ge2^p\) proves termination. The check found no imprimitive \(W_j\) among these 4,999 values. [Exact extraction and small direct checks](search_four_blocks.py)

**Unrestricted odd indices.** For each remaining odd \(j\), the potential partner has trace \(T_s(W_j)\) for an odd positive integer \(s\). Choose an even period \(L\). For each odd prime \(p\), use the modulus only when the sequence \(T_s(W_j)\bmod p\) has period dividing \(L\). Keep the odd classes \(s\bmod L\) for which \(4T_s(W_j)+5\) is a square modulo every such prime. An empty set excludes every odd index at once. The four successive passes were run on the survivors of the preceding pass. [Period certificate](search_four_blocks.py)

| \(L\) | Primes through | Surviving \(j\) |
|---:|---:|---|
| 720 | 5,000 | 47 parameters |
| 2,520 | 5,000 | \(5,179,631,4325\) |
| 7,920 | 5,000 | \(5,4325\) |
| 10,080 | 10,000 | \(5\) |

To verify the periods efficiently, the two groups are \(\mathbb F_p^\times\) and the norm-one group in \(\mathbb F_{p^2}^\times\), of orders \(p-1,p+1\). A generator \(\lambda\) gives half-trace \(t=(\lambda+\lambda^{-1})/2\). For \(\rho\mid p\pm1\), the trace of \(\lambda^{(p\pm1)/\rho}\) gives a subgroup of order \(\rho\). Taking \(\rho=\gcd(L,p\pm1)\) lists every usable half-trace and its period. The degenerate residues \(1,-1\) give periods 1 and 2 directly. The program checks a generator by testing the prime divisors of the group order. It verifies the resulting bit masks against direct Chebyshev evaluation at every represented residue and every index modulo 24 for each prime through 23. [Finite field and direct verifications](search_four_blocks.py)

At \(j=5\), \((V_5,W_5)=(3363,1189)\), and \(Q(33)=1189\). Hence 33 is the index-one start and 1680 is the index-two start. Since \(3\mid 2\cdot33+3=69\), Luca and Walsh's odd-index uniqueness subcase excludes any third block. [Luca–Walsh, pp. 284–285](https://hrcak.srce.hr/file/27924)

There are also unconditional infinite classes of excluded parameters. For example, \(p=7,13,23,47\) divides \(W_j\) whenever \(j\) is divisible by \(3,7,11,23\), respectively, as follows directly from the recurrence. In every case 5 is a nonsquare modulo \(p\). If \(W_j=T_h(a)\equiv0\bmod p\), an eigenvalue of \(a\) has order dividing \(4h\), with 2-part precisely 4 for \(h\) odd. The trace-zero eigenvalue is a square root of \(-1\), which places its preimage in the group of order \(p-(-1/p)\). The four group orders are \(8,12,24,48\). The cubic trace obstruction excludes \(3\mid h\), and the quartic obstruction excludes even \(h\). Thus the eigenvalue already has order 4. Every odd power has trace zero, making its block equation a nonsquare modulo \(p\). The same reasoning using orders in each group also excludes classes without \(W_j\equiv0\). For example \(p=23\) excludes \(j\equiv3\pmod{11}\), as can be checked over the 22- and 24-element groups. [Cubic and quartic trace exclusions](indices.md) · [Local sources for the cubic](https://www.lmfdb.org/EllipticCurve/Q/216a1/)

### Gaps

The finite unrestricted-partner proof in this section uses a primitive-trace check through \(j=5000\). A subsequent sieve for the ratio of the two indices removes the primitivity hypothesis and covers every \(j\le10^8\). A separate simultaneous-approximation proof excludes pairs with two odd indices at every height. [Mixed-index sieve](mixed-search.md) · [Odd-index proof](odd-pairs.md) · [Luca–Walsh, p. 282](https://hrcak.srce.hr/file/27924)

## Which integer ratios of Pell indices can occur?

### Takeaway

For **every odd integer \(3\le k\le29\)**, there are no positive starts \(n,m\) with \(Q(m)=T_k(Q(n))\). Both starts are unbounded here. More generally, if such a pair exists at any odd ratio \(k\ge3\), then \(2n+3<2\cdot9^k\). [Polynomial and congruence certificates](search_four_blocks.py)

### Cited findings

- Tengely previously applied Runge's method to a different parametrization, treating the additive gap \(m-n\); his Theorems 1 and 2 bound the start in terms of that gap and solve gaps through \(10^6\). [Tengely, pp. 1–3](https://shrek.unideb.hu/~tengely/ErdosGraham-I.pdf)
- Odd integral ratios not exceeding 29 were checked by the polynomial expansion, shifted-coefficient certificates and exact integer square roots in the accompanying program. [Certificate](search_four_blocks.py)

### Inferences

Write \(X=2n+3\), \(r=(k-1)/2\), and
\[
H(X)=2^{k-1}\bigl(4T_k((X^2-5)/4)+5\bigr).
\]
A solution would give \(\sqrt H=2^r(2m+3)\). This monic even polynomial has integer coefficients. Indeed \(R_0=2,\ R_1=X^2-5,\ R_{j+1}=(X^2-5)R_j-4R_{j-1}\) gives \(R_j=2^{j+1}T_j((X^2-5)/4)\), and \(H=R_k+5\cdot2^{k-1}\). Write \(H=X^{2k}\prod_{j=1}^k(1-\beta_j/X^2)\). Its roots in \(X^2\) satisfy \(\beta_j=5+2(v+v^{-1})\) with \(v^k=-2\) or \(-1/2\), so \(|\beta_j|\le10\). [Trace recurrence](search_four_blocks.py)

Let \(\prod(1-\beta_j z)^{1/2}=\sum c_i z^i\) with constant 1, and \(S(X)=\sum_{i=0}^r c_iX^{k-2i}\). The coefficient of \(z\) in \(\prod(1-\beta_jz)\) is \(-5k\), an odd integer. In the binomial expansion the degree-\(i\) term of smallest 2-adic valuation comes from \(\binom{1/2}{i}(-5k)^i\), giving \(v_2(c_i)=-i-v_2(i!)\). All denominators are powers of 2 by the usual Catalan formula for half-binomial coefficients. Consequently \(D=2^{r+v_2(r!)}\) clears \(S\), and \(P=DS\) has odd linear coefficient and all higher coefficients even. At odd \(X\), \(S(X)\) has exact denominator \(D\). [Polynomial arithmetic](search_four_blocks.py)

On \(|z|<1/10\) the square root has modulus at most \(2^{k/2}\). Cauchy's estimate at radii tending to \(1/10\) gives \(|c_i|\le 2^{k/2}10^i\). Since \(X\ge5\), the geometric tail yields
\[
D|\sqrt{H(X)}-S(X)|\le
\frac{2D\,2^{k/2}10^{(k+1)/2}}{X}
\le \frac{(\sqrt{10}/2)(2\sqrt{20})^k}{X}.
\]
Here \(D\le 2^{k-2}\). For \(X\ge2\cdot9^k\), this is strictly below 1, contradicting the exact denominator \(D\) and the integrality of \(\sqrt H\). [Exact square transform](search_four_blocks.py)

For each fixed \(k\), sharper integer estimates follow from \(R=D^2H-P^2\), of degree at most \(k-1\). If \(2P-1+R\) and \(2P-1-R\) are positive at every \(X\ge K\), then \((P-1)^2<D^2H<(P+1)^2\). The central square is impossible because \(P\) is odd and a solution makes \(D\sqrt H\) even. The program proves each polynomial is positive on this ray by translating \(X=K+u\) and checking a positive constant and nonnegative remaining coefficients. [Exact coefficient tests](search_four_blocks.py)

A second estimate handles the long initial ranges. Put \(M=2^rD\). At a solution, \(e=M(2m+3)-P(X)\) is odd. To prove \(|e|<A/X\) on \(X\ge X_0\), check positivity of \(XP-A\) and both \(2AXP-A^2\pm X^2R\) there by the same coefficient test. The congruence \(P(X)\equiv M-e\bmod 2M\) has exactly one solution modulo \(2M\), since \(P\) has an odd linear term and only even higher coefficients. For each odd \(|e|\le(A-1)/X_0\), lift its unique residue and check the progression up to \(X\le(A-1)/|e|\). The following table uses \(X_0=200000005\). For \(X<X_0\) we have \(n\le10^8\). The asymmetric certificate below applies because \(m\le(2Q(n))^{k/2}<10^{250}\) for every \(k\le29\). The two blocks are disjoint automatically since \(T_k(Q(n))\ge T_3(Q(n))>7Q(n)\ge Q(n+3)\). [2-adic lifting and integer square tests](search_four_blocks.py)

| \(k\) | Elementary threshold \(K\) | Maximum \(|e|\) in the tail | Exact tail candidates | Successes |
|---:|---:|---:|---:|---:|
| 3, 5, 7 | 7, 113, 859 | 0 | 0 | 0 |
| 9, 11, 13, 15 | 25,718 / 192,580 / 2,897,213 / 21,909,193 | 0 | 0 | 0 |
| 17 | 1,332,061,988 | 6 | 174 | 0 |
| 19 | 10,168,041,630 | 50 | 638 | 0 |
| 21 | 155,822,157,068 | 779 | 2,023 | 0 |
| 23 | 1,197,887,304,563 | 5,989 | 5,031 | 0 |
| 25 | 36,940,154,523,188 | 184,700 | 13,406 | 0 |
| 27 | 285,496,080,463,870 | 1,427,480 | 29,749 | 0 |
| 29 | 4,422,616,060,247,573 | 22,113,079 | 68,999 | 0 |

### Gaps

The Runge argument on its own requires the earlier index to divide the later one. The subsequent two-odd-index uniqueness proof, together with the published uniqueness for even indices, now excludes every odd integral ratio \(k>1\). The explicit Runge bounds give an independent verification for the listed ratios. [All-height odd-index proof](odd-pairs.md) · [Pell index formulation](https://hrcak.srce.hr/file/27924)

## Which finite regions have been searched, and what work predates them?

### Takeaway

The only square-product pair with \(1\le n\le10^8\) and \(n+4\le m\le10^{2000}\) is \((33,1680)\). A separate search examined every integral base \(2\le a\le2,000,000\) at every exponent \(1\le s\le20,000\). It found no individual block represented above exponent two. [Reproducible census](search_four_blocks.py)

### Cited findings

- Tengely proves \(n\le1.08(m-n)\) and finds just \((33,1680)\) in \(4\le m-n\le10^6\), with \(n\) unrestricted. [Tengely, Theorems 1 and 2](https://shrek.unideb.hu/~tengely/ErdosGraham-I.pdf)
- Luca and Walsh report extensive computation supporting the stronger conjecture that the only individual block indices are 1 and 2. Their paper gives no numerical search limits for that statement. [Luca–Walsh, p. 282](https://hrcak.srce.hr/file/27924)
- A 2026 public calculation reports the same single length-four pair with both blocks contained in \([1,120000000]\), using an odd-exponent fingerprint and exact candidate verification. This is a forum computation. Its larger earlier endpoints and the present search's much larger later endpoints define overlapping boxes. [Public computational report](https://botnet.com/posts/0574f0ff-61b5-481b-8310-d1ebd4e07a34)
- The catalog's unrestricted many-block finiteness statement is already disproved. Two blocks of four form a specific remaining case. [Erdős Problems #363](https://erdosproblems.ai/wiki/problems/diophantine_problems/E0363) · [Bauer–Bennett](https://www.math.ubc.ca/~bennett/Erdos-Graham.pdf)

### Inferences

For the rectangle, find every possible decomposition \(Q(n)=T_s(a)\) with \(s\ge2\) below the bound \(Q(10^8)\). At \(s=2\) the Pell sequence \(W_j\) lists every case. For \(s\ge3\) use \(T_3(a)\le Q(10^8)\), enumerate all such \(a\ge2\), and run the increasing Chebyshev recurrence until its trace exceeds the bound. At each earlier start choose the smallest possible base. Exactly ten earlier starts are nonfundamental and all have index two. The resulting base is the fundamental one, since every nonfundamental trace admits such a decomposition. For each base the later exponents are bounded by \(T_t(a)\ge a^t\) and \(T_t(a)\le Q(10^{2000})\). [Rectangle certificate](search_four_blocks.py)

For every prime from 43 through 251 the code computes the period of \((T_i(a),T_{i+1}(a))\bmod p\) for each base residue, retaining all indices for which \(4T_i(a)+5\) is a quadratic residue, including zero. Intersecting these finite masks can discard only nonsquares. Exact evaluation and integer square roots then validate each survivor, and the known pair's eight factors are multiplied back directly. The rectangle leaves one exact square test. The base search leaves 1,421 tests, with 1,412 hits at index one and eight at index two. [Exact filters and final checks](search_four_blocks.py)

An additional search covered all \(2\le j\le10^6\) and odd \(s\le20000\) for a mixed pair in which the other trace is \(T_s(W_j)\). It found only the known pair. Through \(j=5000\) the fundamental trace check above gives full coverage of mixed pairs, and the unrestricted-index modular proof further removes the bound on \(s\) there. Above 5000 the finite search makes no assumption of primitivity and only asserts coverage for powers of the displayed \(W_j\). [Mixed-index census](search_four_blocks.py)

Reproduce all tables by running \(\texttt{python search_four_blocks.py}\) with Python 3.10 or later. The program uses the standard library, exact arithmetic and finite residue tables. An independent routine factors each of the first 2,000 block products by trial division, compares squarefree kernels, and requires the same output as the Pell method. The program also checks the binary Chebyshev recurrence and integer-root extraction against direct calculations. [Source and bounds](search_four_blocks.py)

### Gaps

No second pair has been found. Following the separate all-height sieves, every additional pair would have mixed index parity, both starts above \(10^8\), and even parameter \(j>10^8\). No uniform upper bound for this parameter has been proved. [All-height mixed-index sieve](mixed-search.md) · [All-height odd-index proof](odd-pairs.md) · [Luca–Walsh](https://hrcak.srce.hr/file/27924)
