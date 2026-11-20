# Rational residues of unrestricted partner exponents

Write \(\beta=3+\sqrt8\), \(\beta^j=U_j+V_j\sqrt8\), and \(T_r\) for the first-kind Chebyshev polynomial. A mark is an equality \(5+4T_r(V_j)=y^2\) with positive odd \(r\). Outside finitely many pairs the four-term square problem requires such a mark at the earlier balancing index \(j\). [Pell reduction](evenindex.md)

## Which local tests hold uniformly throughout an exponent progression?

### Takeaway

A small numerator and denominator for the residue of the exponent modulo a divisor of \(\ell+1\) force failures on every sufficiently large input orbit. The use of the negative of a subgroup of the norm-one torus also covers rational residues \(2,-2\), despite the exact square identity \(5+4T_2(V_j)=U_j^2\).

### Cited findings

At a prime \(\ell\equiv7\bmod8\), the \(\beta^j\) inputs on fixing the cofactor of any large prime order \(P\mid\operatorname{ord}_{\ell}(\beta)\) run on one multiplicative coset of order \(P\). The first torus is split. Nonsplit eigenvalues of \(V_j\) lie on the norm-one torus with group of order \(\ell+1\). The Hasse–Weil bound on a geometrically integral smooth projective genus-\(g\) curve has error \(2g\sqrt\ell\). [Torus setup](independent-periods.md) · [Poonen, Corollary 7.2.1](https://math.mit.edu/~poonen/papers/Qpoints.pdf)

### Inferences

**Local theorem.** Let \(\ell\equiv7\bmod8\) be prime, \(mP=\ell-1\), and let the inputs be an arbitrary coset \(w_0H\) of the subgroup \(H\) of order \(P\) in \(\mathbb F_\ell^\times\). Let \(G=\ell+1=kd\). Suppose \(A\ge1\), \(1\le|B|<\ell\), \(A<\ell\), \((A,B)=1\), and \(r\) is any positive odd integer satisfying \(Ar\equiv B\bmod d\). Put \(t=(w-w^{-1})/(2\sqrt8)\). The number of \(w\in w_0H\) with nonsplit eigenvalues \(z,z^{-1}\), with \(-z\) in the order-\(d\) subgroup of the norm-one torus, and with \(\chi(5+4T_r(t))=-1\), is
\[
              \frac{P}{4k}+O\big((A+|B|)\sqrt\ell\big).              \tag{1}
\]
The constant is absolute. For all \(r\) in this odd residue class modulo \(d\), the same \(w\)'s fail. The latter assertion holds because the \(d\)-torsion component of \(z\) is fixed by the exponent class and the sign is fixed by oddness.

Here are the geometric details. Write \(U\) for the norm-one torus. With \(x\) on the split torus and \(v\) on \(U\), take
\[
 w=w_0x^m,\qquad z=-v^{kA},\qquad
 w-w^{-1}=-\sqrt8\,(v^{kA}+v^{-kA}).
\]
On these points \(z^r=-v^{kB}\). All displayed equations descend to \(\mathbb F_\ell\), with Frobenius sending the split coordinate of the geometric torus \(U\) to its inverse under descent. The target function is \(g(-v^{kB})\), where \(g(Z)=5+2(Z+Z^{-1})\).

Over the algebraic closure first take the base curve
\[
             E:\quad w-w^{-1}=-\sqrt8\,(Z+Z^{-1}).
\]
Its projection to \(Z\) is a smooth double cover after completion, branched simply at the four roots of \(Z^2=-2,-1/2\). The poles at \(0,\infty\) are unbranched, and Riemann–Hurwitz gives genus one. Over each pole there are two places with \(w\)-orders \(1,-1\). In particular over \(Z=0\) the two valuation vectors of \((w,Z)\) are \((1,1),(-1,1)\), and over infinity they are \((1,-1),(-1,-1)\).

The simultaneous Kummer pullback \(w=w_0x^m,\ Z=v^{kA}\) is geometrically integral. Indeed \(w^{1/m}\) has degree \(m\) by the simple zero of \(w\). For a prime \(p\mid kA\), \(Z\) is not a \(p\)-th power in the base field as it has a simple zero. If \(Z^{1/p}\) became rational over the cyclic degree-\(m\) extension obtained by adjoining \(w^{1/m}\), then \(p\mid m\), and equality of its unique degree-\(p\) Kummer subfield with the one from \(Z\) implies \(Z=w^a h^p\) for some \(1\le a<p\). This follows directly by comparing the eigenvectors for a generator of the cyclic degree-\(p\) group in the basis \(1,w^{1/p},\ldots,w^{(p-1)/p}\). The valuations over zero exclude every odd \(p\). At \(p=2\), \(wZ\) has divisor \(2P_0-2P_\infty\) at two distinct points. It cannot be a square, since then a rational function with divisor \(P_0-P_\infty\) would give a degree-one map from a genus-one curve to the line. This excludes \(p=2\) as well. The full Kummer group upon adjoining \(v\) therefore has order \(kA\). The characteristic divides neither \(m\) nor \(kA\).

The new curve \(C\) lies geometrically in \(\mathbb P^1\times\mathbb P^1\) with bidegree \((2m,2kA)\). Its geometric genus is \(O(mkA)\). Its affine torus part is smooth, since the base curve is smooth there and both power maps are étale. The points at infinity project to \(v=0,\infty\), with at most \(4m\) such points.

The further cover \(Y^2=g(-v^{kB})\) is geometrically integral. It is enough to find \(x_0^{|B|}=2\) with \(x_0^{2A}\notin\{-2,-1/2\}\). For odd \(|B|\), taking \(|B|\)-th powers rules out both equalities, since \(2^{2A}\) is a square and \((-2)^{|B|},(-1/2)^{|B|}\) are nonsquares in \(\mathbb F_\ell\). For \(|B|=2,4\), the subgroup of squares in \(\mathbb F_\ell^\times\) has odd order and contains 2, so one can take \(x_0\) in that subgroup. For even \(|B|\ge6\), the \(|B|\) roots of \(x_0^{|B|}=2\) have \(|B|/2>2\) distinct values of \(x_0^{2A}\) by coprimality. At any \(v^k=x_0\) so obtained, the target function has a simple zero and the projection of \(C\) to \(v\) is unramified. Over this point the two \(w\)'s are distinct, and extracting the \(m\)-th root is étale. The additional double cover branches at at most \(2m(2k|B|+2)\) points. Its genus is \(O(mk(A+|B|))\) by Riemann–Hurwitz.

Hasse–Weil on \(C\) and on this cover counts \(\ell/2+O(mk(A+|B|)\sqrt\ell)\) affine points of \(C\) where \(g(-v^{kB})\) is a nonsquare. Discarding \(z=\pm1\) costs \(O(mk)\) rational points, since \((A,d)=1\) follows from the congruence. Every counted \(w\) has \(m\) choices of \(x\) and \(2k\) choices of \(v\), since \(v\mapsto v^{kA}\) has kernel of size \(k\) on \(U(\mathbb F_\ell)\) and both eigenvalues occur. Dividing gives (1).

As an exact check in the even-limit case, take \(\ell=100103\), \(P=50051\), \(k=8\), \(d=12513\), \(A=1\), \(B=2\). Both \(\ell,P\) are prime by trial division. Starting at \((U,V)=(1,0)\), apply \((U,V)\mapsto(3U+8V,U+3V)\bmod\ell\) for \(P\) inputs. Among them, 3147 have \(\chi(V^2-1)=-1\) and \(T_d(-V)=1\), precisely the coset in (1). Exactly 1603 have \(9-8V^2\) nonsquare. On all 3147 inputs, each of \(r=d+2,3d+2\) gives exactly \(5+4T_r(V)=9-8V^2\bmod\ell\). The main term of (1) is \(50051/32\).

### Gaps

When \(A+|B|\) or \(k\) is large, the error may exceed the main term. Taking the positive torus coset and \(B/A=2\) would give an identically square target on that coset. The negative coset in (1) uses the actual oddness of \(r\) and avoids this obstruction.

## Which unbounded sets of partner exponents now have zero density of earlier indices?

### Takeaway

Fix coprime integers \(A\ge1,B\ne0\) and a finite set \(S\) of primes. Let \(\mathcal R\) be any set of positive odd integers such that for every \(d\) coprime to the primes in \(S\), all sufficiently large \(r\in\mathcal R\) satisfy \(d\mid Ar-B\). The set of earlier indices \(j\) having a mark for any \(r\in\mathcal R\) has upper density zero among all integers and relative to prime \(j\). There is no prescribed relationship between the sizes of \(j,r\) and no rate of convergence in the hypothesis.

### Cited findings

For some \(\delta>0\), there are \(\gg X/\log X\) primes \(X<\ell\le2X,\ \ell\equiv7\bmod8\), such that \(P_\ell\mid\operatorname{ord}_{\ell}(\beta)\) for a prime \(P_\ell>X^{1/2+\delta}\). The input group can be made independent across \(\gg X^{1/2+\delta}/\log X\) such fields after fixing their small cofactors. [Large-prime-order and matching proof](affine-band-sieve.md) · [Xi's simultaneous shifted-factor theorem](https://www.impan.pl/en/publishing-house/journals-and-series/acta-arithmetica/all/179/4/92216/how-strong-can-primes-be)

### Inferences

Enlarge \(S\) by 2. Remove fields with \(s^L\mid\ell+1\) for some \(s\in S\). The prime number theorem in the finitely many progressions modulo \(s^L\), for fixed sufficiently large \(L\), costs less than half the preceding lower bound. Thus the \(S\)-part \(k_\ell=\prod_{s\in S}s^{v_s(\ell+1)}\) is bounded by a fixed \(K\) throughout the retained family. One can keep \(n\gg X^{1/2+\delta}/\log X\) distinct \(P_\ell\)'s, as each occurs at most \(X/P_\ell+1\) times. Set \(d_\ell=(\ell+1)/k_\ell\). For this fixed \(X\), all but finitely many \(r\in\mathcal R\) satisfy the required congruences for every \(\ell\).

Fix \(j\) modulo the lcm of the \(m_\ell=(\ell-1)/P_\ell\). The inputs in each field run over one coset of order \(P_\ell\) when varying \(j\bmod P_\ell\). All \(P_\ell\)'s exceed all \(m_\ell\)'s. The same local failures from (1) therefore exclude a fraction at least \(1/(5K)\) independently in each field for every \(r\) in the tail of \(\mathcal R\), once \(X\) is large. For prime \(j\), removing \(j=0\bmod P_\ell\) costs at most one class per field, so a fraction \(1/(6K)\) still fails. CRT and the prime number theorem on the surviving reduced classes for each fixed modulus give upper densities \(O(\exp(-n/(6K)))\) in both cases.

Every individual exceptional odd \(r\) at this fixed \(X\) has density zero of earlier indices: run (1) on arbitrarily large independent prime families with \(A=1,B=r,k=1\). The finite set of such \(r\)'s adds zero upper density. Taking \(X\to\infty\) proves the theorem.

For example it applies to all odd exponents \(r=2^{n!}+1\), since \(2^{n!}\equiv1\bmod d\) eventually for every odd \(d\). Their least prime factors tend to infinity, since every fixed odd prime eventually sees residue 2. Thus eliminating bounded prime divisors of \(r\) cannot give this conclusion. The result also applies to arbitrary sequences of distinct prime exponents tending to 2 modulo every odd modulus. Such prime sequences exist by Dirichlet's theorem in reduced classes congruent to 2 modulo growing odd lcms and to 1 modulo a prescribed power of 2.

One may allow countably many possible accumulation points. Suppose the residues of the exponents are regarded in the compact metrizable ring \(\widehat{\mathbb Z}\), and every accumulation point of \(\mathcal R\) belongs to a *countable* set of points each agreeing, outside a finite set of primes, with a nonzero rational number integral there. The same zero-density conclusion follows. Given \(\epsilon>0\), list those limit points. At the \(i\)-th choose sufficiently many of the preceding fields to obtain a clopen neighborhood on which all odd exponents together allow earlier upper density \(<\epsilon 2^{-i}\), in both senses. It is enough in this neighborhood to fix the residues modulo the \(d_\ell\)'s, where the limit point agrees with the rational value. Compactness of the set of limit points gives a finite subcover. All but finitely many \(\mathcal R\) lie in that finite union. Subadditivity for this finite family and the fixed-exponent argument conclude the proof.

### Gaps

An arbitrary sequence of prime exponents can have limits in \(\widehat{\mathbb Z}^{\,\times}\) outside the specified class. The theorem leaves such exponents and the unrestricted uniqueness question open.

## What restriction applies to every partner of a typical earlier index?

### Takeaway

There is an absolute \(\eta>0\) such that, except for \(O(J\exp(-(\log J)^{1/2+\eta}))\) earlier indices \(j\le J\), every odd partner exponent, however large, lacks a short rational residue at almost every member of an explicitly characterized family of auxiliary fields. This restriction applies simultaneously to all partner exponents.

### Cited findings

In the proof of the asymmetric shifted-prime result, a finite partition of the logarithmic sizes is used. Thus on *every* sufficiently large dyadic scale one of finitely many fixed pairs of exponents \(a,b\) occurs, with \(a>1/2,\ b<a\). Each such scale has \(n\gg X^a/\log X\) fields, distinct \(P_\ell>X^a\), \(P^+(\ell+1)\le X^b\), and \(\log M\ll X^b+\sqrt X\log X\) for \(M=\operatorname{lcm}(\ell+1)\). All constants and positive exponent gaps can be chosen uniformly over the finite list. [Asymmetric prime family and entropy estimates](independent-periods.md)

### Inferences

Choose a small fixed \(\rho>0\) such that every pair \(a,b\) above has \(a-1/2>10\rho\) and \(a-b>10\rho\). Use a dyadic scale \(X\asymp c\log J\) with sufficiently small absolute \(c>0\), and its asymmetric family. Say that an integer \(r\) passes the following small-residue test in a field if some \(k\mid\ell+1\) and coprime positive \(A,|B|\), with
\[
    k\le X^\rho,\qquad \max(A,|B|)\le X^\rho,\qquad
       Ar\equiv B\pmod{(\ell+1)/k},
\]
exist. Both signs of \(B\) are allowed. The conclusion is that every odd \(r\) marked with one of the nonexceptional \(j\)'s passes this test in fewer than \(nX^{-\rho}\) of the \(n\) fields.

Indeed, fix a residue \(r\bmod M\) of an odd exponent. For each field with a small-residue test choose one witness \(k,A,B\). Formula (1) gives at least \(P_\ell/(5k)\) failures in every input cofactor class, since \(k(A+|B|)\sqrt\ell/P_\ell=o(1)\). The classes of \(j\bmod P_\ell\) that fail depend only on the chosen exponent residue. Thus if at least \(nX^{-\rho}\) fields have witnesses, the permitted \(j\) density, conditional on every fixed \(j\bmod D\) with \(D=\operatorname{lcm}m_\ell\), is at most \(\exp(-n/(5X^{2\rho}))\). Union over all such \(r\) costs at most \(M\). By the exponent gaps, \(\log M=o(nX^{-2\rho})\). Let \(Q=\prod P_\ell\), so \(\log Q=O(X)\) by Chebyshev. The lcm bound \(\log D=O(X^{1-a})\) gives \(DQ\le J\) on choosing \(c\) small. Completing the final period bounds the number of exceptional \(j\le J\) by
\[
   (J+DQ)M\exp(-n/(5X^{2\rho}))
       \ll J\exp\big(-(\log J)^{1/2+\eta}\big)
\]
for some absolute \(\eta>0\). This error is also \(o(\pi(J))\), so the restriction holds for a relative-density-one set of prime \(j\). The argument used oddness only and accepts unrestricted \(r\) directly, including residues noninvertible modulo \(M\).

In particular, the bound excludes entire unbounded progressions of partner exponents for those \(j\), such as every odd \(r\) within \(X^\rho\) and at nonzero distance from an arbitrary multiple of the same \(M\). The quantitative claim concerns the selection at scale \(\asymp\log J\) for the count through \(J\).

### Gaps

The small-residue test can fail for almost every field at a possible exponent. No local argument here eliminates these remaining exponent classes.
