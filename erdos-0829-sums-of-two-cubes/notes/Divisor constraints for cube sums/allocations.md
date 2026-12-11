# Common prime allocations across distinct occupied denominators

## What survives when the denominators and all local depths vary?

### Takeaway

There is an unconditional common-divisor estimate for an entire fiber. It applies to the full representation count, and hence to any selection of one witness from each occupied denominator. It retains both relative orientations. The price of changing denominators is the explicit additive term \((15/16)\log(q_iq_j/\gcd(q_i,q_j)^2)\).

### Cited Findings

- At a single primitive integer the original project proved that almost every pair of prime-allocation words has common determinant factor greater than \(N^{1/24-\epsilon}\). Its local inequality treated probability measures of mass one at every prime level. [Earlier determinant-density theorem](../Eisenstein%20product%20ideals%20and%20common%20determinant%20factors.md)
- The project also identified the two determinant gcds for variable primitive inputs as Gram expressions of the neutral and signed active levels, and compressed the active coordinates to control short ratios of the sums. [Variable-input Gram identities, equations (4)–(7)](../Separation%20of%20the%20coordinate%20sums.md)
- A separate bound for simultaneous denominator depths uses the rank of the witnesses and the number of primes in the multiplier. The mixed determinant estimate below requires neither parameter to be small. [Simultaneous depths](../../research_notes/Occupied%20denominators%20in%20Estimate%20B/Counting%20simultaneous%20denominator%20depths.md)
- The extremal step used here is the Kővári–Sós–Turán count of common neighborhoods. [MIT notes, Theorem 1.4.2](https://ocw.mit.edu/courses/18-225-graph-theory-and-additive-combinatorics-fall-2023/mit18_225_f23_lec02-05.pdf#page=12)

### Inferences

Factor \(n=dm^3\), with \(d>0\) cube-free. Represent each distinct unordered positive pair by its primitive coordinates \((a_i,b_i)\), where \(a_i^3+b_i^3=N_i=dq_i^3,\ q_i\mid m\). Distinct pairs at \(n\) give distinct primitive rays even when the \(q_i\) repeat. Orient these rays in any way. For each pair put
\[
 g_{ij}=\gcd(q_i,q_j),\quad C_{ij}=\gcd(N_i,N_j)=d g_{ij}^3,\quad
 D_{ij}=\log(q_iq_j/g_{ij}^2),\quad
 H_i=\log N_i,\quad h_{ij}=(H_i+H_j)/2.
\]
Define \(G^+_{ij}=\gcd(C_{ij},|a_i b_j-b_i a_j|)\) and \(G^-_{ij}=\gcd(C_{ij},|a_i a_j-b_i b_j|)\). For every \(0<\eta<1/24\), all but \(O_\eta(M^{2-1/k})\) unordered pairs of the \(M\) rays satisfy **both** inequalities
\[
              \log G^\pm_{ij}+\tfrac{15}{16}D_{ij}>\eta h_{ij}.          \tag{1}
\]
One may take any positive integer \(k>2(1+8\eta/5)/(1-24\eta)\). Thus \(k=3\) works for \(0<\eta<5/376\). The weak bound \(k>4/(1-24\eta)\) suffices without comparing heights. These estimates are uniform in \(d,m\), the rank, the exponents and the choice of witnesses.

To prove (1), at each prime-power level \(p^a\mid n\) of weight \(\log p\), a word is present if \(p^a\mid N_i\). A present word is labeled by the cubic root of unity \(-a_i/b_i\bmod p^a\), with at most three possible labels also at 2 and 3. The total weight present is \(H_i\). The weight of common present levels is \(\log C_{ij}\), the symmetric-difference weight is \(3D_{ij}\), and the weight of common levels with matching labels is \(\log G^+_{ij}\). Swapping coordinates replaces each root by its inverse and gives \(G^-_{ij}\). Distinct unordered positive rays have both determinants nonzero, of absolute value strictly below \((N_i N_j)^{1/3}\).

The necessary local inequality extends the three-letter calculation to subprobability measures. For nonnegative triples \(u,v\) with masses \(p,q\in[0,1]\),
\[
 \|u\|^2+\|v\|^2+4u\cdot v+\tfrac54(p+q-2pq)
                         \ \ge\ \tfrac34(p+q).                         \tag{2}
\]
The coefficient \(5/4\) for the mismatch of presence is best possible with the other coefficients fixed. To verify (2), assume \(p\ge q\), rescale \(u,v\) to masses \(1,r=q/p\), and write \(F=\|u\|^2+\|v\|^2+4u\cdot v\) in this normalized calculation. It suffices to prove \(F\ge 2r-1/2\) at \(p=1\), since the general right side for \(F\) after division by \(p^2\) is \((5/2)r-(1+r)/(2p)\). The zero case is immediate.

Fix \(u+v\); \(F\) is concave as the difference \(u-v\) varies. A minimizing vertex has at most one coordinate where both vectors are positive, since two such coordinates permit a movement in both directions. For \(r<1/4\) the desired inequality is trivial. For \(r\ge1/4\) we show the stronger \(F\ge1/2+r^2\). When the supports are disjoint, one side is a singleton and this follows from \(1+r^2/2\ge1/2+r^2\). If there is a shared coordinate of masses \(s,t\) and one exclusive coordinate on each side, then \(F=1+r^2+2(s+t)^2-2(s+t)+2(1-r)t\ge1/2+r^2\). If the mass-one side is a singleton, its value is at least \(1+t^2+(r-t)^2/2+4t\ge1+r^2/2\). If the mass-\(r\) side is a singleton, it is at least \(r^2+1/2+(4r-1)s+3s^2/2\). These cases exhaust three coordinates. Finally \(1/2+r^2\ge2r-1/2\). To see sharpness in (2), take \(u=(1/2,1/2,0)\), \(v=(0,0,r)\), \(r\uparrow1\). Any admissible replacement coefficient for \(5/4\) is at least \(r+1/4\). This proves optimality for this inequality, without claiming that the limiting distributions occur in an actual fiber.

Let \(A,B\) be two sets of respective sizes \(k,l\ge2\). Use the empirical three-letter subprobability measures among their members at each level. The within-\(A\) average match weight with replacement is at most \((2/3+1/(3k))\bar H_A\): equal indices contribute \(H_i\) and unequal indices have match weight below \((H_i+H_{i'})/3\). The statement for \(B\) is the same. Multiplying (2) by the level weights and summing therefore gives
\[
 \underset{A,B}{\operatorname{avg}}
       \bigl(\log G^\pm_{ij}+\tfrac{15}{16}D_{ij}\bigr)
 \ \ge\ \left(\tfrac{1}{48}-\tfrac{1}{12k}\right)\bar H_A+
        \left(\tfrac{1}{48}-\tfrac{1}{12l}\right)\bar H_B.             \tag{3}
\]
For the minus sign swap all words in \(B\); this preserves its within-set bound.

For each sign, form the graph on unordered rays with edges the failing pairs in (1). In a \(K_{k,l}\) every cross edge has \(D_{ij}\le(16\eta/15)h_{ij}\) and \(|H_i-H_j|\le3D_{ij}\), so \(\bar H_B/\bar H_A\ge(1-8\eta/5)/(1+8\eta/5)\). Subtract \(\eta(\bar H_A+\bar H_B)/2\) from (3). The result is strictly positive for \(k>2(1+8\eta/5)/(1-24\eta)\) and \(l\) sufficiently large depending only on \(\eta,k\). The graph is \(K_{k,l}\)-free. The star count bounds each sign's edges by \(O_{\eta,k}(M^{2-1/k})\); take the union. The dimension-free intermediate inequality (3) can also be applied directly on subsets.

For every individual pair, one of the orientations satisfies the larger threshold
\[
 \log\max(G^+_{ij},G^-_{ij})+\tfrac34D_{ij}
 \ge h_{ij}/6-(\log4)/3.
\]
Indeed put \(s_i=a_i+b_i,\ t_i=\gcd(C_{ij},s_i),\ t_j=\gcd(C_{ij},s_j)\). The earlier Gram expressions give the convention-free identity \(G^+_{ij}G^-_{ij}=C_{ij}\gcd(t_i,t_j)^3/(t_it_j)\). At each common level both neutral roots give two matches, a neutral and an active root give zero, and two active roots give one match in the two orientations. At three there is still only one inverse pair of nonneutral roots. Thus the product is at least \(C_{ij}/(s_i s_j)\); use \(s_i\le(4N_i)^{1/3}\) and \(\log C_{ij}=h_{ij}-(3/2)D_{ij}\). For the three positive pairs \((167,436),(228,423),(255,414)\) of \(87{,}539{,}319=3{,}242{,}197\cdot3^3\), their reduced denominators are \(3,1,1\); the three \((G^+,G^-)\) are \((223,1),(7,31),(1,67)\), respectively, in lexicographic pair-index order. Direct integer arithmetic checks the product identity and \(B_{ij}\mid n^{16}\) in all three comparisons.

### Gaps

If the reduced ratio \(q_i/q_j\) has large height, the second term of (1) can supply the whole inequality. Thus (1) forces a large actual determinant factor for almost every pair in a family with \(D_{ij}=o(h_{ij})\), but does not make that assertion for arbitrary denominator spectra.

## Which computable integer connects this estimate to a pointwise count?

### Takeaway

A bounded number of values of an explicit pair integer suffices for a fixed logarithmic-power bound on the full fiber. The integer uses all prime-depth changes along with the common determinant.

### Cited Findings

- The original primitive result uses a polynomial rank bound when the pairs with large common factors assume a bounded number of gcd values. [Primitive finite-value criterion, equation (5)](../Eisenstein%20product%20ideals%20and%20common%20determinant%20factors.md)

### Inferences

For one fixed orientation define
\[
 B_{ij}=
 \left(\frac{q_iq_j}{g_{ij}^2}\right)^9
 \left(\frac{C_{ij}}{G^+_{ij}}\right)^{16}.
\]
It is a positive divisor of \(n^{16}\) prime by prime. Indeed at a prime it has exponent \(3|e_i-e_j|+16(\min(e_i,e_j)-e_G)\le16\max(e_i,e_j)\), where \(e_i=v_p(N_i)\), \(e_G=v_p(G^+_{ij})\). One has \(B_{ii}=1\). Distinct rays give \(B_{ij}>1\): equality would force \(q_i=q_j\) and \(G^+_{ij}=N_i\), impossible by the archimedean determinant bound. As \(h_{ij}=\log C_{ij}+(3/2)D_{ij}\),
\[
 \tfrac1{16}\log B_{ij}
       =h_{ij}-\bigl(\log G^+_{ij}+\tfrac{15}{16}D_{ij}\bigr).
\]
Let \(t\) be the number of different \(B_{ij}>1\) with \(\log B_{ij}<16(1-\eta)h_{ij}\) among unequal rays. With \(k\) as in (1), and \(\Omega(n)=\sum_{p^a\Vert n}a\),
\[
                 M\ll_\eta\binom{3\Omega(n)+1+t}{t}^{\,k}.            \tag{4}
\]
Indeed the graph of failing pairs for the plus sign has an independent set of size \(\gg_\eta M^{1/k}\), by the random-order lower bound \(\sum_v(1+\deg v)^{-1}\) and Cauchy–Schwarz. For a fixed \(i\), \(\log B_{ij}/16 = (3/16)(H_i+H_j)+(5/8)\log C_{ij}-\log G^+_{ij}\) is an affine linear function of \(H_j\) and the three label indicators at every prime-power level for \(j\). The presence indicator is the sum of its three label indicators. On the independent set, the product of these affine forms shifted by \((\log b)/16\) for the \(t\) good values \(b\) vanishes off its own diagonal and is nonzero on its diagonal. The resulting polynomials are linearly independent in degree at most \(t\) on \(3\Omega(n)+1\) variables. This proves (4). Thus bounded \(t\) suffices without any restriction on the number of denominators or rank. The all-primitive specialization recovers the earlier type of criterion.

### Gaps

The trivial inclusion \(B_{ij}\mid n^{16}\) leaves as many as \(\tau(n^{16})\) possible values. The finite-value criterion and the density theorem give no uniform bound on their variation.

## Can the agreement thresholds alone rule out a large fiber?

### Takeaway

Even the primitive, constant-depth special case has exponentially large artificial allocation sets satisfying the agreement estimates and the exact two-factor distinctness condition. The mixed theorem supplies constraints on genuine integral lifts, and a general bound still needs more information about those lifts.

### Cited Findings

- The primitive determinant paper constructs large abstract ternary codes with pairwise agreement between \(1/6\) and \(1/2\), and unique coordinatewise unordered pair sums, by independent random words and a union bound. [Explicit model in the last paragraph](../Eisenstein%20product%20ideals%20and%20common%20determinant%20factors.md)
- Coherently oriented genuine primitive Eisenstein factors have unique nontrivial ideal quotients across all primitive rays. [Eisenstein quotient reconstruction](../Prime%20switches%20between%20two%20occupied%20divisor%20masks.md)

### Inferences

The exact Eisenstein quotient property and (1) are compatible with exponentially large constant-depth abstract codes. In the model each local alphabet has three letters; a fixed pair has independent matches of mean \(1/3\) per coordinate. A Chernoff bound and a union bound permit \(\exp(c h)\) words whose ordinary and inverse-label matches all lie in \((h/6,h/2)\), with \(c>0\) small and \(h\) the length. For four distinct words, equality of two coordinatewise unordered pair sums has probability \((5/27)^h\), so the same size is compatible with the Sidon condition. This tests only those two arguments and makes no realizability claim for integer lifts.

### Gaps

No bound on the full number of actual cube-sum representations follows from this model. The unconditional pointwise estimate asked in [Erdős problem 829](https://www.erdosproblems.com/829) remains beyond (1)–(4).
