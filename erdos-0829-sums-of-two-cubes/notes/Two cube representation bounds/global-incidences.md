# Incidence bounds for sums of two cubes

## How often can a prime cofactor produce many representations?

### Takeaway

The number of prime-power layers with at least \(t\) representations has a cubic tail. Summing this estimate over all cofactors gives a bound with arbitrary common divisors. Concentration on a single integer remains possible.

### Cited Findings

- For \(L\) distinct real lines, the number of points on at least \(t\) lines is \(O(L^2/t^3+L/t)\) for \(t\ge2\). This follows by duality and the planar point-line incidence theorem. [Székely, Theorems 2 and 3](https://www.cs.tau.ac.il/~michas/szekely.pdf#page=2)
- The project's cofactor argument uses Eisenstein prime powers as points and a fixed family of real lines indexed by divisors of the cofactor. Its elementary exceptional-set bound counts intersections of pairs of lines. [Cofactor theorem](<../../reports/Two cube representation bounds.md>)

### Inferences

Let \(U(n)\) count unordered nonnegative representations. For \(p\nmid6M\) and \(j\ge1\), write \(U_p(Mp^j)\) for those with at least one \(p\)-adic unit coordinate. Write \(\omega=e^{2\pi i/3}\), \(N(z)=|z|^2\) and \(\operatorname{Tr}(z)=z+\bar z\). Define \(Z_M=\{0\ne z\in\mathbb Z[\omega]:N(z)\mid M\}\) and \(L=|Z_M|\). Unique factorization gives at most \(6\tau(d)\) elements of norm \(d\), whence \(L\le6\tau_3(M)\). Here \(\tau_r\) counts ordered positive \(r\)-factorizations.

**The rich-layer estimate.** For every \(M\ge1\) and integer \(t\ge2\),
\[
\#\{(p,j):p\nmid6M,\ j\ge1,\ U_p(Mp^j)\ge t\}
 \ll L^2/t^3+L/t. \tag{1}
\]
For \(a^3+b^3=Mp^j\), put \(s=a+b\) and \(\alpha=a+\omega b\). Then \(sN(\alpha)=Mp^j\) and \(\operatorname{Tr}(\omega\alpha)=-s\). If \(p\mid s\), reduction gives \(N(\alpha)\equiv3a^2\not\equiv0\bmod p\). Thus \(\alpha\in Z_M\). Using \(a\le b\) in this case makes \(\alpha\) unique to the representation, and \(-N(\alpha)\operatorname{Tr}(\omega\alpha)/M=p^j\) fixes its layer. There are at most \(L\) representations of this type over **all** layers.

If \(p\nmid s\), then \(p\) splits, since an inert prime dividing \(N(\alpha)\) divides both coordinates. Fix \(\pi_p\) of norm \(p\). The transposition sends \(\alpha\) to \(\omega\bar\alpha\), so orient the pair so that \(\alpha=\pi_p^jz\) with \(z\in Z_M\). Exactly one orientation works because both primes over \(p\) dividing \(\alpha\) would imply \(p\mid a,b\). The point \(X=\pi_p^j\) belongs to
\[
\ell_z:\quad \operatorname{Tr}(\omega zN(z)X)=-M.
\]
Distinct \((p,j)\) give distinct points by norms. Distinct \(z\) give distinct lines because \(z\mapsto z|z|^2\) is injective and the nonzero right side is fixed. Each counted representation gives a different line at that point. For \(t\ge4\) the layers with at least \(t/2\) representations of the first type number \(\le2L/t\). Apply the rich-point estimate with threshold \(\lceil t/2\rceil\) to the remaining layers. For \(t=2,3\) count layers with any first-type representation by \(L\) and the rest by \(\binom L2\). This proves (1).

**Summing every eligible cofactor.** For \(X\ge Y\ge5\), put \(T=X/Y\), \(E=\lfloor\log X/\log Y\rfloor\ge1\) and
\[
B(T,t)=T\left(\frac{(1+\log T)^8}{t^3}+
                 \frac{(1+\log T)^2}{t}\right).
\]
Then
\[
\sum_{\substack{n\le X\ {\rm squarefree}\\ U(n)\ge t}}
 \#\{p\mid n:p\ge Y\}\ll B(T,t),                                      \tag{2}
\]
\[
\sum_{\substack{n\le X\\ U(n)\ge tE}}
 \#\{p\mid n:p\ge Y,\ 3\nmid v_p(n)\}\ll E B(T,t).                     \tag{3}
\]
For (2) use \(M=n/p\). For (3), write \(n=Mp^k\) with \(p\nmid M\). Stripping only the common power of \(p\) from the coordinates partitions the representations into positive layers \(j\equiv k\bmod3\), since \(3\nmid k\). There are at most \(E\) layers. One has \(U_p(Mp^j)\ge t\), and the detected \((M,p,j)\) can arise from at most \(E\) exponents \(k\). In both sums \(M\le T\). Now \(\tau_3(M)^2\le\tau_9(M)\) because every pair of triples of prime exponents with equal totals is the pair of margins of a nonnegative \(3\times3\) integer matrix. Summing \(\tau_r\) by fixing \(r-1\) factors gives \(\sum_{M\le T}\tau_r(M)\le T(1+\log T)^{r-1}\).

### Gaps

For a particular integer, (1) bounds how many prime powers the **same** cofactor can support. In (2) or (3), a different prime divisor of the target integer usually gives a different cofactor. Summing counts gives no contradiction when just that integer has many representations.

## How far does pooling all factorizations of one integer go?

### Takeaway

For any fixed \(u\), only \(O_u((1+\log n)^u)\) ordered pairs of distinct representations can differ at most \(u\) prime ideals. This covers arbitrary common divisors. Consequently, almost every representation of a hypothetical superpolylogarithmic fiber could be far from every other one in its prime-ideal exponents.

### Cited Findings

- The project already proved multiplicative uniqueness on the trace-one line for all common divisors. It also relates elliptic energy to products and quotients of the represented rational divisors. [Divisor products and elliptic sums](../divisor-products.md)
- The existing determinant analysis works with prime-ideal exponents and the arithmetic factors of determinants. Another project note investigates grids of represented divisors. [Eisenstein product ideals](../Eisenstein%20product%20ideals%20and%20common%20determinant%20factors.md) · [Sieve for divisor products](../A%20sieve%20for%20products%20of%20represented%20divisors.md)

### Inferences

For an ordered representation write \(\alpha=a+\omega b\), and put \(F(z)=zN(z)\), an injective multiplicative map. All the \(F(\alpha)\) lie on \(\operatorname{Tr}(\omega X)=-n\). Every splitting \(\alpha=\gamma z\) gives a point \(F(\gamma)\) incident to \(\operatorname{Tr}(\omega F(z)X)=-n\). Use a set of \(k\) distinct possible factors \(\gamma\), pooling any prime blocks. At most \(2\binom k2\) incidences lie on lines containing two or more of these points, because \(d\le2\binom d2\) for \(d\ge2\) and every pair determines one line.

More directly, for each \(\lambda\ne1\), at most one ordered pair satisfies \(\alpha/\alpha'=\lambda\). The point \(F(\alpha')\) lies on the original line and on its inverse image under multiplication by \(F(\lambda)\). The lines are distinct because only the identity complex multiplier preserves an affine line missing zero. This recovers the existing trace-one result since \(-\omega F(\alpha)/n=-\omega\alpha/(a+b)\). For \(p^e\Vert n\), each valuation of \(\alpha\) above \(p\) belongs to \([0,e]\) as \(N(\alpha)\mid n\). Over all prime ideals, the sum of these upper bounds is \(\le2\sum_{p^e\Vert n}e\). Choosing at most \(u\) nonzero signed valuation differences, then one of six units, gives \(O_u((1+\log n)^u)\) possible ratios. Quotient uniqueness proves the pair estimate.

