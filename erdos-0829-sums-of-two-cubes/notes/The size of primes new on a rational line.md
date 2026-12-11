# The size of primes new on a rational line

Every signed multiple \(jG\) with \(j\ge3\) has a good split prime new in its Fermat denominator and in the corresponding Mordell abscissa numerator. At \(j=2\) the unique exception up to sign is \(G=(2,-1)\) on \(F_7\). This gives the sharp uniform supremum two in the numerator question of Everest, Ingram and Stevens. It applies to every rational line in every ambient rank. [Exact primitive product](#exact-primitive-weight-on-a-signed-rational-line) · [Proof of the sharp bound](#the-sharp-exceptional-index-on-every-rational-line)

Let \(d>0\) be cube-free, \(G\) a generator of a saturated rational line on \(F_d:x^3+y^3=d\), and \(P=[j]G\) positive. Write \(Y=H(P)=3\widehat h_{F_d}(P)\). Unconditionally, for \(j\ge2\) and \(Y>C\log(2d)\), some good split prime \(p\), with \(e=v_p(q(P))\), first occurs at index \(j\) and satisfies both
\[
 p\gg \frac{j^2}{(\log(2j))^B},\qquad
 p^e\gg\frac{Yj^2}{\log(2+Y)(\log(2j))^B}.                         \tag{A}
\]
Here and below the constants \(B,C\) and the implied constants can be taken absolute. For prime-power \(j\), both factors \((\log(2j))^B\) can be omitted. In particular unconditional ordinary primes of size \(\gg j^2\) occur for every sufficiently high positive prime-power multiple, even in arbitrarily high rational rank. The minimum in this assertion is taken along the specified rational line.

Under rational \(abc\), for any \(j\ge1\) and \(Y>C\log(2d)\), some prime \(p\equiv1\bmod3\), \(p\nmid d\), occurs exactly once in the denominator of \(P\), first occurs at index \(j\) on the line, and satisfies
\[
                   p\ \ge\ \frac{cYj^2}{\log(2+Y)(\log(2j))^B}.       \tag{1}
\]
In particular on every fixed line this gives \(p\gg_{d,G} j^4/(\log(2j))^{B+1}\) for its sufficiently large positive multiples. When \(j\) is a prime power the factor \((\log(2j))^B\) can be omitted in (1). With the bounded-degree Vojta assumption of the companion note, the same lower bound survives the deletion of the denominators of *any fixed number* \(k\) of other points \(W\ne\pm P\) with \(H(W)\le Y\), after replacing the height cutoff by \(C_k\log(2d)\).

Akbary and Yazdani obtain a \(j^{3-\epsilon}\) greatest-prime bound under \(abc\) on general denominator sequences at \(j\)-invariant zero or 1728. Their estimate uses divisibility of the finite group order. Here the split-prime weight supplied by the positive Fermat sector lets one use the annihilator of the reduced point under complex multiplication. [Akbary–Yazdani, Theorem 1.9 and Lemma 3.3](https://arxiv.org/pdf/1505.06500#page=5) · [Split primes of exponent one new on the line](Which%20shorter%20points%20can%20cover%20a%20denominator.md#how-much-of-a-denominator-is-new-on-its-own-line)

## The missing factors of the annihilator

Write \(\mathcal O=\mathbb Z[\omega]\), \(\omega^2+\omega+1=0\). On \(E'_d:y^2-dy=x^3\) one has \([\omega](x,y)=(\omega x,y)\). Let \(A\) be the image of \(G\) under the degree-three rational isogeny, so that \(H(G)=\widehat h(A)\). First work with the split good primes of exact exponent one retained by the companion lemma under \(abc\), giving a set \(S\) with \(\sum_{p\in S}\log p\ge c_0Y\). For each \(p\in S\), choose one prime of \(\mathbb Q(\omega)\) above \(p\). The reduction \(\bar A\) has exact additive order \(j\) because the kernel of reduction is the first denominator level.

The ideal \(\mathfrak a_p=\operatorname{Ann}_{\mathcal O}(\bar A)\) contains \((j)\). Write \(\mathfrak b_p=(j)\mathfrak a_p^{-1}\), so \(N\mathfrak a_p\,N\mathfrak b_p=j^2\). We claim
\[
 \sum_{p\in S}(\log p)\log N\mathfrak b_p
 \ \ll\ Y\left(1+\sum_{\substack{\ell\mid j\\\ell\equiv1\bmod3}}
                              \frac{\log\ell}{\ell-1}\right).          \tag{2}
\]
All weights are nonnegative, so the same upper bound holds on every subset of \(S\).

If \(\ell^e\parallel j\) is inert in \(\mathcal O\), the power of \((\ell)\) in \(\mathfrak a_p\) is exactly \(e\). Indeed \(\mathfrak a_p\cap\mathbb Z=(j)\). For \(\ell=3\) the exponent at \(1-\omega\) is \(2e-1\) or \(2e\), so this prime costs at most \(\log3\) in \(\log N\mathfrak b_p\). If \(\ell=\lambda\bar\lambda\) splits, with integral generators of norm \(\ell\), the two exponents in \(\mathfrak a_p\) have maximum \(e\). Whenever the exponent of \((\lambda)\) in \(\mathfrak b_p\) is at least \(h\), the point
\[
                             Z=[j/\lambda^h]A
\]
reduces to \(O\) at the chosen prime above \(p\). It is nonzero in characteristic zero and has canonical height \(Y/\ell^h\). Scale to the fixed \(E'_1\) over \(\mathbb Q(\omega,\sqrt[3]d)\), of degree at most six. The scaling uses units at \(p\). At a chosen place above each such \(p\) the pole of the abscissa therefore contributes at least \(\log p/6\) to the global half-height of that abscissa. The latter is at most \(Y/\ell^h+O(1)\) with an absolute constant on the fixed curve. Consequently the **sum** of the \(\log p\) with this deficiency is \(O(Y/\ell^h+1)\). The same estimate holds for \(\bar\lambda\). [Canonical height under CM and formal reductions](cm-denominator-nets.md#counting-local-subgroups-by-their-index) · [CM division indexed by ideals](https://msp.org/ant/2008/2-2/ant-v2-n2-p04-s.pdf)

Multiply by \(\log\ell\), sum over \(1\le h\le e\), both prime ideals, and all split \(\ell\mid j\). The geometric sums give the prime sum in (2) and the constant terms cost \(O(\log(2j))\). The ramified term costs \(O(Y)\) since \(\sum_{p\in S}\log p\le\log q(P)\ll Y\) in the stated height range. Finally \(j^2\ll Y/\log(2d)\). This proves (2).

The prime sum in (2) is \(O(1+\log\log(3j))\). Split at \(\log(3j)\). Use the elementary Chebyshev bound and partial summation below this cutoff. Above it use \(\sum_{\ell\mid j}\log\ell\le\log j\). Thus there is \(K\ll(\log(2j))^{B_0}\), for an absolute \(B_0\), such that primes with \(N\mathfrak b_p\le K\) carry at least \(c_0Y/2\) of the logarithmic weight. This is Markov's inequality applied to (2). For a prime power \(j\) the prime sum is bounded absolutely, so \(K\) may be chosen absolute.

## Counting the possible Frobenius elements

At a good split \(p\), Frobenius commutes with \(\mathcal O\) and is an algebraic integer \(\pi_p\in\mathcal O\) of norm \(p\). Indeed the centralizer of the CM field in the elliptic endomorphism algebra is that field, and \(\mathcal O\) is its full ring of integers. Since \(\bar A\) is rational over \(\mathbb F_p\), one has \(\pi_p-1\in\mathfrak a_p\). It is nonzero.

For each integral ideal \(\mathfrak b\mid(j)\) with \(N\mathfrak b\le K\), put \(\mathfrak a=(j)/\mathfrak b\). For \(p\le X,\ X\ge2\), the element \(\pi_p-1\) lies in the disk of radius \(1+\sqrt X\). Every Eisenstein ideal is principal, hence a rotated and scaled copy of the same triangular lattice. The number of **nonzero** elements of \(\mathfrak a\) in this disk is \(O(X/N\mathfrak a)\), including when the disk is smaller than its minimum. There are \(O(K)\) ideals of norm at most \(K\) by counting their generators in a disk. Since \(1/N\mathfrak a=N\mathfrak b/j^2\), we obtain
\[
 \sum_{\substack{p\in S,\ p\le X\\N\mathfrak b_p\le K}}\log p
                       \ll \frac{K^2 X\log(2X)}{j^2}.                 \tag{3}
\]
Different rational primes have different Frobenius norms. With \(X\) the largest prime in the retained set, the left side is at least \(c_0Y/2\). If \(X\ge Yj^2\) the claimed bound follows directly. For smaller \(X\), \(\log(2X)\ll\log(2+Y)\) since \(j^2\ll Y\). This gives (1).

For the rational point coming from \((1,12)\) on \(F_{1729}\), an exact calculation checked the annihilator norm identity and \(\pi_p-1\in\mathfrak a_p\) at every one of the 327 good split primes below 5000. The complementary ideal had norm greater than one in 309 cases. This checks the local identities for all those primes, independently of a positivity or size restriction on the multiple. [Finite-group verifier](../code/check_829_cm_annihilator.py)

For the deletion assertion, inequality (2) of the companion note, with its \(\epsilon\) chosen in terms of \(k\), shows that the discarded independent competitors cost at most \(c_0Y/4\). The other primes were already new on the rational line. The preceding sum and Markov argument apply to the remaining primes, enlarging \(K\) by changing its absolute exponent if necessary.

## Keeping the full valuations removes the abc assumption

For \(j\ge2\), let \(S\) now consist of *all* good split primes first occurring at \(j\), and give \(p\) weight \(w_p=v_p(q(P))\log p\). The unconditional part of the companion lemma gives \(\sum_{p\in S}w_p\gg Y\) after accounting for bad split primes. To see this last point, suppose \(p\mid d,\ p\equiv1\bmod3\). After scaling to \(E'_1\) over \(\mathbb Q_p(\sqrt[3]d)\), every nonzero rational point \(R\) in the isogeny image on the twist is in the formal group, at depth \(v_p(q(R))+v_p(d)/3\) in the normalization \(v_p(p)=1\), where \(q(R)\) denotes its Fermat denominator. This depth is at least \(1/3>1/(p-1)\). The formal logarithm of the good integral model is an isometry there. Multiplication by \(j\) adds \(v_p(j)\) to the depth, so
\[
                 v_p(q([j]G))=v_p(q(G))+v_p(j).
\]
A bad split prime first seen at \(j\ge2\) must therefore equal \(j\) and have exponent one. Removing it costs at most \(\log j\). [Formal logarithm, Chapter IV](https://www.math.ens.psl.eu/~obenoist/refs/Silverman.pdf)

Inequality (2) holds with \(w_p\) in place of \(\log p\). In its key step, once \(Z=[j/\lambda^h]A\) reduces to \(O\), the equality \([\lambda^h]Z=[j]A\) shows that the two formal depths **agree**. The order of the good reduction group is divisible by three because \((0,0)\) has order three. For \(p\ge7\) the only multiple of \(p\) in its Hasse interval is \(p\) itself, so \(p\nmid j\). The CM endomorphism \([\lambda^h]\) therefore has unit tangent at \(p\) and preserves formal depth. Thus each place used in the height of \(Z\) carries the full contribution \(w_p/6\). All remaining summations proving (2) go through unchanged.

Retain a fixed positive fraction of this weight with \(N\mathfrak b_p\le K\) exactly as before, and let \(M\) be the largest \(p^{v_p(q(P))}\) in this retained set. Each such prime is at most \(M\) and contributes at most \(\log M\). The same count of nonzero Eisenstein integers as in (3) bounds the full retained weight by \(O(K^2M\log(2M)/j^2)\). This proves the second inequality of (A). At the prime attaining \(M\), the nonzero element \(\pi_p-1\in\mathfrak a_p\) also gives
\[
                   (1+\sqrt p)^2\ge N\mathfrak a_p\ge j^2/K .
\]
This proves the first inequality for the **same** prime. A finite list of competitors can still be avoided at the full level \(p^e\) under (2) of the companion note, by removing the weight of every level which a listed competitor reaches.

In fact the ordinary finite group at most of this logarithmic weight has a large smaller invariant factor. The group \(\mathcal O\bar A\) has exponent \(j\), size \(j^2/N\mathfrak b_p\), and at most two integer generators. Its smaller invariant factor is \(j/N\mathfrak b_p\). For any fixed \(0<\theta<1\), good split primes at which the ambient group's smaller invariant factor is at most \(j^{1-\theta}\) have \(N\mathfrak b_p\ge j^\theta\). By weighted (2) they contribute in total
\[
                     O\!\left(\frac{Y(1+\log\log(3j))}{\theta\log j}\right)
\]
among primes first seen at \(j\). Thus even allowing repeated prime factors, cyclic reduction accounts for a vanishing fraction of the required new split weight as \(j\) grows.

## Exact primitive weight on a signed rational line

Let \(G\) be **any** rational point of infinite order. All the following assertions are unconditional and allow either coordinate sign at every multiple. Write \([j]G=(u_j/q_j,v_j/q_j)\) in primitive form and put \(A_j=u_j^2-u_jv_j+v_j^2\). For \(j>1\), write \(j=3^a k\), \(3\nmid k\). Let \(\Pi_j\) be the product of \(p^{v_p(q_j)}\) over good split primes first occurring in the denominator sequence at \(j\) **and dividing \(A_j\)**. Then, uniformly also in \(d,G\),
\[
 \log\Pi_j=\frac23 H(G)\,j^2
       \prod_{\ell\mid k,\ \ell\ {\rm prime}}(1-\ell^{-2})
       +O\!\left(2^{\omega(k)}+\log(2j)\right).                       \tag{B}
\]
At the integer level one has the stronger identity
\[
 \prod_{b\mid k} A_{j/b}^{\mu(b)}
       =3^{c_j}(e_j\Pi_j)^3,\qquad c_j\in\{0,1\},\qquad
           e_j\mid\operatorname{rad}(j),\quad 3\nmid e_j.             \tag{C}
\]
In fact \(\Pi_j>1\) for **every \(j\ge3\)**. At \(j=2\) the only exception up to sign is \(G=(2,-1)\) on \(F_7\), as proved below. Every divisor \(h\ge2\) of \(j\) therefore supplies a distinct good split prime of \(q_j\), apart from this possible exception at \(h=2\). Take its first occurrence at \(h\) and use the denominator subgroup property. Consequently
\[
 \#\{p\mid q_j:p\equiv1\bmod3,\ p\nmid d\}
   \ge \tau(j)-1-\mathbf1_{\{2\mid j,\ G=\pm(2,-1)\ \mathrm{on}\ F_7\}} .
\]
For the primes obtained this way, those with \(3\nmid j/h\) divide the quadratic factor \(A_j\), and those with \(3\mid j/h\) divide the linear factor \(u_j+v_j\). Intermediate multiples need not be positive.

At one \(n=dm^3\) this gives an absolute per-line bound using just the good split primes of \(m\). Each represented index \(j\ge2\), apart from the one exception, uses a different one of these primes when \(G\) generates the saturated line. Thus this line has at most \(1+\#\{p\mid m:p\equiv1\bmod3,\ p\nmid d\}\) represented unsigned points, with one more allowed on the exceptional line. It also bounds their distinct heights. Different saturated lines can assign the same prime.

**Height of the quadratic factor.** On the fixed Fermat cubic the projective height of \([u:v:q\sqrt[3]d]\) differs from \(H\) by an absolute bounded amount, since a hyperplane cuts out the class \(3O\). At every finite place one numerator is a unit. Also \(q d^{1/3}=|u^3+v^3|^{1/3}\le 2^{1/3}\max(|u|,|v|)\). Thus \(\log\max(|u|,|v|)=H+O(1)\) for either sign. The quadratic form \(u^2-uv+v^2\) is positive definite, so
\[
                          \log A_j=2j^2H(G)+O(1)
\]
with an absolute error, including when the two cubes nearly cancel. This uniform error is what permits Möbius inversion. [Projective height calculation](How%20many%20prime%20powers%20distinguish%20a%20higher-rank%20point.md#recording-the-cubic-root-removes-the-conjectural-input)

**Local proof of (C).** At a good split prime \(p\), let \(h\) be its first denominator index. On the scaled Fermat cubic the reduction of \([h]G\) is one of the three infinity flexes. If it is the origin, none of its multiples contributes to the norm at \(p\). If it is a nonzero flex, \(p\mid A_i\) precisely when \(h\mid i\) and \(3\nmid i/h\). This follows by multiplication in the order-three group of flexes; at all other indices the reduction is affine. At a contributing index one has
\[
         v_p(A_i)=3v_p(q_i)=3\bigl(v_p(q_h)+v_p(i/h)\bigr)
\]
by the formal logarithm on the isogeny image. For a fixed \(3\)-adic valuation of \(i\), Möbius inversion over the other primes sends the first term to its primitive index \(i=h\). The lift \(v_p(i/h)\) contributes exactly one at indices \(i/h=p^b,\ b\ge1\), and zero otherwise. Indeed \(v_p(n)=\sum_{b\ge1}{\bf1}_{p^b\mid n}\). Thus each surplus prime occurs only once in \(e_j\) and divides \(j\).

At a bad split \(p\mid d\), the scaled point \(G\) reduces to a flex over the cubic field. If it is nonzero, its multiples have a norm contribution precisely when \(3\nmid i\), and then
\[
        v_p(A_i)=v_p(d)+3v_p(q_1)+3v_p(i).
\]
Here we used the exact formal depth at a bad split prime proved above. An origin reduction contributes nothing. The constant term cancels unless \(j=1\), and the variable term again contributes only at positive powers of \(p\). Inert primes never divide the primitive norm. At three one has \(v_3(A_i)={\bf1}_{3\mid d q_i}\): if \(3\mid u_i+v_i\), the expression \((u_i+v_i)^2-3u_iv_i\) has valuation one. For \(3\mid d\) this is constant. Otherwise \(3\mid q_i\) is the indicator of multiples of one index by the denominator subgroup property. At fixed \(a=v_3(i)\) either indicator is zero or it is the indicator of multiples of a fixed integer prime to 3 in the variable \(i/3^a\). Its Möbius transform takes only the values zero and one. This proves (C). Taking logarithms and using \(\sum_{b\mid k}\mu(b)(j/b)^2=j^2\prod_{\ell\mid k}(1-\ell^{-2})\) proves (B).

## The sharp exceptional index on every rational line

Write \(M(P)=\max(|u|,|v|)\) for the primitive numerators of a signed point. The doubling formula sends their ratio to
\[
                    [f:g]=[v(2u^3+v^3):-u(u^3+2v^3)] .
\]
The canceling gcd is at most three. A common prime must divide both \(2u^3+v^3\) and \(u^3+2v^3\) and hence equals 3. If \(u\equiv v\bmod3\), their cubes agree modulo nine and the gcd has valuation exactly one. For \(|u|\ge|v|\) put \(z=v/u\). If \(|z|\ge1/2\), then \(|z(2+z^3)|\ge1/2\). If \(|z|\le1/2\), then \(|1+2z^3|\ge3/4\). Thus \(M(P)^4/6\le M(2P)\le3M(P)^4\), also when the coordinates are swapped. Iteration and the preceding projective-height identity give
\[
         \log M(P)-\tfrac13\log6\le H(P)\le\log M(P)+\tfrac13\log3 .
\]
Every nontorsion \(G\) has \(H(G)>1/4\). If \(M(G)\ge3\) the lower bound even exceeds \(1/2\). If \(M(G)=2\), then up to coordinate swap the only possibilities are \((1,2)\) on \(F_9\) and \((-1,2)\) on \(F_7\). Their doubles have \(M=20,5\), respectively, and \((\log5-\frac13\log6)/4>1/4\). Smaller primitive numerators only give torsion.

The bounds \(3M^2/4\le u^2-uv+v^2\le3M^2\) now give the explicit error
\[
 |\log A_i-2i^2H(G)|\le E=\log3+\tfrac23\log6<2.30 .
\]
Write \(Q(k)=\prod_{\ell\mid k}(1-\ell^{-2})\), taking prime \(\ell\). If \(\Pi_j=1\), the exact product (C) implies
\[
 \tfrac12 j^2 Q(k)<2j^2H(G)Q(k)
       \le\log3+3\log j+E\,2^{\omega(k)} .                            \tag{D}
\]
For \(j\ge9\), use \(Q(k)\ge1/\zeta(2)>0.60\) and \(2^{\omega(k)}\le\tau(k)\le2\sqrt j\). Already at \(j=9\), \(0.30j^2>1.10+3\log j+4.60\sqrt j\), and each term on the right divided by \(j^2\) decreases thereafter. At \(j=5\), \(Q(k)=24/25\) and \(2^{\omega(k)}=2\), also contradicting (D). At \(6\le j\le8\), \(Q(k)\ge3/4\), \(2^{\omega(k)}=2\), and the inequality fails already at \(j=6\). This proves the assertion at every \(j\ge5\).

For \(j=2\), every prime \(p\ne3\) dividing \(u^2+uv+v^2\) is split and good, is new in \(q_2\), and divides \(A_2\). Indeed \(u/v\) has order three modulo \(p\), \(u^3+v^3\equiv2v^3\ne0\bmod p\), and
\[
                f^2-fg+g^2=(u^2-uv+v^2)(u^2+uv+v^2)^3 .
\]
The cancellation in the doubling law affects only 3. If the second norm has no such prime it equals 1 or 3, since its 3-adic valuation is at most one. Its value is at least \(3M^2/4\), so \(M\le2\). Among the two nontorsion choices just listed, \((1,2)\) has norm 7 while \((-1,2)\) has norm 3 and \(q_2=3\). At \(j=4\), apply the result at index two to \(2G\). This point cannot be the exceptional one because \(H(2G)>1\), whereas \(H((-1,2))\le(\log5+\frac13\log3)/4<1/2\). A prime in \(q_4\) absent from \(q_2\) must first occur at index four. At \(j=3\), the tripling formula supplies a good new prime of \(\Phi_9(u,v)=u^6+u^3v^3+v^6\) dividing \(A_3\). The sextic has 3-adic valuation at most one, is at least \(3M^6/4>3\) on nontorsion inputs, and its other primes are coprime to \(dq_1\). This finishes the proof without a finite search. [Tripling identity and local orders](Split%20primes%20of%20the%20multiplier%20and%20division%20by%20three.md#the-zero-coset-only-needs-primes-equal-to-one-modulo-nine) · [Integer verifier](../code/check_829_split_multiplier.py)

**Consequence for the Mordell numerator sequence.** On \(Y^2=X^3-432d^2\), the abscissa corresponding to \([i]G\) is \(X_i=12d q_i/(u_i+v_i)\). Let \(N_i\) be its numerator in lowest terms. At a prime in \(\Pi_j\), \(p\nmid6d(u_j+v_j)\), so \(v_p(X_j)=v_p(q_j)>0\). At every earlier \(i\) the denominator \(q_i\) is prime to \(p\), and the equation \(u_i^3+v_i^3=dq_i^3\) gives \(p\nmid u_i+v_i\) there as well. Thus \(p\) divides \(N_j\) and none of \(N_1,\ldots,N_{j-1}\). For \(d=7,\ G=(2,-1)\) the first two abscissas are 84 and 28, realizing failure at index two. It follows that the **supremum of the numerator Zsigmondy bounds over all cube-free twists and nontorsion rational points is exactly two**. Negative cores follow by simultaneous negation of both Fermat coordinates, preserving the abscissa. Everest, Ingram and Stevens proved an upper bound of 12 for this numerator sequence in Theorem 2.3 and identified the \(d=7\) example as a possible extremum. Their full-denominator primitive-divisor theorem already holds for every \(j>1\), including this example at the prime 3. [Everest, Ingram and Stevens, Theorem 2.3 and the numerator question](https://www.cambridge.org/core/services/aop-cambridge-core/content/view/CC8969923369008EE487155720A6C2C7/S1461157000000024a.pdf/primitive-divisors-on-twists-of-fermats-cubic.pdf#page=6)

In fact the **whole set of exceptional numerator indices** is empty for every nontorsion input except the example and its symmetries, where it is exactly \(\{2\}\). At index one the real equation gives \(X_1^3\ge432d^2\), so \(N_1>1\) and at least one prime divides it. The verifier checked the match to reduced abscissa numerators in 1,764 cases at indices 2 through 15 over all coprime signed slopes of maximum numerator at most 14 and positive cube sum, omitting torsion. [Reproducible numerator check](../code/check_829_split_multiplier.py)

**Size with either sign.** Outside the single exception, \(\log\Pi_j\ge cH([j]G)\) for all \(j\ge2\) with an absolute \(c>0\). For large \(j\), (B) and \(H(G)>1/4\) absorb the error uniformly. For bounded \(j\) the same works once \(H(G)\) is large, and the remaining primitive pairs form a finite set by the explicit bound on \(M(G)\). Each has \(\Pi_j>1\). Applying the weighted CM annihilator proof above to these very primes now gives both size bounds in (A) for **all signed multiples** and at all heights, with the stated exception. For the exponent-one version, rational \(abc\) on the three coprime terms of \(u^3+v^3=dq^3\), using their largest absolute value, gives
\[
 3H(P)\le(1+\delta)\bigl(2H(P)+\log d+\log\operatorname{rad}q(P)\bigr)
                     +O_\delta(1).
\]
Together with \(\log q(P)\le H(P)-(\log d)/3+O(1)\), this bounds \(\log(q/\operatorname{rad}q)\) by \(3\delta H(P)/(1+\delta)+(2/3)\log d+O_\delta(1)\). All repeated prime powers cost at most twice this amount. Taking \(\delta\) small in terms of \(c\) proves (1) for either sign when \(H(P)>C\log(2d)\). The complete proof of the sharp exceptional index above is unconditional.

## When a rank-two prime also works in the full group

Fix a rank-two twist, a full basis \(A_1,A_2\) of its isogeny image, and let \(D_h\) be the gcd of the two square-root abscissa denominators of \([h]A_1,[h]A_2\). These are the usual denominators of the Fermat preimages. For \(P=[j]G\) in the shell \(Y\le H(P)<2Y\), an independent \(W\) with \(H(W)\le H(P)\) has nonzero coefficient determinant \(s=|\det(P,W)|\le C_dY\), and \(j\mid s\). The determinant is taken in the chosen basis. Both basis multiples by \(s\) are integral linear combinations of \(P,W\) after applying the isogeny. Hence every split prime shared with such a \(W\) divides \(D_s\). This gives the following pointwise sufficient inequality for an ordinary full-group prime under \(abc\):
\[
                 \sum_{u\le C_dY/j}\log\operatorname{rad}D_{ju}<c_0Y.   \tag{4}
\]
Indeed the split primes of exact exponent one already new on the line have log product at least \(c_0Y\) for high \(Y\). The prime selection on the line already excluded lower collinear points.

In particular, an additional estimate \(\log\operatorname{rad}D_h\ll_d h^\alpha\) would prove the full-group conclusion for every \(j\gg_d Y^\alpha\), with a sufficiently large implied lower-bound constant. If \(\alpha<1/2\), it proves it on **every sufficiently high positive multiple of each fixed rational line**. If the estimate holds for every \(\alpha>0\), it handles every lattice vector whose coefficient gcd exceeds \(Y^\delta\), for any fixed \(\delta>0\) and all sufficiently large \(Y\). The simultaneous-gcd assumption here is stronger than the usual conjectural \(o(h^2)\) bound. [Silverman on simultaneous elliptic denominators](https://arxiv.org/abs/math/0407415)

## A density criterion in the full rank-two group

For a fixed rank-two twist, a weaker mean estimate suffices for a statement about almost every point, including the indivisible directions. Suppose that
\[
                 \sum_{h\le X}\log\operatorname{rad}D_h=o_d(X^2).      \tag{5}
\]
Under \(abc\) and (5), all but \(o_d(Y)\) positive points of height in \([Y,2Y)\) have an exponent-one split prime which divides no other unsigned point's denominator at height at most their own. The shell has \(\gg_d Y\) positive points by real equidistribution.

For each good split \(p\) let \(I_p\) be the size of the image \(L_p\) of the two rational generators in \(E'_d(\mathbb F_p)\). Its reduction kernel in the real rank-two coefficient lattice has covolume \(I_p\) times the fixed ambient covolume. If two independent points of height at most \(2Y\) belong to that kernel then \(I_p\ll_d Y\). Moreover there are \(O_d(Y/I_p)\) points of height at most \(2Y\) in the kernel. Both successive minima are \(O(\sqrt Y)\), so translates of a reduced fundamental parallelogram about the counted points fit in a disk of radius \(O(\sqrt Y)\). Since the exponent of \(L_p\) is at most \(I_p\), \(p\mid D_h\) for some \(h\le I_p\). Thus (5) implies \(\sum_{I_p\le X}\log p=o_d(X^2)\), and partial summation gives \(\sum_{I_p\le X}(\log p)/I_p=o_d(X)\). The total weight of prime incidences at which a second independent short point exists is therefore \(o_d(Y^2)\). Each positive point failing the asserted conclusion would consume at least \(c_0Y\) of this weight through the ordinary primes already new on its line. This proves the density claim.

Part of this estimate can be proved without (5). Let \(I^*_p=|L_p+\omega L_p|\), choosing a prime above each good split \(p\). For any \(B'\ge1\),
\[
 \sum_{\substack{Y\le H(P)<2Y\\P\ {\rm positive}}}
 \ \sum_{\substack{p\mid q(P),\ I_p^*/I_p\le B'\\
   \exists W\ {\rm independent\ of}\ P,\ H(W)\le H(P),\ p\mid q(W)}}\log p
                       \ \ll_d (B')^{3/2}Y^{3/2}.                      \tag{6}
\]
Here the inner sum runs over good split primes only. To prove it, the four independent points \(A_1,\omega A_1,A_2,\omega A_2\) give \(\sum_{I_p^*\le V}\log p\ll_d V^{3/2}\). In fact a four-dimensional coefficient box of side \(O(V^{1/4})\) with more than \(V\) points has \(O(V)\) differences of height \(O_d(\sqrt V)\). For each prime in the sum two box points have the same reduction. Sum the denominator log weights of all possible nonzero differences, using the fixed-field height comparison. Independence follows by subtracting a relation's complex conjugate. Hence \(\sum_{I_p\le X,\ I_p^*/I_p\le B'}\log p\ll_d(B'X)^{3/2}\). Partial summation and the same planar count prove (6). [CM lattice bound](cm-denominator-nets.md#counting-local-subgroups-by-their-index)

For instance fix \(0<\gamma<1/3\) and take \(B'=Y^{1/3-\gamma}\). Under \(abc\) alone, aside from \(O_d(Y^{1-3\gamma/2})\) points in the shell, every failure of the full-group ordinary-prime assertion must get at least \(c_0Y/2\) of its logarithmic weight from split exponent-one primes **new on its line** with \(I_p\ll_dY\) and \(I_p^*/I_p>Y^{1/3-\gamma}\). At any such prime the smaller invariant factor of \(E'_d(\mathbb F_p)\) exceeds \(Y^{1/3-\gamma}\). Indeed if \(L_p\) has invariants \(a\mid b\), the CM enlargement still has exponent \(b\), hence size at most \(b\) times the smaller ambient invariant. Divide by \(I_p=ab\). Cyclic reduction contributes none of the required weight at large \(Y\).

## How large the shared primes must be

Let \(J_d(Y,X)\) denote the sum in (6) restricted to \(p\le X\), now allowing every CM enlargement. For \(X\ge Y\ge2\) one has unconditionally
\[
             J_d(Y,X)\ll_d Y^{9/8}\bigl(X\log(2X)\bigr)^{3/8}.         \tag{7}
\]
Indeed (6) bounds the part with \(I_p^*/I_p\le B\) by \(O_d((BY)^{3/2})\). In the complementary part the smaller ambient invariant exceeds \(B\). Counting the possible Frobenius elements gives a total \(\log p\) weight at most \(M\ll X\log(2X)/B\) at these primes. Independently, the weight of all good split primes with \(I_p\le U\) is \(O_d(U^2)\). For this last bound, two of more than \(U\) rational group elements in a square of side \(O(\sqrt U)\) coincide on reduction. There are \(O(U)\) possible nonzero differences, each of height \(O_d(U)\). Thus the weight for the complementary primes of index at most \(U\) is \(O_d(\min(U^2,M))\). Integrating this bound against \(dU/U^2\) gives \(O_d(\sqrt M)\) for their reciprocal-index weighted sum. Multiplying by \(O_d(Y)\) accounts for the short-point incidences as above. Taking \(B=(X\log(2X)/Y)^{1/4}\) proves (7). [Frobenius count](cm-denominator-nets.md#bounding-the-exceptional-primes-of-one-multiplier)

For fixed \(0<\delta<1\) put \(X=Y^{7/3-\delta}\). Small shared primes now contribute \(O_d(Y^{2-3\delta/8}(\log(2Y))^{3/8})\) over the whole shell. Combine this with (6) at \(B=Y^{1/3-\gamma}\), \(0<\gamma<1/3\). Assuming rational \(abc\), outside a set of
\[
 O_d\!\left(Y^{1-3\delta/8}(\log(2Y))^{3/8}+Y^{1-3\gamma/2}\right)
\]
points, **every** failure of the full-group ordinary-prime conclusion must have at least \(c_0Y/2\) logarithmic weight at good split primes of exact exponent one new on its own line satisfying all three conditions
\[
           p>Y^{7/3-\delta},\qquad I_p\ll_d Y,\qquad
           I_p^*/I_p>Y^{1/3-\gamma}.
\]
In fact the two discarded classes together consume at most half the weight outside the stated set, by summing their incidences. In particular these primes have reduction image of index \(\gg_d Y^{4/3-\delta}\) in the ambient finite group, by Hasse's bound. Estimate (7) places no upper cutoff on the primes still capable of supplying that weight.

### Full prime powers without abc

There is also an unconditional restriction. Fix \(0<\delta<1/3\) and \(0<\gamma<1/3\). Outside \(o_d(Y)\) points in the rank-two shell, either a good split prime power distinguishes the unsigned point from all others through its own height, or at least \(cY\) of its log denominator comes from good split primes new on its line for which, writing \(e=v_p(q(P))\),
\[
 \begin{split}
 p&>Y^{4/3-\delta},\qquad p^e>Y^{7/3-\delta},\\
 h_p&>Y^{1/3-\gamma},\qquad I_{p,e}=I_{p,1}\ll_dY .
 \end{split}                                                         \tag{8}
\]
Here \(h_p\) is the smaller ambient group invariant. At each prime in (8), **every** rational point whose denominator is divisible by \(p\) has denominator divisible by \(p^e\). In particular a contribution with \(e\ge2\) requires the entire rational reduction kernel to lie in the second formal subgroup.

Count shared levels \(p^i\) with weight \(\log p\) per level. The count at a level with two independent points through height \(2Y\) is \(O_d(Y/I_{p,i})\) and \(I_{p,i}\ll_dY\), by the same planar argument. The first-index bounds used above persist at every depth. The total weight with \(I_{p,i}\le U\) is \(O_d(U^2)\); on primes with \(h_p\le B\) it is \(O_d((BU)^{3/2})\). The four-dimensional collision proof applies because the split formal factor is cyclic of \(p\)-power order and the reduction at a good prime has prime-to-\(p\) order. In particular the smaller group invariant stays \(h_p\) at every depth. [Bounds including all formal levels](cm-denominator-nets.md#counting-local-subgroups-by-their-index)

For full factors \(p^e\le X\), every constituent level satisfies \(p^i\le X\). On the primes with \(h_p>B\) these levels have total weight \(O(X\log(2X)/B)\), since each prime contributes at most \(\log X\). The proof of (7) therefore bounds the incidences from these full factors, with the same right side. For the separate cutoff on the prime \(p\le X\), now allow **all** \(i\). At one good prime the formal-index formula gives \(\sum_{i\ge1}(\log p)/I_{p,i}\ll_d1\). The total at \(h_p>B\) is thus \(O_d(YX/B)\). Adding the low-\(h_p\) bound \(O_d((BY)^{3/2})\) and choosing \(B=(X/\sqrt Y)^{2/5}\) gives \(O_d(Y^{6/5}X^{3/5})\) for \(X\ge\sqrt Y\). [Per-prime sum at arbitrary depth](cm-denominator-nets.md#bounding-the-exceptional-primes-of-one-multiplier)

Apply the first estimate at \(X=Y^{7/3-\delta}\), the second at \(X=Y^{4/3-\delta}\), and the low-\(h_p\) bound at \(B=Y^{1/3-\gamma}\). Each total is \(o_d(Y^2)\). The bad split primes of the fixed twist can also be discarded. For each such prime, at each depth the full lattice count, with no independence restriction, is \(O_d(\sqrt Y+Y/I_{p,i})\). The largest possible depth is \(O_d(Y/\log p)\). The first formal subgroup again has an isometric logarithm since \(p\ge7\), so \(\sum_i1/I_{p,i}<\infty\) at this fixed prime. Its unrestricted total is \(O_d(Y^{3/2})\).

Unconditionally the full split factors new on the line supply \(\gg Y\) weight at each positive point. If none at a good prime distinguishes it, each full good factor has an independent competitor through its own height, which passes all the factor's constituent levels. The preceding bounds and Markov's inequality leave \(\gg Y\) weight satisfying the first three cutoffs in (8) outside \(o_d(Y)\) points. For each retained full level write \(b\) for the minimum positive formal depth of a rational kernel point. Since \(I_{p,e}=I_{p,1}p^{\max(0,e-b)}\ll_dY\) and \(p\gg Y^{4/3-\delta}\), one has \(e\le b\) for large \(Y\). The target itself has exact depth \(e\), so \(e=b\). This proves the last assertion as well as (8).

### A sufficient condition on reduction images

For a fixed rank-two twist, suppose that for some \(\alpha>3/7\) all sufficiently large good split primes satisfy \(I_p\gg_d p^\alpha\). Under rational \(abc\), a density-one subset of its positive points then has an ordinary split prime of exact exponent one new against its entire rational group. Indeed choose \(\delta>0\) so \(\alpha(7/3-\delta)>1\). The size and index conditions following (7) are incompatible. The reduction-image assumption is additional and is unproved here.

The same image assumption gives the sharp \(R(dm^3)\ll_{d,\alpha}\sqrt{1+\log m}\) bound **for every square-free multiplier**, and under \(abc\) for every multiplier. To see this, pick \(3/7<\alpha'<\min(\alpha,2/3)\). The total first-level weight at index \(\le U\) on good split primes is
\[
 O_{d,\alpha}\!\left((BU)^{3/2}+ U^{1/\alpha'}\log(2U)/B\right)
                    \ll_{d,\alpha} U^{2-\epsilon}
\]
for some \(\epsilon>0\). The second term uses \(p\ll_{d,\alpha} U^{1/\alpha'}\) and the Frobenius count for \(h_p>B\). Taking \(B=U^{(2/5)(1/\alpha'-3/2)}\) gives the exponent \(3/5+3/(5\alpha')<2\) before the logarithm. The finitely many exceptional primes have bounded first-level weight. The reciprocal-index estimate and the squared-minimum estimate in the rank-two denominator argument now give the square-root bound, since \(L^{1-1/(2-\epsilon)}\log(2L)\ll_\epsilon\sqrt L\). Under \(abc\) the good first levels carry a fixed fraction of every sufficiently high positive point's height. [Denominator count from first levels](cm-denominator-nets.md#bounding-the-exceptional-primes-of-one-multiplier)

If the minimum positive depth \(b_p\) of the whole rational reduction kernel is one at all sufficiently large good split primes, the density-one assertion for distinguishing **prime powers** follows from (8) under the same image assumption, without \(abc\). In this case \(p^e=p\) throughout (8), contradicting the image bound. This assertion concerns a first occurrence of a prime power. An earlier point can contain its underlying prime to a smaller exponent.
