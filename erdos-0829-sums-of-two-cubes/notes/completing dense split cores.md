# Completing a prescribed set of split prime divisors

Let \(R(n)\) count the ordered positive representations of \(n\) as a sum of two cubes. Let \(P\) be a square-free product of rational primes \(p\equiv1\pmod3\). Write \(h=\omega(P)\), \(P^+(P)=\max_{p\mid P}p\), and \(r_d=\operatorname{rank}_{\mathbb Z}(x^3+y^3=d)(\mathbb Q)\) for cube-free \(d\). The following statements concern integers divisible by an arbitrary prescribed \(P\).

1. Every sufficiently large \(P\) has at least \(P^{1-o(1)}\) different square-free multiples \(d\asymp P^3\) supported on split primes, each with a primitive positive representation, at most eight primes outside \(P\), and \(1\le r_d\le16\). Here \(P\) is the sum of the two coordinates. If \(P^+(P)=P^{o(1)}\), the bounds eight and sixteen improve to four and eight.
2. Suppose \(P^+(P)=P^{o(1)}\). For each fixed \(0<\epsilon<1/10\) there are at least \(P^{\epsilon-o(1)}\) distinct integers \(n\asymp P^{3/2+3\epsilon}\) with a primitive positive representation, \(P\mid n\), \((P,n/P)=1\), and \(\Omega(n/P)\ll1+1/\epsilon\) with an absolute implied constant. The cube-free part \(d\) of every such \(n\) has \(1\le r_d\ll1+1/\epsilon\). In this construction every prime of \(P\) divides the quadratic norm of the two coordinates.
3. Under the same smoothness hypothesis, there are square-free products \(t=P^{o(1)}\) of an absolutely bounded number of split primes, coprime to \(P\), such that \(r_{Pt}\) is absolutely bounded. Every prescribed vector of cubic character values on \(P\) occurs among these short almost primes, with the rank conclusion for each vector that makes the matrix below invertible. No positive representation is assumed in this third statement.

