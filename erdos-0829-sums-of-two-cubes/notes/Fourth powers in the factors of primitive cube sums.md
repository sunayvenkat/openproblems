# Fourth powers in the factors of primitive cube sums

Let \(N=a^3+b^3\), with \(a>b>0\) coprime, and put \(s=a+b,\ t=a-b,\ Q=a^2-ab+b^2=N/s\). Then \(4Q=s^2+3t^2\), \(N<s^3<4N\), and \(\gcd(s,Q)\mid3\). If \(3\mid N\), then \(3\mid s\) and \(v_3(Q)=1\). Every prime divisor of \(Q\) other than 3 is \(1\bmod3\). The sole equal primitive pair is \((1,1)\).

## Counting across all inputs with prescribed exceptional primes

**Theorem 1.** Fix a prime power \(k=\ell^e\ge4\). For every finite set \(S\) of rational primes, there are at most \(A_k^{1+|S|}\) ordered coprime pairs \(a,b>0\) for which \(k\mid v_p(a^3+b^3)\) at every \(p\notin S\). The count sums over all positive values of \(a^3+b^3\), with no height bound. The constant depends only on \(k\). In particular, at a given \(N\), the primitive count satisfies a fixed logarithmic-power bound whenever the number of primes whose exponents are nonzero modulo \(k\) is \(O(\log\log(3N))\), with a fixed implied constant.

Work in the Eisenstein integers of \(K=\mathbb Q(\omega)\), \(\omega^2+\omega+1=0\). Outside the prime above 3 the factors \(s,\alpha=a+\omega b,\bar\alpha\) are pairwise coprime. A common prime would divide \((1-\omega)b\) or \((\omega-\bar\omega)b\) and then \(a\). Their valuations outside the primes over \(S\cup\{3\}\) are multiples of \(k\). The identity \(s+\omega\alpha+\omega^2\bar\alpha=0\) gives
\[
 z=-\omega\alpha/s,\qquad 1-z=-\omega^2\bar\alpha/s .
\]
Since \(\mathbb Z[\omega]\) is a unique factorization domain with six units, each of \(z,1-z\) belongs to one of at most \(6k^{2|S|+1}\) classes modulo \(K^{\times k}\). Choose representatives \(u,v\) supported over \(S\cup\{3\}\). For fixed classes, write \(z=u X^k,\ 1-z=v Y^k\). Every such \(z\) gives a point \((u^{1/k}X,v^{1/k}Y)\) on the same smooth Fermat curve \(C_k:x^k+y^k=1\). The first coordinate recovers \(z\) by taking its \(k\)-th power. In turn \(z\) recovers \(b/s\) by a nonconstant affine linear map, hence both positive coordinates by coprimality.

Let \(J_k\) be the Jacobian and fix once and for all a number field \(K_0\) containing \(K,\mu_k\) and \(J_k[\ell]\). The field \(L=K_0(u^{1/k},v^{1/k})\) is a Galois \(\ell\)-extension of degree at most \(k^2\). Let \(T\) consist of the primes of \(K_0\) over \(S,3,\ell\) and the bad reduction primes of \(J_k\). Then \(|T|\ll_k1+|S|\) and \(L/K_0\) is unramified outside \(T\).

Here is a rank bound that does not depend on the sizes of the primes of \(S\). Let \(G\) be the Galois group of the maximal pro-\(\ell\) extension of \(K_0\) unramified outside \(T\). The number \(d(G)\) of topological generators equals \(\dim_{\mathbb F_\ell}\operatorname{Hom}(G,\mathbb F_\ell)\). Kummer theory bounds this last dimension by the dimension of the \(T\)-units modulo \(\ell\)-th powers plus the \(\ell\)-rank of the \(T\)-ideal class group. Indeed, a defining radical has valuation divisible by \(\ell\) outside \(T\), and the ideal obtained by dividing these valuations by \(\ell\) gives the class group term. Dirichlet's unit theorem and the class number of the fixed field \(K_0\) give \(d(G)\le |T|+O_k(1)\).

