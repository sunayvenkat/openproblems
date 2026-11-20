# Counting pairs of consecutive blocks with the same prime divisors

For positive integers \(m\) and \(h\), put \(B_h(m)=m(m+1)\cdots(m+h-1)\). Write \(\operatorname{rad}(n)\) for the product of the distinct primes dividing \(n\). Let \(F_{k,\ell}(X)\) count the pairs \(1\le x<y\le X\) with \(\operatorname{rad} B_k(x)=\operatorname{rad} B_\ell(y)\). Overlapping blocks are allowed. This is the counting function in Lebowitz-Lockard's 2025 preprint. Theorem 5 there gives an upper bound \(X^{1+o(1)}\), and the author raises the question of a bound \(O(X^{1-\delta})\) for some \(\delta>0\). [Lebowitz-Lockard, Theorem 5 and the end of §4](https://arxiv.org/html/2507.09899v1)

**Theorem.** For every fixed \(k,\ell\ge2\) and every \(\varepsilon>0\),
\[
F_{k,\ell}(X)\ll_{k,\ell,\varepsilon} X^{2/3+\varepsilon}.
\]
In particular the bound applies to the disjoint pairs in Erdős problem 931. The proof bounds the number of pairs at each scale. It permits an infinite sequence of increasingly sparse examples. [Catalog statement](https://conjectures.io/problems/erdos931-erdos-931)

## Two estimates for the prime factors

**Partners of one fixed block.** If one start is fixed, the number of possible partners up to \(X\) is \(X^{o(1)}\), uniformly for starts up to \(X\). In fact the common radical \(R\) satisfies \(R\le (X+\max(k,\ell))^{\max(k,\ell)}\). If \(s\) distinct primes divide \(R\), then \(s!\le R\), whence \(s=O_{k,\ell}(\log X/\log\log X)\). Every prime in the partner's first term divides \(R\). For any fixed \(\eta>0\), the number of possible first terms is at most
\[
X^\eta\prod_{p\mid R}(1-p^{-\eta})^{-1}
\le X^\eta(1-2^{-\eta})^{-s}=X^{\eta+o(1)}.
\]
Since \(\eta\) is arbitrary this proves the estimate. We use it in both directions.

**Large repeated prime powers.** Define \(E_h(u)=B_h(u)/\operatorname{rad} B_h(u)\). For \(U\ge2\), \(1\le T\le U\), and every \(\eta>0\),
\[
\#\{1\le u\le 2U:E_h(u)>T\}
\ll_{h,\eta} U^\eta\bigl(U/T+T^2\bigr). \tag{1}
\]
To prove this, write \(d_i=(u+i)/\operatorname{rad}(u+i)\), \(0\le i<h\). The ratio \(E_h(u)/\prod_i d_i\) is bounded by a constant \(C_h\) because a prime dividing two block terms divides their nonzero difference, which is less than \(h\). Put \(L=T/C_h\). Bounded \(L\) gives (1) directly, so suppose \(L\ge2\).

If some prime \(p>L\) divides \(d_i\), then \(p^2\mid u+i\). Summing \((2U+h)/p^2\) over \(p>L\) and the \(h\) positions gives \(O_h(U/L)\) possibilities. In the remaining case, \(E_h(u)>T\) implies \(\prod_i d_i>L\) and all prime factors are at most \(L\). Multiply these factors one at a time until their product first reaches \(L\), retaining their positions. This gives divisors \(a_i\mid d_i\) with \(L\le A=\prod_i a_i\le L^2\).

Set \(m_i=a_i\operatorname{rad}(a_i)\), so that \(m_i\mid u+i\). For any compatible tuple, \(\gcd(m_i,m_j)\mid j-i\) for \(i<j\). Checking prime exponents gives
\[
\operatorname{lcm}(m_0,\ldots,m_{h-1})
\ \ge\ \frac{\prod_i m_i}{\prod_{i<j}\gcd(m_i,m_j)}
\ \gg_h\ \prod_i m_i .
\]
The Chinese remainder theorem consequently bounds the number of \(u\) per tuple by \(O_h(U/\prod_i m_i+1)\). The number of ordered tuples with \(A\le L^2\) is \(O_h(L^2(1+\log L)^{h-1})\), by summing over the first \(h-1\) entries and bounding the last by \(L^2/\prod_{i<h-1}a_i\). For \(0<\eta<1\), the sum of the reciprocal products is at most
\[
\sum_{\prod a_i\ge L}\frac1{\prod_i a_i\operatorname{rad}(a_i)}
\le L^{-1+\eta}
\left(\sum_{a\ge1}\frac{a^{-\eta}}{\operatorname{rad}(a)}\right)^h .
\]
The last series converges. Its Euler factor at \(p\) is \(1+p^{-1-\eta}/(1-p^{-\eta})\). These estimates prove (1), after choosing the intermediate exponents small enough to absorb powers of \(\log U\).

## When the later block is longer

Suppose \(k<\ell\) and \(Y\le y<2Y\). Equal radicals and \(x<y\) imply
\[
E_\ell(y)\ge B_\ell(y)/B_k(x)\gg_{k,\ell}Y^{\ell-k}.
\]
For large \(Y\) this exceeds \(Y^{1/3}\). Applying (1) at that threshold leaves \(O(Y^{2/3+\eta})\) choices for \(y\), each with \(Y^{o(1)}\) partners. Summing over intervals with \(Y\) a power of two proves the theorem in this case.

## When the lengths are equal

Write \(h=k=\ell\) and \(T=X^{1/3}\). By (1) and the partner estimate, pairs with either \(E_h(x)>T\) or \(E_h(y)>T\) contribute \(O_{h,\varepsilon}(X^{2/3+\varepsilon})\). For every remaining pair the product ratio equals \(a/b=E_h(x)/E_h(y)<1\) in lowest terms, with \(a,b\le T\).

For \(u=2x+h-1\), \(v=2y+h-1\), put
\[
H(u)=\prod_{i=0}^{h-1}(u+2i-h+1)=2^h B_h(x).
\]
The shifts sum to zero. The coefficient of \(u^{h-2}\) is \(-\tfrac12\sum_{i=0}^{h-1}(2i-h+1)^2<0\). It follows that \(H(u)^{1/h}=u+O_h(1/u)\) for our positive arguments, and \(H(u)^{1/h}\asymp_h u\). For \(\theta=(a/b)^{1/h}\), the ratio identity gives \(u\asymp_h\theta v\) and
\[
|u/v-\theta|\ll_h 1/(\theta v^2).
\]
When \(V\le v<2V\), distinct fractions \(u/v\) are separated by at least \(1/(4V^2)\). Only \(O_h(1+\theta^{-1})\) slopes occur on this scale. On a fixed reduced slope \(s/t\), write \(u=sw,\ v=tw\). The polynomial \(bH(sw)-aH(tw)\) has at most \(h\) zeros. If it vanished identically, its coefficients of degrees \(h\) and \(h-2\) would force \(s=t\) and \(a=b\). This contradicts \(x<y\).

There are \(O_h(\log(2X))\) scales. Summing the per-ratio bound uses \(\sum_{1\le a<b\le T}(b/a)^{1/h}\ll_h T^2\), since \(1/h<1\). The contribution is \(O_h(T^2\log(2X))\), as required.

## When the earlier block is longer

Suppose \(k>\ell\). Restrict the starts to \(K\le x<2K\), \(Y\le y<2Y\), with \(K,Y\) powers of two and \(K\le Y\). Write \(N=Y^{2/3}\). If \(K\le N\), the partner estimate bounds the number of pairs by \(O(NY^{o(1)})\). Otherwise put \(A=K/N\) and \(B=Y/N\). Discarding starts with \(E_k(x)>A\) or \(E_\ell(y)>B\) costs \(O_{k,\ell,\eta}(Y^{2/3+\eta+o(1)})\) pairs by (1), since \(K/A=Y/B=N\) and \(A^2,B^2\le N\).

For the remaining pairs the reduced ratio \(a/b=B_k(x)/B_\ell(y)=E_k(x)/E_\ell(y)\) has \(a\le A,\ b\le B\), and \(a/b\asymp_{k,\ell}R=K^k/Y^\ell\). The number of available ratios is at most
\[
O_{k,\ell}\!\left(\min(B^2R,A^2/R)\right).
\]
Indeed, for each \(b\) there are at most \(O(Rb)\) positive integers \(a\), and for each \(a\) at most \(O(a/R)\) positive integers \(b\). As functions of \(K\), the two bounds vary as \(K^k\) and \(K^{2-k}\), respectively. Since \(k\ge3\), their minimum is at most their common value at \(K=Y^{(\ell-1)/(k-1)}\). This gives
\[
\#\{\text{ratios}\}\ll_{k,\ell}Y^{(\ell-1)/(k-1)-1/3}. \tag{2}
\]

For each ratio, the pairs lie on the curve \(b B_k(x)-a B_\ell(y)=0\). Put \(g=\gcd(k,\ell)\) and give \(x,y\) weights \(\ell/g,k/g\). The terms of greatest weight are \(b x^k-a y^\ell\). Over \(\mathbb C\) this factors into \(g\) distinct binomials \(x^{k/g}-c_j y^{\ell/g}\) up to a constant. Each binomial is irreducible because the two exponents are coprime. Indeed, in the Laurent polynomial ring a unimodular monomial change of variables sends \(x^{k/g}y^{-\ell/g}-c_j\) to \(z-c_j\), and the original binomial has no monomial factor. The highest-weight forms multiply under factorization. The highest-weight form of every nonconstant factor thus contains a nonempty product of those binomials, with a pure \(x\) term of degree at least \(k/g\). Every component has ordinary degree at least \(k/g\).

Pila's lattice-point theorem for an absolutely irreducible plane curve of degree \(d\ge2\) bounds its integer points in a square of side \(2Y\) by \(O_{d,\eta}(Y^{1/d+\eta})\), uniformly in its coefficients. A complex component distinct from its conjugate contributes only \(O_{k,\ell}(1)\) real points by Bézout. Hence a ratio contributes \(O_{k,\ell,\eta}(Y^{g/k+\eta})\) pairs. [Pila, *Density of integer points on plane algebraic curves*, theorem on p. 1](https://people.maths.ox.ac.uk/pila/alcurves.pdf)

Combining this with (2) gives an exponent at most \(2/3+\eta\), since \(g\mid k-\ell\) implies \(g/k\le(k-\ell)/(k-1)\). There are \(O((1+\log X)^2)\) pairs of scales. Taking each intermediate \(\eta\) sufficiently small in terms of the stated \(\varepsilon\) completes the proof. \(\square\)

The theorem gives a power saving over the cited 2025 estimate. The optimal exponent and the historical priority of this bound remain undetermined.