The bounds on rank give uniform powers of \(1+\log m/\log(2d)\) for \(R(dm^3)\) for every positive integer \(m\), with constants depending only on the displayed rank bound. In statements 1 and 2 the original represented integer itself has \(2\le R(n)\ll_\epsilon1\), with an absolute upper bound in statement 1. Indeed \(\log n/\log d=O(1)\) in both cases, and the normalized Mordell–Weil lattice has absolute minimum spacing. The two coordinates differ for large \(P\). [Height and common-denominator bounds](geometry.md) · [Silverman’s cube-count estimate](https://doi.org/10.1080/00029890.1993.11990409)

For example take \(P\) to be the product of the split primes up to \(Y\). Then \(h\sim\log P/\log\log P\) by the prime number theorem in the progression \(1\bmod3\). Statement 2 gives positively represented \(n\) with
\[
 \omega_{\rm split}(n)\sim {1\over 3/2+3\epsilon}{\log n\over\log\log n}
\]
and a common bound for their entire cube-multiplier towers. A diagonal choice \(\epsilon\downarrow0\) attains the factor \(2/3\), with \(R(n)\) growing more slowly than any preassigned divergent bound if the thresholds in \(P\) are chosen successively. This last conclusion applies at the constructed \(n\). The uniform bound on the towers in statement 2 holds for **fixed** \(\epsilon\). Statement 3 preserves the full constant \(1\) and an absolute rank bound. It makes no assertion of representability. The unrestricted pointwise question about every \(n\) remains open.

## The diagonal of the cubic character matrix

Choose at each \(p\mid P\) a nontrivial cubic character in additive notation \(c_p:\mathbb F_p^\times\to\mathbb F_3\). In the rational plus matrix the old \(h\)-by-\(h\) block after multiplying \(P\) by \(u\) coprime to \(P\) is
\[
 A(P)-\operatorname{diag}(c_p(u))_{p\mid P}.
\]
Removing a cube from \(u\) preserves this block. For an arbitrary \(h\)-by-\(h\) matrix \(A\) over \(\mathbb F_3\), at least \(2^h\) choices of \(z\in\mathbb F_3^h\) make \(A-\operatorname{diag}(z)\) nonsingular. Expose \(z\) one coordinate at a time, maintaining an invertible leading block. Its next determinant has nonzero slope equal up to sign to the previous determinant, so two choices always work. Fix any one such \(z\). If the cube-free part of \(Pu\) gains \(j\) split primes, \(i\) inert primes and possibly \(3\), its matrix nullity is at most \(j\). Thus
\[
 r_{\operatorname{cf}(Pu)}\le 2j+i+\mathbf1_{3\mid u}\le2\Omega(u).
 \tag{1}
\]
Here \(\operatorname{cf}\) removes the maximal cube divisor. Only \(c_p(u)=z_p\) on the old primes is required. [Cubic character descent and the rational plus matrix](dense-prime-residue-rank.md)

## Positive square-free multiples with prescribed coordinate sum

Set \(x\in[P/4,P/3]\), \(y=P-x\), \(q=P^2-3Px+3x^2\). Then \(d=Pq=x^3+y^3\), \(q\asymp P^2\), and \(q\equiv3x^2\bmod p\) at \(p\mid P\). Require \(c_p(x)=(z_p-c_p(3))/2\) on every such prime. The corresponding word is detected by character orthogonality, with \(3^h\) Fourier coefficients of absolute value \(3^{-h}\). All characters are extended by zero on the nonunits. The full-modulus density is
\[
 \delta_P=3^{-h}{\varphi(P)\over P}=P^{-o(1)}
\]
by the elementary maximal order of \(\omega(P)\) and the usual lower bound for \(\varphi(P)/P\).

For square-free \(g\) supported away from \(6P\), \(g\mid q\) selects \(\rho(g)\le2^{\omega(g)}\) classes of \(x\bmod g\). The roots are simple since the discriminant is \(-3P^2\). At \(p\nmid6P\) their count is two for \(p\equiv1\bmod3\) and zero otherwise. Each progression of \(x\) is an interval for a translated character modulo \(P\), up to a constant of absolute value one. For the principal character, inclusion-exclusion costs \(O(2^h)\) in each progression. For every nonprincipal character the Pólya–Vinogradov bound costs \(O(2^h\sqrt P\log(2P))\), by removing the primes outside the primitive conductor by inclusion-exclusion. Thus the main count is \((P/12)\delta_P\rho(g)/g\) with aggregate absolute error \(P^{0.99+o(1)}\) over \(g\le P^{0.49}\). At \(2,3\) the polynomial \(q\) has no roots. On the chosen word \(q\) is a unit at every \(p\mid P\). [Pólya–Vinogradov and short character estimates, introduction](https://arxiv.org/abs/1201.0299)

Apply the lower linear sieve at level \(P^{0.49}\) with \(z_0=P^{0.24}\). Its parameter \(0.49/0.24>2\) gives a positive lower main coefficient. The dimension-one upper product bound is uniform in \(P\), since deleting primes of \(P\) can only help and Mertens’ bound in \(1\bmod3\) gives the required product inequality. The surviving count is \(\gg P\delta_P/\log P\). Each \(q\) on this set has \(\Omega(q)\le8\). [Iwaniec, Rosser’s sieve](https://www.impan.pl/shop/publication/transaction/download/product/102606?download.pdf=) · [Mertens’ theorem in arithmetic progressions](https://people.math.carleton.ca/~williams/papers/pdf/057.pdf)

Among these survivors, square divisors \(p^2\mid q\) for \(z_0\le p\le P^{0.99}\) cost \(O(P/z_0+P^{0.99})\) by counting the two roots modulo \(p^2\). If \(p>P^{0.99}\), write \(q=kp^2\) with \(k\ll P^{0.02}\). Then \(4kp^2-3(2x-P)^2=P^2\). The element \(2kp+(2x-P)\sqrt{3k}\) has norm \(kP^2\). There are \(\le\tau(kP^2)=P^{o(1)}\) corresponding ideals, and \(O(\log P)\) generators in the permitted range per ideal. Both conjugates are positive and polynomially bounded above and below, and consecutive distinct totally positive units differ by a factor at least \((3+\sqrt5)/2\). For square \(3k\) use the two ordinary integer factors of \(kP^2\). The loss is \(P^{0.02+o(1)}\). The surviving \(q\)'s are distinct since \(q'(x)<0\) in the chosen interval. The pair is primitive by \((x,P)=1\), and every prime of the primitive quadratic norm \(q\) is split, since none is \(3\). This proves statement 1 with eight. The good pair gives a nontorsion point for large cube-free \(d\) by the height bound. [Quadratic norm tail in detail](represented-large-selmer.md)

For smooth \(P\), the interval estimate in the next section, in its linear version, replaces the error per progression by \(O((P/g)P^{-c})\) for every \(g\le P^{0.9}\), with fixed \(c>0\). The sum of errors is \(O(P^{1-c+o(1)})\), using \(\sum_{g\le P^{0.9}}2^{\omega(g)}/g\ll(\log P)^2\). Set \(z_0=P^{0.44}\). The linear sieve still has parameter greater than two and \(\Omega(q)\le4\). The square-divisor tail is unchanged.

## Cubic characters of varying cross-ratios on short intervals

The following estimate allows the local Möbius forms to vary with \(P\) and with each prime. Suppose \(P^+(P)=P^{o(1)}\). At each \(p\mid P\) take either \(f_p(v)=(v+a_p)/(v+b_p)\), with \(a_p\ne b_p\bmod p\), or a linear \(f_p(v)=v+a_p\). Select an arbitrary cubic word for the values \(f_p(v)\), requiring regular nonzero values at all primes. Its full-period density \(\delta\) is a product of the local densities. Every prescribed word has \(\delta\ge(1/7)^h=P^{-o(1)}\). Indeed the cross-ratio maps the affine line minus its zero and pole bijectively onto \(\mathbb F_p^\times\setminus\{1\}\); each cubic class occurs \((p-1)/3\) or \((p-1)/3-1\) times. For a linear map each occurs \((p-1)/3\) times.

For each fixed \(0<\lambda<1\) there exists \(c_\lambda>0\) such that an interval of length \(P^\lambda\le L\le 2P\) contains
\[
                 L\delta+O_\lambda(LP^{-c_\lambda})                 \tag{2}
\]
members of the word, uniformly in its position and the local coefficients, once \(P\) in the smooth sequence is sufficiently large. Any arithmetic progression with step prime to \(P\) and \(L\) consecutive terms satisfies the same statement, by absorbing the substitution into the coefficients and adjusting the linear character target. We give the proof to retain this uniformity. It uses the smooth-modulus differencing method of Graham and Ringrose. [Cochrane, Granville and Zheng, introduction and Section 6](https://arxiv.org/html/2601.10927v1)

Expand the word into products of local cubic characters by orthogonality; the Fourier coefficients have total absolute value \(1\). For a product let \(Q\mid P\) be the product of the primes at which the character exponent is nonzero. At each remaining prime exclude at most two roots. Expand these exclusions by inclusion-exclusion over \(e\mid P/Q\); there are at most \(3^h\) resulting residue classes summed over all \(e\). Terms with \(e>P^{\lambda/8}\) contribute \(O(3^h(LP^{-\lambda/8}+1))\), for both the interval count and the corresponding full mean times \(L\). For smaller \(e\) one obtains intervals for the primitive product of length \(L'\asymp L/e\gg P^{7\lambda/8}\), with coefficient differences remaining units. If \(Q\le P^{\lambda/4}\), complete periods with error \(O(Q)\) per class. This includes the principal term. Otherwise the full mean of the primitive product is at most \(1/Q\) in absolute value. Locally it is zero for a linear factor and has magnitude \(1/p\) for a cross-ratio by summing a nonprincipal character over all nonzero residues except one.

For \(Q>P^{\lambda/4}\), put \(U=P^{\lambda/32}\). Greedily take a terminal divisor \(Q_*\in[U,U^2]\), then factor the rest into pairwise coprime \(Q_j\le U^2\) in blocks of size at least \(U\), except possibly the last block. This uses \(P^+(P)<U\) and at most \(k\le32/\lambda+1\) blocks. At step \(j\) average over shifts \(h_j Q_j\) for \(1\le h_j\le J=\lfloor U^3\rfloor\). All displacements are \(O(U^5)=o(L')\). For a sum of a \(Q_j\)-periodic function \(A\), \(|A|\le1\), times the remaining factor \(B\), write the shifted averages with a common outer variable and apply Cauchy–Schwarz to remove \(A\). The union of the shifted intervals has length at most \(L'+JQ_j\). On expanding the square and translating common shifts, the normalized absolute sum \(T\) satisfies
\[
   T^2\ll J^{-1}+J^{-1}\sum_{1\le h\le J}T_h.
\]
Here \(T_h\) is the absolute correlation sum of \(B(v+hQ_j)\overline{B(v)}\) on the intersection interval, normalized by the original \(L'\). This inequality holds for every resulting subinterval of length at most \(L'\). Iteration and Jensen reduce the initial normalized sum to \(O_k(J^{-1/2^k}+(\mathbb E T_{\mathbf h})^{1/2^k})\). For zero blocks simply complete the terminal sum.

At the end the modulus is \(Q_*\). At \(p\mid Q_*\) the rational function has zeros and poles among the original zero and pole shifted by the \(2^k\) subset sums of \(h_jQ_j\). When all marked positions are distinct there is a zero or pole of order \(1\) or \(2\) modulo three; the corresponding complete character sum is \(\ll_k\sqrt p\) by Weil’s bound. At a collision use \(p\). The bad shift vectors satisfy at most \(C_k\) nontrivial affine linear equations modulo \(p\). Two different subset sums give a nonzero coefficient, and the only equation with identical subset sums would equate the distinct original zero and pole. Consequently at most \(C_k p^{k-1}\) vectors are bad. For each \(b\mid Q_*\), CRT and \(J\ge Q_*\) give \(\Pr(\text{bad at every }p\mid b)\le 2^k C_k^{\omega(b)}/b\). Writing \(D\) for the product of bad primes and summing over divisors gives \(\mathbb E\sqrt D\le 2^k\prod_{p\mid Q_*}(1+C_k/\sqrt p)=P^{o(1)}\). The averaged normalized complete sum is therefore at most \(Q_*^{-1/2}P^{o(1)}\). Completing intervals adds \(O(Q_*/L')\). Both save a fixed power of \(P\), and so does the iterated bound, since \(k\) depends only on \(\lambda\). All factors \(3^h\), \(C_k^h\) are \(P^{o(1)}\). This proves (2). [Weil’s rational character estimate, Cochrane and Pinner](https://www.math.ksu.edu/~cochrane/research/stepmix.pdf)

## Positive points from the lattice of an Eisenstein ideal

In \(\mathbb Z[\omega]\), \(\omega^2+\omega+1=0\), choose one prime above each \(p\mid P\). Their product has a generator \(\alpha_0=A+B\omega\) of norm \(P\). Rotate by a unit to put its argument in \([\pi/6,\pi/2]\), an interval of length \(\pi/3\) inside the cone generated by \(1,\omega\). Then \(A,B\asymp\sqrt P\) and are positive and coprime. Fix \(X=P^\epsilon\) and use
\[
 x+\omega y=(A+B\omega)(v+\omega),\quad
 x=Av-B,\qquad y=Bv+A-B,\qquad X\le v\le2X .
\]
Both coordinates are positive and strictly increasing for large \(P\). Put \(S(v)=x+y=(A+B)v+A-2B\), \(T(v)=v^2-v+1\), and \(u(v)=S(v)T(v)\). Thus
\[
       x^3+y^3=P\,u(v),\qquad u(v)\asymp\sqrt P\,X^3.             \tag{3}
\]
The coefficients of \(S\) are coprime: their gcd divides \(3\gcd(A,B)\), and \(3\nmid A+B\) since \(P\equiv(A+B)^2\bmod3\).

At \(p\mid P\) choose the root \(r\) of \(r^2+r+1=0\) for which \(A+rB=0\). Its conjugate component \(A+r^2B\) is a unit. From \(x+ry=0\) it follows that \(S(v)\) is a fixed nonzero scalar times \(x+r^2y=(A+r^2B)(v+r^2)\) modulo \(p\): the scalar is \((1-r)/(r^2-r)\). Hence on units
\[
           c_p(u(v))=\text{constant}+c_p\big((v+r)/(v+r^2)\big).
\]
The equality uses \(T(v)=(v+r)(v+r^2)\bmod p\) and \(2=-1\) in \(\mathbb F_3\). Prescribe the word of these cross-ratios that makes \(c_p(u)=z_p\). This also ensures \(p\nmid u\) for each \(p\mid P\). The resulting pair is primitive. Indeed if a rational prime \(\ell\nmid P\) divided both \(x,y\), the multiplication matrix of \(\alpha_0\) is invertible modulo \(\ell\) and would imply \((v,1)\equiv(0,0)\). A prime of \(P\) cannot divide both coordinates, as it is a unit on \(S(v)\).

For \(p\nmid6P\), the polynomial \(u\) has \(\rho(p)\le3<p\) roots. For \(2,3\) choose a residue of \(v\bmod6\) on which \(u\) is a unit. Modulo \(2\), \(T\) is always a unit and \(S\) has at most one root, and modulo \(3\), \(T\) has one root and \(S\) has at most one. For every square-free \(g\) supported outside \(6P\), \(g\mid u\) gives \(\rho(g)\le3^{\omega(g)}\) classes. On each progression modulo \(6g\), (2) gives the expected density with error \(O((X/g)P^{-c_\epsilon})\) uniformly for \(g\le D=X^{1/2}\). Summing absolute errors costs \(O(X P^{-c_\epsilon+o(1)})\), using \(\sum_{g\le D}3^{\omega(g)}/g\ll(\log(2D))^3\). The principal count before sieving is \(X\delta/6\), with \(\delta\ge7^{-h}\). At the primes of \(P\) there is nothing to sieve.

The elementary dimension-three upper product condition holds with absolute constant from \(\rho(p)\le3\), as does \(V(z)\gg(\log z)^{-3}\). Fix an absolute \(s_0\) large enough for the lower-bound fundamental lemma in dimension three, and sieve to \(z=D^{1/s_0}\). This leaves \(\gg X\delta/(\log X)^3=P^{\epsilon-o(1)}\) possible \(v\). Each satisfies
\[
         \Omega(u)\le{\log u\over\log z}\ll 1+1/\epsilon .
\]
Together with (1) and (3) this proves statement 2. The integers \(n\) are distinct by strict increase. The cube-free part \(d\) is divisible by \(P\); it has a positive rational point after scaling, and the point is nontorsion for large \(P\). [Fundamental lemma, Ford, Theorem 3.6](https://ford126.web.illinois.edu/sieve2023.pdf#page=38)

## The exponent \(3/2\) for a first primitive represented multiple

Define \(M(P)=\min\{x^3+y^3:x,y>0,\ (x,y)=1,\ P\mid x^3+y^3\}\). Among square-free split \(P\) with \(\omega(P)\sim\log P/\log\log P\), the sharp worst-case exponent is \(3/2\). More precisely, every sequence in this class satisfies
\[
 \limsup_{P\to\infty}\frac{\log M(P)}{\log P}\le\frac32,
\]
and there is such a sequence on which the quotient converges to \(3/2\). On that sequence the same exponent is attainable by the bounded-rank construction of statement 2, in the diagonal sense stated at the beginning. Primitivity is part of the lower bound.

Fix \(0<\alpha<1,\ \eta>0\), and take \(Y\to\infty\). Let \(P_0\) be the product of the split primes up to \(2\alpha\log Y\). Then \(P_0=Y^{\alpha+o(1)}\) and \(\omega(P_0)\sim\alpha\log Y/\log\log Y\). Choose an integer \(k\to\infty\) with \(k=o(\log\log Y)\), put \(W=Y^{(1-\alpha)/k}\), and append any \(k\) distinct split primes in \((W,2W]\). The prime number theorem in the fixed progression supplies \(\gg W/\log W\) choices for each prime before removing previous selections. By unique factorization there are at least \(\binom{\gg W/\log W}{k}=Y^{1-\alpha-o(1)}\) distinct resulting \(P\). Here \(k\log\log Y+\log(k!)=o(\log Y)\), and eventually the two prime pools are disjoint. Each \(P\) has size \(Y^{1+o(1)}\) and \(P^+(P)=P^{o(1)}\).

For primitive positive \(x,y\le H=Y^{1/2-\eta/3}\) satisfying \(P_0\mid x^3+y^3\), each \(p\mid P_0\) is a unit on \(y\). The residue \(-x/y\) is one of three cube roots of unity at \(p\). Thus all possible pairs belong to at most \(3^{\omega(P_0)}=Y^{o(1)}\) planar lattices of covolume \(P_0\). A box of side \(H\) contains \(O(1+H^2/P_0)\) primitive vectors in such a lattice with positive coordinates. To see this, order their distinct directions by angle in \((0,\pi/2)\). Distinct primitive vectors have distinct directions, their determinants are nonzero multiples of \(P_0\), and the triangles they span in consecutive directions have disjoint interiors inside \([0,H]^2\). Thus their number minus one is at most \(2H^2/P_0\).

Every candidate \(P\) with \(M(P)\le Y^{3/2-\eta}\) occurs as a divisor of one of the corresponding \(x^3+y^3\). Each such integer has \(Y^{o(1)}\) positive divisors. The number of exceptional \(P\) is therefore
\[
     \ll Y^{o(1)}\big(1+Y^{\,1-2\eta/3-\alpha}\big)
          =o\!\left(Y^{1-\alpha-o(1)}\right),
\]
where the final comparison means that the ratio to the preceding lower bound for the candidate family tends to zero. Almost all its members have \(M(P)>Y^{3/2-\eta}\). Let \(\alpha\uparrow1\) and \(\eta\downarrow0\) successively, taking \(Y\) sufficiently large at each step. This gives an extremal sequence of the required prime count with \(\liminf\log M(P)/\log P\ge3/2\). Statement 2 supplies the matching upper bound for each fixed \(\epsilon>0\). In fact its upper exponent for \(M(P)\) also follows immediately by selecting any fixed primitive multiplier \(v+\omega\) coprime in norm to \(P\), for example the unit multiplier \(1\), and choosing an associate of \(\alpha_0\) in the interior positive cone. This simpler observation makes clear that the extra content of statement 2 is simultaneous control of the rank, the cofactor and the number of different represented integers.


There are exactly \(2^h\) distinct integers of the form \(P(x+y)\) coming from \(x^2-xy+y^2=P\) with \(x,y>0\), for \(P>1\). Indeed there are \(2^h\) Eisenstein ideals of norm \(P\), each with six unit-associated generators. The open cone spanned by \(1,\omega\) has angle \(2\pi/3\) and contains exactly two generators per ideal. No generator is on a boundary ray, as \(P\) is nonsquare. All resulting ordered pairs are primitive, and interchanging the coordinates acts freely. Each unordered pair is determined by its norm and sum, since \(3xy=(x+y)^2-P\). These \(2^h\) distinct represented multiples all lie in \([P^{3/2},2P^{3/2}]\), without an assertion on their individual ranks.


## An exact positive example

For the product of the first twelve split primes
\[
 P=20081234831514625951,\qquad \alpha_0=4253050699+4678956474\omega,
\]
the norm is exactly \(P\). Taking \(v=16\) gives
\[
\begin{aligned}
 (x,y)&=(63369854710,\ 74437397809),\\
 n&=666928891636089749118780292457129
    = P\cdot 241\cdot881\cdot3121\cdot50119 .
\end{aligned}
\]
The \(12\)-by-\(12\) original principal block has rank twelve over \(\mathbb F_3\); the \(15\)-by-\(15\) full matrix has rank fourteen. The only inert prime is \(881\), so \(1\le r_n\le3\). The local character was computed by raising its argument to \((p-1)/3\bmod p\), mapping the three results to \(0,1,2\), and Gaussian elimination was performed modulo three. An exact independent count examined all \(65{,}536\) divisors \(s\mid n\) and checked whether \((4n/s-s^2)/3\) is a nonnegative integer square \(b^2\) with \(s>b\) and \(s-b\) even. The displayed pair was the only unordered positive pair.

## All-split almost primes in every short cubic word

Fix \(0<\epsilon<1/10\), \(X=P^\epsilon\), and a word \(c_p(t)=z_p\) on all \(p\mid P\). Restrict \(X<t\le2X\) to \(t\equiv1\bmod3\). Set \(\delta=3^{-h}\varphi(P)/P\). As in (2), for square-free \(g\) coprime to \(3P\), the count of this word on \(g\mid t\) is
\[
         {X\delta\over3g}+O_\epsilon((X/g)P^{-c_\epsilon}),
                \qquad g\le X^{9/10}.                              \tag{4}
\]
For \(g\) with a prime of \(P\) it vanishes. The aggregate absolute error in (4) has a power saving even with any fixed divisor-function weight. One can alternatively apply [Cochrane, Granville and Zheng, Corollary 2](https://arxiv.org/html/2601.10927v1) to these linear words after separating the finitely many exceptional primes in a fixed progression.

Sieve the inert primes to \(z_-=\sqrt{2X}+1\) at level \(D_-=X^{3/4}\). Iwaniec’s half-dimensional lower and upper weights have main coefficients \(f_-(3/2)>0\) and \(F_-(3/2)<\infty\), up to \(o(1)\). This prime set is the fixed progression \(2\bmod3\); Mertens’ product verifies its dimension condition. Separately sieve split primes outside \(P\) to \(z_+=X^\theta\) at level \(D_+=X^{1/10}\). Here \(\theta>0\) is an absolute, sufficiently small constant. The fundamental lemma gives upper and lower coefficients \(1+O(\eta)\), \(1-O(\eta)\), with \(\eta\) as small an absolute constant as needed by decreasing \(\theta\). Removing primes of \(P\) only decreases the upper product condition. Both sifting products are \(\gg1/\sqrt{\log X}\) by Mertens in the two fixed progressions. [Iwaniec, *The half dimensional sieve*](https://matwbn.icm.edu.pl/ksiazki/aa/aa29/aa2914.pdf) · [Ford, fundamental lemma](https://ford126.web.illinois.edu/sieve2023.pdf#page=38)

For completeness let \(l_i\le I_i\le U_i\) denote lower and upper divisor weights for each of the two sieve indicators. Since \(U_i\ge I_i\ge0\),
\[
 I_- I_+\ \ge\ l_- U_+ + U_- l_+ - U_-U_+ .
\]
Indeed the right side decreases upon replacing either \(I_i\) by \(l_i\), and with both \(I_i\) in its place the difference is \((U_--I_-)(U_+-I_+)\). The coprime supports of the two sieves make their main coefficients factor. To bound the first product from below one uses \(U_+\ge1+o(1)\) in the product measure, and the other two combine to cost at most \(O(\eta)F_-(3/2)\). Thus the combined main coefficient is positive for absolute \(\eta\) small enough. Equivalently if the individual coefficients are \(f_-,F_-,1+e_L,1+e_U\), the combined coefficient is \(f_-(1+e_U)+F_-(e_L-e_U)\), with both errors \(O(\eta)+o(1)\). The product of the levels is \(X^{0.85}\), within (4). This leaves \(\gg X\delta/\log X\) integers.

Each survivor is \(1\bmod3\). Any remaining inert prime factor exceeds \(\sqrt{2X}\). Its total multiplicity would have to be even by reduction modulo three, which is impossible for \(t\le2X\). Thus every factor is split and exceeds \(X^\theta\). Integers with a square factor above \(X^\theta\) number \(O(X^{1-\theta}+\sqrt X)\), negligible relative to the preceding lower count at fixed \(\epsilon\). This gives at least \(P^{\epsilon-o(1)}\) square-free, all-split \(t\) in the word with \(\Omega(t)\le\lceil2/\theta\rceil\), an absolute constant independent of \(\epsilon\). Taking \(\epsilon\downarrow0\) diagonally proves statement 3. For \(h\sim\log P/\log\log P\) the smoothness condition follows automatically: after removing the largest prime the product is at least \(h!\), whose logarithm is \((1-o(1))\log P\).