For the subgroup \(G_L\) fixing \(L\), Schreier's generator inequality gives \(d(G_L)\le1+[L:K_0]\,(d(G)-1)\). Every cyclic \(\ell\)-extension of \(L\) unramified outside \(T\) lies in this tower, since the compositum of its conjugates is still an \(\ell\)-extension over \(K_0\). The multiplication-by-\(\ell\) Kummer map embeds \(J_k(L)/\ell J_k(L)\) into characters with values in the constant group \(J_k[\ell]\). They are unramified away from \(T\), by good reduction and the finite étale multiplication map at primes away from \(\ell\). Thus
\[
 \operatorname{rank}J_k(L)\le 2g(C_k)d(G_L)\ll_k 1+|S|.
\]
The Fermat curve has genus \((k-1)(k-2)/2\ge3\) and a rational base point. The uniform Mordell–Lang bound gives \(\#C_k(L)\le c_k^{1+\operatorname{rank}J_k(L)}\). Multiplying by the number of class pairs proves the assertion. This argument uses the generalized Fermat descent and the modern exponential rank bound. For a pure fourth power, Bruin already proved that there are no nontrivial coprime solutions. [Darmon and Granville](https://www.math.mcgill.ca/darmon/pub/Articles/Research/12.Granville/pub12.pdf) · [Dimitrov, Gao and Habegger](https://annals.math.princeton.edu/2021/194-1/p04) · [Gao, Ge and Kühne](https://arxiv.org/html/2105.15085v4#S1.SS1) · [Bruin](https://link.springer.com/chapter/10.1007/10722028_9)

## Ninth powers across all denominators of a cubic twist

**Theorem 1a.** Let \(m,k\) be powers greater than one of the same prime \(\ell\). Suppose \(1/m+2/k<1\). Across all inputs, the number of primitive pairs for which
\[
             m\mid v_p(s),\qquad k\mid v_p(Q)\qquad(p\notin S)
\]
is at most \(A_{m,k}^{1+|S|}\), uniformly in the exceptional primes. For \(m=2,\ k=8\), the coordinate sum need only be a square outside \(S\). For \(m=9,\ k=3\), the quadratic factor need only be a cube there.

Use the Eisenstein factors and \(z\) of Theorem 1. Fix \(\xi^k=-1\) and normalize the curve
\[
                  V^m=\frac{1+U^k}{(U-\xi)^k}.
\]
The radicand has \(k-1\) simple zeros and a pole of order \(k-1\) at \(\xi\). It is a unit at infinity. A simple zero gives degree \(m\), and \(\gcd(m,k-1)=1\) gives ramification index \(m\) at all \(k\) branch points. Riemann–Hurwitz yields \(g=(m-1)(k-2)/2>1\), precisely under the stated inequality.

Fix a number field containing \(K,\xi,\mu_{mk}\), the \(\ell\)-torsion of the Jacobian of this curve, and a geometric base point. Adjoin \(u\) satisfying \(u^k=z/(1-z)\). Outside primes over \(S\cup\{3,\ell\}\), this cyclic extension is unramified, since the numerator and denominator are unit multiples of \(\alpha,\bar\alpha\), with valuations divisible by \(k\). Adjoin an \(m\)-th root \(v\) of the radicand evaluated at \(u\). At poles of \(u\) the radicand is a unit. At integral \(u\), the \(k\) roots of \(-1\) have distinct residues away from \(\ell\). At any of these roots other than \(\xi\) the valuation of the radicand is \(v_{\mathfrak p}(1+u^k)\), whereas at \(\xi\) it is \((1-k)v_{\mathfrak p}(1+u^k)\). A positive valuation of \(1+u^k=1/(1-z)\) comes from \(s\), hence is divisible by \(m\). All other valuations are zero. Away from \(\ell\), adjoining an \(\ell\)-power root of an element with valuation divisible by that power requires only an unramified extension, by Hensel's lemma on units.

The point \((u,v)\) recovers \(z=u^k/(1+u^k)\). Its field lies in a Galois \(\ell\)-extension of degree at most \(k m^k\) unramified outside the indicated set. Indeed the conjugates of the cyclic second stage are abelian \(\ell\)-extensions over the first. There are at most \(A_{m,k}^{1+|S|}\) possibilities for this Galois field. With the notation of Theorem 1, \(d(G)\ll_{m,k}1+|S|\). Every Galois quotient of degree at most \(D=k m^k\) is detected by a permutation representation into the symmetric group on \(D\) letters, and there are at most \((D!)^{d(G)}\) choices of generator images. Over each field the same Schreier and Jacobian argument as in Theorem 1 gives at most \(A_{m,k}^{1+|S|}\) points. Increasing the constant absorbs the product. This is a quantitative application of the solvable-cover approach to generalized Fermat equations. [Darmon and Granville, §§3–4](https://www.math.mcgill.ca/darmon/pub/Articles/Research/12.Granville/pub12.pdf) · [Uniform Mordell–Lang, Theorem 1.1](https://arxiv.org/html/2105.15085v4)

For the denominator applications the genera are seven for \(m=3,k=9\) and four for \(m=9,k=3\). In the latter case take \(\xi=-1\) and \(w=(u-1)/(u+1)\). The curve is \(4v^9=1+3w^2\).

**Application to the occupied denominators in Erdős #829.** Fix cube-free \(d\). Outside \(3d\) the prime exponents in both \(s\) and \(Q\) are multiples of three for every primitive pair at every \(dq^3\). For either choice \(F=s\) or \(F=Q\), and any fixed finite set of primes \(T\), there are at most
\[
                  A^{1+\omega(d)+|T|}
\]
such pairs across **all** \(q\ge1\) for which \(9\mid v_p(F)\) whenever \(p\nmid3d\) and \(p\notin T\). Use \((m,k)=(9,3)\) for \(F=s\) and \((3,9)\) for \(F=Q\). In particular for \(q\mid M\), the pairs whose reduced primitive coordinates have at most \(j\) exceptions outside \(3d\) in either factor contribute at most
\[
                  2 A^{1+\omega(d)+j}\sum_{i=0}^j\binom{\omega(M)}i
\]
to the entire unordered count at \(dM^3\), including pairs with common factors by rescaling. Thus for \(\omega(d)=O(\log\log(3dM^3))\) and fixed \(j\), these contributions satisfy the desired fixed logarithmic power independently of all gcds. A sequence violating the bound in this range must draw its excess from pairs with more than \(j\) exceptions in **both** factors, for every fixed \(j\). The ninth-power condition places no upper bound on the primes or exponents in the ninth-power part.

## An elliptic curve for each fourth-power class

Write \(36Ns=Ck_s^4\) with \(C>0\) fourth-power-free. Associate to the primitive pair the following rational point:
\[
 E_C^-:\ Y^2=X^3-CX,\qquad
 P_s=\left(-\frac{3s^2}{k_s^2},\frac{9s^2t}{k_s^3}\right).
\]
The equation follows from \(4Q-s^2=3t^2\). For each nonempty class \(C\) at fixed \(N\), let \(M_C\) be its number of primitive pairs and \(r_C\) the rational rank of the subgroup generated by its \(P_s\).

**Theorem 2.** Each \(P_s\) has infinite order. At fixed \(N\), any two distinct pairs in one class give independent points over \(\mathbb Q\). Uniformly in \(C,N\), one has \(M_C\ll4^{r_C}\).

For every integral \(D\ne0\), the order of the torsion on \(y^2=x^3+Dx\) over \(\mathbb Q\) divides 4. At good primes \(p\equiv3\bmod4\) the curve has \(p+1\) points by pairing \(x\) with \(-x\). For each odd prime \(\ell\), Dirichlet's theorem supplies such \(p\ne\ell\) with \(p+1\) prime to \(\ell\). Good primes \(p\equiv3\bmod8\) bound the 2-part by 4. When \(D<0\), full rational 2-torsion already exhausts this bound if \(-D\) is a square. Otherwise the sole rational point of order two is \((0,0)\), and a rational half would require \(X^2=D\) by duplication. Hence every \(P_s\), which has positive \(Y\), has infinite order.

### Two uniform height estimates

Use the rational 2-isogeny with kernel \(\{O,(0,0)\}\) to \(y^2=x^3+4Cx\). Set \(b_2=2\) if \(16\mid4C\), and \(b_2=1\) otherwise. Rescale the image curve to \(E_B:y^2=x^3+Bx\) with fourth-power-free \(B=4C/b_2^4>0\). The resulting image \(P'_s\) has
\[
 x(P'_s)=\frac{X(P_s)^2-C}{b_2^2X(P_s)}
        =\left(\frac{3t}{b_2 k_s}\right)^2 .
\]
Let \(w_s=b_2k_s/\gcd(b_2k_s,3t)\), and let \(g=\gcd_s w_s\) in the given class. The gcd cancelled in \(w_s\) divides 6. For \(p\ge5\), \(p\mid k_s\) implies \(p\mid N\), while \(p\mid t,N\) would force \(p\mid a,b\). At 3, if \(3\mid N\) then \(t\) is a unit, and otherwise \(3\nmid k_s\). At 2, an odd \(N\) has odd \(t\). If \(v_2(N)=1\), then \(v_2(k_s)=1,\ b_2=1\). If \(4\mid N\), then \(v_2(t)=1\). Since \(C(\gcd_s k_s)^4=36N\gcd_s s\), this yields
\[
 B g^4\ge N(\gcd_s s)/9.
\]
All points generated by the \(P'_s\) belong at each \(p\mid g\) to the formal subgroup of denominator at least \(p^{v_p(g)}\). Indeed \(x\) in reduced form has denominator \(w^2\), and the formal parameter \(-x/y\) at infinity has valuation \(v_p(w)\). Formal addition and negation preserve this valuation lower bound on the integral equation. Thus \(g\mid w\) for every nonidentity point of this subgroup.

For a nontorsion point of \(E_B\), write \(Z=x^2/B=U/V\) in lowest terms, \(U,V>0\). Then \(Bw^4\mid UV(U+V)^2\). At \(p\mid w\) one has \(v_p(V)=4v_p(w)+v_p(B)\). At \(p\mid B\) with \(p\nmid w\), put \(f=v_p(B)\le3,\ a_0=v_p(x)\ge0\). If \(2a_0<f\), then \(3a_0=v_p(y^2)\) is even, so \(a_0=0\) and \(v_p(V)=f\). If \(2a_0>f\), then \(a_0+f\) is even, so \(v_p(U)=2a_0-f>0\) is \(f\bmod4\) and is at least \(f\). In case of equality \(f=2,\ a_0=1\), and \(v_p(U+V)\) is positive and odd by the curve equation. Consequently \(h(Z)=\log\max(U,V)\ge(\log(Bw^4)-\log4)/4\).

On either curve \(y^2=x^3+Dx\) put \(Z=x^2/D\). Its canonical height satisfies \(\hat h(P)=\lim_{j\to\infty}4^{-j-1}h(Z(2^jP))\), since \(h(Z)=2h(x)+O_D(1)\). The duplication map is
\[
 Z(2P)=\frac{(Z-1)^4}{16Z(Z+1)^2}.
\]
For signed coprime numerator \(u\) and denominator \(v>0\), the raw homogeneous pair is \(((u-v)^4,16uv(u+v)^2)\). A common divisor can occur only at 2 and only when both entries \(u,v\) are odd. In that case one of \(u-v,u+v\) has valuation exactly 1, the gcd divides 64, and the reduced next pair has opposite parities. Opposite parities persist. If \(Z>0\), the largest raw absolute value is at least \((15/16)^4\max(u,v)^4\). This follows from the numerator if the smaller entry is at most \(1/16\) of the larger, and from the denominator otherwise. Summing the resulting height inequalities gives
\[
 \hat h(P)\ge\tfrac14 h(Z)+\tfrac13\log(15/16)-\tfrac1{16}\log64.
\]
In particular every nontorsion point of the subgroup generated by the \(P'_s\) satisfies
\[
 \hat h(P)\ \ge\ \tfrac1{16}\log N-\tfrac1{16}\log2304+\tfrac13\log(15/16)
 \ >\ \tfrac1{16}\log N-0.506.                                      \tag{1}
\]

For the source points \(Z=-s^3/(4N)=-s^2/(4Q)\), its height is exactly \(\log(4Q/c_0)\), where \(c_0=\gcd(s^2,4Q)\in\{1,3,4,12\}\) is fixed by \(N\). This uses that \(Q\) is odd, and \(v_3(Q)=1\) exactly when \(3\mid N\). The first cancellation factor \(g_0\) of the duplication map is also fixed by \(N\). It is 16 if \(v_2(N)=1\) and 1 otherwise. Indeed, only in the first case are numerator and denominator both odd, with \(Z\equiv-1\bmod4\), because \(s/2\) is odd and \(Q\equiv1\bmod4\). For \(Z=-u/v<0\), \(u,v>0\), the largest raw absolute value is exactly \((u+v)^4\) by
\[
 (u+v)^4-16uv(u-v)^2=(u^2-6uv+v^2)^2.
\]
The iterates are negative. Hence
\[
 0\le \hat h(P_s)-\tfrac14 h(Z)+\tfrac1{16}\log g_0\le\tfrac13\log2.
\]
Isogeny doubles the canonical height. Since \(s\) varies by a factor less than \(4^{1/3}\), it follows both that
\[
 \hat h(P'_s)=\tfrac13\log N+O(1),
 \qquad
 |\hat h(P'_s)-\hat h(P'_{s'})|\le\log2.                             \tag{2}
\]

### Packing and independence

The images \(P'_s\) are distinct. The kernel point of the isogeny sends \(X\) to \(-C/X>0\) on a source point with \(X<0\), and \(X^2/C=s^3/(4N)\) recovers \(s\). The latter sum determines the unordered pair.

Work first modulo torsion in the subgroup generated by these images. In one coset modulo 4 there are at most \(O(1)\) distinct free-lattice vectors of our set. Indeed, for \(H=\log N\), nonzero differences in the coset have squared canonical norm at least \(16(H/16-0.506)\) by (1), whereas each vector has squared norm \(H/3+O(1)\) by (2). Distinct vectors therefore have scalar product at most \(-H/6+O(1)\). Nonnegativity of the squared norm of their sum bounds their number absolutely for all sufficiently large \(H\). Small \(N\) are absorbed in the constant. The torsion has at most four elements, and the number of cosets is \(4^{r_C}\). This proves the count in Theorem 2.

If two distinct sums at the same \(N\) are in one class, their ratio is a nontrivial rational fourth power strictly between \(4^{-1/3}\) and \(4^{1/3}\). Each inert prime and the prime 3 occur in \(s\) to an exponent determined by \(N\). The numerator and denominator of the reduced ratio must therefore both contain a split prime to at least the fourth power. The smallest two distinct split primes are 7 and 13, so \(N\ge(7\cdot13)^4\). In a subgroup of rank one, two nontorsion points with different absolute free coordinates have heights differing by at least three times the height of a generator modulo torsion. By (1) this exceeds \(\log2\) in this range, contrary to (2).

The remaining possibility would give \(P_s=\pm P_{s'}+T\) with rational torsion \(T\), since the preimage under an isogeny of a torsion point is torsion. The point \((0,0)\) sends a negative \(X\) to a positive one. If \(C\) is a square, write \(r=\sqrt C\) and \(\zeta=-X/r\), which lies in \((1/2,1)\) for our points. Addition by \((r,0)\) sends \(\zeta\) to \((1-\zeta)/(1+\zeta)<1/3\), by the chord formula. The remaining point of order two is the sum of these two and sends this interval to positive \(X\). Identity torsion leaves \(X\) unaltered, determining \(s\). This proves independence in all cases.

## Consequences for a single input

Suppose \(S\) is a finite set of rational primes. At any one \(N\), at most \(A^{1+|S|}\) primitive pairs satisfy
\[
 2\mid v_p(a+b)\quad\hbox{and}\quad 4\mid v_p(a^2-ab+b^2)
 \quad(p\notin S\cup\{2,3\}),                                      \tag{3}
\]
where \(A\) is absolute. Indeed \(36Ns=36s^2Q\), so the positive fourth-power-free integer \(C\) is supported on \(S\cup\{2,3\}\), giving at most \(4^{|S|+2}\) classes. In the rational 2-isogeny descent, the image on \(E_C^-\) is described by signed square classes supported on \(C\), and the image on the dual curve by square classes supported on \(2C\). This follows by taking the square class of \(x\), sending \((0,0)\) to the class of the coefficient of \(x\). A valuation away from the coefficient must be even by the curve equation. The two image dimensions sum to \(2+\operatorname{rank}E_C^-(\mathbb Q)\), by the dual isogenies whose composite is multiplication by two. Thus \(\operatorname{rank}E_C^-(\mathbb Q)\le2\omega(C)+O(1)\). Summing Theorem 2 proves (3). [Silverman and Tate, *Rational Points on Elliptic Curves*, Chapter III](https://doi.org/10.1007/978-3-319-18588-0)

An input-only choice is to take in \(S\) the split primes whose exponents in \(N\) are not multiples of four and the inert primes whose exponents in \(N\) are odd. All its primitive pairs satisfy (3). This allows arbitrarily many inert primes of exponent two as well as split primes of exponent four. More flexibly, in any set of pairs for which (3) fails outside some fixed \(S\cup\{2,3\}\) at at most \(j\) primes per pair, the bound is
\[
 A^{1+|S|+j}\sum_{i=0}^{j}\binom{\omega(N)}i .
\]
The exceptional primes may vary with the pair. For fixed \(j\) and \(|S|=O(\log\log(3N))\), this is a fixed logarithmic power. For example, at a perfect square \(N\), one only has to count primes in \(Q\) whose exponents are \(2\bmod4\), apart from 2 and 3.

There is also an exact interpretation at square-free inputs. Over the field
\[
 F=\mathbb Q(i,C_s^{1/4}:s\ \text{represented at }N)
\]
scale each \(P_s\) to a point on \(E:y^2=x^3-x\) by dividing coordinates by \(C_s^{1/2},C_s^{3/4}\), using positive real roots. Write \(V\) for their span in \(E(F)\otimes_{\mathbb Z}\mathbb Q\) under complex multiplication by \(\mathbb Q(i)\). For \(\sigma\in\operatorname{Gal}(F/\mathbb Q(i))\), the point scaled from \(C\) has character \(\sigma(C^{1/4})/C^{1/4}\), with \(i\) acting by \((x,y)\mapsto(-x,iy)\). Characters for two sums agree precisely when their ratio is a rational fourth power. Indeed the ratio of the two positive roots would lie in \(\mathbb Q(i)\cap\mathbb R=\mathbb Q\), and \(C_sk_s^4=36Ns\). Different characters give independent eigenspaces. Within one class, independence over \(\mathbb Q\) of the rational points on \(E_C^-\) implies independence over \(\mathbb Q(i)\), by adding and subtracting a relation and its complex conjugate on the rational twist. Thus
\[
 \dim_{\mathbb Q(i)} V=\sum_C r_C .
\]
At square-free \(N>2\), distinct positive sums are distinct divisors with no ratio a rational fourth power. Hence the number of unordered positive pairs is **exactly** this dimension. The degree of \(F\) can grow with the number of primes dividing \(N\). Bounding how many of these characters occur at one square-free \(N\) is still open.

### Which sums of the elliptic points have a rational half?

Put \(K_0=\mathbb Q(\zeta_{24})\) and \(F=K_0(C_s^{1/4}:s\ \text{represented})\); this fixed enlargement of the base field preserves the independence already proved. Denote by \(W_s\) the point scaled onto \(E:y^2=x^3-x\). Let \(h=\#\{p\mid N:p\equiv1\bmod3\}\). For any subset \(I\) of the unequal primitive representations, set
\[
 \theta_s=\frac{s+i\sqrt3\,t}{2\sqrt Q},\qquad
 \delta_s=\theta_s^2=\frac{s+i\sqrt3\,t}{s-i\sqrt3\,t}.
\]
All square roots of positive rationals in these formulas are the positive real ones. The following criterion requires calculations only in the fixed field \(K_0\):
\[
 \sum_{s\in I} W_s\in 2E(F)
 \quad\Longleftrightarrow\quad
 \left[\prod_{s\in I}\delta_s\right]\in
 \langle[C_s]:s\ \text{represented}\rangle
 \quad\text{in }K_0^\times/K_0^{\times4}.                           \tag{4}
\]
The dimension over \(\mathbb F_2\) spanned by the \(W_s\) modulo \(2E(F)\) is at most \(h\). At square-free \(N>2\) **any one, two or three distinct points are independent modulo two**.

Indeed \(\sqrt Q=k_s^2\sqrt {C_s}/(6s)\in F\) and \(x(W_s)=-s/(2\sqrt Q)\) is a square in \(F\), by its original expression \(-3(s/k_s)^2/\sqrt{C_s}\). Full 2-descent on the elliptic curve with roots \(0,1,-1\) tests divisibility by two using the square classes of \(x,x-1,x+1\). Their product is a square. Since \((1+\theta_s)^2/\theta_s=2(1-x)\) and \(2,-1\) are squares in \(F\), the three classes are \(1,[\theta_s],[\theta_s]\). A sum has a half precisely when \(\prod\theta_s\) is a square. Because \(i\in F\), this is equivalent to \(\prod\delta_s\) being a fourth power in \(F\). Kummer duality for the explicitly adjoined fourth roots gives (4). [Silverman, *The Arithmetic of Elliptic Curves*, Chapter X](https://www.math.brown.edu/johsilve/AECHome.html)

Write \((s+i\sqrt3\,t)/2\) as an Eisenstein integer of norm \(Q\). In the Eisenstein field each \(\delta_s\) is a unit times a product of powers of \(\pi_p/\bar\pi_p\), one chosen prime above each \(p\equiv1\bmod3\) dividing \(N\). The \(h\) ratios generate a subgroup in \(F^\times/F^{\times4}\); the six Eisenstein units are fourth powers in \(K_0\). All the \(\delta_s\) have order at most two in this subgroup, since \(\theta_s\in F\). Its elements of order dividing two form a space of dimension at most \(h\), proving the bound.

For square-free represented \(N>2\), one has \(3\nmid N\), since \(3\mid s\) would give \(9\mid N\). Each \(Q\) is square-free and greater than one. Indeed \(Q=1\) for a positive primitive pair requires \(a=b=1\). If (4) holds, the valuations of \(\prod\delta_s\) above two conjugate primes over each \(p\equiv1\bmod3\) must agree modulo four, since the \(C_s\) are rational. These valuations are opposites and \(K_0\) is unramified at \(p\). Their common parity is therefore even, which forces \(\prod_{s\in I}Q_s\) to be an integer square. One \(Q_s\) cannot be a square, and two distinct square-free divisors cannot have a square product. In a square product of three such divisors each prime occurs at most twice, so \(N^2/(Q_1Q_2Q_3)\) would be an integer square. But \(N<s_i^3<4N\) puts this quotient strictly between 1 and 4.

This gives an exact description of the missing estimate on this route. At square-free \(N>2\) write \(\Lambda=\sum_s\mathbb Z W_s\), taking only the displayed points. It is a free group of rank \(P(N)\) by the character argument. Then
\[
 P(N)=\dim_{\mathbb F_2}\frac{\Lambda\cap2E(F)}{2\Lambda}
          +\dim_{\mathbb F_2}\operatorname{im}\bigl(\Lambda\longrightarrow E(F)/2E(F)\bigr).
\]
The second term is at most \(h\le\log_2 N\). Bounding the first term by a fixed logarithmic power is necessary and sufficient on square-free inputs. Criterion (4) describes it as the space of binary relations whose elliptic sums acquire halves in \(F\). Its nonzero relations involve at least four representations. No uniform bound for this dimension is obtained here. At \(1729\) the splitting primes 1873 and 4297 give respective quadratic-character rows \((1,-1)\) and \((-1,1)\) for \(1-x(W_s)\) at sums \(13,19\), independently certifying the two directions. [Exact residues](../code/check_829_quartic_twists.gp)

## Infinitely many inputs in one elliptic class

Fix \(C\) and assume at least one unequal primitive pair occurs at some \(N\). Let \(r=\operatorname{rank}E_C^-(\mathbb Q)\). Across all \(N\le X\), the total number of these pairs in class \(C\) is
\[
                         \asymp_C (\log X)^{r/2}\quad(X\longrightarrow\infty).
\]
To see this, the image of all such pairs is precisely the set of rational points \((x,y)\) on the real open arc
\[
 \tfrac12<-x/\sqrt C<1,\qquad y>0,\qquad x\in-3\mathbb Q^{\times2}.
\]
For the inverse take \(v=\sqrt{-x/3}>0\) rational and \(u=y/(9v^3)\). Substitution gives \(u^2=(C/(9v^4)-1)/3\), so \(0<u<1\). Take the unique coprime positive \(a,b\) with \(a/b=(1+u)/(1-u)\). Then \(t/s=u\), \(36Ns=C(s/v)^4\) and \(s/v\) is an integer since \(36Ns\) is integral and \(C\) is fourth-power-free. This inverts both coordinates.

For these points (2) on the source gives \(\hat h(P_s)=\tfrac16\log N+O(1)\). A ball of squared height \(T\) in the rational Mordell–Weil group has \(\asymp_C T^{r/2}\) points by lattice point counting. This gives the upper bound. For the lower bound take one of the represented points \(P\). The coset \(P+2E_C^-(\mathbb Q)\) has the same \(x\)-square class by 2-isogeny descent. Multiples of \(2P\) are dense in the real identity component, which is a circle, since \(P\) has infinite order. Finitely many translates of the open arc by these multiples cover the component containing \(P\), by compactness. Moving a coset point to the arc by one of these finitely many translations changes its height norm \(\sqrt{\hat h}\) by a bounded amount, with bounded multiplicity. The lower bound follows from counting this finite-index coset in a ball of slightly smaller radius.

For \(C=12\), the pair \((2,1)\) at \(N=9\) gives \(P=(-3,3)\). This curve has rank one. On \(E_{12}^-\) the descent image contains the independent square classes \(-3,-2\) from \((-3,3),(-2,4)\). Among the eight classes supported on \(-1,2,3\), the class \(-1\) is impossible since \(W^2=-U^4+12V^4\) with coprime \(U,V\) has no solution modulo 3 when \(3\nmid U\), and otherwise has odd valuation at 3. On the dual curve the positive possibilities are \(1,2,3,6\), and \((0,0)\) realizes \(3\). The class 2 would require \(W^2=2U^4+24V^4\), impossible modulo 16 for odd \(U\), and of odd valuation at 2 for even \(U\). Thus the rank is \(2+1-2=1\). By Theorem 2 there is **at most one** primitive pair of this class at each \(N\), and the number of inputs \(N\le X\) where it occurs grows on the order of \(\sqrt{\log X}\). This also explains why Theorem 1, which counts across all inputs, needs a stronger prime-exponent condition than (3).

For an example where two pairs genuinely occupy one class, take
\[
 N=99231677212822366786286592191400352446033466.
\]
The pairs \((462850932272155,42108910490631)\) and \((367318688198535,367595636735131)\) have sums with ratio \((67/61)^4\) (larger over smaller). They have the same \(C=29184469345468828092938250453541299621\). With \(t=a-b\) in the displayed orders, reduction on \(E_C^-\) at 23 gives \([8]P_1=O,\ [8]P_2=(18,13)\). At 47, \([16]P_1=(9,25),\ [16]P_2=O\). The nonzero reductions have order three. Thus an integer relation between the points must have both coefficients divisible by three. There is no rational 3-torsion, so division and infinite descent give an independent certificate of rank at least two. [Exact verifier](../code/check_829_quartic_twists.gp)
