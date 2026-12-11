# Choosing a smaller clearing multiplier for sums of two cubes

Write \(n=dm^3\), with \(d>0\) cube-free and \(b=\frac13\log d\). Each positive representation gives a rational point \(P\) on \(u^3+v^3=d\) of reduced denominator \(q_P=W(P)\mid m\). For a nonempty set \(T\) of these points define \(M=|T|\), \(m_T=\operatorname{lcm}_{P\in T}q_P\), and

\[
 D(T)=\frac{b+M^{-1}\sum_{P\in T}\log q_P}{b+\log m_T}.
\]

We assume \(b+\log m_T>0\). Choosing the least clearing multiplier maximizes this ratio, and \(D(T)\ge 1/M\) because \(\log m_T\le\sum_{P\in T}\log q_P\). The fourfold Vojta argument bounds \(M\) whenever \(D(T)\ge\theta>0\) is fixed. Can a large fiber produce a large such subset by a sequence of choices of smaller multipliers? Two obstructions concern genuine points and a third concerns what divisor incidences alone can prove.

## Every subfamily on a rational cyclic subgroup

For points on any one rational cyclic subgroup of positive rank, with an absolute implied constant,

\[
 \sum_{P\in T}(b+\log q_P)\ll b+\log m_T,\qquad
 \frac1M\le D(T)\ll\frac1M. \tag{1}
\]

Choose a generator \(P_0\) of the subgroup and let \(H=\widehat h(\phi P_0)\), where \(\phi(u,v)=(-uv,u^3)\) maps to \(Y^2-dY=X^3\). For every \(j\ge1\), assign the weight \(w_j\) obtained by summing \(\log p\) over prime-power levels \(p^e\) that first divide \(W(jP_0)\) at index \(j\). Each level occurs precisely on multiples of its first index, by the formal subgroup filtration. For every \(j\ge j_0\) on the positive arc, with an absolute \(j_0\), the rank-one estimate gives

\[
 w_j\gg j^2H,\qquad b+\log W(jP_0)\ll j^2H.
\]

