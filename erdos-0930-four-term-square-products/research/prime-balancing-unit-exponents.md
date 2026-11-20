# The balancing index and the exponent of the odd block's quadratic unit

Write \(\beta=3+\sqrt8\), \(\beta^n=U_n+V_n\sqrt8\), and \(T_n\) for the first-kind Chebyshev polynomial. Assume \(j\ge3\) is odd, \(t=V_j\), and \(y^2=5+4T_r(t)\) with \(y>0\) and \(r>0\) odd. Let
\[
        Q=y+\sqrt{y^2-1}=\eta^s,
\]
where \(\eta>1\) generates the totally positive norm-one units in the **maximal order** of its real quadratic field. This field is also \(\mathbb Q(\sqrt{t+1})\), since \(y^2-1=4(t+1)A_r(t)^2\) for a positive integer \(A_r(t)\). For odd primes \(p\), put \(\epsilon_p=(2/p)\) and \(w_p=v_p(V_{p-\epsilon_p})\).

## Which powers of primes dividing the neighbors of \(j\) can divide \(s\)?

### Takeaway

Every \(p\ge5\) dividing \(j-1\) satisfies \(v_p(s)\le w_p-1\). For \(p\ge5\) dividing \(j+1\), let \(b=2^{v_2(j+1)-1}\). Then
\[
 v_p(s)\le
 \begin{cases}
 w_p-1,&p\nmid U_bV_b,\\
 2w_p-1,&p\mid U_bV_b .
 \end{cases}                                                     \tag{1}
\]
All these bounds hold for the full odd-index mark, with no upper bound on \(r\). Primes that can appear on the second line of (1) have \(\beta\)-order a power of two. There are \(O(\sqrt x)\) such primes through \(x\).

### Cited findings

