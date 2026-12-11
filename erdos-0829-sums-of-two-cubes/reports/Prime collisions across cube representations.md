# Prime collisions across cube representations

Let \(M\) be the number of unordered positive representations of \(n\) as a sum of two cubes and put \(H=\log(2n)\). Fix either orientation of each pair. At least half the representations have the following property. The denominators of the elliptic **differences** from that representation to all the others have least common multiple with logarithm at least \((\tfrac14-o(1))M\log M-\tfrac13\log n\). This holds even if one keeps only the split prime powers arising from the two nonidentity flexes. If \(r\) is the median multiplicative rank of these denominators, then
\[
                         M\log(2M)\ll H(1+r).
\]
The factor \(\log M\) comes from summing congruence depths over inert primes. The same rank estimate holds for explicit gcds of the original four coordinates. A three-representation test gives a sharp square-divisibility condition. A construction on \(x^3+y^3=9\) shows that a positive fraction of all triples can meet that condition at every prime in an arbitrarily large prescribed finite subset of a positive-density set. A uniform polynomial upper bound for the median gcd rank remains open. [Erdős problem 829](https://www.erdosproblems.com/829) · [Earlier chord-denominator bound](<Prime divisors of elliptic chords.md>)

## One sign of the elliptic differences

Write \(n=dm^3\), \(d>0\) cube-free, and choose any \(M\ge2\) distinct unordered positive representations \(A_i^3+B_i^3=n\). They give points \(P_i=(A_i/m,B_i/m)\) on \(F_d:x^3+y^3=d\). The origin is \(O=[-1:1:0]\), and negation swaps the two coordinates. Write
\[
 R_{ij}=P_i-P_j=(u_{ij}/W_{ij},v_{ij}/W_{ij})
\]
in reduced form with \(W_{ij}>0\). The two numerators are coprime because \(d\) is cube-free. Define
\[
 W^*_{ij}=\prod_{\substack{p\equiv1\bmod3\\p\nmid u_{ij}+v_{ij}}}
                   p^{v_p(W_{ij})},\qquad
 L_i^*=\mathop{\rm lcm}_{j\ne i} W^*_{ij}.
\]
The product includes eligible primes dividing \(n\). For each \(i\), let \(r_i^*\) be the rank over \(\mathbb Q\) of the integer prime-valuation vectors of its \(W_{ij}^*\). This is their multiplicative rank. Define \(r_i\) using the full \(W_{ij}\).

**Theorem 1.** Uniformly in \(n\), the chosen subset and its orientations,
\[
 \frac1M\sum_i\log L_i^*\ \ge\
       \bigl(\tfrac12-o(1)\bigr)M\log M-\tfrac13\log d
       \quad(M\longrightarrow\infty).                                      \tag{1}
\]
For \(0<\beta\le1\), let \(r_{(\beta)}\) be the \(\lceil\beta M\rceil\)-th smallest of either \(r_i^*\) or \(r_i\). Then
\[
                           M\log(2M)\ll_\beta H(1+r_{(\beta)}).             \tag{2}
\]
The corresponding quantile of \(\log L_i^*\) is at least \((\tfrac12-o_\beta(1))\beta M\log M-\tfrac13\log d\).

**Proof.** Evaluate the rational function
\[
 f(R)=\frac{(x+y)^3}{d}=\frac{(u+v)^2}{u^2-uv+v^2},\qquad
 \mathcal F=\prod_{i<j}f(R_{ij}).
\]
At the real place \(0<f(R_{ij})\le1\). Indeed, the secant through \(P_i\) and \(-P_j\) meets the strictly concave positive arc \(y=(d-x^3)^{1/3}\) at these two distinct points. Its third intersection lies outside that arc. Strict concavity excludes tangency at either endpoint. Negating that intersection gives \(R_{ij}\), so \(xy\le0\). Also \(x+y=d/(x^2-xy+y^2)>0\) and \((x+y)^3=d+3xy(x+y)\).

At \(3\), the coprime numerators give \(v_3(f)=2v_3(u+v)-\mathbf1_{3\mid u+v}\ge0\). At an inert prime \(p\equiv2\bmod3\), the quadratic form \(u^2-uv+v^2\) is a unit, whence \(v_p(f)=2v_p(d)+6v_p(W)\). If \(p\nmid d\), the smooth cubic over \(\mathbb F_p\) has \(p+1\) points because cubing is bijective and \(O\) is its only rational point at infinity. Every equal-reduction pair has \(p\mid W_{ij}\). Cauchy's inequality counts at least \((M^2/(p+1)-M)/2\) such pairs. For \(p\mid d\) every pair already contributes at least two, which gives the same lower bound for \(v_p(\mathcal F)\). Summing over the inert primes up to \(M\) yields
\[
 \sum_{p\equiv2\bmod3}v_p(\mathcal F)\log p
          \ge \bigl(\tfrac32-o(1)\bigr)M^2\log M.                         \tag{3}
\]
Here \(\sum_{p\le M,\ p\equiv2(3)}\log p/(p+1)\sim\frac12\log M\), and the term subtracted by Cauchy's inequality costs \(O(M^2)\). [Selberg, prime number theorem for arithmetic progressions](https://doi.org/10.4153/CJM-1950-007-5)

At a split prime \(p\equiv1\bmod3\), pass to \(F_1\) over \(L=\mathbb Q_p(\sqrt[3]d)\) by \([X:Y:Z]\mapsto[X:Y:\sqrt[3]d\,Z]\). Its good model has three distinct infinite flexes \(C=\{O,J,-J\}\). For a primitive cube root \(\zeta\), the automorphism \((x,y)\mapsto(\zeta x,\zeta^2y)\) is translation by a generator of \(C\). Indeed its only projective fixed-point candidates are the coordinate axes' vertices, all off the cubic. An automorphism with a nonidentity origin-fixing part \(h\) has a fixed point by surjectivity of \(1-h\). Write \(E_\ell\) for the kernel of reduction modulo the \(\ell\)-th power of the uniformizer and \(e\) for the ramification index of \(L/\mathbb Q_p\). At infinity take \(Y=1\), \(z=Z/Y\). The equation \(X^3+1=z^3\) gives \(v_L(X+1)=3v_L(z)\) at \(O\), while \(X+1\) is a unit at \(\pm J\). The local parameter \(z\) measures the congruence depth at each flex. Away from them \(f\) is a unit. Thus
\[
 v_p f(R)=\frac3e\sum_{\ell\ge1}\bigl(
    2\mathbf1_{R\in E_\ell}-\mathbf1_{R\in J+E_\ell}
                             -\mathbf1_{R\in-J+E_\ell}\bigr).             \tag{4}
\]
The use of \(F_1(L)\) includes the primes dividing \(d\). [Silverman, Chapters III, IV and VII](https://doi.org/10.1007/978-0-387-09494-6)

In an orbit of \(C\) on the quotient by \(E_\ell\), let \(b_0,b_1,b_2\) count the marks in its three residue classes. The contribution to the sum over unordered pairs before multiplication by \(3/e\) is
\[
 S=2\sum_a {b_a\choose 2}-\sum_{a<b} b_ab_b
     =\tfrac12\sum_{a<b}(b_a-b_b)^2-\sum_a b_a.                         \tag{5}
\]
When just one class is occupied \(S\ge0\). Otherwise every mark has a partner in another class and \(-S\le\sum b_a\). As the depth increases a pair on different branches can only disappear. Charging each mark once per such level in its orbit therefore gives
\[
       -v_p\mathcal F\ \le\ \sum_i\max_{j\ne i}(-v_p f(R_{ij}))_+ .
\]
By \((u+v)(u^2-uv+v^2)=dW^3\), whose factors are coprime away from \(3\), the summand before maximization equals \(v_p(d)+3v_p(W_{ij})\) if \(p\mid dW_{ij}\) and \(p\nmid u_{ij}+v_{ij}\), and equals zero otherwise. Now \(\log\mathcal F\le0\). Combining its prime factorization with (3) proves (1).

Each \(W_{ij}\le mn\le n^{4/3}\). To see this directly, take \(P=[A:B:m]\) and \(-Q=[E:C:m]\) with \(A^3+B^3=C^3+E^3=n\). The cubic restricted to \(sP+t(-Q)\) has equation \(3st(su+tv)=0\), where \(u=A^2E+B^2C-n\), \(v=AE^2+BC^2-n\). Strict Hölder gives \(-n<u,v<0\). The third intersection has last coordinate \(m(v-u)\ne0\), as \(P-Q\ne O\) and \(O\) is the only rational point at infinity. Reduction and negation give the bound. [Exact formula for both denominators](<Prime divisors of elliptic chords.md>)

For positive integers at most \(n^{4/3}\) with valuation vectors of rank \(r>0\), take \(r\) independent coordinate rows. Choose \(r\) columns maximizing the absolute determinant on those rows. Every column is a linear combination of these with coefficients of absolute value at most one, by Cramer's rule. Nonnegativity bounds each coordinate maximum by the sum of the chosen columns there. Thus \(\log\operatorname{lcm}\le(4/3)r\log n\), also true at rank zero. Apply (1) to the \(\lceil\beta M\rceil\) marks of least rank. Inside that sublist each rank can only decrease, and its full lcm dominates its filtered lcm. This proves (2). Choosing the sublist of least \(L_i^*\) proves the last assertion. \(\square\)

### A test using only the four integer coordinates

For a pair of rows divide all four entries by \(g=\gcd(A_i,B_i,A_j,B_j)\) and call the resulting rows \((a,b),(c,e')\). Put \(N=n/g^3\), \(Q(x,y)=x^2+xy+y^2\) and
\[
 D_0=\gcd\bigl(Q(a,c),Q(b,e'),|ab-ce'|\bigr),\qquad
 \kappa_{ij}=D_0/\gcd(3,D_0).
\]
For \(p\ne3\), a power \(p^\ell\mid D_0\) forces \(p\equiv1\bmod3\) and
\((c,e')\equiv(\zeta^t a,\zeta^{-t}b)\bmod p^\ell\) for \(t=1\) or \(2\). Indeed some coordinate is a unit, its quadratic forces its partner to differ by a primitive cube root, and \(ab\equiv ce'\) forces the other congruence. Conversely the rotation implies all three divisibilities. The quadratic on a unit coordinate has 3-adic valuation at most one. Thus \(\kappa_{ij}\) records the exact depths of these pairwise integral congruences.

If \(\rho_i\) is the multiplicative rank of the \(\kappa_{ij}\) at \(i\), then
\[
 \frac1M\sum_i\log\mathop{\rm lcm}_{j\ne i}\kappa_{ij}
    \ge(\tfrac12-o(1))M\log M-\tfrac13\log n,\qquad
          M\log(2M)\ll_\beta H(1+\rho_{(\beta)}).                        \tag{5a}
\]
To prove the transfer, work over \(\mathbb Q_p(\theta)\), \(\theta^3=N\), with ramification index \(e_p\). If \(f(R_{ij})\) has a pole, (4) makes the two projective coordinates \([a:b:\theta]\), \([c':e'':\theta]\) congruent after a nonidentity rotation to depth \(\ell=e_p(-v_pf)/3\), where \((c',e'')\) is the rotated second row. Their minors \(\theta(a-c'),\theta(b-e'')\) consequently have valuation at least \(\ell\), even with integral representatives having a common factor. When \(\ell>v_L(\theta)\) the preceding gcd test gives \(\ell-v_L(\theta)\le e_pv_p\kappa_{ij}\). Hence \((-v_pf)_+\le v_pN+3v_p\kappa_{ij}\). Now repeat the proof of (1) and (2), using \(\kappa_{ij}\le3N^{2/3}\). For instance \((1,12),(9,10)\) at \(1729\) give \(\kappa=13\), while reversing the second gives \(\kappa=1\).

## An external prime meeting three representations

Call \(p\) *external* when \(p\equiv1\bmod3\) and \(p\nmid6n\). At such a prime the original \(F_n\) has good reduction. Three marks occupy different branches of one flex orbit at depth \(\ell\) exactly when their original coordinates are, in some order, congruent modulo \(p^\ell\) to
\[
          (a,b),\qquad(\zeta a,\zeta^2 b),\qquad(\zeta^2 a,\zeta b).      \tag{6}
\]
Here \(\zeta\in\mathbb Z_p\) is a primitive cube root. All points use the affine chart, so these are ordinary simultaneous coordinate congruences.

**Theorem 2.** For three fixed marked rows put \(s_i=A_i+B_i\), \(V=s_1s_2s_3\), \(U=A_1A_2A_3+B_1B_2B_3\), \(D=n-U\). Let \(Z\) be the product, over their external witnessing primes, of the largest power \(p^\ell\) satisfying (6). Then
\[
 \begin{split}
 Z &\mid \gcd\left(\sum_i A_i,\ \sum_i B_i,\
             \frac{V-n}{\gcd(n,V)},\ \frac{\sum_i s_i}{\gcd(s_1,s_2,s_3)}
                          \right),\\
 Z^2&\mid \operatorname{num}(D/n),\qquad
             0<D<n,\qquad Z<\frac{3n}{\gcd(n,V)}.                         \tag{7}
 \end{split}
\]
Here \(\operatorname{num}\) means the numerator in lowest terms. In particular \(Z\ll n^{1/3}\) and \(Z^2<n/\gcd(n,D)\). When \(n\) is squarefree, write \(e=n/\operatorname{lcm}(s_1,s_2,s_3)\). Then \(Z<3e\). A witnessed \(p^\ell\) requires the three sum divisors together to omit an input factor \(e>p^\ell/3\).

**Proof.** Each \(s_i\) divides \(n\), and \(n^{1/3}<s_i\le(4n)^{1/3}\), with equality at the upper end only at the diagonal. Hence \(n<V<4n\). Strict Hölder on the three positive rows gives \(0<U<n\). Both coordinate sums in (6) vanish, and the product of the three rotated sums equals \(a^3+b^3\). Thus \(p^\ell\mid V-n\). The divisors removed in (7) divide products of primes of \(n\), so all external powers survive. For squarefree \(n\), \(\gcd(n,V)=\operatorname{lcm}(s_1,s_2,s_3)\).

For the square, rotate the three rows back by the respective rotations from (6), working modulo \(p^{2\ell}\). Each triple of first coordinates \(X_i\), and likewise of second coordinates \(Y_i\), is now constant modulo \(p^\ell\). The rotations preserve each sum of cubes and each coordinate triple product. The identity
\[
 \sum_i X_i^3-3X_1X_2X_3=
        \tfrac12(\sum_iX_i)\sum_{i<j}(X_i-X_j)^2
\]
applied to the two columns gives \(p^{2\ell}\mid3D\). As \(p\nmid3n\), this proves the square in (7). When all three input pairs are primitive, one can read \(\gcd(n,D)\) away from three directly. For \(q^v\parallel n\), \(q\ne3\), set \(\xi_i=-A_i/B_i\bmod q^v\). The \(B_i\) are units and the \(\xi_i\) are cube roots of one. The full \(q^v\) cancels from \(D/n\) when \(\xi_1\xi_2\xi_3=1\), since \(U\equiv(\prod B_i)(1-\prod\xi_i)\bmod q^v\). Otherwise \(q\nmid D\) because distinct cube roots stay distinct modulo \(q\).

The certificate can also be computed from just three primitive signed minors. Let \(x,y,z\) be respectively \(\det(P_1,P_2),\det(P_2,P_3),\det(P_3,P_1)\) for the **original integer row vectors**, divided by their common positive gcd. All are nonzero. The coordinate relation \(yP_1+zP_2+xP_3=0\) and the identity \(a^3+b^3+c^3=3abc\) when \(a+b+c=0\) give \(n(x^3+y^3+z^3)=3xyzU\). Thus
\[
             \frac Dn=-\frac{(x+y+z)(x^2+y^2+z^2-xy-yz-zx)}{3xyz}.
                                                                            \tag{8}
\]
\(\square\)

**A sharp exponent.** At \(n=641008324294275023784=19\cdot3231246^3\) the three oriented ordered pairs are
\[
 (1077082,8616656),\quad(4846869,8078115),\quad(7568328,5920218).
\]
Modulo 103 they give \((11,88),(101,31),(94,87)\) in the order of (6), with \(\zeta=56\). The primitive minors are \((-538541,-528447,958358)\). Both the coordinates and (8) give \(D/n=159135/538541=15\cdot103^2/538541\). Thus the attained depth is one and \(v_{103}(D/n)=2\). The verifier also gives a depth-two triple with \(D/n=80\cdot13^4/10019821\) and checks the gcd test on 566 orientations. [Exact verification script](../code/verify-cube-collisions.py)

### How often the three-branch test must be used

At an external prime and a given level, an orbit with occupancies \((1,1,0)\) up to permutation gives one isolated pair. In a three-occupied orbit choose a largest disjoint collection of triples (6). Write its sorted occupancies as \((a+u,a+v,a)\), \(u\ge v\ge0\). Equation (5) gives
\[
                 -S=3a+u+v-u^2-v^2+uv\le3a+1 .
\]
When \(a=0\), a positive contribution requires \((u,v)=(1,1)\). When \(a\ge1\), the \(a\) disjoint triples cover a debit at most \(4a\). Let \(\omega_1(n)\) count the distinct prime factors \(p\equiv1\bmod3\) of \(n\). After excluding those primes and any further set of \(s\) primes, the remaining external primes satisfy
\[
 \sum_p\log p\sum_{\ell\ge1}
 \bigl(\#\text{isolated pairs}+4\#\text{selected triples}\bigr)_{p,\ell}
 \ge(\tfrac12-o(1))M^2\log M-O\!\left(MH(1+\omega_1(n)+s)\right).      \tag{9}
\]
Indeed the deleted part of the negative valuation is at most \(M\log d+3M(\omega_1(n)+s)\log(n^{4/3})\) by the proof of (1). At each remaining prime one may work on \(F_n\) itself, with \(e=1\) in (4). A given isolated pair contributes at most \(\log W_{ij}\) over all primes and levels, since its depth forces \(p^\ell\mid W_{ij}\). One triple contributes at most \(\log Z\) before its weight four, by (7). If \(M\log(2M)\) exceeds a sufficiently large constant times \(H(1+\omega_1(n)+s)\), at least one type occurs on \(\gg M^2\log(2M)/H\) distinct sets of indices.

## Simultaneous reuse in a whole fiber

**Theorem 3.** There is a positive-density set of split primes with the following property. For every fixed nonempty finite subset \(S\), there are thresholds \(t_p\ge1\). For arbitrary fixed \(h_p\ge t_p\) one can find infinitely many \(n=9m^3\), coprime to \(S\) and with \(M\to\infty\), having \(M\gg_{S,\boldsymbol h}(\log(2n))^{1/3}\) unordered positive representations. The *whole* fiber can be oriented so that \(\gg_{S,\boldsymbol h}M^3\) distinct triples satisfy (6) modulo \(p^{h_p}\) and \(v_p(D/n)=2h_p\), simultaneously at every \(p\in S\).

**Proof.** On \(E=F_9\), the point \(G=(1,2)\) generates the torsion-free rational group. Indeed the map \(X=108/(a+b),\ Y=324(a-b)/(a+b)\), followed by \((X,Y)\mapsto(X/9,Y/27)\), gives \((4,-4)\) on \(y^2=x^3-48\). At 7 the first short model is \(Y^2=X^3+1\), with 12 points including infinity. There \(G=(1,4)\), \(2G=(0,6)\) and \(4G=(0,1)\) is a nonidentity infinite flex in the plane model. Thus \(G\bmod7\notin3E(\mathbb F_7)\). [LMFDB, rational group and generator of 243.a1](https://www.lmfdb.org/EllipticCurve/Q/243/a/1)

Apply Chebotarev to the Frobenius class at 7 in \(\mathbb Q(E[9],[3]^{-1}G,\zeta_3)\). This finite Galois field is unramified at 7 by good reduction and the finite étale division maps. Its class gives a positive density of primes \(p\equiv1\bmod3\) with \(\#E(\mathbb F_p)\equiv3\bmod9\) and \(G\bmod p\notin3E(\mathbb F_p)\). The first group condition follows from \(\det(1-\mathrm{Frob}_p\mid E[9])\), and the second from the lack of a fixed point on \([3]^{-1}G\). Thus the unique order-three subgroup is the three infinite flexes. [Chebotarev density theorem](https://math.mit.edu/classes/18.785/2021fa/LectureNotes28.pdf#page=6) · [Silverman, good reduction and division points](https://doi.org/10.1007/978-0-387-09494-6)

Let \(b_0=\operatorname{lcm}_{p\in S}(\#E(\mathbb F_p)/3)\), which is prime to \(3\). At each \(p\in S\), \(b_0G\) reduces to a nonidentity flex \(J_p\), lifted as the corresponding infinite flex over \(\mathbb Q_p\). Take \(t_p\) to be the finite formal depth of \(b_0G-J_p\). With \(b=b_0\prod_{p\in S}p^{h_p-t_p}\), write \(bG=J_p+\eta_p\). The added scalar is \(1\bmod3\), and the formal logarithm at \(p\ge7\) preserves valuation on the first depth subgroup, so \(\eta_p\) has depth exactly \(h_p\).

For \(0\le j<J\), set \(Q_j=(1+bj)G\) and \(m_J=\operatorname{lcm}_{j}W(Q_j)\). Each \(Q_j\) reduces at the selected primes to a rotation of the finite \(G\), hence \(p\nmid m_J\). Every residue class of \(j\bmod 3\prod_{p\in S}p\) visits a fixed open positive arc with positive frequency. This follows from irrational rotation by a nontorsion point on the connected real elliptic circle. Take one index each from the classes \(0,1,2\), all on the arc, giving \(\gg_S J^3\) distinct triples. At each selected prime their three flex phases are distinct. Rotating them back leaves the three points \(G+j\eta_p\).

To check exactness, take the first such point \((A,B)\) as base. Let the two other first-coordinate increments divided by \(p^{h_p}\) be \(u,v\). Their second-coordinate increments divided by \(p^{h_p}\) are \(-A^2u/B^2,-A^2v/B^2\bmod p\). Expanding the square identity in Theorem 2 for these rational points of \(F_9\) gives
\[
 \frac{9-\prod a_i-\prod b_i}{p^{2h_p}}
       \equiv \frac{9A}{B^3}(u^2-uv+v^2)\pmod p.
\]
The first coordinate is a local parameter at \(G\bmod p\), since \(3\cdot2^2\) is a unit. Thus \(u,v\) are a common unit times \(1,2\bmod p\). Their quadratic form is three times a square unit, giving exact doubled depth. The ratio \(D/n\) is invariant under clearing denominators.

At \(n_J=9m_J^3\), canonical height gives \(\log W(kG)=O(k^2)\), so \(\log(2n_J)=O_b(J^3)\). Every \(k>1\) has a prime divisor of \(W(kG)\) absent from all earlier denominators. Therefore no \(|k|>1+b(J-1)\) occurs in this fiber. Since all rational points are multiples of \(G\), the full unordered count lies between \(\gg_S J\) and \(O_b(J)\). This proves the asserted positive fraction of all triples and the height bound. \(\square\) [Everest–Ingram–Stevens, Theorem 1.1](https://arxiv.org/pdf/math/0703553#page=1)

For \(b=7,\ J=21\), the full fiber at \(9m_J^3\) has 16 unordered positive pairs. In the orientation using positive indices, 23 triples cycle simultaneously at 13 and 31, and 21 of those attain exact doubled depth at both primes. [Full-fiber enumeration](../code/verify-cube-collisions.py)

## What a common conductor can distinguish

There is also an exact description by rational \(j\)-invariants. The off-diagonal unordered positive pairs at \(n=dm^3\) are in bijection with \(0<j<1728\) satisfying
\[
 \mathbb Q(E[2])=\mathbb Q(\sqrt{-3}),\qquad
 [\Delta(E)]=[-432d^2]\text{ in }\mathbb Q^\times/\mathbb Q^{\times6},
 \qquad \operatorname{den}(j/6912)\mid n^2.                              \tag{10}
\]
For these \(j\), rational models differ by quadratic twist, preserving both data on the left. The roots of a short Weierstrass cubic with this 2-division field are \(r,(-r\pm s\sqrt{-3})/2\) for \(r,s\in\mathbb Q,\ s>0\). Put \(a=(s-r)/2,\ b=(s+r)/2\). The cubic is \(X^3+3abX+a^3-b^3\), and \(0<j<1728\) gives \(a,b>0\). Direct calculation gives \(\Delta=-432(a^3+b^3)^2\) and \(j/6912=(ab)^3/(a^3+b^3)^2\). The sixth-power class makes \((a^3+b^3)/d\) a rational cube. Rescale to \(F_d\), writing the pair in common denominator \(W\). The reduced denominator of \(j/6912\) is exactly \((dW^3)^2\), so the last condition means \(W\mid m\). Conversely these computations apply to every off-diagonal pair, and the unordered ratio is unique since \(z^3/(1+z^3)^2\) is strictly increasing for \(0<z<1\). [Kraus's Frey construction](https://projecteuclid.org/journals/experimental-mathematics/volume-7/issue-1/Sur-l%C3%A9quation-asp-3bsp-3csp-p/em/1047674269.full)

All these \(j\) occur at the **same conductor** \(576T^2\), \(T=\prod_{q\mid n,\ q\ge5}q\). This assertion uses the project's local Tate calculation. For the appropriately oriented primitive Frey curves, the conductor exponent at 2 is 4 or 5, at 3 it is 2, and every \(q\ge5\) is good or multiplicative. Twist by \(2T\). At \(q\mid T\) the twist has tame conductor exponent 2, and at 3 it is unramified. At 2 a nontrivial finite wild subgroup cannot fix precisely one dimension since its determinant is one. The original single wild break is therefore \((f_2-2)/2\le3/2\). The scalar quadratic twist has break 2, producing conductor exponent 6. [Prior local Tate calculation and sign convention](../notes/Frey%20curves%20on%20one%20cubic%20twist.md) · [Ulmer, conductor integral in §9](https://www.ams.org/proc/2016-144-06/S0002-9939-2015-12880-8/S0002-9939-2015-12880-8.pdf)

The sixth-power class is essential for a count on this modular family. Take products of \(k=\lfloor\sqrt X/(10\log X)\rfloor\) distinct split primes up to \(X\) in the Eisenstein integers, choosing one prime ideal above each, and generators in the sector \(|\arg\alpha|\le\pi/6\). For \(h\sim X/(2\log X)\) eligible rational primes there are \(2^k\binom hk\) ideals and at most \(2X^{k/2}\) positive integral traces. Hence \(\exp(ck)\) distinct squarefree norms \(v\) occur at one trace \(t\), since at most two generators have a given trace and norm. Writing \(\alpha=(t+b\sqrt{-3})/2\) gives positive coprime cube coordinates \((t\pm|b|)/2\) with sum of cubes \(tv\). At \(n_*=1729m_*^3\), \(m_*=t\prod_{q\le X,\ q\equiv1(3)}q\), all these \(j\) have the required denominator divisor, 2-field and common conductor. Their discriminants \(-432t^2v^2\) lie in distinct sixth-power classes. Thus relaxing that one condition admits at least \(\exp(c\sqrt{\log n_*}/\log\log n_*)\) candidates on actually represented inputs. [Eisenstein construction and trace count](<Divisor constraints for cube sums.md>)

## The all-input conclusion under a published conjecture

Let \(R(n)\) be the original ordered nonnegative count. For the full positive list, \(|R(n)-2M|\le2\), allowing a diagonal pair or a zero coordinate. Assume Pasten's weak logarithmic-error Conjecture 2.3 for the fixed Fermat cubic \(F_1\) over \(\mathbb Q\), its origin divisor and degree bound three. His Theorem 3.3 supplies \(B_3\) bounding its rank over every field of degree at most three. The marks \([A:B:\sqrt[3]n]\) are on \(F_1(\mathbb Q(\sqrt[3]d))\) with projective height \(O(H)\), hence canonical height \(O(H)\) on the fixed curve. Northcott finiteness in degree at most three gives a uniform positive gap in nonzero canonical height and a uniform bound on torsion. Packing disjoint balls of fixed radius in the Mordell–Weil lattice, inside a ball of radius \(O(\sqrt H)\), proves
\[
                              R(n)\ll H^{B_3/2}\qquad(n\ge1).
\]
The earlier support estimate on groups of bounded rank also gives \(R(dm^3)\ll_{B_3}(1+\omega_1(m))^{B_3+2}\) under the same hypothesis. [Pasten, Conjecture 2.3 and Theorem 3.3](https://arxiv.org/html/1805.11205v2#S3) · [Support-dependent estimate](<Cube sums with restricted split primes.md>)

Unconditionally, (5a) reduces the question to bounding the median multiplicative rank of the explicit positive integers \(\kappa_{ij}\) by a fixed power of \(\log(2n)\). This condition is also necessary since every such rank is at most \(M-1\). Theorem 3 rules out a uniform \(o(M^3)\) bound on how often each external prime can witness triples. It leaves open stronger restrictions specific to larger fibers. The uniform rank estimate remains open even for squarefree \(n\).