Indeed \(H\gg\log(2d)\), and subtracting the weights at indices \(j/\ell\) for prime divisors \(\ell\mid j\) costs at most \(j^2H\sum_{\ell}\ell^{-2}+O((1+\omega(j))\log(2d))\). The sum of reciprocal prime squares is less than one. For the represented indices, \(\sum w_j\le\log m_T\) since their first levels are disjoint. Each absolute index occurs at most twice, from \(jP_0\) and \(-jP_0\). The bounded number of indices \(j<j_0\) contributes \(O(b+\log m_T)\). This proves (1). [Rank-one denominator argument and lower construction](arithmetic.md) · [Everest, Ingram and Stevens](https://arxiv.org/html/math/0703553)

For any fixed positive-rank-one twist there are full representation fibers of unbounded size \(R(dm^3)\asymp_d(\log m)^{1/3}\) along a sequence. Formula (1) holds simultaneously for every subfamily of every such fiber. Thus even for complete arithmetic fibers a positive fixed \(\theta\) can permit only boundedly many points after any number of changes of multiplier.

## Translated boxes on genuine higher-rank twists

Fix \(d\), independent \(P_1,\ldots,P_r\), and \(J\to\infty\). Take the positive points \(S_J\) in the box

\[
 T_J+\sum_{i=1}^r j_iP_i,\qquad
 T_J=\lceil J\log J\rceil P_1,\qquad 0\le j_i<J.
\]

There are \(\asymp J^r\) such points. Translation preserves the absolute values of all exponential sums for characters of the real elliptic circle, so the positive arc has a fixed lower density. The square root of the canonical height is a norm on the free lattice. Thus \(\log W(P)\asymp J^2\log^2 J\) on \(S_J\), whereas \(\log W(P-Q)\ll J^2\) for distinct \(P,Q\in S_J\). Constants here and below may depend on \(d,P_1,\ldots,P_r\). The formal subgroup condition gives

\[
 \gcd(W(P),W(Q))\mid W(P-Q).
\]

For any \(T\subset S_J\) with \(M=|T|\ge1\), give each level \(p^e\mid m_T\) weight \(\log p\) and let \(n_{p,e}\) count its occurrences in \(T\). Put \(A=J^2\log^2J\) and \(B=J^2\). Then \(\sum(\log p)n_{p,e}\asymp MA\), while its second-moment counterpart satisfies

\[
 \sum(\log p)n_{p,e}^2=
 \sum_{P,Q\in T}\log\gcd(W(P),W(Q))\ll MA+M^2 B.
\]

Cauchy–Schwarz yields \(\log m_T\gg MA/(1+MB/A)\). In particular

\[
 D(T)\ll M^{-1}+(\log J)^{-2}. \tag{2}
\]

The exact translated-box estimate gives \(\log m_{S_J}\asymp J^{r+2}\log^2 J\). Consequently these genuine sets can have size

\[
 |S_J|\asymp\frac{(\log m_{S_J})^{r/(r+2)}}
 {(\log\log m_{S_J})^{2r/(r+2)}}.
\]

Any fixed positive threshold for \(D(T)\) retains \(O_\theta(1)\) of them for large \(J\). The higher-rank construction concerns subsets of complete representation fibers. The rank-one result above applies to entire fibers. [Translated-box theorem and proof](cm-denominator-nets.md)

## A superpolynomial family of square-free divisors

Let \(s\) tend to infinity through primes, and take \(k=\lfloor\sqrt{s}\rfloor\). Label \(\mathbb F_s^2\) with \(s^2\) distinct rational primes \(p_{x,y}\equiv1\bmod3\) in \([Y,2Y]\), where \(Y\asymp s^2\log s\). The prime number theorem for the fixed progression \(1\bmod3\) provides that many labels when the implicit constant is large enough. Set \(m=\prod_{x,y}p_{x,y}\), and for all \(s^k\) polynomials \(f\in\mathbb F_s[X]\) of degree \(<k\) put

\[
 q_f=\prod_{x\in\mathbb F_s} p_{x,f(x)}.
\]

Each divisor is square-free, contains only split primes, and occurs once. The constant polynomials cover the ground set, so \(m\) is already the least common multiple. Distinct polynomial graphs intersect in at most \(k-1\) points, by the bound on roots in a field. [Reed and Solomon, polynomial evaluation codes](https://doi.org/10.1137/0108018)

For a subfamily \(T\) of \(M\) graphs, the sum of the coordinate occurrence counts is \(Ms\), and their squared sum is at most \(Ms+M(M-1)(k-1)\). Therefore Cauchy–Schwarz bounds the size of their union from below by \(Ms^2/(s+(M-1)(k-1))\). For any \(b\ge0\), taking \(m_T=\operatorname{lcm}_{f\in T}q_f\) gives

\[
 \frac{b+M^{-1}\sum_{f\in T}\log q_f}{b+\log m_T}
 \le
 \frac{b+s\log(2Y)}{s\log Y}
 \left(\frac1M+\frac{k-1}{s}\right). \tag{3}
\]

In particular for fixed \(b\) every choice of \(T\) with a fixed positive threshold \(\theta\) has \(M=O(1/\theta)\) for sufficiently large \(s\). The original cardinality \(s^{\lfloor\sqrt s\rfloor}\) exceeds every power of \(\log m\asymp s^2\log s\). Choosing divisors one after the other cannot improve on (3), which already ranges over all terminal subfamilies and gives each its optimal multiplier. For the whole family \(D\asymp1/s\), so a bound on its size uniform down to those moving thresholds would have to grow superpolynomially in \(1/\theta\) in this model.

There is also a subgroup realization of each local incidence. Associate to \(f=\sum_{j=0}^{k-1}a_jX^j\) the integer vector \(v_f=(1,a_0,\ldots,a_{k-1})\), choosing residues from \(0,\ldots,s-1\). For each \((x,y)\), give \(\mathbb Z^{k+1}\) the index-\(s\) kernel of the surjective linear form

\[
 v\longmapsto \sum_{j=0}^{k-1}v_{j+1}x^j-yv_0\pmod s .
\]

Membership equals \(p_{x,y}\mid q_f\). Every shared prime level persists under differences of its vectors. This realizes the subgroup and distinct-denominator constraints. Elliptic realizability and the uniform canonical-height formula for this family remain unproved.

All distinct pairs satisfy \(\gcd(q_f,q_g)/\sqrt{q_fq_g}\le(2Y)^{k-1}/Y^s\). Even the sum of all off-diagonal terms tends to zero. Thus these divisors have normalized Gál sum \(s^k+o(1)\), essentially its diagonal minimum. General upper bounds for such sums are compatible with a superpolynomial family of this kind. The intersection of any four distinct graphs also contains at most \(k-1\) prime positions, of total weight \(o(\log q_f)\). [Bondarenko and Seip, GCD sums and complete sets of square-free numbers](https://arxiv.org/abs/1402.0249)

## A divisor model satisfying the sharp quadratic height comparison

There is a stronger abstract example in which every marked denominator also has the correct quadratic height to within one absolute unit. For arbitrarily large primes \(p\equiv1\bmod3\), it has the following properties.

* A rank-\(p\) lattice \(\Lambda\), a positive quadratic form \(H\), a cube-free \(d\) with \(b=\tfrac13\log d\asymp p^2\), and a square-free \(m\) supported on primes \(P\equiv1\bmod3\), with \(\log m\asymp p^7\).
* For every \(P\mid m\) and \(e\ge1\), nested kernel sublattices with cyclic quotient of order \(pP^{e-1}\). Let \(W_*(z)\) record all their valuation levels at the primes of \(m\), including levels deeper than one. Every nonzero \(z\in\Lambda\) satisfies \(b+\log W_*(z)\le H(z)+O(1)\).
* At least \(\exp(c\sqrt p)\) marked vectors \(v\), with pairwise distinct \(q_v=W_*(v)\mid m\) and \(|H(v)-b-\log q_v|\le1\). Every subfamily \(T\) of \(M\) marked vectors satisfies \(D(T)\ll 1/M+1/p\). The constants are absolute.

Thus even a quadratic height with the sharp additive error, together with cyclic formal subgroup filtrations at every prime of the clearing multiplier, admits superpolynomial families. No elliptic curve is constructed here.

**A lattice with many equal-length points in one slice.** Take \(k=\lfloor\sqrt p/4\rfloor\) and \(h=2k-1\). Index \(p\) integer coordinates by \(j=0,\ldots,p-1\), and let \(\Lambda_0\) consist of the vectors \(z\) with \(\sum z_j=0\) and \(\sum z_jj^a\equiv0\bmod p\) for \(1\le a<k\). Every nonzero \(z\in\Lambda_0\) has \(\|z\|_2^2\ge2k=h+1\). Indeed its positive and negative coordinates define two disjoint multisets of the same size \(t=\frac12\sum|z_j|\). If \(t<k\), Newton's identities in characteristic \(p>k\) give both multisets the same monic root polynomial, a contradiction. Finally \(\sum z_j^2\ge\sum|z_j|\). This is the minimum bound for the Craig lattice, and the binary slice below uses the same power-sum method as Bennett, Hhan, Li and Stephens-Davidowitz. [Craig lattice and binary-coset construction, §§2 and 4](https://arxiv.org/pdf/2610.14380)

Among the binary vectors of weight \(h\), some common vector of power sums modulo \(p\) occurs at least

\[
 \binom ph p^{-(k-1)}\ge(p/h)^h p^{-(k-1)}\ge 2^h\sqrt p
\]

times. All these marked vectors lie in \(y+\Lambda_0\) for any one member \(y\). Put \(\Lambda=\Lambda_0+\mathbb Z y\), and \(\ell(z)=(\sum_jz_j)/h\). This lattice has rank \(p\), since \(\Lambda_0\) has finite index in the sum-zero lattice and \(y\) has nonzero coordinate sum. For \(\ell(z)\ne0\), \(\|z\|_2^2\ge h|\ell(z)|\). In particular every nonzero vector has squared norm at least \(h\), and every marked vector has squared norm \(h\) and \(\ell(v)=1\).

**Cyclic quotient kernels.** On \(\Lambda/p\Lambda\simeq\mathbb F_p^p\), choose \(J=p^4\) linear functionals \(L_i\) such that none is a scalar multiple of \(\ell\bmod p\), and every nonzero residue \(z\) satisfies

\[
 \#\{i:L_i(z)=0\}\le (1+1/(4h))J/p. \tag{4}
\]

Independent uniform linear functionals work with positive probability. For a fixed nonzero residue the count is binomial with mean \(p^3\). Its Chernoff upper-tail bound at relative deviation \(1/(4h)\) is \(\exp(-c p^3/h^2)\le\exp(-c'p^2)\). The union bound costs \(p^p\), and the probability of any prohibited scalar multiple is at most \(Jp^{1-p}\). For row \(i\) and symbol \(a\in\mathbb F_p\), use the index-\(p\) kernel of \(L_i-a\ell\).

Take a prime \(r\) with \(p<r<2p\), and assign to the \(Jp\) row-symbol pairs distinct primes

\[
 P\equiv1\bmod 3r,\qquad Y\le P\le Y(1+1/J),\qquad
 e^{p^2}\le Y\le 2e^{p^2}.
\]

The Siegel–Walfisz theorem gives \(\gg X/(\varphi(3r)\log X)\) such progression primes in \([X,2X]\), \(X=e^{p^2}\), since \(3r\ll\sqrt{\log X}\). Partition into \(J\) equal intervals and choose a most populated interval. Its relative width is at most \(1/J\), and it contains more than \(Jp\) progression primes. Set \(m=\prod P\), and choose for \(d\) a product of \(2p\) distinct primes congruent to \(1\bmod3\) in \([e^p,2e^p]\). The fixed-modulus prime number theorem supplies them. Thus \(b\asymp p^2\) and the twist parameter has \(2p\) distinct split factors. Put \(A=J\log Y\), so \(\log m\asymp pA\asymp p^7\). [Thorner and Zaman, uniform prime number theorem in arithmetic progressions](https://arxiv.org/abs/2108.10878)

**All local depths.** Let \(\zeta\) be a primitive \(r\)-th root of unity. Associate to nonzero \(z\) the algebraic integer

\[
 B(z)=\sum_{j=0}^{p-1}z_j\zeta^j\ne0.
\]

Its defining polynomial has degree \(<r-1\). For each labelled prime \(P\), fix one prime ideal \(\mathfrak P\) over \(P\) in \(\mathbb Q(\zeta)\). Its local field is \(\mathbb Q_P\) because \(P\equiv1\bmod r\). Define level \(e\ge1\) by requiring first-kernel membership and \(v_{\mathfrak P}(B(z))\ge e-1\). These are kernels of the map into \(\mathbb Z/p\mathbb Z\times\mathbb Z/P^{e-1}\mathbb Z\) with components \(L_i-a\ell\) and \(B(z)\bmod\mathfrak P^{e-1}\). This map is surjective. The first component is surjective by construction. The index \([\mathbb Z^p:\Lambda]=h[\{z:\sum z_j=0\}:\Lambda_0]\) divides \(hp^{k-1}\), so it is prime to \(P\). The restriction of \(B\) to \(\Lambda\) therefore remains surjective modulo \(P^{e-1}\), since its zeroth coordinate coefficient is \(1\). The targets have coprime orders, giving joint surjectivity. Every quotient is cyclic. At any vector already in the first kernel, multiplication by an integer \(a\ne0\) increases its valuation level by exactly \(v_P(a)\).

Let \(F(z)\) be the sum of \(\log P\) over the first kernels containing \(z\), and define \(W_*(z)\) by also counting all deeper levels. Norms give

\[
 0\le\log W_*(z)-F(z)
 \le \log\big|\operatorname {Norm}(B(z))\big|
 \le (r-1)\log\sum_j |z_j|
 \le 2p\log\|z\|_2^2. \tag{5}
\]

When \(\|z\|_2^2\le2h\), this norm is \(<e^{p^2}\) for sufficiently large \(p\). Thus the difference in (5) is zero throughout that ball. If \(\ell(z)\not\equiv0\bmod p\), precisely one level in each row occurs, so \(A\le F(z)\le A+1\). If \(\ell(z)\equiv0\bmod p\) and \(z\notin p\Lambda\), (4) gives \(F(z)\le(1+1/(4h))(A+1)\). If \(z\in p\Lambda\setminus\{0\}\), then \(F(z)=\log m\le p(A+1)\) and \(\|z\|_2^2\ge p^2h\).

Set \(H(z)=(A+b)\|z\|_2^2/h\). In the ball \(\|z\|_2^2\le2h\), a nonzero vector with \(\ell(z)\equiv0\bmod p\) must have \(\ell(z)=0\) and norm squared at least \(h+1\). The gap \(A/h\) covers the excess \(A/(4h)+O(1)\) in \(F(z)\). All other vectors in that ball have \(F(z)\le A+1\), so \(b+\log W_*(z)\le H(z)+1\). Outside the ball with \(z\notin p\Lambda\), \(b+F(z)\le 3H(z)/4\) for sufficiently large \(p\). In \(p\Lambda\setminus\{0\}\) the same bound follows from \(\|z\|_2^2/h\ge p^2\). Finally \(2p\log\|z\|_2^2\le H(z)/4\) outside the ball, since \(A/h\gg p\) and \(\log t\le t\). This proves the global height inequality for the local data. Every marked vector has \(H(v)=A+b\), \(A\le\log W_*(v)\le A+1\), and no higher levels.

For distinct marked \(v,w\), \(v-w\notin p\Lambda\) by their binary coordinates. They share a label in row \(i\) exactly when \(L_i(v-w)=0\). Equation (4) bounds their common log weight by \(O(A/p)\). It also makes their denominators distinct. The same prime-level Cauchy–Schwarz calculation as in (2), with diagonal weight \(\asymp A\), gives \(D(T)\ll 1/M+1/p\), since \(b/A\ll1/p\). One may include the negative of every marked vector, which repeats each denominator exactly twice and changes only the absolute implied constant. Replacing the product of all labels by the actual least common multiple of the marked denominators preserves the conclusion and can only reduce \(\log m\); the pairwise estimate also gives that this least common multiple has log weight \(\gg pA\).

In fact the signed marked vectors constitute the entire set where \(H(z)=b+\log W_*(z)+O(1)\), for any fixed error bound at least one and all sufficiently large \(p\). Equality \(\|z\|_2^2=h\) forces \(\ell(z)=\pm1\) and equality in \(\sum z_j^2\ge\sum|z_j|\ge|\sum z_j|\). These are exactly the signed binary vectors in the chosen power-sum class. For \(h<\|z\|_2^2\le2h\), the preceding bounds give \(H(z)-b-\log W_*(z)\ge 3A/(4h)-O(1)\). Outside the ball, (5) is at most \(H(z)/8\) for sufficiently large \(p\), and the gap is at least \(H(z)/8\).

**Extension to complex multiplication.** The same local data admit the action of \(\mathbb Z[\omega]\), \(\omega^2+\omega+1=0\), with the expected quadratic scaling. On \(\Lambda_{\rm CM}=\Lambda+\omega\Lambda\) give \(Z=z+w\omega\) the squared norm

\[
 Q(Z)=\tfrac12(\|z\|_2^2+\|w\|_2^2+\|z-w\|_2^2)
\]

and height \(H_{\rm CM}=(A+b)Q/h\). For \(Z\ne0\), at least two of the three summands are at least \(h\), so \(Q\ge h\). Equality forces a unit times a signed marked vector. Choose a prime \(\pi\mid p\) in \(\mathbb Z[\omega]\) of norm \(p\). Use \(z+(\omega\bmod\pi)w\in\Lambda/p\Lambda\) for the first kernels, and \(B(z)+\omega B(w)\) at a prime of \(\mathbb Q(\omega,\zeta)\) above each \(P\) for the deeper ones. Choose it over the original prime of \(\mathbb Q(\zeta)\), which is possible since \(P\equiv1\bmod3r\) splits completely. The polynomial determining \(B(z)+\omega B(w)\) is nonzero of degree \(<r-1\) over \(\mathbb Q(\omega)\). The extension \(\mathbb Q(\omega,\zeta)/\mathbb Q(\omega)\) has degree \(r-1\) since \(3\) and \(r\) are coprime. The kernels therefore have finite depth at every nonzero \(Z\), and multiplication by \(\omega\) preserves them. Their quotients retain the same cyclic orders, since their rational restrictions were surjective.

The full first-level weight \(p(A+O(1))\) can occur for a vector reducing to zero modulo \(\pi\). Such a vector belongs to \(\pi\Lambda_{\rm CM}\) by freeness over \(\mathbb Z[\omega]\), hence \(Q(Z)\ge ph\) because \(Q(\pi V)=pQ(V)\). For any other vector its first-level weight is at most \((1+1/(4h))(A+1)\) by (4). At the minimum, the signed marked vectors and their units have unit \(\ell\)-value modulo \(\pi\) and record just \(A+O(1)\). Every larger value of the integer \(Q\) exceeds \(h\) by at least one. The extra log weight at higher levels is bounded by \(2(r-1)\log(\sum_j|z_j|+\sum_j|w_j|)\) using the cyclotomic norm. It vanishes for \(Q\le 2ph\), since \(\sum_j|z_j|+\sum_j|w_j|\le 2Q\) and every label exceeds \(e^{p^2}\). For \(Q>2ph\), the full first-level weight is at most \(p(A+1)\), whereas the norm contribution is \(O(p\log(2Q))\). These estimates give \(b+\log W_*(Z)\le H_{\rm CM}(Z)+O(1)\) throughout; at a vector divisible by \(\pi\) with \(Q\le2ph\), the margin \((p-1)b\gg p\) absorbs the \(O(p)\) label variation. Thus even the height and subgroup estimates on the doubled lattice used in the complex multiplication counting argument are compatible with this family.

The construction leaves open an arithmetic restriction applying to large collections on a single elliptic curve, or one involving primes outside the chosen multiplier. A counterexample to Erdős's conjecture would require actual representations on the same cubic twist.