Luca and Walsh derive the simultaneous Pell equations for the mixed case. On the fundamental even branch their first half-trace is \(V_j\). For \(p\ge5\) one has \(v_p(U_p-3)=v_p(V_p-\epsilon_p)=w_p\) by the balancing recurrence and Frobenius. [Luca–Walsh, pp. 282–284](https://hrcak.srce.hr/file/27924#page=2) · [Prime-balancing valuation and proof](prime-balancing-indices.md) · [Odd-block unit identity](odd-pell-exponents.md)

### Inferences

If an odd prime \(\ell\ne3\) has \(t\equiv1\bmod\ell\), then \(y\equiv\pm3\bmod\ell\). The norm-one reductions of \(Q\) are consequently \(\pm\beta^{\pm1}\) in the split multiplicative group or in the nonsplit norm-one group of order \(G_\ell=\ell-(2/\ell)\). Indeed \(t+1\equiv2\bmod\ell\), so the quadratic field is unramified there and has the same split type as \(\mathbb Q(\sqrt2)\). Because \(Q=\eta^s\), these images are \(s\)-th powers. If \(\beta\) has order divisible by \(p^k\) at \(\ell\), with \(p\) odd, cyclicity gives \(p^{k+v_p(s)}\mid G_\ell\). The unit sign has no effect on the \(p\)-part.

First take \(p\mid j-1\) and \(p\ge5\). Write \((1+\sqrt2)^p=a_p+b_p\sqrt2\). Then \(a_p^2-2b_p^2=-1\), \(U_p=2a_p^2+1\) and \(a_p\equiv1\bmod p\). Hence \(v_p(a_p-1)=w_p\). For every prime \(\ell\mid a_p\), the identity \(2b_p^2\equiv1\bmod\ell\) gives \((2/\ell)=1\); \(\ell\) is odd and \(\ell\ne p\). Furthermore
\[
 a_p=\beta^{-(p-1)/2}\Phi_p(\beta)
\]
by summing the geometric progression. Thus \(\beta\) has order exactly \(p\) modulo \(\ell\), and \(\ell\equiv1\bmod p\). In particular \(\ell\ne3\). Now \(\beta^j=\beta\bmod\ell\), so \(t\equiv1\bmod\ell\). Every prime factor of \(a_p\) is \(1\bmod p^{1+v_p(s)}\), giving the stated valuation bound from their product.

Next take \(p\mid j+1\). Write \(a=v_2(j+1)\), \(b=2^{a-1}\), \(D=4bp\), and
\[
 H=\frac{U_{bp}}{U_b}=\frac{T_p(U_b)}{U_b}.
\]
This is an odd integer. Its real cyclotomic factorization is \(H=\beta^{-\varphi(D)/2}\Phi_D(\beta)\). It follows either by taking the quotient of \(\beta^{2bp}+1\) by \(\beta^{2b}+1\) and pairing inverses, or from \(\Phi_{4b}(Z^p)=\Phi_{4b}(Z)\Phi_{4bp}(Z)\). Hence each prime \(\ell\ne p\) of \(H\) has exact \(\beta\)-order \(D\) by separability. Such a prime exceeds 3. Since \(j+1\) is divisible by \(2bp\) to an odd multiple, \(\beta^{j+1}=-1\bmod\ell\), yielding \(t=V_j\equiv1\bmod\ell\). Every such \(\ell\) is \(\pm1\bmod p^{1+v_p(s)}\). After removing all \(p\)-factors, \(H\) itself must therefore be \(\pm1\) in that modulus.

Here are the three evaluations that give (1).

- If \(p\nmid U_b V_b\), use \(H=T_b(U_p)/U_b\). Since \(T'_b(3)=bV_b\) and \(v_p(U_p-3)=w_p\), one has \(v_p(H-1)=w_p\). In particular the sign of the product is \(+\) already modulo \(p\).
- If \(p\mid V_b\), then \(p\nmid U_b\). The identity \(U_{bp}-U_b=16V_{b(p-1)/2}V_{b(p+1)/2}\) gives \(v_p(H-1)=2w_p\). Each factor has valuation \(w_p\). Indeed whenever \(p\mid V_n\) and \(p\nmid k\), the binomial expansion at \(U_n+V_n\sqrt8\) gives \(v_p(V_{nk})=v_p(V_n)\). Use a common multiple of \(n\) and \(p-\epsilon_p\) to see that this valuation is \(w_p\) whenever \(p\nmid n\).
- If \(p\mid U_b\), the identity \(V_{2b}=2U_b V_b\) gives \(v_p(U_b)=w_p\). In \(\mathbb Q[X]\), \(T_p(X)/(pX)\) has constant coefficient \(\sigma=(-1)^{(p-1)/2}\) and quadratic coefficient \(-\sigma(p^2-1)/6\), a \(p\)-adic unit for \(p\ge5\). The coefficients follow by expanding the Chebyshev differential equation \((1-X^2)T_p''-XT'_p+p^2T_p=0\) at zero. All coefficients except the leading coefficient are \(p\)-integral, by \(T_p(X)\equiv X^p\bmod p\). The leading contribution has valuation \((p-1)w_p-1>2w_p\). Hence \(v_p(H)=1\) and \(v_p(H/p-\sigma)=2w_p\).

The exception \(p\mid U_bV_b\) forces \(\beta^{4b}=1\bmod p\). The order is thus a power of two. To bound the number of such primes, choose \(2^k\) between \(\sqrt x\) and \(2\sqrt x\). All primes with order at most \(2^k\) divide the nonzero integer \(V_{2^k}\), whose logarithm is \(O(\sqrt x)\). All remaining primes have \(2^k\mid p-(2/p)\), giving \(O(\sqrt x)\) possibilities through \(x\). The reciprocals of the exceptional primes consequently have a convergent sum.

### Gaps

The nonexceptional bound is particularly restrictive when \(w_p=1\). It specifies the exact additional allowance in terms of \(w_p\) for any higher-valuation prime, without any distributional assumption about such primes.

## What do the smallest two primes force at every height?

### Takeaway

One always has \(4^{v_2(s)}\mid j+1\). When \(3\nmid j\) and \(3\nmid r\), one also has \(9\nmid s\), and \(3\mid s\) requires \(j\equiv23,35\bmod36\). The latter two classes occupy one sixth of the reduced prime classes modulo 36. The known restrictions \(3\nmid j,r\) apply to an actual pair of four-term blocks on the fundamental even branch.

### Cited findings

The mixed problem excludes a multiple of three in the balancing index and in the odd mark index; both assertions were verified at all heights. [Balancing-index exclusion](mixed-density.md) · [Cubic mark exclusion](indices.md)

### Inferences

Write \(k=v_2(s)\). For \(k>0\) let \(x\) be half the integral trace of \(\eta^{s/2^k}\). Then \(y=T_{2^k}(x)\), and \(x\) is an integer: starting from an odd full trace, every doubling \(X\mapsto X^2-2\) would leave the full trace odd, whereas \(2y\) is even. Repeated doubling gives
\[
 y^2-1=(x^2-1)\left(2^k\prod_{i=0}^{k-1}T_{2^i}(x)\right)^2.
\]
If \(x\) is even the product includes \(x\); if \(x\) is odd then \(8\mid x^2-1\). Consequently \(v_2(y^2-1)\ge2k+2\). In the odd mark, the integral polynomial \(A_r(t)\) is odd, since \(A_1=1,\ A_3=2t-1\), and \(A_{r+2}=2tA_r-A_{r-2}\). Also \(V_j+1=2U_{(j-1)/2}V_{(j+1)/2}\) and \(v_2(V_n)=v_2(n)\), by \(V_{2m}=2U_m V_m\) and parity on odd indices. Thus \(v_2(y^2-1)=2+v_2(j+1)\).

For \(j\equiv1\bmod3\), the prime 7 divides \(a_3=7\) and \(\beta\) has order 3 there, with \(G_7=6\). The preceding reduction excludes \(3\mid s\). For \(j\equiv5\bmod12\), use \(\ell=11\); here \(\beta\) has order 12, \(\beta^j=-\beta^{-1}\), and \(G_{11}=12\). Again \(3\nmid s\).

The remaining reduced class is \(j\equiv11\bmod12\). Here \(b=2^{v_2(j+1)-1}\) is even and \(v_3(V_b)=1\) since \(V_2=6\) and \(b/2\) is a power of two. For \(p=3\) the same cyclotomic quotient equals \(H=U_{3b}/U_b=4U_b^2-3\), so \(H-1=32V_b^2\) has 3-adic valuation 2. The prime 3 does not divide \(H\). Every \(\ell\mid H\) has exact \(\beta\)-order \(12b\), and the finite-group argument therefore gives \(1+v_3(s)\le2\).

Finally, if \(3\mid s\), write \(y=T_3(x)\) with \(x\in\frac12\mathbb Z\). On this class \(t\equiv-1\bmod3\) and \(y\equiv x\equiv e\bmod3\) with \(e=\pm1\). Write \(x=e+3u\) in \(\mathbb Z_3\). Then \(y-e=27u(1+2eu)^2\). If \(v_3(y^2-1)=3\), necessarily \(eu\equiv-1\bmod3\), and \((y^2-1)/27\equiv1\bmod3\). On the other hand, \(y^2-1=4(t+1)A_r(t)^2\), with \(A_r(-1)=(-1)^{(r-1)/2}r\) and \(3\nmid r\). The recurrence modulo 81 gives \((U_{36},V_{36})=(1,54)\) and \(V_{11}=53\bmod81\). Every odd \(j\) has \(3\mid U_j\), hence \(V_{j+36}\equiv V_j\bmod81\). For \(j\equiv11\bmod36\) one therefore has \(v_3(y^2-1)=3\) and \((y^2-1)/27\equiv2\bmod3\), a contradiction. This leaves just \(23,35\bmod36\).

### Gaps

The two remaining prime classes permit a cube in these tests. The calculation supplies necessary conditions on the exponent of the unit.

## What happens at the balancing prime \(q=j\) itself?

### Takeaway

Let \(j=q\ge5\) be prime. When \((2/q)=1\), the condition \(v_q(s)\ge w_q\) forces \(r\equiv\pm2\bmod q\). When \((2/q)=-1\), one has
\[
 v_q(s)\le v_q(r)+\left\lfloor (w_q-1)/2\right\rfloor .                 \tag{2}
\]
In particular, an inert balancing prime \(q>10^8\) with \(w_q\le2\) cannot divide \(s\), since the absolute two-logarithm bound gives \(\gcd(r,s)<10^8\) for \(r\ge3\). For \(r=1\) formula (2) gives the same conclusion directly.

### Cited findings

Frobenius gives \(t\equiv\epsilon_q\bmod q\) and \(v_q(t-\epsilon_q)=w_q\). For \(q\ge5\), \(x\equiv e\in\{1,-1\}\bmod q\), and odd \(d\), the local formula is \(v_q(T_d(x)-e)=v_q(x-e)+2v_q(d)\). Its proof applies also to rational \(q\)-integral \(x\). [Frobenius and local Chebyshev formula](prime-balancing-indices.md) · [Absolute coprimality estimate for \(r,s\)](odd-pell-exponents.md)

### Inferences

In the inert case the local formula gives \(v_q(y^2-1)=w_q+2v_q(r)\). Put \(k=v_q(s)\) and let \(x\in\frac12\mathbb Z\) be the half-trace of \(\eta^{s/q^k}\). Then \(y=T_{q^k}(x)\) and \(x\equiv y\equiv e\bmod q\) for some \(e=\pm1\). Applying the local formula again gives \(v_q(y^2-1)=v_q(x-e)+2k\ge1+2k\), proving (2).

In the split case fix either square root of 8 in \(\mathbb Z_q\) and use \(\beta=3+\sqrt8\) there. Write \(D=\beta^{q-1}-1\). It has valuation \(w=w_q\): the term \(U_{q-1}-1\) has valuation \(2w\) by the Pell equation, and \(V_{q-1}\sqrt8\) has valuation \(w\). Inverting \(1+D\) gives
\[
 t=1+(3/\sqrt8)D+O(D^2),\qquad T_r(t)=1+r^2(3/\sqrt8)D+O(D^2)
\]
in \(\mathbb Z_q\). Choose \(Y\in\{y,-y\}\) congruent to 3 and the root \(Z=Y+\sqrt{Y^2-1}\) congruent to \(\beta\). Differentiating the two simple local square roots, or squaring the expansions, yields
\[
 Y=3+(2r^2/\sqrt8)D+O(D^2),\qquad Z=\beta(1+(r^2/4)D+O(D^2)).
\]
Thus \(Z^{q-1}-1\equiv(1-r^2/4)D\bmod q^{w+1}\). The two local images of \(Q\) and their negatives exhaust the choices here. Since \(q\) is odd, \(Z\) is a \(q^k\)-th power in \(\mathbb Z_q^\times\) for \(k=v_q(s)\). Fermat's theorem and binomial lifting give \(Z^{q-1}\equiv1\bmod q^{k+1}\), proving the asserted congruence.

### Gaps

The case \(s=1\) remains possible. These all-height constraints on the actual Pell exponents leave open the existence of a second pair of blocks.

## Can a positive proportion of \(r-2\) divide both \(j\) and \(s\)?

### Takeaway

Along every infinite family of distinct fundamental-branch triples \((j,r,y)\) with \(r\ge3\),
\[
                   \frac{\gcd(j,s,r-2)}r\longrightarrow0.           \tag{3}
\]
For prime \(j=q\), the preceding split-prime test and (3) imply that sufficiently large pairs with \(w_q=1\), \(q\mid s\) and \(r/q\) bounded by any fixed constant must have \(r=kq-2\) for a positive odd \(k\). The other progression \(r=kq+2\) has only finitely many such pairs.

### Cited findings

The proof uses the number-field Subspace Theorem at the two archimedean embeddings of \(\mathbb Q(\sqrt2)\), and the fixed-index finiteness of integer points on each curve \(y^2=5+4T_r(t)\) for \(r\ge3\) odd. Its polynomial has simple roots since the only critical values of \(T_r\) are \(1,-1\). [Normalized Subspace Theorem and conjugate-place technique](odd-pell-exponents.md) · [Corvaja–Zannier on algebraic powers](https://arxiv.org/pdf/math/0403522#page=3) · [Siegel's theorem](https://arxiv.org/abs/0907.2097)

### Inferences

Suppose (3) fails. Pass to infinitely many triples with fixed positive odd \(k=(r-2)/g\), where \(g=\gcd(j,s,r-2)\). Bounded \(g\) would give bounded \(r\), and then fixed-index finiteness would bound \(t\) and \(j\). Thus take \(g\to\infty\), whence \(j\ge g\to\infty\). Put
\[
 F=\mathbb Q(\sqrt2),\quad M=(1+\sqrt2)^j,\quad
 B=M^{2/g}=\beta^{j/g}\in F,\quad c=2^{-3/4}.
\]
The conjugates of \(M,B\) are \(-M^{-1},B^{-1}\). Their sizes obey
\(\log B+\log g=o(\log M)\). With \(z=\sqrt{t+\sqrt{t^2-1}}\), one has the exact expansion at \(M=\infty\)
\[
 z=cM\,W(M^{-4}),\qquad
 W(X)=\sqrt{\frac{1-X+\sqrt{1-34X+X^2}}2}\in\mathbb Q[[X]],\quad W(0)=1,
\]
obtained by substituting \(t=(M^2-M^{-2})/(4\sqrt2)\). For \(g\mid s\) the quantity \(\rho=\eta^{s/g}\) has integral trace \(x=\rho+\rho^{-1}\). The relation \(y^2=2z^{2r}+5+2z^{-2r}\) yields \(Q=\sqrt8 z^r(1+O(z^{-2r}))\). The equality \(r=kg+2\), together with \(\sqrt8 c^2=1\), therefore gives
\[
 \rho=Bc^k M^k W(M^{-4})^{\,k+2/g}\bigl(1+O(z^{-2r}/g)\bigr).      \tag{4}
\]
In particular \(x/(BM^k)\to c^k\).

Choose a fixed integer \(n\ge k+2\). The first \(n+1\) coefficients of \(W(X)^{\pm(k+2/g)}\) are polynomials in \(1/g\) over \(\mathbb Q\), the coefficient of \(X^m\) having degree at most \(m\). This follows by expanding \((1+(W(X)-1))^{\pm(k+2/g)}\). The remainders are \(O_k(X^{n+1})\) uniformly for \(g\ge1\), by analyticity on a fixed sufficiently small disk and boundedness of the exponents. Using (4) and its reciprocal, clearing denominators in \(1/g\) with \(g^n\), gives an approximation to \(g^n x\) with absolute error \(O(M^{-1})\). Its terms have the form
\[
             C\,g^h B^\tau M^i,\quad C\in F(c),\quad
             0\le h\le n,\quad \tau\in\{-1,1\},
\]
where \(i=k-4m\) or \(-k-4m\), \(0\le m\le n\). The error bound uses \(g^nB=M^{o(1)}\) and \(r\to\infty\). The same expansion gives the sharper leading-term estimate \(x/(B M^k)=c^k+O(M^{-1})\).

Here are the details allowing the coefficients \(g^hB^\tau\) to vary. From the infinite sequence select an infinite subsequence on which the dimension of the \(F\)-span of their numerical tuples is as small as possible. Retain a subset \(f_1,\ldots,f_d\) of the original coordinate functions whose evaluations give an injective projection of that span onto \(F^d\). Every original function is a fixed \(F\)-linear combination of these, and every nonzero \(F\)-linear combination of the \(f_\nu\) vanishes only finitely often on this subsequence. Otherwise restricting to its zeros would lower the minimal dimension. Each fixed combination has logarithmic height \(o(\log M)\). A nonzero one has absolute value between \(M^{-o(1)}\) and \(M^{o(1)}\), by the product formula in \(F\). The collection of original functions is stable under conjugation, since \(B\) is sent to \(B^{-1}\). Consequently the conjugate basis also spans the original functions with fixed \(F\)-coefficients.

Let \(I\) be the symmetric set formed by the possible exponents \(i\) and their negatives. At the first archimedean embedding use the coordinates
\[
                 g^n x,\quad f_\nu M^i\quad(1\le\nu\le d,\ i\in I).
\]
Take the first form to be the first coordinate minus its approximation and leave all other coordinates as forms. At the second embedding the additional coordinates are \((-1)^i\bar f_\nu M^{-i}\) and the first coordinate is unchanged. Their span with fixed coefficients again gives the very same approximation, since \(-I=I\) and the conjugate basis spans all the required functions. Both lists are triangular. At either embedding the product of the ordinary absolute values of the forms is \(O(M^{-1+o(1)})\), since the other coordinates contribute \(\prod_\nu|f_\nu|^{|I|}\), or its conjugate counterpart, and \(\sum_{i\in I} i=0\).

For the normalized inequality take a fixed finite Galois number field containing the coefficients, repeating each specified embedded form at the places over the corresponding real embedding of \(F\), using inverse-embedded coefficients. The normalized archimedean weights total one. All coordinates are algebraic integers; hence the product of their finite-place maxima is at most one. Their projective height \(\mathcal H\) is bounded by \(M^{O_k(1)}\), and tends to infinity because ratios of two coordinates at opposite exponents include \(M^{2i}\) for a fixed \(i>0\). If \(l\) is the number of coordinates, the archimedean product of the form values divided by their local maxima is at most \(\mathcal H^{-l}M^{-1+o(1)}<\mathcal H^{-l-\delta}\) for some fixed \(\delta>0\). The Subspace Theorem gives a proper linear subspace containing infinitely many of these vectors. Expanding the coefficients of a relation in a basis of the Galois field over \(F\) supplies a nonzero relation over \(F\). Thus
\[
          C_0g^n x+\sum_{i\in I}P_i M^i=0
\]
infinitely often, with fixed \(C_0\in F\), and each \(P_i\) a fixed \(F\)-linear form in \(f_1,\ldots,f_d\). If \(C_0=0\), take the largest \(i\) having a nonzero form. Its value is eventually \(M^{-o(1)}\) or larger, while all smaller powers together are \(O(M^{i-1+o(1)})\), a contradiction. Thus \(C_0\ne0\). The same argument eliminates all powers \(i>k\), since \(g^n x=M^{k+o(1)}\).

It follows that
\[
 \frac{x}{BM^k}=-\frac{P_k}{C_0g^nB}+ O(M^{-1+o(1)}).
\]
The displayed main term lies in \(F\) and has logarithmic height \(o(\log M)\). But \(c^k\notin F\): its square \(2^{-3k/2}\in F\) has negative conjugate since \(k\) is odd. The height inequality for the difference of two algebraic numbers, followed by the product formula in the fixed field \(F(c)\), bounds the nonzero distance of that main term to \(c^k\) below by \(M^{-o(1)}\). This contradicts (4) and proves (3).

### Gaps

The argument gives no effective rate in (3). Replacing \(r-2\) by \(r+2\) introduces the factor \(8^{1/g}\) in (4), outside the fixed coefficient field. This proof establishes only the displayed sign.

## Which prime balancing indices have a partner close to a small multiple of the index?

### Takeaway

Fix a finite set \(E\) of **nonzero** integer offsets. Uniformly for \(1\le K\le\log\log X\), the number of primes \(X<q\le2X\) for which \(j=q\) has any square mark of index \(r=kq+e\), \(1\le k\le K,\ e\in E\), is
\[
                 \ll_E \frac{K X}{\log X\,\log\log X}.              \tag{5}
\]
In particular, for each positive function \(f(q)\to0\), the prime balancing indices with a mark satisfying
\[
             v_q(s)\ge w_q,\qquad r\le f(q)\,q\log\log q
\]
have relative natural density zero among all primes. At the ordinary primes \(w_q=1\) the exponent condition is simply \(q\mid s\). No upper bound on the largest prime factor of \(r\) is assumed.

### Cited findings

For every odd prime \(p\mid r\) the height estimate \(\log\log(4T_{r/p}(V_q))\ll p^2\log(2p)\) applies. Montgomery–Vaughan bound the number of primes in any one reduced class modulo \(m<X\) lying in an interval of length \(X\) by \(2X/(\varphi(m)\log(X/m))\). [Three-root height estimate](mixed-diophantine.md) · [Montgomery–Vaughan, Theorem 2](https://doi.org/10.1112/S0025579300004708)

### Inferences

Since \(V_q\gg\beta^q\), the height estimate shows that every prime \(p\mid r\) exceeds \(z=c\sqrt{\log X/\log\log X}\) for sufficiently small absolute \(c>0\). For \(r=kq+e\) with \(e\in E\) and \(k\ge1\), certainly \(r>1\) for sufficiently large \(X\). Let \(m\) be the product of the primes from 3 to \(z\). It satisfies \(m=\exp(O(z))=X^{o(1)}\). Among reduced classes for \(q\bmod m\), for every \(\ell\mid m\) with \(\ell\nmid ke\) the condition \(\ell\nmid kq+e\) removes exactly one of the \(\ell-1\) classes. Allow every class at the omitted primes. Thus the allowable proportion is at most
\[
 \prod_{\substack{3\le\ell\le z\\\ell\ {\rm prime}\\\ell\nmid ke}}
     \left(1-\frac1{\ell-1}\right)
 \ll_E \frac{k}{\varphi(k)\log z}.
\]
Indeed the unrestricted product is \(O(1/\log z)\) by Mertens, and removing the primes of \(ke\) costs \(O_E(k/\varphi(k))\) by comparison with the convergent product of \(1+1/(\ell(\ell-2))\). Sum Brun–Titchmarsh over these classes and then over \(k\le K\), using \(\log(X/m)\gg\log X\) and \(\sum_{k\le K}k/\varphi(k)\ll K\). The last estimate follows by expanding \(k/\varphi(k)=\sum_{d\mid k}\mu^2(d)/\varphi(d)\). This proves (5), including composite odd indices.

For \(v_q(s)\ge w_q\), formula (2) at an inert \(q\) forces \(q\mid r\). Then \(q\mid(r,s)\), impossible for \(q>10^8\) by the two-logarithm theorem. At a split \(q\), the moving-prime congruence gives \(r=kq\pm2\); positive odd \(r\) gives \(k\ge1\) for \(q\ge5\). Apply (5) with the two offsets. On the dyadic interval take \(K=1+O(\sup_{q>X} f(q)\log\log X)=o(\log\log X)\); replacing it by the next integer does not change this limit. The prime number theorem and dyadic summation give relative density zero. The finitely many possible imprimitive even branches add no prime density to the four-term application.

### Gaps

The density conclusion constrains pairs for which the balancing prime divides the quadratic-unit exponent to the specified power. In particular \(s=1\), a zero offset \(r=kq\), and arbitrarily large \(r/q\) are outside the corresponding tests. The density of all prime indices supporting a pair remains undetermined.

## How large can a common divisor of the balancing index and either unit exponent be?

### Takeaway

Let \(j\ge3\) and \(r\ge3\) be odd, \(t=V_j\), and \(y>0\) satisfy \(y^2=4T_r(t)+5\). Choose \(c=1\), or \(c=3\) when \(3\mid y\). In the maximal order of \(\mathbb Q(\sqrt{y^2-c^2})\) let \(\epsilon>1\) generate the totally positive norm-one units, and put
\[
       Q=(y+\sqrt{y^2-c^2})/c=\epsilon^s,\qquad g=\gcd(j,s).
\]
Then
\[
                       g<10^{17}r\log(2r).                          \tag{6}
\]
In particular, along any family of prime balancing indices \(j=q\) with \(r=o(q/\log q)\), sufficiently large \(q\) divide neither of the defined maximal-order exponents. No hypothesis on exceptional primes is needed.

### Cited findings

We use Matveev's real-field lower bound in the form stated by Bugeaud, Mignotte and Siksek. For \(n\) positive algebraic numbers in a real number field of degree \(D\), a nonzero \(\prod\alpha_i^{b_i}-1\) has logarithmic absolute value greater than
\[
 -1.4\,30^{n+3}n^{4.5}D^2(1+\log D)(1+\log B)\prod A_i,
\]
where \(B=\max |b_i|\) and \(A_i\ge\max(Dh(\alpha_i),|\log\alpha_i|,0.16)\) for absolute logarithmic height \(h\). The stated theorem needs no multiplicative independence of the bases. [Bugeaud, Mignotte and Siksek, Theorem 9.4](https://annals.math.princeton.edu/wp-content/uploads/annals-v163-n3-p05.pdf#page=21) · [Odd-block unit formulas](odd-pell-exponents.md)

### Inferences

Write \(\eta_0=1+\sqrt2,\ z=(t+\sqrt{t^2-1})^{1/2},\ w=z^{-2r}\). Set \(\sigma=1\) for \(c=1\) and \(\sigma=-1\) for \(c=3\), and define
\[
 E_\sigma(w)=\frac{\sqrt{1+(5/2)w+w^2}+1+\sigma w}{2},\qquad
 e_j=\tfrac12\log\!\left(1+z^{-4}+
                          \frac{\eta_0^{-2j}}{\sqrt8\,z^2}\right).
\]
The two Pell equations give **exactly**
\[
 Q=\frac{\sqrt8}{c}\,z^r E_\sigma(w),\qquad
 \log z=j\log\eta_0-\tfrac34\log2-e_j .
\]
For the first identity use \(y^2=2z^{2r}+5+2z^{-2r}\) and \(\sqrt{y^2-c^2}=\sqrt2(z^r+\sigma z^{-r})\). For the second, \(\eta_0^{2j}=\sqrt8(z^2+z^{-2})+\eta_0^{-2j}\). Thus \(1<E_\sigma(w)<1+2w\), \(z^2>\eta_0^{2j}/7\), and \(0<e_j<(9/16)z^{-4}<28\eta_0^{-4j}\).

The positive algebraic unit \(\delta=\epsilon^{4s/g}\eta_0^{-4jr/g}\) lies in \(\mathbb Q(\epsilon,\sqrt2)\), of degree at most four. Its logarithm enters the exact identity
\[
 \Lambda=g\log\delta+(3r-6)\log2+4\log c
               =4\log E_\sigma(w)-4r e_j .                         \tag{7}
\]
It cannot vanish. Vanishing would make the algebraic unit \(\delta^g\) equal the rational number \(2^{6-3r}c^{-4}\), whose 2-adic valuation is nonzero. For the minus sign, \(3\mid y\) makes \(Q=y/3+\sqrt{(y/3)^2-1}\) an integral unit. Its positivity and norm one give \(h(Q)=\tfrac12\log Q\).

It suffices to consider \(j\ge10,\ r<g\le j\). In this range \(\log z>0.78j\), since \(\log\eta_0>0.88\) and \((\log7)/2<1\). Hence (7) gives \(|\Lambda|<121r e^{-3.5j}<e^{-2.5j}\) and \(|e^\Lambda-1|<e^{-2j}\). Also \(Q<2y<6z^r\), \(\log z<j\), and \(h(\eta_0)<1/2\). The height triangle inequality gives
\[
               h(\delta)\le(4/g)h(Q)+(4jr/g)h(\eta_0)<5jr/g.
\]
Take \(A_\delta=20jr/g,\ A_2=3,\ A_3=5\), omitting the last base for \(c=1\). The absolute logarithm at the chosen embedding of a unit in this field is at most four times its height, so these are admissible. The coefficient bound is \(B\le3g\), since \(r<g\). In the displayed version of Matveev's theorem the coefficient of \((jr/g)(1+\log(3g))\) is below \(2\cdot10^{15}\), using \(n\le3,\ D\le4\). Comparison gives \(g<10^{15}r(1+\log(3g))\). At \(G=10^{17}r\log(2r)\) the latter right side with \(g=G\) is smaller than \(G\), since \(1+\log(3G)<26\log(2r)\) for \(r\ge3\). The function \(x/(1+\log(3x))\) increases for \(x\ge1\). This proves (6). The cases \(j<10\) or \(g\le r\) satisfy it directly.

### Gaps

Estimate (6) allows \(g=1\) and also permits \(q\mid s\) when \(r\) is comparable to or larger than \(q\).

## Which congruence controls the minus-unit exponent at the balancing prime?

### Takeaway

Let \(j=q\ge5\) be prime, \(t=V_q,\ y^2=4T_r(t)+5\) with \(y>0\), \(r\ge1\) odd. In both classes \(q\equiv1\bmod4\), the recurrence gives \(V_q\equiv1\bmod3\), so \(3\mid y\). Define \(s_-\) by \(Q_-=(y+\sqrt{y^2-9})/3=\epsilon_-^{s_-}\) as in (6). Set \(w=v_q(V_{q-(2/q)})\).

* If \(q\equiv1\bmod8\), then \(v_q(s_-)\le v_q(r)+\lfloor(w-1)/2\rfloor\). In particular \(q>10^8,\ w\le2\) imply \(q\nmid s_-\) at every odd \(r\).
* If \(q\equiv5\bmod8\), put \(N=q+1\), and define the integers \(B_n\) by \((1+\sqrt{-8})^n=A_n+B_n\sqrt{-8}\). If \(v_q(s_-)\ge w\), then \(q^w\mid B_N\) and
  \[
            27r^2\,\frac{V_N}{q^w}\equiv
                              4\frac{B_N}{q^w}\pmod q .              \tag{8}
  \]
  At \(w=1\) the right side depends on a second fixed Lucas quotient. If the value \(4(B_N/q)/(27V_N/q)\) is a quadratic nonresidue, then \(q\nmid s_-\) for every \(r\). A nonzero square confines \(r\) to two classes if \(q\mid s_-\). This condition permits \(q\) and \(r\) to be unrelated primes.

### Cited findings

For odd \(d\), \(q\ge5\) and \(x\in\mathbb Z_q\) with \(x\equiv e=\pm1\bmod q\), the local Chebyshev identity is \(v_q(T_d(x)-e)=v_q(x-e)+2v_q(d)\) when \(x\ne e\). Also \(V_q\equiv (2/q)\bmod q\) and \(v_q(V_q-(2/q))=w\). The separate common-exponent bound gives \(\gcd(r,s_-)<10^8\) at odd \(r\ge3\). [Chebyshev lifting and Frobenius](prime-balancing-indices.md) · [Two-logarithm proof of the exponent bound](odd-pell-exponents.md)

### Inferences

Suppose first \(q\equiv1\bmod8\). The identity \((y/3)^2-1=4(T_r(t)-1)/9\) gives valuation \(w+2v_q(r)\). If \(k=v_q(s_-)\), put \(x=\tfrac12\operatorname{Tr}(\epsilon_-^{s_-/q^k})\in\frac12\mathbb Z\). Then \(T_{q^k}(x)=y/3\equiv\pm1\bmod q\) and \(x\equiv y/3\bmod q\) by Frobenius. Applying the same local identity shows \(v_q((y/3)^2-1)\ge1+2k\). This proves the first assertion. The exclusion for \(q>10^8\) uses the stated gcd bound when \(r\ge3\); for \(r=1\) it follows immediately.

Suppose next \(q\equiv5\bmod8\). The ring \(R=\mathbb Z_q[\sqrt{-8}]\) is unramified quadratic, since \((-2/q)=-1\). Set \(J=\sqrt{-8}\) and \(\lambda=(1+J)/3\), of norm one. We have \(U_N\equiv1\bmod q^{2w}\) by \(U_N^2-8V_N^2=1\) and \(\beta^N\equiv1\bmod q\). Thus \(t=3V_N-U_N\equiv-1+3V_N\bmod q^{w+1}\). Choose \(Y\) from \(y,-y\) so \(Y\equiv1\bmod q\). As \(T_r(-1)=-1,\ T'_r(-1)=r^2\), expansion in \(\mathbb Z_q\) gives
\[
 Y\equiv1+6r^2 V_N\pmod{q^{w+1}} .
\]
In \(R\) let \(Z=(Y+\sqrt{Y^2-9})/3\), using the square root congruent to \(J\bmod q\). Its existence follows from Hensel's lemma. Differentiating \(Y+\sqrt{Y^2-9}\) at \(Y=1\), or squaring directly, gives
\[
              Z/\lambda\equiv1+(Y-1)/J\pmod{q^{w+1}} .
\]
The completions needed for \(Q_-\) are in \(R\), because \(y^2-9\) is a unit with nonsquare residue \(-8\). The possible signs and conjugations replace \(Q_-\) by \(\pm Q_-^{\pm1}\). Its norm-one fundamental unit reduces into the cyclic group of order \(N=q+1\). Thus \(q^w\mid s_-\) implies \(Z^N\equiv1\bmod q^{w+1}\); \(N\) is even, so either choice of overall sign is allowed.

Since \(Z\equiv\lambda\bmod q^w\), we have \(\lambda^N\equiv1\bmod q^w\) and hence \(q^w\mid B_N\). Write \(\lambda^N=a+bJ\), with \(b=B_N/3^N\). Its norm gives \(a\equiv1\bmod q^{2w}\). Multiplying the expansion of \(Z^N-1\) by \(J\) now yields
\[
           0\equiv-8B_N/3^N+6N r^2V_N\pmod{q^{w+1}} .
\]
Dividing by \(q^w\) and using \(N\equiv1,\ 3^N\equiv9\bmod q\) proves (8).

For exact examples, \(q=10\,000\,000\,469\) gives \(V_N/q\equiv4\,887\,539\,413\) and \(B_N/q\equiv820\,002\,742\bmod q\). The resulting value for \(r^2\) is \(6\,825\,449\,721\), a quadratic nonresidue. At \(q=10\,000\,000\,061\) the two quotients are \(2\,841\,003\,734\) and \(8\,223\,144\,752\), and the condition is \(r\equiv\pm2\,023\,582\,390\bmod q\).

The following Python check runs from the directory of this note using the existing exact quadratic-ring power routine. It constructs \(Z^N\) directly modulo \(q^2\) for every odd residue representative at each ordinary prime \(q\equiv5\bmod8,\ q\le850\). All 15,358 comparisons agree; 26 primes give no admissible residue. The last loop verifies the two larger examples, including primality by trial division. [Quadratic-ring arithmetic](imprimitive-wieferich.py)

~~~python
from math import isqrt
from runpy import run_path

power = run_path("imprimitive-wieferich.py")["quadratic_power"]

def prime(q):
    return q >= 2 and all(q % d for d in range(2, isqrt(q) + 1))

def quotients(q):
    modulus = q*q
    v = power(3, 1, 8, q+1, modulus)[1]
    b = power(1, 1, -8, q+1, modulus)[1]
    assert v % q == b % q == 0
    return v//q, b//q

checked = empty = 0
for q in range(5, 851, 8):
    if not prime(q):
        continue
    v, b = quotients(q)
    if v == 0:  # This finite comparison uses w=1.
        continue
    m = q*q
    t = power(3, 1, 8, q, m)[1]
    ok = 0
    for a in range(q):
        r = a if a % 2 else a+q
        tr = power(t, 1, t*t-1, r, m)[0]
        y2 = (4*tr+5) % m
        Y = 1 + q*(((y2-1)//q)*pow(2, -1, q) % q)
        rad = (Y*Y-9)*pow(-8, -1, m) % m
        root = 1 + q*(((rad-1)//q)*pow(2, -1, q) % q)
        assert Y*Y % m == y2 and root*root % m == rad
        one = power(Y*pow(3,-1,m), root*pow(3,-1,m), -8, q+1, m) == (1,0)
        assert one == ((27*a*a*v-4*b) % q == 0)
        ok += one
        checked += 1
    empty += (ok == 0)
assert (checked, empty) == (15358, 26)

for q, v, b, c, sign in (
    (10000000469, 4887539413, 820002742, 6825449721, -1),
    (10000000061, 2841003734, 8223144752, 4139309574, 1),
):
    assert prime(q) and quotients(q) == (v,b)
    assert c == 4*b*pow(27*v,-1,q) % q
    assert pow(c,(q-1)//2,q) == sign % q
assert 2023582390**2 % 10000000061 == 4139309574
~~~

### Gaps

The congruence tests divisibility of the minus-unit exponent; a prospective point with \(q\nmid s_-\) passes this particular condition. The two large-prime examples concern this local test and make no existence assertion for a square partner.