**Optimizing the support-size weighting.** For squarefree \(n\) with \(h\) split prime factors, consider a slice of actual representations on which \(\alpha\) uses \(\theta h=2h/3\) oriented primes. Split these into \(ah\) and \(bh\) primes, \(a+b=\theta\). The two ambient sets have sizes at most \(6\binom{h}{ah}2^{ah}\) and \(6\binom{h}{bh}2^{bh}\). Every representation certifies \(\binom{\theta h}{ah}\) distinct incidences, using a consistent allocation of the unit. Writing \(H(x)=-x\log x-(1-x)\log(1-x)\), the \(2/3\)-power term of the usual incidence bound with these ambient estimates, divided by the certification multiplicity, has exponential rate
\[
G(a)=\tfrac23\{H(a)+H(b)+\theta\log2\}-\theta H(a/\theta).
\]
Its second derivative is \((1-3a)/(3a(1-a))+(1-3b)/(3b(1-b))\ge0\). Indeed the numerators are opposites and \(a(1-a)\le b(1-b)\) when \(a\le b\) since \(a+b<1\). Symmetry gives
\[
\min G=G(1/3)=\tfrac43\log3-\tfrac{10}{9}\log2
       =\log2+\tfrac19\log(3^{12}/2^{19})>\log2.
\]
Thus even the optimized main term using these ambient sizes is slightly larger than the elementary \(2^h\) divisor bound on unordered representations. Here each possible \(s=a+b\mid n\) fixes \(ab=(s^3-n)/(3s)\). Arithmetic reductions in the actual sizes of the two ambient sets are outside this calculation.

### Gaps

The pooling bound for a dictionary with polynomially many factors gives no bound on lines that contain just one point of the dictionary. Weighting choices of support sizes still leaves an exponential term. One would need an arithmetic reason that many points fall on the same residual lines, or another bound that counts even single incidences.

