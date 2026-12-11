# Exceptional primes in Erdős problem 829

Erdős 829 asks whether the number \(R(n)\) of ordered representations of \(n\) as two cubes is at most \(K(1+\log n)^C\) for absolute \(K,C\) and every \(n\ge1\). We count nonnegative coordinates. Requiring positive coordinates changes the count by at most two. **For each cofactor \(M\), a computable set of \(O(\tau_3(M)^2)\) exceptional primes controls every exponent in \(Mp^k\).** Planar incidence geometry gives a sharper estimate for prime powers with many representations. A separate construction gives represented integers \(n=dm^3\), with \(d\) cube-free, for which the number of divisors of \(m\) is at least \(2^h\), \(h\sim\log n/(3\log\log n)\), and \(R(n)\) is bounded by an absolute constant. Every prime divisor of \(n\) can be required to be \(1\bmod 3\). [Erdős’s problem](https://www.erdosproblems.com/829)

In the earlier project's reduction, a representation with coordinate gcd \(g\) gives a positive coprime pair for \(d(m/g)^3\), with \(g\mid m\). One estimate counts pairs for a fixed divisor, and another counts the divisors that actually occur. The construction below controls the total across both estimates. A second family has exactly one unordered pair even though arbitrarily many primes divide both parts. For unrestricted integers the last section applies the project's bounded-rank argument under Pasten's weak logarithmic-error conjecture.

## One cofactor controls every exponent of a new prime

Let \(U(n)\) count unordered nonnegative pairs. In \(\mathcal O=\mathbb Z[\omega]\), with \(\omega=e^{2\pi i/3}\), put \(Z_M=\{z\ne0:\mathrm N(z)\mid M\}\) and \(L=|Z_M|\). **For each \(M\ge1\) there is a computable set of at most \(L+\binom L2\) primes such that, for every other prime \(p\nmid6M\) and every \(k\ge1\),**

\[
 U(Mp^k)\le\left\lceil k/3\right\rceil+\mathbf1_{3\mid k}U(M),
 \qquad L\le6\tau_3(M),
\]

where \(\tau_3(M)\) counts ordered factorizations into three positive integers. Indeed, the number of Eisenstein integers of norm \(t\) is at most \(6\tau(t)\) by unique factorization, and \(\sum_{t\mid M}\tau(t)=\tau_3(M)\).

Strip the largest common power of \(p\) from the two coordinates. The remaining pair \((a,b)\) represents \(Mp^j\) with \(j\equiv k\pmod3\) and \(0\le j\le k\). The layer \(j=0\) contributes exactly \(U(M)\) when present. For \(j>0\), write \(s=a+b\) and \(\alpha=a+\omega b\). Then \(s\mathrm N(\alpha)=Mp^j\) and \(\operatorname{Tr}(\omega\alpha)=-s\). If \(p\mid s\), then \(p\nmid\mathrm N(\alpha)\), since \(\mathrm N(\alpha)\equiv3b^2\not\equiv0\pmod p\). Therefore \(\alpha\in Z_M\), and \(-\operatorname{Tr}(\omega\alpha)\mathrm N(\alpha)/M\) specifies \(p^j\) and hence \(p\). This gives at most \(L\) exceptional primes.

If \(p\nmid s\), then \(p\) splits, since an inert divisor of \(\mathrm N(\alpha)\) would divide both coordinates. Fix \(\pi\) with \(p=\pi\bar\pi\) and orient the unordered pair so \(\pi^j\mid\alpha\). Exactly one orientation works, as transposition sends \(\alpha\) to \(\omega\bar\alpha\) and \(p\) does not divide both coordinates. Writing \(\alpha=\pi^j z\) gives \(s\mathrm N(z)=M\). The point \(\xi=\pi^j\) lies on the real affine line

\[
                 \operatorname{Tr}(\omega z\mathrm N(z)\,\xi)=-M.
\]

Distinct \(z\in Z_M\) give distinct lines because \(z\mapsto z|z|^2\) is injective, the real trace pairing is nondegenerate and the right side is fixed and nonzero. Two representations in the same layer yield distinct \(z\) and a common intersection. Each pair of lines has at most one intersection, and its norm can equal a power of at most one prime. Enumerating the integral intersections and the earlier trace values with nonnegative coordinates gives the stated exceptional set. Outside it every positive layer contributes at most one.

Every nonempty positive layer satisfies \(p^j\le M^2\) when \(M\ge2\). If \(p\nmid s\), use \(s\mid M\) and \(Mp^j=a^3+b^3\le s^3\). If \(p\mid s\), put \(q=\mathrm N(\alpha)\mid M\). Then \(s\le2\sqrt q\) gives \(p^j=sq/M\le2\sqrt M\le M^2\). For \(M=1\) there are no positive layers at \(p\ge5\). Thus a finite calculation also decides which candidates truly give multiple representations in a layer.

In particular, a square-free \(n\) with two different unordered representations must be exceptional for the cofactor \(n/p\) at **every** prime \(p\ge5\) dividing it. More generally, any prime \(p\ge5\) with \(3\nmid v_p(n)\) outside its cofactor’s exceptional set gives \(R(n)\le2\lceil v_p(n)/3\rceil\).

**Multiplicity over all prime powers of a fixed cofactor.** Let \(B_M(p,j)\) count unordered representations of \(Mp^j\) in which \(p\) does not divide both coordinates. For every integer \(r\ge2\),

\[
 \#\{(p,j):p\nmid6M,\ j\ge1,\ B_M(p,j)\ge r\}
     \ll \frac{L^2}{r^3}+\frac{L}{r}.
\]

Across all \((p,j)\), at most \(L\) representations have \(p\mid a+b\), since their \(\alpha\in Z_M\) determine the layer and the pair. Thus at most \(2L/r\) layers have at least \(r/2\) representations of this kind. In each remaining layer counted on the left, more than \(r/2\) distinct lines pass through \(\pi^j\). Points from different layers are distinct because their norms differ. For \(r\ge4\), the Szemerédi–Trotter bound on points incident to at least \(t\ge2\) of \(L\) real lines gives the formula with \(t=\lfloor r/2\rfloor+1\). For \(r=2,3\), count the at most \(L\) layers with any representation of the first kind, then pairs of intersecting lines. In particular, outside at most \(O(L^2/r^3+L/r)\) primes, every \(k\) satisfies \(U(Mp^k)\le(r-1)\lceil k/3\rceil+\mathbf1_{3\mid k}U(M)\). [Szemerédi–Trotter incidence theorem](https://terrytao.wordpress.com/2009/06/12/the-szemeredi-trotter-theorem-and-the-cell-decomposition/)

There is also a bound at **every** \(p\nmid6M\), including exceptional primes,

\[
                       U(Mp^k)\le2\tau(M),
\]

where \(\tau(M)\) counts positive divisors. In any layer with \(p\nmid s\), including \(j=0\), the divisor \(s\mid M\) determines \(j\) because \(s^3/4\le Mp^j\le s^3\) and \(p\ge5\). For a layer with \(p\mid s\), put \(q=\mathrm N(\alpha)\mid M\). Then \(s=(M/q)p^j\) lies in \([\sqrt q,2\sqrt q]\), which again determines \(j\) for a fixed \(q\). In either case \(s\) and \(q\) determine the unordered pair via \(ab=(s^2-q)/3\). There are at most \(\tau(M)\) choices in each case.

For \(M=91\), the 54 lines and the trace values give the candidate set \(\{11,17,19,37,109,307,1423,6991\}\). Testing its layers up to \(p^j\le91^2\) leaves **exactly one prime**, \(19\), with two representations in a positive layer. Indeed \(91\cdot19=1729=1^3+12^3=9^3+10^3\). The theorem's inequality therefore holds for every \(p\nmid546\) other than \(19\), for all \(k\ge1\). Exact divisor enumeration also checks the generic and all-prime cofactor inequalities on their respective domains for all 13,272 triples \(1\le M\le100\), \(5\le p\le100\) prime with \(p\nmid M\), and \(1\le k\le6\). [Verification script](../code/verify-example.mjs)

## Exactly one representation with many primes dividing both parts

Let \(M\) be the product of the first \(h\) primes \(p_j\equiv1\bmod3\). For every sufficiently large \(h\), there are at least \(M^{7-o(1)}\) different integers \(n\asymp M^{15}\) such that

\[
 R(n)=2,\qquad v_{p_j}(n)=4\ (1\le j\le h),\qquad
 q\equiv1\pmod3\text{ for every prime }q\mid n .
\]

Thus, writing \(n=dm^3\) with \(d\) cube-free, all \(h\) primes divide both \(d\) and \(m\), and \(m\) has at least \(2^h\) divisors. Here \(h\sim\log n/(15\log\log n)\). Each of these \(n\) has exactly one occupied divisor in the earlier project's denominator count.

Take a prime \(\ell\equiv1\bmod3\) between \(M^3\) and \(2M^3\), set \(s=M\ell\), and choose \(s/4\le t\le s/3\) coprime to \(s\). Form the unordered pair \((Mt,M(s-t))\). There are \(M^{3-o(1)}\) choices for \(\ell\) by the prime number theorem in the fixed progression. For each one, inclusion–exclusion gives \(\phi(s)/12+O(\tau(s))\) choices for \(t\). Here \(\phi(s)/s\ge1/(2(h+1))\), since \(p_j\ge j+1\), and \(\tau(s)=2^{h+1}\). The number of distinct candidate pairs is at least \(M^{7-o(1)}\), since their sum determines \(s\) and their smaller coordinate determines \(t\). [Prime number theorem in arithmetic progressions](https://kskedlaya.org/ant/chap-primes-in-ap.html)

Their cube sums are \(n=M^3sQ\asymp M^{15}\), where \(Q=3t^2-3st+s^2\). Each \(p_j\) divides \(s\) once and does not divide \(Q\). No prime congruent to \(2\bmod3\) divides the Eisenstein norm \(Q=\mathrm N(t+\omega(s-t))\), since such a prime would divide both \(t\) and \(s-t\). Also \(3\nmid Q\). This proves the factorization assertions.

Heath-Brown's corollary bounds the number of integers up to \(Y\) with two distinct unordered nonnegative representations by \(O_\epsilon(Y^{4/9+\epsilon})\). Each integer supports at most \(\tau(n)\) unordered pairs, since their sum divides \(n\) and determines the pair. The divisor bound \(\tau(n)=n^{o(1)}\) therefore puts the number of candidate pairs at integers with a second representation at most \(M^{20/3+o(1)}\). The exponent \(20/3\) is strictly smaller than \(7\). Every surviving pair has unequal positive coordinates and gives its own integer with \(R(n)=2\). Equivalently, the proportion of candidates with a second representation is \(O_\delta(M^{-\delta})\) for each fixed \(\delta<1/3\). [Heath-Brown, corollary on sums of two cubes](https://doi.org/10.4064/aa-79-1-17-30)

## One residue class determines the slope

Write \(\omega=e^{2\pi i/3}\), \(\mathcal O=\mathbb Z[\omega]\), and let \(\mu_6\) be its six units. A rational prime \(q\equiv1\pmod3\) splits as \(q=\pi_q\bar\pi_q\). Choose one generator and put \(u_q=\pi_q/\bar\pi_q\). Denote the set of split prime divisors of \(n\) by \(S_1(n)\).

**Theorem.** Suppose \(P\ge5\) is a prime congruent to \(2\pmod3\) with \(3\nmid v_P(n)\). Choose \(T\subseteq S_1(n)\). If the map

\[
 (k_q)_{q\in T}\longmapsto\left[\prod_{q\in T}u_q^{k_q}\bmod P\right]
 \quad\text{in }(\mathcal O/P\mathcal O)^\times/\mu_6,
 \qquad |k_q|\le v_q(n),
\]

is injective on the indicated integer box, then

\[
                    R(n)\le\prod_{q\in S_1(n)\setminus T}(2v_q(n)+1).                 \tag{1}
\]

To prove this, put \((x,y)=g(a,b)\) with \(\gcd(a,b)=1\), and let \(\alpha=a+\omega b\). We have \(n=g^3(a+b)\alpha\bar\alpha\). By unique factorization in the Euclidean domain \(\mathcal O\),

\[
 z=\alpha/\bar\alpha=\eta\prod_{q\in S_1(n)}u_q^{k_q},\qquad \eta\in\mu_6,\qquad |k_q|\le v_q(n).
\]

Inert and ramified prime ideals are fixed by conjugation, so their valuations cancel. At a split prime the difference of the two valuations has absolute value at most \(v_q(\alpha\bar\alpha)\). Since \(3\nmid v_P(n)\), the prime \(P\) divides \(a^3+b^3\). Neither coordinate vanishes modulo \(P\), and cubing is bijective on \(\mathbb F_P^\times\), hence \(a\equiv-b\pmod P\). This forces \(z\equiv(\omega-1)/(\bar\omega-1)=-\omega\pmod P\).

Fix the exponents outside \(T\). The injectivity assumption now determines every exponent in \(T\). The residue \(-\omega\) also determines \(\eta\), since reduction is injective on \(\mu_6\) at \(P\ge5\). Two pairs with the same \(z\) have \(\alpha/\alpha'\) fixed by conjugation and therefore rational. They have the same slope, and \(n\) fixes their positive scale. This proves (1). The hypothesis on \(P\) excludes the axial pairs, which occur only at perfect cubes.

For example, \(n=35\,131\,793\,669\,480\,646\,047=521\cdot7^4\cdot13^4\cdot983324887\) has exactly two ordered representations. For each of its 100 divisors \(s\mid n\), an unordered pair requires \((4n/s-s^2)/3=t^2\) for an integer \(0\le t\le s\) of the same parity as \(s\). Checking these gives the sole unordered pair \((1\,078\,714,3\,235\,687)\). [Exact verification script](../code/verify-example.mjs)

## Constructing inputs with many common prime factors

Take the first \(h\) primes \(p_j\equiv1\pmod3\), put \(M=\prod_{j\le h}p_j\), and initially fix the exponent limit \(E=4\). There is an inert prime \(P\in[e^{C_1h},2e^{C_1h}]\) for which the map in (1) is injective on \([-E,E]^h\), for an absolute \(C_1\) and all large \(h\). Here is an explicit way to exclude every possible collision. For each nonzero \(v\in[-2E,2E]^h\cap\mathbb Z^h\), write \(A_v=\prod_j\pi_j^{\max(v_j,0)}\bar\pi_j^{\max(-v_j,0)}\) and \(B_v=\bar A_v\). The integer \(N_{\mathbb Q(\omega)/\mathbb Q}(A_v^6-B_v^6)\) is nonzero because the two terms have different valuations at some \(\pi_j\). Any prime permitting the collision divides this integer. Its logarithm in absolute value is \(O(E\log(2M))\), so the logarithm of the entire exceptional product is \(O((4E+1)^h E\log(2M))\). The sum of \(\log P\) over inert primes in \([Y,2Y]\) is asymptotic to \(Y/2\). Choosing \(Y=e^{C_1h}\) with \(C_1>\log17\) gives the assertion. Also \(p_h\sim2h\log h\) and \(\log M\sim h\log h\). ([Prime number theorem for fixed arithmetic progressions](https://kskedlaya.org/ant/chap-primes-in-ap.html))

Set \(b=\lfloor h/\log h\rfloor\) and \(S=P\prod_{j\le b}p_j\). Choose an integer \(S/4\le t\le S/3\), and put

\[
 Q=3t^2-3St+S^2,\qquad n=M^3 S Q=(Mt)^3+\big(M(S-t)\big)^3.
\]

We can choose \(t\) so that \(Q\) is coprime to \(PM\) and \(\Omega(Q)\le 2/\delta\), where \(\Omega\) counts prime factors with multiplicity and \(\delta>0\) is absolute. Indeed, the polynomial has no roots modulo 2 or 3, and at most two roots modulo any other prime. For square-free \(k\), its root count \(\rho(k)\) is multiplicative. The number of \(t\) in the interval with \(k\mid Q\) is \((S/12)\rho(k)/k+O(\rho(k))\). The sieve has dimension at most two by \(\rho(p)\le2\) and Mertens’ product estimate. Its total remainder up to \(D=S^{1/2}\) is \(O(D\log D)\), since \(\rho(k)\le\tau(k)\). The lower-bound sieve at \(z=S^\delta\), with \(\delta\) sufficiently small that \(\log D/\log z\) is a sufficiently large absolute constant, therefore leaves \(\gg S/(\log S)^2\) choices with no prime below \(z\) dividing \(Q\). All \(p_j<z\) for large \(h\). Removing multiples of \(P\) costs at most \(O(S/P+1)\), negligible here, and ensures \(P\nmid Q\), since \(Q\equiv3t^2\pmod P\). Finally \(Q<S^2\), giving the claimed bound on \(\Omega(Q)\). ([Tao, fundamental lemma of sieve theory, Lemma 17](https://terrytao.wordpress.com/2015/01/21/254a-notes-4-some-sieve-theory/))

Now \(v_P(n)=1\) and \(v_{p_j}(n)=4\) for \(j\le b\), or 3 for \(j>b\). Applying (1) and \(2e+1\le3^e\) gives **\(2\le R(n)\le3^{2/\delta}\)**. Write \(n=dm^3\) with \(d\) cube-free. Each of the first \(b\) split primes divides both \(d\) and \(m\), while every one of the \(h\) primes occurs exactly once in \(m\). Hence \(\tau(m)\ge2^h\). Here \(\log S=\Theta(h)\), \(\log n\sim3h\log h\), and every exact prime power dividing \(n\) is at most \(\exp(O(h))=n^{o(1)}\). In particular \(b\sim\log n/(3(\log\log n)^2)\). Alternatively, taking \(b=h\) makes all \(h\) primes divide both parts and gives \(h\sim\log n/(6\log\log n)\), with the same constant bound on \(R(n)\).

## All prime divisors can be split

Choose \(P\equiv1\pmod3\) instead, outside the \(p_j\). At a prime ideal \(\mathfrak p\mid P\) require reduction modulo \(\mu_6\) to be injective on products of **all \(2h\) generators** \(\pi_j,\bar\pi_j\) with exponents in \([-4,4]\). For each nonzero difference vector in \([-8,8]^{2h}\), form the numerator and denominator \(A,B\) of the generator product from its positive and negative exponents. They have disjoint ideal support, giving \(A^6\ne B^6\). Exclude primes dividing \(N(A^6-B^6)\). With at most \(17^{2h}\) factors, the same argument selects a split \(P\in[e^{C_2 h},2e^{C_2 h}]\) for sufficiently large fixed \(C_2\). The sieve still gives \(Q\) coprime to \(PM\), hence \(\gcd(t,S)=1\). Since \(Q\) is the norm of \(t+\omega(S-t)\), an inert divisor of \(Q\) would divide both \(t\) and \(S-t\). Also \(3\nmid Q\), so every prime dividing \(n\) is split.

For a representation put \(U=x+y,\ V=\omega(x+\omega y),\ W=\bar V\). Then \(U+V+W=0\) and \(UVW=n\). Exactly one term vanishes modulo \(\mathfrak p\) since \(v_P(n)=1\). Fix its label and let \(z'\) be the ratio of the other two terms, in a fixed order. We have \(z'\equiv-1\pmod{\mathfrak p}\). The valuations of \(z'\) above \(P\) are determined by the label, since conjugation fixes \(U\) and swaps \(V,W\). Freeze also both valuations above each residual \(q^e\parallel Q\), with at most \((2e+1)^2\) possibilities. After these choices, two ratios can differ only by a unit and a product of the \(2h\) designated generators. Their reductions agree. The chosen injectivity fixes their exponent vectors, and then their units agree as well. A ratio of any two of \(U,V,W\) determines \(x:y\) because the three linear forms are pairwise nonproportional. This gives **\(2\le R(n)\le3\cdot9^{\Omega(Q)}\)**, with the same two choices of \(b\) and the same prime-count asymptotics. For general all-split inputs with \(e_P=v_P(n)\) prime to three, the same estimate acquires a factor at most \(1+\lfloor e_P/3\rfloor\) upon fixing the exponent \(e_P-3v_P(\gcd(x,y))\) on the primitive slope and using the product of \((2v_q(n)+1)^2\) over the remaining split primes.

A finite example of the split-prime criterion is \(n=258113162190240993141253657=7^4\cdot13^4\cdot101281\cdot37163499405577\). At \(P=101281\) take \(\omega\equiv50219\). The \(9^4=6561\) products from the four generators \(3+\omega,3+\bar\omega,4+\omega,4+\bar\omega\), with exponents in \([-4,4]\), give distinct classes modulo \(\mu_6\). Testing all 100 divisors gives the sole unordered pair \((209677104,629030857)\). [Exact verification script](../code/verify-example.mjs)

## The criterion also permits unrestricted valuations

For each \(h\) repeat the prime selection with \(E_h=\lceil e^h\rceil\). The exceptional-product estimate gives an inert \(P=P(h)\le\exp(O(h^2))\). Fix \(b_0\). For **every** \(n\) with \(3\nmid v_P(n)\) and at most \(b_0\) split prime divisors outside \(\{p_1,\ldots,p_h\}\), there is a bound \(R(n)\ll_{b_0}(1+\log n)^{C(b_0)}\). When all designated exponents are at most \(E_h\), (1) bounds the count by \((1+2\log_2 n)^{b_0}\). Here and throughout, missing primes have exponent zero.

For the other case, let \(s=|S_1(n)|\). The project's unit-equation bound \(R(n)\le C_0^{s+1}\), with absolute \(C_0\), follows as follows. Use \(\alpha=x+\omega y\) for the original pair. Its quotient \(z=\alpha/\bar\alpha\) is unchanged by division by the gcd. Write \(z=z_0 u^3\) using at most \(6\cdot3^s\) representatives, by reducing split exponents modulo three. The identity \(n=-\omega^2\bar\alpha^3 z(1+\omega^2 z)\) gives \(w^3=1+\omega^2 z\) for \(w=c/(\bar\alpha u)\), where \(c^3=-n/(\omega^2 z_0)\). For each fixed \(z_0\) this takes place in \(L=\mathbb Q(\omega,c)\) of degree at most six. Outside the primes over 3 and the \(s\) split primes, \(w\) is integral and \((w-1)(w-\omega)(w-\omega^2)=\omega^2z\) is a unit. Thus \((w-1)/(\omega-1)\) and \(-(w-\omega)/(\omega-1)\) are units outside those primes and sum to one. The unit group has rank \(O(s+1)\), so the Beukers–Schlickewei theorem gives \(\exp(O(s+1))\) choices for \(w\). Each \(w\) determines \(z\), and hence the representation. If an exponent exceeds \(E_h\), then \(\log n\ge e^h\) and \(s\le h+b_0\), proving the claimed logarithmic-power bound in this last case. ([Beukers and Schlickewei, Theorem 1.1](https://www.impan.pl/en/publishing-house/journals-and-series/acta-arithmetica/all/78/2/109078/the-equation-x-y-1-in-finitely-generated-groups))

## A conditional proof for arbitrary integers

If every prime of \(d\) is split, no inert \(P\) satisfies (1). The split-prime construction works by choosing \(P\) *after* the other primes so that all the required classes are distinct. For an arbitrary integer the permissible \(P\) are already fixed. Their residue groups can be too small to distinguish the exponent vectors. The cofactor bound has a related limitation. Each time one removes a prime from a fixed integer, the cofactor changes. The estimate for the number of exceptional primes for one cofactor leaves open the possibility that every eligible prime of the integer is exceptional for its own cofactor. The incidence bound and Heath-Brown's count both allow isolated integers with high multiplicity.

One established conjecture supplies a complete conditional proof. On the fixed curve \(E:X^3+Y^3=Z^3\), a representation gives \((x/\sqrt[3]n,y/\sqrt[3]n)\) over \(K_d=\mathbb Q(\sqrt[3]d)\). The coordinate \(u=X/Z\) has pole divisor linearly equivalent to \(3O\), with \(O=[1:-1:0]\). Consequently \(3\hat h=h(u)+O_E(1)\) and \(3h(u)=h(x^3/n)\le\log n\). Northcott’s theorem gives an absolute positive lower bound for nonzero canonical heights on \(E\) in degree at most three, and a uniform bound on the torsion count. Packing the points in the Euclidean norm \(\sqrt{\hat h}\) gives \(R(n)\le T_E(1+c_E\sqrt{1+\log n})^{\operatorname{rank} E(K_d)}\). Pasten’s Theorem 3.3 deduces a uniform bound for these ranks from his weak logarithmic-error Conjecture 2.3 for this one elliptic curve in degree three. That logarithmic-error estimate remains the assumption. Priority for the unconditional family and criterion has not been established. ([Silverman on cubic twists](https://doi.org/10.1080/00029890.1993.11990409), [Pasten, Theorem 3.3](https://arxiv.org/html/1805.11205v2#S3))
