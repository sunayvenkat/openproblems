# How early do divisible blocks return?

For a block \((n+1),\ldots,(n+k)\), let its first return be the least \(m>n\) for which its product divides the product of the block beginning at \(m+1\). **For each fixed \(k\ge3\), every starting point has a return by \(C_k n^{k-1}\). For each fixed \(k\ge2\) and \(0<\delta<1/k\), almost every starting point has its first return after \(n^{1+\delta}\).** These are affirmative answers to both fixed-length growth questions Erdős and Straus posed on page 64 of their 1977 paper. Interpolation constructs the return for every start. A determinant counts the rare starts with an early return. A weaker form of the density conclusion already follows from Bombieri and Pila's 1989 theorem. The catalog problem that prompted this investigation, Erdős #931, concerns equality of prime factors and remains open. ([Erdős and Straus, p. 64](https://www.renyi.hu/~p_erdos/1977-18.pdf#page=2) · [Bombieri and Pila](https://people.maths.ox.ac.uk/pila/Ovals.pdf) · [Conjectures.io #931](https://conjectures.io/problems/erdos931-erdos-931) · [ErdősProblems.ai #931](https://erdosproblems.ai/wiki/problems/diophantine_problems/E0931))

## Bounds for every start and for almost every start

Write \(A(n,k)=(n+1)\cdots(n+k)\), and let \(f(n,k)\) denote its first return. The minimum exists because \(m=n+A(n,k)\) works. Erdős and Straus asked for an upper bound \(f(n,k)<n^{k-\eta}\), with some \(\eta>0\), for all or almost all large \(n\) at fixed \(k>5\). They also asked for \(f(n,k)>n^{1+\delta}\) for infinitely many, perhaps almost all, \(n\) for some \(\delta>0\) at fixed \(k>1\). Here “almost all” means that the proportion of exceptional integers up to \(X\) tends to zero as \(X\to\infty\). ([Original definition and questions](https://www.renyi.hu/~p_erdos/1977-18.pdf#page=2))

**Upper bound.** For every fixed \(k\ge3\) there is a constant \(C_k\) such that \(f(n,k)\le C_k n^{k-1}\) for every positive integer \(n\). In the historical question one can, for example, take \(\eta=1/2\) at every \(k>5\).

**Lower bound.** For \(k\ge2\) fixed and all real \(N,T\ge1\),
\[
\#\bigl\{(n,m)\in\mathbb Z^2:
 N\le n<2N,\ n<m\le Tn,\ A(n,k)\mid A(m,k)\bigr\}
 \ll_k T^k\log(2T).
\tag{1}
\]
In particular, for every \(\delta>0\),
\[
\#\{n\le X:f(n,k)\le n^{1+\delta}\}
 \ll_{k,\delta} X^{k\delta}\log(2X).
\tag{2}
\]
For \(0<\delta<1/k\) this is \(o(X)\). More precisely, for every fixed \(C>1/k\), almost all \(n\) satisfy
\[
 f(n,k)>\frac{n^{1+1/k}}{(\log n)^C}.
\tag{3}
\]
For example, at length four, fewer than a proportion tending to zero have a return by \(n^{5/4}/\sqrt{\log n}\).

To deduce (2), apply (1) on \(N\le n<2N\) with \(T=(2N)^\delta\) and sum over dyadic intervals. For (3), take \(T=(2N)^{1/k}/(\log N)^C\) for \(N\ge3\). The number of exceptional starts in that interval is \(O_{k,C}(N(\log N)^{1-kC})=o(N)\). The dyadic sum is \(o(X)\), by first fixing a threshold above which each interval has exceptional proportion at most an arbitrary \(\varepsilon>0\).

## Interpolation constructs a return for every start

Fix \(k\ge6\). Write \(B(X)=A(X,k)\), \(D_i=(i-1)!(k-i)!\), \(C_i=\binom{k-1}{i-1}\), and introduce the cardinal polynomials
\[
 L_i(X)=\frac{(-1)^{i-1}}{D_i}\prod_{s\ne i}(X+s).
\]
They satisfy \(L_i(-r)=\boldsymbol1_{r=i}\) and are integral at every positive integer because \(L_i(n)=(-1)^{i-1}\binom{n+i-1}{i-1}\binom{n+k}{k-i}\). An integer combination \(F\) of \(1,L_1,\ldots,L_k\) that sends every \(-i\) into \(\{-1,\ldots,-k\}\) gives \(B(X)\mid B(F(X))\) over \(\mathbb Q[X]\). Division by the monic polynomial \(B\) keeps all coefficients in \(\mathbb Z[1/(k-1)!]\). Thus \(B(n)\) divides \(B(F(n))\) at all primes \(p>k-1\). The construction below handles the finitely many smaller primes while keeping \(2\le\deg F\le k-1\). ([Full construction and finite checks](../research_notes/Radical%20collisions%20and%20consecutive%20blocks/interpolation%20upper%20bound.md))

Fix a target position \(j\), and put \(K=\prod_{p\le k-1}p^{\max(0,v_p(B(n))-v_p(D_j))}\). It suffices to arrange \(K\mid F(n)+j\). Indeed, the \(j-1\) terms preceding \(F(n)+j\) in the later block have product divisible by \((j-1)!\), and the \(k-j\) terms following it supply \((k-j)!\). For each \(p\le k-1\), set aside an index \(b_p\) where \(v_p(n+b_p)\) is maximal. Every remaining index satisfies \(v_p(n+i)\le v_p(|i-b_p|)\). Set aside a second distinct index if needed, and denote the remaining set by \(I\).

For \(k\ge22\) choose \(j=\lceil k/2\rceil\), \(M=\operatorname{lcm}(1,\ldots,k-1)\), and \(G=\gcd(K,\{L_i(n):i\in I\})\). Then \(K/G\mid M C_j\). To see this, for \(p\mid K\) subtract the valuation of \(L_i(n)\) from that of \(K\). The result is \(v_p(n+i)+v_p(D_i)-v_p(D_j)\), at most \(v_p(M)+v_p(C_j)\) because \(D_i\mid(k-1)!\). This bounds the exponent for every \(i\in I\).

Consider the \(j^{|I|}\) sums \(\sum_{i\in I}e_i L_i(n)\) with \(0\le e_i\le j-1\). They occupy at most \(K/G\) residue classes modulo \(K\). The inequality \(j^{|I|}>MC_j\) holds for every \(k\ge22\). For \(k\ge64\), the elementary bound \(M\le4^{k-1}\) and \(\pi(k-1)\le k/3+2\) give \(|I|\ge3k/5\), so \(j^{|I|}\ge32^{3k/5}=8^k>MC_j\). For \(22\le k\le63\), the minimum of \(\lfloor j^{k-\pi(k-1)}/(MC_j)\rfloor\) is 2, attained at \(k=24\). The lcm bound follows by induction from the two middle binomial coefficients for even and odd arguments. ([Exact finite certificate](../../../erdos-0389-consecutive-block-divisibility/preprints/first-divisible-blocks/anc/verify_upper_widths.py) · [Induction and integer bounds](../research_notes/Radical%20collisions%20and%20consecutive%20blocks/interpolation%20upper%20bound.md))

Two distinct choices of coefficients therefore give the same residue. Let \(H=\sum_{i\in I}d_iL_i\) be their difference. Then \(K\mid H(n)\). The polynomial \(H\) has the two set-aside nodes as roots and is nonzero at another node. Thus \(2\le\deg H\le k-1\). Each of the two polynomials \(-j\pm H\) maps the marked nodes into the required interval since \(|d_i|\le j-1\). Choose the sign giving \(m=|H(n)|-j\). For fixed \(k\) only finitely many such polynomials occur, and each nonzero \(H\) has degree at least two. Hence \(m>n\) for every sufficiently large \(n\), uniformly over the choices, and \(m\ll_k n^{k-1}\).

For \(6\le k\le21\), take \(j=1\) and retain only the original set-aside positions. For a remaining \(i\), put
\[
 s_i=\prod_{p\le k-1}p^{\max(0,v_p(|i-b_p|)-v_p(C_i))}.
\]
Since \(D_1/D_i=C_i\), the valuation bound above yields \(K\mid s_iL_i(n)\). It suffices that at least one \(s_i\le k-1\). Then \(F=-1-s_iL_i\) maps all marked nodes into the required interval, and replacing \(F\) by \(-k-1-F\) if necessary makes the leading coefficient positive while preserving the block product up to sign.

The small-width check requires only sixteen finite integer calculations. Define
\[
 M_k=\prod_{p\le k-1}p^{\max_{1\le b\le k}\sum_{i\ne b}
       \max(0,v_p(|i-b|)-v_p(C_i))},\qquad r=k-\pi(k-1).
\]
The product of the \(s_i\) over the remaining indices divides \(M_k\). The certificate verifies \(M_k<k^r\) except at 8 and 16. At \(k=8\) the product divides \(7!\). If four remaining factors were all at least 8, at least three would equal 8 because \(8^2 9^2>7!\), contradicting \(v_2(7!)=4\). At \(k=16\) the product divides \(15!\), and at least eight of ten factors would equal 16 because \(16^7 17^3>15!\), contradicting \(v_2(15!)=11\). This completes all \(k\ge6\). The original quadratic witnesses cover \(k=3,4,5\), and finitely many initial \(n\) can be absorbed into \(C_k\). ([Finite certificate](../../../erdos-0389-consecutive-block-divisibility/preprints/first-divisible-blocks/anc/verify_upper_widths.py) · [Original low-degree identities](https://www.renyi.hu/~p_erdos/1977-18.pdf#page=2))

## Few starting points give an early return

### Rational slopes give an elementary proof

An elementary argument already answers the question for every \(0<\delta<1/(k+1)\). For an admissible pair in (1), its integer quotient \(q=A(m,k)/A(n,k)\) satisfies \(2\le q\le T^k\), because each \((m+i)/(n+i)\le m/n\). Set \(u=2n+k+1\), \(v=2m+k+1\), and \(P(z)=\prod_{i=1}^k(z+2i-k-1)\). Thus \(P(v)=qP(u)\). The offsets occur in opposite pairs. If \(H\) is the set of positive offsets and \(C_k=\sum_{h\in H}h^2\), then on the positive branch \(z>k-1\),
\[
0\le z-P(z)^{1/k}
=z\left(1-\prod_{h\in H}(1-h^2/z^2)^{1/k}\right)
\le C_k/z.
\]
The last inequality follows from \(1-\prod(1-a_i)\le\sum a_i\) for \(0\le a_i\le1\) and from taking a \(k\)th root of a number in \([0,1]\). Writing \(t=q^{1/k}\), we obtain \(|v/u-t|\ll_k t/N^2\) uniformly in \(q\).

All fractions \(v/u\) in this interval have reduced denominator at most \(4N+k+1\). Distinct fractions therefore differ by at least \((4N+k+1)^{-2}\). There are \(O_k(1+t)\) candidate slopes. Each slope \(c>1\) produces at most one pair for a given \(q\), since
\[
\frac{P(cu)}{P(u)}=
 c^k\prod_{h\in H}\left(1+\frac{h^2(1-c^{-2})}{u^2-h^2}\right)
\]
decreases strictly with \(u>k-1\). Summing over \(2\le q\le T^k\) gives \(O_k(T^{k+1})\) pairs. This proves the historical assertion with an explicit power saving and uses only elementary inequalities and spacing of rational numbers.

### A determinant bounds the number of pairs for each quotient

The stronger estimate (1) follows from **\(O_k(\log(2q))\) pairs per fixed quotient \(q\)** in an entire dyadic interval, uniformly in its location. Denote \(A(s,k)\) by \(B(s)\) and let \(w(s)=B(s)^{1/k}\) on the positive real line. The positive graph \(B(m)=qB(n)\) has the form \(m=g_t(n)\) with \(w(g_t(n))=t w(n)\), where \(t=q^{1/k}\). We use the real determinant method of Bombieri and Pila and the convergent expansion of this particular graph at infinity. ([Bombieri and Pila, *The number of integral points on arcs and ovals*](https://people.maths.ox.ac.uk/pila/Ovals.pdf))

**Uniform expansion.** With \(z=1/s\) and \(\phi(z)=\prod_{i=1}^k(1+iz)^{1/k}\) on the branch equal to one at zero, \(w(s)=s\phi(1/s)\). The holomorphic map \(z/\phi(z)\) has derivative one at zero and a holomorphic local inverse. Consequently \(w^{-1}(s)=s\psi(1/s)\) near positive infinity with \(\psi\) holomorphic near zero. The function
\[
\frac{g_t(s)}{ts}=\phi(z)\psi\!\left(\frac{z}{t\phi(z)}\right)
=\sum_{j\ge0}a_j(t)z^j
\]
is uniformly bounded on a fixed disk about zero for all \(t\ge1\). Cauchy's estimates give \(|a_j(t)|\le L^{j+1}\) for a constant \(L\ge2\) depending only on \(k\). Increase \(L\) so the expansion holds throughout \(s\ge4L\).

**The determinant.** Suppose \(N\ge4L\). Fix an integer \(D\ge1\), and set \(M=2D+1,\ S=D(D+1)/2,\ E=M(M-1)/2=D(2D+1)\). For \(M\) distinct integral points on the graph whose first coordinates lie in a subinterval of \([N,2N]\) of length \(h\), form the determinant \(\Delta\) of the values of the monomials
\[
1,n,\ldots,n^D,\qquad m,nm,\ldots,n^{D-1}m.
\]
For \(1\le i\le D\), subtract from column \(n^{i-1}m\) its polynomial part in \(n\). It is a linear combination of the first \(D+1\) columns. The remainder is \(\sum_{j\ge1}t a_{i+j}(t)n^{-j}\). By multilinearity, only tuples \(j_1,\ldots,j_D\) with distinct entries contribute, because repeated negative powers give identical monomial columns. Their sum \(J\) is at least \(S\). After writing \(n=Nx\), the determinant for such a tuple has a factor \(N^{S-J}\).

For nodes \(x\in[1,2]\) in an interval of length \(h/N\), the determinant of the rescaled monomials is at most
\[
 M!\,2^E(5/2)^S2^J(h/N)^E.
\tag{4}
\]
Indeed, passing from evaluation rows to successive Newton divided differences factors out the Vandermonde determinant, bounded by \((h/N)^E\). A divided difference of order \(s\) is bounded by the maximum of the \(s\)th derivative divided by \(s!\). Cauchy's estimate on the circle of radius \(1/2\) about each real point of \([1,2]\) bounds this by \(2^s(5/2)^e\) for \(x^e\) and by \(2^s2^j\) for \(x^{-j}\). Multiplication in the determinant expansion proves (4).

The product of Laurent coefficients contributes at most \(t^D L^{S+D+J}\). Since \(N\ge4L\) and \(J\ge S\),
\[
 N^{S-J}(2L)^J\le(4L)^S2^{-J}.
\]
The sum of \(2^{-J}\) over all tuples of positive indices equals one. Together with (4), this gives
\[
 |\Delta|\le t^D(K_k h/N)^E
\tag{5}
\]
for a constant \(K_k\ge1\) independent of \(D,N,t\). The absorption of fixed factors is uniform because \(D,S\le E\) and \((M!)^{1/E}\) stays bounded.

**Integrality and intersection.** Choose \(D=\lceil\log(2t)\rceil\) and \(h=N/(3K_k)\). Since \(t^{D/E}=t^{1/(2D+1)}\le e^{1/2}<3\), equation (5) gives \(|\Delta|<1\). The original determinant has integer entries, hence vanishes. If the interval contains at least \(M\) points, every \(M\)-row minor vanishes. Therefore one nonzero polynomial \(P_0(n)+Q_0(n)m\) of degree at most \(D\) vanishes on all of them. Intervals with fewer points already satisfy the required \(O(D)\) estimate.

The curve \(B(m)-qB(n)=0\) has no vertical component since it is monic in \(m\). Any shared nonvertical component with \(P_0+Q_0m=0\) would give the rational-function identity \(B(R(n))=qB(n)\) with \(R=-P_0/Q_0\). A finite pole of \(R\) gives a pole on the left, so \(R\) must be a polynomial. Degrees make it affine. It must permute the real set of roots \(\{-1,\ldots,-k\}\). Because \(k\ge2\), its slope is real and has absolute value one. Comparison of leading coefficients then contradicts \(q\ge2\). Bézout's theorem now gives at most \(kD\) points per subinterval. A bounded number of these intervals cover \([N,2N]\). For \(N<4L\) there are \(O_k(1)\) starts, and \(B(m)\) is strictly increasing. This proves the uniform \(O_k(\log(2q))\) bound. Summing it over \(2\le q\le T^k\) proves (1).

## Classical estimates and the three quadratic bounds

The qualitative answer has another derivation. Bombieri and Pila bound the integral points of an absolutely irreducible plane curve of degree \(d\ge2\) in a square of side \(Y\) by \(O_{d,\varepsilon}(Y^{1/d+\varepsilon})\), uniformly in its coefficients. The affine-component argument above rules out every complex line in \(B(m)-qB(n)=0\). There are at most \(k\) components. Nonreal components have only their finitely many intersections with their conjugates as possible real points. For \(N\le n<2N,\ m\le n^{1+\delta}\), each quotient therefore contributes \(O_{k,\varepsilon}(N^{(1+\delta)(1/2+\varepsilon)})\) points. There are \(O_k(N^{k\delta})\) quotients for each fixed \(0<\delta<1\). Choosing \(\varepsilon\) sufficiently small gives density zero for the exceptions when **\(\delta<1/(2k+1)\)**. Thus the existence of some power gain was already a consequence of the 1989 theorem. We found no earlier statement of the logarithmic uniform bound proved above, and priority for this particular application remains unverified. ([Bombieri and Pila, Theorem 5](https://doi.org/10.1215/S0012-7094-89-05915-2) · [Pila's uniform formulation](https://people.maths.ox.ac.uk/pila/alcurves.pdf))

For each fixed \(k\ge3\), the polynomial gap theorem of Choi, Lam and Tarnu also gives \(f(n,k)/n\to\infty\) for *every* sequence of starts tending to infinity. Chan gives the quantitative bound \(f(n,3)\gg n(\log n)^{1/6}/(\log\log n)^{1/3}\) for all sufficiently large \(n\). At length two, a Pell equation supplies infinitely many \(n\) with a return of size about \(\sqrt2\,n\). The density-one quantifier in (3) permits those returns. The 2026 results of Zheng and collaborators and of Kripner and collaborators concern the question on page 66, where \(n\) stays fixed and the length \(k\) can depend on \(m\). ([Choi, Lam and Tarnu](https://www.sfu.ca/~schoia/paper/gap2.pdf) · [Chan, Theorem 2](https://arxiv.org/html/2408.01306#S1) · [Erdős and Straus, pp. 63–66](https://www.renyi.hu/~p_erdos/1977-18.pdf) · [Zheng et al., Appendix C.5](https://arxiv.org/pdf/2608.16977#page=46) · [Kripner et al.](https://hexagonmath.org/2610.00239v1))

Erdős and Straus suggested that their quadratic upper bounds for \(k=3,4,5\) were attained infinitely often, perhaps for almost all \(n\). For \(k=3\), their value \(n^2+4n+1\) is **never attained**. Put \(m=n^2+3n-1\). Then \((m+1)(m+3)=n(n+3)(n+1)(n+2)=nA(n,3)\), yielding a smaller return for every \(n\ge1\). Charles R. Greathouse IV recorded exactly this bound in 2024. The OEIS sequences use the first element of the block as their index, giving \(f(n,3)=\mathrm{A069753}(n+1)-1\) and \(f(n,2)=\mathrm{A069752}(n+1)-1\). ([Original quadratic bounds](https://www.renyi.hu/~p_erdos/1977-18.pdf#page=2) · [Greathouse's formula](https://oeis.org/A069753) · [Triangular sequence](https://oeis.org/A069752))

For \(k=4\) put \(U=(n+1)(n+4)/2\). Then \(U+1=(n+2)(n+3)/2\), and
\[
 \frac{A(U-2,4)}{A(n,4)}=\frac{(U-1)(U+2)}4.
\]
The quotient is integral exactly when \(n\equiv0,1,2,3\bmod8\). For \(k=5\) take \(V=(n+2)(n+3)/2\). The identities \(V-1=(n+1)(n+4)/2\) and \(V-3=n(n+5)/2\) give
\[
 \frac{A(V-4,5)}{A(n,5)}=\frac{n(V-2)(V+1)}8.
\]
This is integral for every multiple of eight. Each construction supplies \(m=n^2/2+O(n)>n\) for all sufficiently large starts in its progression. The proposed values \(n^2+5n+2\) and \(n^2+6n+4\) therefore each fail on a set of positive density. Infinitely many exact attainments at either length remain possible. ([Erdős and Straus, p. 64](https://www.renyi.hu/~p_erdos/1977-18.pdf#page=2))

## Equal prime factors lead to a different question

Conjectures.io #931 specifies disjoint blocks with the **earlier length at least the later length, and both lengths at least three**. It asks for finiteness for each fixed pair of lengths. ErdősProblems.ai lists this statement as **open**. No independent catalog entry was located for the fixed-length divisibility question on page 64. ([Conjectures.io statement](https://conjectures.io/problems/erdos931-erdos-931) · [ErdősProblems.ai status and quantifiers](https://erdosproblems.ai/wiki/problems/diophantine_problems/E0931))

An exact identity shows why the length order matters. Set \(B_j(x)=x(x+1)\cdots(x+j-1)\), and choose a positive Pell solution \(U^2-8v^2=1\). Then \(U\) is odd and
\[
 B_4\!\left(\frac{U-3}{2}\right)
=\frac{(U^2-9)(U^2-1)}{16}
=4v\, B_3(v-1).
\]
Every prime dividing \(4v\) already divides \(B_3(v-1)\). The products have exactly the same prime factors. The powers of \(3+\sqrt8\) give infinitely many such pairs, and \((U-3)/2\sim\sqrt2\,v\) makes the blocks disjoint eventually. This refutes the broader Conjecture 11 of Lebowitz-Lockard, which permits the length pattern \((3,4)\). **The catalog asks about the opposite ordering in this case.** ([Lebowitz-Lockard, §4](https://arxiv.org/html/2507.09899v1#S4) · [Catalog #931](https://erdosproblems.ai/wiki/problems/diophantine_problems/E0931))

For the separate 1980 counting question about pairs of two-term blocks, let \(F_{2,2}(X)\) count starts \(1\le x<y\le X\) for which \(x(x+1)\) and \(y(y+1)\) have the same prime factors. An explicit family gives
\[
 F_{2,2}(X)\ \ge\ \frac{\sqrt[3]4}{3}X^{1/3}-O(1).
\]
Take \(x=(u^2-4)/3\) and \(y=(u^3-3u-2)/4\). Then \(x+1=(u^2-1)/3,\ 4y=(u-2)(u+1)^2,\ 4(y+1)=(u+2)(u-1)^2\), so prime support agrees away from 2 and 3. Both products are even whenever the two starts are integral. For positive large \(u\), integrality and agreement at 3 together amount to \(4\nmid u\) and \(u\equiv1,2,7,8\bmod9\). Indeed, the first product has numerator \((u^2-4)(u^2-1)\) and denominator nine, while the second contains 3 for every \(3\nmid u\). These are twelve residue classes modulo 36. The positive parameters have \(u\le(4X)^{1/3}+O(1)\), and their first starts are distinct. For example, \(u=7\) gives \((x,y)=(15,80)\), with common radical 30. ([Erdős, 1980, p. 392](https://www.renyi.hu/~p_erdos/1980-11.pdf#page=2) · [Lebowitz-Lockard's counting formulation](https://arxiv.org/html/2507.09899v1#S4))

## Conclusion

The two bounds leave a quantitative question even at length three. The quadratic construction gives \(f(n,3)\ll n^2\) for every start, while (3) puts the first return beyond \(n^{4/3}/\sqrt{\log n}\) for almost every start. Determining the typical exponent, and deciding whether the logarithmic allowance in (3) can be removed, remain open here. For the ordered equal-prime-factor problem #931, an unbounded sequence of increasingly sparse collisions is consistent with the available estimates. A proof of global finiteness or an infinite family in the catalog's length order remains to be found. ([1977 first-return questions](https://www.renyi.hu/~p_erdos/1977-18.pdf#page=2) · [ErdősProblems.ai #931](https://erdosproblems.ai/wiki/problems/diophantine_problems/E0931))
