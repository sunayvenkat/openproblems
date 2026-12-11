# Second division on an independent line of cube representations

Fix a positive cube-free integer \(d\) and independent points \(P,Q\) on \(F_d:x^3+y^3=d\) over \(\mathbb Q\), using \([1:-1:0]\) as origin. Let \(n=dm^3\) and \(H=\log(2n)\). Take any subset \(I\) of indices for which \(T_j=P+jQ=(A_j/W_j,B_j/W_j)\) is positive and written in coprime common terms with \(W_j>0\) dividing \(m\). Put \(M=|I|\), \(K=\max(2,\max_{j\in I}|j|)\), \(h_j=\log W_j\), and \(t_j=(A_j+B_j)/W_j\). Write \(s_j=mt_j\) for the sum of the corresponding two integer coordinates. Implied constants may depend on \(d,P,Q\). For the empty list the assertions are immediate.

## What can a single shell certify?

### Takeaway

There is one split separating prime \(p\asymp H/\log H\), for \(H\) sufficiently large, such that on **every** shell \(J\le |j|<2J\) the valuation columns have rank at least the number of its selected marks minus \(O(1)\). The same prime certifies the stronger whole-line tensor estimate below.

### Cited Findings

- For positive points, \(h_j=\widehat h(\phi T_j)-(\log d)/3+O(1)=g j^2+O(|j|+1)\) with \(g>0\), where \(\phi(x,y)=(-xy,x^3)\) maps to \(E'_d:y^2-dy=x^3\). For **every** finite set \(B\) of indices the denominator excess obeys
  \[
  \mathcal D(B)=\sum_{j\in B}h_j-\log\operatorname{lcm}_{j\in B}W_j
  \ll (1+\operatorname{diam}B)^2 .
  \]
  In particular \(K\ll\sqrt H+1\). [Height identity and proof of (4)](../Heights%20above%20the%20local%20order%20cutoffs.md)
- If \(v_s\) is the low elliptic point modulo \(p\) and \(a_{s,q}=3^{-1}v_q(4n)-v_q(s)\), the rank \(r_2\) of the columns \(v_s\otimes(1,a_s)\) satisfies \(\log_p[\Gamma_2:\Gamma_1]\le2(M-r_2)\). For independent columns the marked lattice stops at \(\Gamma_1\) at every later layer. Here and below the lattice uses precisely the indicated marks. [Second-layer criterion and its proof](<../../reports/Ranks in one cube class.md>)
- At the point \(P+jQ\), the sum of weights of its levels of local image order at most \(D\) is \(O_{d,P,Q}(|j|+(D^2+|j|D)/(\log |j|)^{1/100})\) when \(\sqrt{|j|}\le D\le |j|^{3/2}\). [Multiplication-table estimate (2), with proof](../Multiplication%20tables%20and%20a%20single%20denominator%20test.md)

### Inferences

Write \(e_{qj}=v_q(t_j)\), \(w_{qj}=v_q(W_j)\). At \(q\nmid6d\), \(a_{s_j,q}=-e_{qj}\) and
\[
 e_{qj}\in\{-w_{qj},2w_{qj}\}.
\]
Indeed \(A_j^3+B_j^3=dW_j^3\). If \(q\mid W_j\), both numerators are units, and \(q\) cannot divide both \(A_j+B_j\) and \(A_j^2-A_jB_j+B_j^2\). Thus \(v_q(A_j+B_j)\) is zero or \(3w_{qj}\). For \(q\nmid W_j\) neither the numerator sum nor denominator of \(t_j\) is divisible by \(q\). All used good primes divide \(m\).

In one shell assign each prime to a mark with maximum \(w_{qj}\). The sum of logarithmic weights \(w_{qj}\log q\) unassigned to \(j\) across the columns is exactly \(\mathcal D\) of the shell, hence \(O(J^2)\). Except for \(O(1)\) columns every mark retains at least \(3h_j/4\). Drop those exceptions and the at most \(\omega(6d)\) owners of bad primes. For each remaining \(i\), combine its assigned good rows \(e_{qj}\) with real coefficients \(\operatorname{sgn}(e_{qi})\log q\). The resulting square matrix has diagonal at least \(3h_j/4\) in column \(j\), and off-diagonal absolute column sum at most \(2(h_j/4)\). It has full rank by strict diagonal dominance. Bounded small indices, where \(h_j\) may vanish, contribute \(O(1)\) exclusions.

This supplies an integer minor of the good rows for all retained columns. Choose such minors for the enlarged dyadic shells \(2^a\le |j|<2^{a+2}\), with the same proof and constants. They cover every shell in the statement, and each index is used at most twice. Independence passes to every subset of retained columns.

**Every mark in a sufficiently high window.** If rows from primes dividing \(6d\) are included, the multiplication-table estimate eliminates every omission in \(X\le |j|\le X(\log X)^{1/400}\) for sufficiently large \(X\). In this window every shared prime-power level has local order dividing a nonzero difference of two indices, hence at most \(2X(\log X)^{1/400}\). Estimate (2) at each mark bounds the weight of all its shared levels by \(o(h_j)\), uniformly in the window. With one maximum-depth owner per prime, all weight unassigned to a mark belongs to such levels. At an arbitrary \(q\ne3\) with \(w_{qj}>0\), \(e_{qj}\) is \(-w_{qj}\) or \(2w_{qj}+v_q(d)\), by the coprimality of the two factors at \(q\). At \(q=3\) with \(w_{qj}>0\), the units \(A_j,B_j\) are opposite modulo 3, so \(v_3(A_j^2-A_jB_j+B_j^2)=1\) and \(e_{3j}=2w_{3j}+v_3(d)-1\ge w_{3j}\). At \(w_{qj}=0\) one has \(0\le e_{qj}\le v_q(d)\) by \(A_j+B_j\mid dW_j^3\). Consequently each column has diagonal \(\ge h_j-o(h_j)\) and off-diagonal sum \(\le 2o(h_j)+O_d(1)\), where the fixed additive error sums over the finitely many bad primes. The integer rows \(e_{qj}\) can all be extracted from \((1,a_{s_j})\) by \(e_{qj}=v_q(4d)/3-a_{s_j,q}\) at primes \(q\mid2n\), which includes every used prime dividing some \(W_j\). This proves full column rank. The constants in the width permit enlarging it by any fixed factor for sufficiently large \(X\). To ensure one common \(p\) for all these windows, begin at \(X_a=2^a\) and certify \([X_a,4X_a(\log X_a)^{1/400}]\). Each index is used \(O(1+\log\log(3K))\) times; the determinant estimate below still gives total log \(o(H/\log H)\). This argument strengthens the published-in-the-project assertion for denominator valuations to the character of the coordinate sum used here.

### Gaps

The scalar proof on disjoint shells alone does not supply near-independence for their union. Within a prefix \(|j|\le L\) it gives \(O(1+L^{2/3})\) omissions, since \(v\) distinct positive denominator heights have sum \(\gg v^3-O(1)\). The shell bound \(\#\{j:J\le|j|<2J\}\ll1+H/J^2\) and \(K\ll\sqrt H+1\) give \(O(H/L^2)\) indices above \(L\). Taking \(L=H^{3/8}\) yields the whole-line scalar result with \(O(H^{1/4})\) omissions. The next argument uses both low coordinate rows.

## How do formal denominators control the tensor on the whole line?

### Takeaway

The integer matrix with rows \(e_{qj},j e_{qj}\) for \(q\nmid6d\) has a subset of \(M-O(\log(2K)\log\log(3K))\) independent columns. Its reduction modulo a suitable split separating prime has the same guarantee.

### Cited Findings

- On an integral Weierstrass equation the formal parameter is \(-x/y\). Over \(\mathbb Q_q\) the formal logarithm preserves valuation and identifies the depth-\(r\) formal subgroup with \(q^r\mathbb Z_q\) for \(r>1/(q-1)\). [Silverman, Chapter IV, Theorem 6.4 and the valuation estimate in its proof](https://www.math.ens.psl.eu/~obenoist/refs/Silverman.pdf#page=150)
- The excess \(\mathcal D(B)\) equals \(\sum_q(\sum_{j\in B}w_{qj}-\max_{j\in B}w_{qj})\log q\) by prime factorization. Its quadratic bound holds with both signs of the indices and for every subset. [Proof of (4)](../Heights%20above%20the%20local%20order%20cutoffs.md)

### Inferences

**Formal depth.** For \(q\mid W_j\) both numerators are \(q\)-adic units for every \(q\), including bad primes. The parameter of \(\phi T_j\) is \(B_jW_j/A_j^2\), so its depth is exactly \(w_{qj}\). If \(w_{qj}=0\) the point has integral affine coordinates on \(E'_d\) and is outside the formal subgroup. For any odd \(q\), let \(D_q\) generate the integers \(b\) for which \(b\phi Q\) is formal. This subgroup has finite index by compactness; \(\phi Q\) is nontorsion. For nonzero multiples \(b\) of \(D_q\),
\[
 w_q(b\phi Q)=w_q(D_q\phi Q)+v_q(b/D_q).
\]
Here \(w_q\) of a formal point is its parameter depth. For \(q=2\) this formula holds with \(D_2\) defined using depth at least two.

**Assign at most two marks to each good prime.** Among its positive \(w_{qj}\) choose \(i\) with least \(|i|\) and \(k\) of greatest depth. Ties can be broken arbitrarily. If they coincide, or if \(|i-k|<|k|/2\), keep only \(k\); otherwise keep both. Define \(b_j=\max(1,|j|)\). With one owner the constant polynomial \(L_{qk}=1\) satisfies \(b_k|L_{qk}(j)|/b_j\le2\) whenever \(w_{qj}>0\). For two owners use
\[
 L_{qi}(j)=\frac{j-k}{i-k},\qquad L_{qk}(j)=\frac{j-i}{k-i}.
\]
For each retained owner \(r\), \(b_r|L_{qr}(j)|/b_j\le4\) on that same support. Indeed \(b_i\le b_j,b_k\), the denominator is at least \(|k|/2\), and \(b_k=|k|\) in the two-owner case. These polynomials are one at their own indices and zero at the other owner.

**Weight on a shell.** Fix \(J\le |j|<2J\), \(J\ge1\). At primes with a single kept owner, every contributing \(k\) has \(|k|\le2b_j\), so all unassigned weights on the shell at these primes sum to \(O(J^2)\) by \(\mathcal D\) of \(|j|\le4J\). At a two-owner prime the least index \(i\) is in \(|i|\le2J\) whenever the shell has a hit. For the unassigned hits, the sum of \(\min(w_{qi},w_{qj})\) never exceeds \(\sum w_{qj}-\max w_{qj}\) on that prefix. If the index of the maximum differs from \(i\), its minimum can be paid from \(i\)'s own weight. Summing over the primes gives another \(O(J^2)\), with logarithmic weights.

If \(w_{qi}<w_{qj}\le w_{qk}\) and \(j\ne k\), the formal depths of \((j-i)\phi Q\) and \((j-k)\phi Q\) are respectively \(w_{qi}\) and at least \(w_{qj}\). Thus at each good prime
\[
          0<w_{qj}-w_{qi}\le v_q(j-k)-v_q(j-i)\le v_q(j-k).
\]
For \(q>J\) its excess times \(\log q\) is at most \(\log(2K)\), hence at most \(C\log(2K)\min(w_{qi},w_{qj})\log q/\log(2J)\). For \(q\le J\), at most \(4J+1\) indices occur per prime and the same absolute excess weight is at most \(\log(2K)\) each. As \(\pi(J)\ll J/\log(2J)\), the total unassigned weight in the shell is
\[
   \ll J^2\left(1+\frac{\log(2K)}{\log(2J)}\right).
   \tag{1}
\]
Bad primes can be omitted using one deepest mark \(k\) for each. Delete those at most \(\omega(6d)\) indices. At every other hit \(j\) its depth is at most that of \((j-k)\phi Q\), hence \(w_{qj}\ll_{d,Q}1+\log(2K)\) by the formal formula (if \(q=2\) and the depth is one the assertion is immediate). Their total weight is \(O_{d,Q}(J\log(2K))\) and fits (1). The treatment of the bad primes does not require using their character rows.

**Linear independence.** Mark \(j\) exceptional if less than \(31h_j/32\) is assigned to it at good primes. From (1) the number of exceptional positive marks in this shell is \(O(1+\log(2K)/\log(2J))\), with \(O(1)\) small indices also discarded. Summing over \(J=2^a\) gives \(O(\log(2K)\log\log(3K))\) deletions.

For each remaining owner \(r\), form the row with entries
\[
 \frac{b_r}{b_j}\sum_{q:\,r\ {\rm owns}\ q}
     \operatorname{sgn}(e_{qr})(\log q)L_{qr}(j)e_{qj}.
\]
Apart from the common column scaling these are linear combinations of the integer rows \(e_{qj},j e_{qj}\). The diagonal in retained column \(j\) is at least \(31h_j/32\). Another owner's polynomial is zero at \(j\) whenever \(j\) also owns that prime. At each unassigned prime there are at most two owner terms, their normalized absolute value is bounded by four each, and \(|e_{qj}|\le2w_{qj}\). Thus the whole off-diagonal absolute sum is at most \(16h_j/32\). The matrix is strictly column-diagonally dominant. It follows that the indicated original integer rows contain a nonzero minor of full size on the retained columns.

### Gaps

The first and deepest hits may be far apart. The proof of (1) bounds the intermediate jumps using \(\log(2K)\); it does not give bounded codimension on an arbitrary union of shells. Under rational \(abc\), the exponent-one version of the earlier multiplication-table theorem gives every sufficiently high positive \(j\) a good prime \(q\) with \(w_{qj}=1\) and first-level order \(>2|j|\). Every other \(|i|\le|j|\) therefore has \(w_{qi}=0\). In increasing order of \(|j|\) these rows form a triangular scalar minor with diagonal \(-1\) or \(2\). Thus conditional on \(abc\) the whole-line deficiency is \(O_{d,P,Q}(1)\), at every separating prime \(p\ge5\) away from the fixed low saturation index. [Conditional ordinary-prime assertion and proof](../Multiplication%20tables%20and%20a%20single%20denominator%20test.md)

## Which lattice conclusion follows at one prime?

### Takeaway

For the full selected line there is a split separating \(p\asymp H/\log H\) with \(\log_p[\Gamma_2:\Gamma_1]\ll_{d,P,Q}\log(2K)\log\log(3K)\). After that many deletions the selected lattice stops at its first enlargement. Every shell has the same conclusions with \(O(1)\) at this same prime.

### Cited Findings

- The rational Fermat-to-Mordell map identifies the low elliptic mark with \(T_j=P+jQ\), up to a sign from the ordering. Scaling \(E_n^-\) to \(E_d^-\) removes the multiplier. The common-prime separation threshold is \(p>(1/3+\epsilon)H/\log H\) for sufficiently large \(n\). [Low quotient and separating-prime argument](<../../reports/Ranks in one cube class.md>)
- The split primes \(p\equiv1\bmod 3\) in \([U,2U]\) have log weight asymptotic to \(U/2\). [Prime number theorem in progressions](https://kskedlaya.org/ant/chap-primes-in-ap.html)

### Inferences

The two fixed points span a lattice of finite index in its rational saturation in the free Mordell–Weil group. Away from the finitely many prime divisors of that index their classes are independent modulo \(p\). As \(p\gg\sqrt H\), all the selected \(j\) are distinct modulo \(p\); all the low marks are nonzero. Distinct indices also give distinct unordered representations by independence, since equality up to sign at two distinct indices would force a nonzero rational relation between \(P,Q\). Thus signs from orientation may be removed by scaling columns. Two linear functionals on the low span send \(\bar P+j\bar Q\) to \(1\) and \(j\). Consequently \(e_{qj},j e_{qj}\) are rows of the second-layer tensor after taking fixed linear combinations and changing signs.

Each column has \(\sum_{q\nmid6d}|e_{qj}|\le 2h_j/\log2\). By Hadamard, the log of the absolute value of the integer minor for the whole line, and the sum of logs for the enlarged shell minors, are \(O(M\log(2H))\). In the latter sum each mark occurs at most twice. The rows with the additional factor \(j\) cost at most \(\log(1+K)\) per column. As \(M\ll1+\sqrt H\), the combined log is \(o(U)\) at \(U=H/\log H\). The split-prime estimate therefore gives one \(p\in[U,2U]\) avoiding every chosen nonzero minor and the fixed saturation index. This proves the tensor rank estimates at the same prime.

With \(k=\min(2,M)\), the first index is \(p^{2(M-k)}\). The cited residual-kernel criterion gives the asserted upper bound for \(\log_p[\Gamma_2:\Gamma_1]\) and equality \(\Gamma_j=\Gamma_1\) at every \(j\ge2\) on the retained sublist. The shell statements apply to any sublist in any shell, with this same \(p\), by taking subsets of the independently certified columns in an enlarged dyadic shell.

### Gaps

The constants and low directions concern a fixed independent affine line on a fixed twist. There is no bound here on how many such lines can contribute at one unrestricted integer. This does not resolve Erdős 829.