## Can sparse arithmetic supports avoid every block cut and higher product collision?

### Takeaway

Yes, at the level of prime valuations. There are squarefree split integers with superpolylogarithmically many candidate factorizations that meet the real size condition, respect transposition, permit no dense binary factorization graph, and have unique products through order \(\lfloor\sqrt h\rfloor\). They expose the information gained by enforcing the actual complex trace equation.

### Cited Findings

- The prime number theorem in the fixed progression \(1\bmod3\) gives \(\gg h^3/\log h\) split primes between \(h^3\) and \(2h^3\). [Kedlaya, Theorem 4.12](https://kskedlaya.org/ant/chap-primes-in-ap.html)

### Inferences

For large \(h\equiv0\bmod3\), fix \(0<c<(\log4)/4\). Partition \([h^3,2h^3]\) into \(O(h)\) intervals of multiplicative width \(\le e^{c/h}\). One contains \(h\) split primes \(p_i=\pi_i\bar\pi_i\). Set \(n=\prod_i p_i\), so \(\log n\sim3h\log h\). A word in \(0,+,-\) selects \(s\) as the product of the neutral primes and \(\alpha\) as the product of the indicated \(\pi_i,\bar\pi_i\). Always \(sN(\alpha)=n\). Restrict to balanced words, with \(h/3\) of each symbol. The interval width gives \(|\log(s^3/n)|\le2c\), and at least one of each three cyclic relabelings has \(s^3>n\), since the three block products are distinct and multiply to \(n\). Hence at least a third of the balanced words meet \(n<s^3<4n\), the real size range for two unequal positive cubes. A uniform ternary word meets both conditions with probability \(\gg1/h\) by Stirling's formula. Both conditions persist on swapping \(+,-\).

Draw \(N_0=\lfloor e^{0.1\sqrt h}\rfloor\) independent words uniformly from this collection, and append their swaps. There is a choice with the following properties, simultaneously.

1. Distinct words agree in fewer than \(h/2\) positions. They share fewer than \(h/3\) positions with a matching active sign. Only paired swaps have the same neutral support.
2. For every \(1\le j\le\lfloor\sqrt h\rfloor\), two different \(j\)-element multisets of the \(2N_0\) candidate words have distinct products of their \(\alpha\)'s, even modulo units.

To establish 1, fix one allowed word. For an independent unconditioned ternary word the two matching counts have distributions \(\mathrm{Bin}(h,1/3)\) and \(\mathrm{Bin}(2h/3,1/3)\). Their indicated upper tails are \(e^{-\Omega(h)}\) by the exponential Markov inequality. The probability of a specified neutral support is \(2^{2h/3}/3^h\). Conditioning costs \(O(h)\), unchanged for swaps. Sum over \(O(N_0^2)\) pairs. For a word and its own swap the matching counts are \(h/3\) and zero.

For 2, compare any two distinct multisets of the labeled words, allowing repetitions. Cancel common occurrences. Some original random word and its swap have a coefficient pair \((u,v)\ne(0,0)\) in this comparison. At an unconditioned coordinate their contribution to the difference of symbol histograms is one of
\[
 (u+v)e_0,\qquad u e_+ +v e_-,\qquad v e_+ +u e_- .
\]
These three vectors are not all equal. Conditioning on the other random words gives probability at most \(2/3\) of histogram equality at a coordinate. Across \(h\) coordinates, before imposing admissibility, this is at most \((2/3)^h\). At most \(2j\) base words participate, so conditioning them costs \((Ch)^{2j}\). With \(t=\lfloor\sqrt h\rfloor\) the total failure probability is at most \(t(2N_0+1)^{2t}(Ch)^{2t}(2/3)^h=o(1)\), since \(0.2<\log(3/2)\). Equality of products modulo units would imply matching active histograms by unique factorization and then matching neutral counts because the lengths agree.

For every cut of the full set of prime positions into two blocks, projection to the larger side is injective by property 1. Even pooling *all* ways of splitting the active prime factors into two complementary subproducts leaves a graph in which each edge has an endpoint of degree one. Indeed the larger factor contains at least \(h/3\) oriented actives. Property 1 identifies its word, which then fixes the complementary factor. Thus every connected component is a star or an isolated vertex. The number of unordered candidates is \(N_0\), which beats every fixed power of \(\log n\). If uniqueness is required only up to a fixed order, the same union bounds even allow \(N_0=e^{c_jh}\) for sufficiently small positive \(c_j\).

### Gaps

These candidate Eisenstein factorizations satisfy the norm, support, symmetry and size tests. We have not imposed \(\operatorname{Tr}(\omega\alpha)=-s\). Thus their graph is a combinatorial graph of possible splittings, and the construction supplies neither a family of actual multiple representations nor a lower bound on \(U(n)\). It rules out deducing a polylogarithmic bound solely from the stated intersection-degree and product-recovery restrictions. A determinant using further congruence sizes or the actual complex positions could still work.
