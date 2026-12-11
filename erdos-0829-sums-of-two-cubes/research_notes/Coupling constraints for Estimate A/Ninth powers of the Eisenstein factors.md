# Ninth powers of the Eisenstein factors

Let \(N=dq^3>2\), with \(d\) cube-free. Write \(P_d(q)\) for its unordered primitive positive representations. At a fixed denominator the factorization itself supplies residue equations in addition to the global Selmer equations. At primes occurring only in the multiplier, its ninth-power test recovers the cubic residue matrix of the multiplier, with cell-dependent diagonal entries. At suitably chosen square-free cores, the lifted off-diagonal entries in both directions can be prescribed independently. Both statements concern the same digit \(w_p\) used by the quadratic graph and the elliptic height bound.

## The local calculation

Put \(k=\mathbb Q(\omega)\), where \(\omega^2+\omega+1=0\), and fix a primary generator \(\pi_j\) above each split prime \(p_j\). Write \(E_j=v_{p_j}(N)\). For a primitive pair define
\[
 U=a+b,\qquad V=\omega(a+\omega b),\qquad W=\bar V .
\]
Their product is \(N\) and \(U+V+W=0\). The digit \(w_i=0,1,-1\) records which of \(U,V,W\) contains \(\pi_i^{E_i}\). At \(\pi_i\) the corresponding ratio \(V/W,W/U,U/V\) is \(-1\). The digit determines the assignment of \(\bar\pi_i\) by complex conjugation. At inert primes only \(U\) has positive valuation. At three the exponents of all factors are fixed by \(v_3(N)\) and primitivity. Once the digits are fixed, the only remaining choice in \(V\) is one of the six units. [Factorization at every prime](../../notes/cubic-residue-matrix.md#the-three-local-equations-become-one)

Take \(p_i\equiv1\bmod9\). On cubes in \(\mathbb F_{p_i}^\times\) define the additive character \(\ell_i\) by \(x^{(p_i-1)/9}=\omega^{\ell_i(x)}\) at \(\pi_i\). Its kernel consists of the ninth powers. In particular \(\ell_i(x^3)=c_i(x)\), where \(x^{(p_i-1)/3}=\omega^{c_i(x)}\). Use any extension to a full ninth-symbol exponent \(L_i:\mathbb F_{p_i}^\times\to\mathbb Z/9\), choosing a primitive ninth root with cube \(\omega\). On cubes \(L_i=3\ell_i\).

Suppose for now that \(j\ne i\) and both \(\pi_j^{E_j},\bar\pi_j^{E_j}\) are cubes at \(\pi_i\). Set \(x=\ell_i(\pi_j^{E_j}), y=\ell_i(\bar\pi_j^{E_j})\). In the three cyclically ordered ratios above, the contribution of index \(j\), with columns \(w_j=0,1,-1\), is
\[
 \begin{pmatrix}0&x-y&y-x\\-x-y&y&x\\x+y&-x&-y\end{pmatrix}_{w_i,w_j}
       =(x-y)w_j-(x+y)w_i\quad\text{in }\mathbb F_3 .
\]
The surviving conjugate self factor contributes \(\ell_i(\bar\pi_i^{E_i})w_i\) when it is a cube. These identities use only the three ways to assign each prime to the factors. They also explain why simply taking logarithms modulo nine on arbitrary units and treating the result as a ternary linear system would give incorrect equations. [Single-prime table before division](../../notes/prime-factor-congruences.md#decoding-with-powers-of-three)

Now fix the exterior digits and the unit. In each of \(U,V,W\) keep just the exterior factors, giving three units \(U_0,V_0,W_0\) at the pivot. The ninth-symbol exponents of \(V_0/W_0,W_0/U_0,U_0/V_0\) are \(b_0,b_+,b_-\), with sum zero modulo nine. If the pivot's own digit is fixed, the corresponding \(b\) must be divisible by three to allow a solution with all other displayed contributions cubical. Include any surviving fixed self factor in that test. If the digit is free and the self factor is cubical, the number of choices for which \(3\mid b\) is zero, one or three. In the last case \(b_0/3,b_+/3,b_-/3\) sum to zero in \(\mathbb F_3\). They are the values of an affine function of \(w_i\), since the affine functions on \(\mathbb F_3\) are exactly the triples of values with sum zero. In the singleton case first fix that digit and use the one resulting linear row. Thus a fixed exterior cell gives affine ternary equations even when individual exterior factors are noncubes.

## Multiplier primes

Let \(J=\mathcal B_q\) be the split primes \(p_j\mid q\), away from \(3d\), for which \(d\) is a cube modulo \(p_j\). Fix a word in the genuine core ninth-division ideal kernel and the tangent unit satisfying the first-order multiplier equations. There are at most \(3^{\kappa_q}\) such choices. They determine every split digit outside \(J\). Allowing up to six representatives of the factorization unit is sufficient. Further first-order, quadratic graph or Selmer restrictions can be imposed on these same words. [Core ray norm and fixed digits](global.md#computing-every-remaining-row-in-a-field-of-degree-nine)

Take as rows \(I=\{i:p_i\mid N,\ p_i\equiv1\bmod9\}\). The columns are the \(t=|J|\) free digits. At distinct indices the entries of the lifted matrix are
\[
 H_{ij}=v_{p_j}(q)\,c_j(p_i),\qquad i\in I,\ j\in J,\quad i\ne j .
\]
Indeed \(E_j=3v_{p_j}(q)\), so its two factors are automatically cubes at every other pivot. Their difference of lifted exponents equals \(v_{p_j}(q)(c_i(\pi_j)-c_i(\bar\pi_j))=v_{p_j}(q)c_j(p_i)\) by cubic reciprocity for primary generators. This works even at a fixed core pivot, since the two unit factors at its known letter can be evaluated directly. At a free pivot its conjugate self factor is also cubical. The previous calculation supplies its diagonal entry and the constant term. Any singleton pivot may be kept as a fixed-digit equation together with its lifted row. The ordinary cubic matrix has zero off-diagonal columns at these multiplier primes.

Let \(\rho\) be the minimum rank of the displayed rectangular matrix over all choices for the entries \(H_{ii}\) with \(i\in I\cap J\). Let \(H_{\mathcal C}\) denote the actual affine system in a particular exterior cell, including any forced digits. Then
\[
 P_d(q)\ \le\ 6\,3^{\kappa_q}
             \min\{2^t,\,3^{t-\rho}\}.
\]
For the second bound every nonempty cell has rank at least \(\rho\); for the first, the neutral support determines \(a+b\) and hence the unordered pair. When \(d=1,2\), the same argument works by enumerating their core and unit choices directly. In particular the conclusion does not need a class field of degree nine for these two twists.

There is a stronger conclusion when the undetermined digits carry little weight. Fix \(A\subseteq J\), and let \(b\) bound the dimension of the projection of each nonempty affine solution space onto the coordinates \(A\). After also imposing the quadratic graph one can use \(3^b\) equal to any upper bound for the number of projections that survive. If for fixed \(K\ge0\)
\[
 \sum_{j\in J\setminus A}\frac{v_{p_j}(N)\log p_j}{\log N}
       \ \le\ \frac12+\frac{K}{\sqrt{\max(2,r_d)}} ,
\]
then \(P_d(q)\ll_K 3^{\kappa_q+b}(1+r_d)^{O_K(1)}\). Fixing one projection pins all digits outside \(J\setminus A\), so the result follows from the fixed-digit height bound in each cell. This yields a polynomial bound even when the affine system still admits exponentially many distinct words. [Fixed-digit height inequality](geometry.md#the-affine-height-bound-on-every-primitive-stratum)

### Two passes after genuine ninth descent

The full elliptic \(9\)-Selmer projection gives two successive tests even when \(3\mid v_p(q)\). Let \(b_9\) denote the dimension of the joint digit image on the split core and the pure split primes with \(t_p=v_3(\#E_d(\mathbb F_p))\le4\), after requiring a local infinity flex at these multiplier primes. Additional linear restrictions on this projection, including the genuine core ideal rows, may be imposed. The established local calculation shows that fixing this image fixes every one of those digits. Every still-undetected pure split prime has \(p\equiv1\bmod27\). Indeed its CM Frobenius \(\varpi\) satisfies \(t_p=v_{1-\omega}(\varpi-1)\ge5\). Write \(\varpi-1=9(1-\omega)z\). Both \(\operatorname{Tr}(\varpi-1)\) and \(\operatorname{Nm}(\varpi-1)\) are divisible by 27, since \(\operatorname{Tr}((1-\omega)z)\in3\mathbb Z\). Now \(p=\operatorname{Nm}(\varpi)\equiv1\bmod27\). [Local Selmer projection](../../notes/Cassels%E2%80%93Tate%20constraints%20on%20primitive%20cube%20pairs.md#which-descent-level-reads-a-prime-in-the-clearing-multiplier) · [CM Frobenius calculation](../../notes/Split%20primes%20of%20the%20multiplier%20and%20division%20by%20three.md)

Partition the remaining primes into \(J_1,J_2,J_*\) according as \(v_3(v_p(q))=0,=1,\ge2\). For \(a=1,2\) let \(\rho_a\) be the minimum over the diagonal of the rank of the \(J_a\)-by-\(J_a\) matrix with off-diagonal entries
\[
      \frac{v_{p_j}(N)}{3^a}\,c_j(p_i)\pmod3 .
\]
The empty matrix has rank zero. Then
\[
 P_d(q)\le 6\,3^{\,b_9+(|J_1|-\rho_1)+(|J_2|-\rho_2)}\,2^{|J_*|}.
\]
Indeed the ninth-character rows at the pivots \(J_1\) are independent of all \(J_2,J_*\) digits, since their factors occur to exponents divisible by nine. After fixing \(J_1\), all undetermined factors are ninth powers. At each \(J_2\) pivot there is a character of order 27. On ninth powers \(x=y^9\) the exponent of \(x^{(p_i-1)/27}\) to base \(\omega\) is exactly \(c_i(y)\). Apply the same table, checking the exterior exponents for divisibility by nine in \(\mathbb Z/27\). Once again all three values sum to zero and division gives an affine row or a forced digit. Factors from \(J_*\) are already 27th powers, so this pass pins all but the indicated number of degrees of freedom in \(J_2\). The residual neutral support determines the sum. One may replace \(2^{|J_*|}\) by \(O_K((1+r_d)^{O_K(1)})\) if \(J_*\) carries at most \(1/2+K/\sqrt{\max(2,r_d)}\) of \(\log N\). Both passes may also be intersected with the quadratic graph on the actual candidate words. This deduction uses precisely the congruence forced at the primes that evade genuine ninth descent.

## Square-free primes and a directed path

Let \(p_1,\ldots,p_h\equiv1\bmod27\) be distinct and occur to exponent one. Suppose \(\pi_j,\bar\pi_j\) are cubic residues at \(\pi_i\) for \(i\ne j\). The conjugate self factor is a cube as well, by cubic reciprocity and conjugation. Write \(a_{ij}=\ell_i(\pi_j), b_{ij}=\ell_i(\bar\pi_j)\) for \(i\ne j\) and \(b_{ii}=\ell_i(\bar\pi_i)\). On the bare product the ninth-power test at these primes gives
\[
 Tw=0,\qquad T_{ij}=a_{ij}-b_{ij}\quad(i\ne j),\qquad
 T_{ii}=b_{ii}-\sum_{j\ne i}(a_{ij}+b_{ij}) .
\]
Every Eisenstein unit is a ninth power at these pivots. With arbitrary additional factors, fixing their split digits creates the exterior terms described above. No angular or size assumptions are needed for these equations.

In particular suppose \(T_{i,i+1}\ne0\) for \(1\le i<h\), and all other off-diagonal coefficients in those \(h-1\) rows vanish. Once \(w_i\) is known, row \(i\) either excludes it or determines \(w_{i+1}\) uniquely. With \(u\) additional split primes, this gives \(P_d(q)\le3^{u+1}\) at every primitive completion in which the selected valuations remain one. The count includes arbitrary valuations and symbols at the exterior primes. The common unit costs no extra factor under \(p_i\equiv1\bmod27\). More generally the same induction applies if each row used has exactly one still-unknown neighboring digit after its own letter is known. For the multiplier matrix \(H\), a directed path gives rank at least \(h-1\) on those \(h\) columns for every diagonal completion when its off-diagonal pattern on that block is the path. The minor on rows \(1,\ldots,h-1\), columns \(2,\ldots,h\) is triangular with nonzero diagonal.

## Prescribing the lifted rows

For all sufficiently large \(Y\) one can choose \(h=\lfloor c\log Y\rfloor\) primes in \([Y/2,Y]\), for an absolute \(c>0\), for which all the ordinary quadratic and cubic entries vanish and **every prescribed directed off-diagonal pair** \((a_{ij},b_{ij})\) occurs. Here the prescriptions may depend on \(h\). In particular the first-order equations can coincide identically on families for which \(T\) has full rank and on families for which \(T=0\).

To prove the statement put \(B=\mathbb Q(\zeta_9)\), \(\omega=\zeta_9^3\), \(G=\mathrm{Gal}(B/\mathbb Q)=\langle\sigma,c_0\rangle\), where \(\sigma\zeta_9=\zeta_9^4\) and \(c_0\) is complex conjugation. Choose rational primes split in the ray class field of \(B\) modulo \(6^6\mathcal O_B\) and in \(\mathbb Q(\zeta_{216},\sqrt[4]{-3})\). These fields are fixed, Galois over \(\mathbb Q\) and unramified outside \(2,3\). Above each such \(p\), choose a marked prime \(\mathfrak P\) as specified below and a generator \(\eta_p\equiv1\bmod 6^6\mathcal O_B\). Its norm to \(k\) is a primary generator \(\pi_p\) of the underlying Eisenstein prime. The quartic splitting makes the conjugate quadratic self-edge zero. Cubic reciprocity gives the cubic self-symbol one. [Self-symbol calculation](../../notes/Eisenstein%20quadratic%20graph%20of%20a%20fixed%20fiber.md)

For two different marked primes above \(p,q\) put
\[
 \left(\frac{g\eta_q}{\mathfrak P}\right)_9=\zeta_9^{z_g},
       \qquad g=\sigma^b c_0^j,\quad 0\le b<3,\quad 0\le j<2.
\]
The congruence on the generators makes them eighteenth powers at all places above \(2,3\), by Hensel's lemma applied at 1 since \(v(6^6)>2v(18)\). Hilbert reciprocity consequently identifies this symbol with \((\eta_p/g\mathfrak Q)_9\). Conjugating back gives exponent \(\chi(g)^{-1}z_g\) for \((g^{-1}\eta_p/\mathfrak Q)_9\), where \(\chi(g)=(-1)^j4^b\bmod9\). [Milne, power reciprocity law, Theorem VIII.5.11](https://www.jmilne.org/math/CourseNotes/CFT.pdf#page=256)

For \(j=0\), prescribe \(\sum_b z_{\sigma^b}=3A\bmod9\). The two norms \(\pi_q\) at \(\mathfrak P\) and \(\pi_p\) at \(\mathfrak Q\) are then cubic residues, with lifted exponents
\[
       A,\qquad A-\sum_b b z_{\sigma^b}\pmod3 .
\]
For \(j=1\), prescribing \(\sum_b z_{\sigma^bc_0}=3D\bmod9\) gives for the two conjugate norms the lifted exponents \(D,-D+\sum_b b z_{\sigma^bc_0}\). Within either triple one can prescribe its sum modulo nine and its weighted sum modulo three independently, by taking \(z_2=0\), choosing \(z_1\) modulo three, and taking \(z_0\) to give the desired sum. These six local symbols therefore realize all four lifted exponents in the two directions. Require the independent quadratic character of each of the six generators to be trivial using the eighteenth-power symbol. Quadratic reciprocity then makes both directions quadratic residues.

Here is the prime supply for the simultaneous prescriptions. Mark primes using one auxiliary rational prime \(l\) split completely in \(B\) and different from \(2,3\). Take a generator \(\xi\) at one prime above \(l\), using the class number one of \(B\). In \(D_0=B(\sqrt{g\xi}:g\in G)\) the six signs are independent by valuations; inertia at the six primes above \(l\) generates the full sign group. Thus \(D_0\) intersects the fixed splitting fields just used in \(B\), after adjoining \(B\) to them. Select the rational Chebotarev class with exactly one negative sign and fixing the splitting fields. Exactly one \(\mathfrak P\) above each selected \(p\) has its negative sign at the identity coordinate. This fixes the marking. The initial pool has \(\gg Y/\log Y\) primes. [Cyclotomic class number](https://www.lmfdb.org/NumberField/6.0.19683.1) · [Thorner and Zaman, fixed-field prime estimate](https://msp.org/ant/2019/13-5/ant-v13-n5-p02-s.pdf)

For a selected rational \(q\), the auxiliary field \(B(\sqrt[18]{g\eta_q}:g\in G)\) is Galois over \(\mathbb Q\) with Kummer group \((\mathbb Z/18)^6\) over \(B\). The valuations at its six distinct primes above \(q\) prove independence and the local tame inertia groups generate its entire group over \(B\). It is therefore linearly disjoint over \(B\) from the maximal abelian exponent-\(18\) extension of \(B\) unramified outside the fixed places \(V_0=\{2,3,l,\infty\}\) over \(\mathbb Q\). The auxiliary fields fit inside the corresponding extension with \(q\) also allowed. On the marked branch of the sign field use the indicator of any specified six eighteenth-symbols minus \(18^{-6}\), on conjugate branches transport it by conjugation, and put zero elsewhere. The stabilizer of the branch fixes \(B\) and acts trivially by conjugation on its abelian Kummer group. This defines a class function of mean zero on every coset above the fixed-place field. On any chosen subsets of the prime pool Smith's Theorem 5.8 therefore bounds the discrepancy in the count of these neighbors by \(O(Y^{2-1/20})\), including an \(O(Y)\) correction for equal primes. Here \([B:\mathbb Q]=6\) and the exponent is 18. [Smith, Definition 5.7 and Theorem 5.8](https://arxiv.org/pdf/2207.05674#page=40)

While the current and future pools each have size at least \(Y^{99/100}\), the fraction of current choices having fewer than \(1/(2\cdot18^6)\) of the desired neighbors in one future pool is \(O(Y^{-3/100})\). Apply the discrepancy estimate with the bad set as one of its subsets. The union over \(O(\log Y)\) future pools still excludes a vanishing fraction. A sufficiently small absolute \(c\) absorbs the constant shrinkage at every step. For control of the diagonal, first retain the largest of the three classes of \(b_{ii}\); its initial size is still \(\gg Y/\log Y\). For \(h\ge2\) choose the differences \(a_{ij}-b_{ij}\) to give the off-diagonal entries and choose one sum \(a_{ij}+b_{ij}\) in each row to produce its desired diagonal. Sums and differences are independent in \(\mathbb F_3\). This realizes any entire \(T\), including the zero matrix.

The square-free two-representation completion theorem applies to each directed-path product just constructed. Its progression puts each selected prime into \(9x^2+12x+7\) to exact exponent one and forces \(N/p_i\equiv1\bmod p_i\). The sieve supplies at most an absolute \(u\) further split primes. The resulting integers satisfy
\[
  2\ \le\ P_N(1)\ \le\ 3^{u+1},\qquad
  \dim\ker M\ge h-u,\qquad h\asymp\sqrt{\log N}.
\]
The lower bound uses the two displayed pairs of that conic. The upper bound uses only the directed path at the selected primes and allows all exterior symbols. [Conic and square-free sieve](geometry.md#actual-two-point-families)

## A represented finite check

Take \((p_i,\pi_i)=(46441,1+216\omega),(129169,415+207\omega),(134353,199+423\omega)\), in that order. Each prime is \(1\bmod216\), the image of \(\omega\) at the marked primes is respectively \(215,622,128953\), and all off-diagonal and conjugate self sixth-power symbols are trivial. Direct modular powering gives
\[
 T=\begin{pmatrix}2&2&1\\1&1&0\\0&0&1\end{pmatrix}.
\]
Thus \(w_3=0\) and \(w_1=-w_2\). Of the two interval divisors \(129169,134353\) only \(134353\) survives. The actual pair gives \(805948383233737=44920^3+89433^3\). The example also has an independent archimedean trace check. [Trace computation](residues.md#when-does-the-exact-eisenstein-trace-bound-a-represented-integer)

For a multiplier example take \(a=167393894,b=1\). Then \(a^3+1=d\cdot703^3\) with \(703=19\cdot37\) and \(d=3^2\cdot5\cdot7\cdot127\cdot397\cdot1627\cdot522469\). Both pure primes see \(d\) as a cube. Mark them by \(-2+3\omega,7+3\omega\), so the images of \(\omega\) are \(7,10\). Fix the actual core digits and unit. Removing the two multiplier contributions leaves \(U_0=24405\) and \(V_0=-832789-234635\omega\). At 19 the three exterior exponents after division are \((1,2,0)\), at 37 they are \((2,2,2)\). The resulting equations are
\[
 \begin{pmatrix}1&1\\0&2\end{pmatrix}
 \begin{pmatrix}w_{19}\\w_{37}\end{pmatrix}
 =\begin{pmatrix}2\\1\end{pmatrix}\quad\text{in }\mathbb F_3 .
\]
All nine assignments pass the ordinary cubic equations on these fixed core digits; the lifted rows retain just \((0,-1)\). The verifier checks every cyclic unit ratio on all 27 assignments of the square-free example and all nine assignments here, using direct modular exponentiation independently of the linear formula. [Executable integer checks](../../code/check_829_cubic_residues.mjs)

## How many divisors can pass bounded-order factor tests?

Fix an integer \(m\ge1\). For the fixed twist \(d=14892734776537\) there are infinitely many \(N=dq^3\) with \(P_d(q)=0\) and at least
\[
             \exp\!\left(c_m\,\frac{\log N}{\log\log N}\right)
\]
distinct divisors \(s\) in \(N<s^3<4N\) having all the following properties on one common orientation for each \(s\).

* The quadratic graph, ordinary cubic matrix and genuine core ninth-division ideal rows hold.
* At every \(p^E\parallel N\), for every character of \((\mathbb Z/p^E)^\times\) of order at most \(m\), the ratio of the two surviving **globally factored** Eisenstein terms has the character value of \(-1\). This holds at both primes over \(p\).
* At every \(p\mid 6N\), at every prime \(p\le c'_m\log\log N\) and over the reals, a primitive local point has the exact sum \(s\) in coordinates cleared by \(q\) and the localization of the **same genuine global \(18\)-Kummer class**. The real coordinates are positive. At other places this global class is supplied by its rational point, without assigning an exact sum there.

In particular the number of candidate sums can achieve the classical \(\log N/\log\log N\) scale in its logarithm. The construction uses multiplier valuations divisible by a fixed common multiple. It proves a limitation on counting via those projections, while Estimate A counts actual pairs.

**Proof.** Take the primitive point \(P_0=(3208,24585)\) on \(a^3+b^3=d\), with \(s_0=27793\) and factors \(U_0,V_0,W_0\) as above. Set \(L=\mathrm{lcm}(18,1,\ldots,m)\). Take rational primes split completely in a fixed Galois field containing \(\zeta_{2L}\), \(\sqrt[L]{U_0},\sqrt[L]{V_0},\sqrt[L]{W_0}\), \(\sqrt{3d/s_0}\), all \(54\)-torsion on \(E_d\) and all \(18\)-division points of \(P_0\). Require the fixed congruences \(p\equiv1\bmod\ell^{b_\ell}\) at the finite set of primes dividing \(6dL\,s_0(24585-3208)\). The exponents can be chosen so that the local exact-sum branch through \(P_0\) stays in \(P_0+18E_d(\mathbb Q_\ell)\) for \(s/q\) sufficiently close to \(s_0\). This follows from continuity of the nonzero square root of \((4d/t-t^2)/3\) near \(t=s_0\) and openness of the local coset. These splitting and congruence conditions are compatible by complete splitting. [Fixed-place and flex calculations](residues.md#how-many-divisor-candidates-can-match-a-genuine-global-division-class)

There are \(\gg_m Y/\log Y\) suitable primes in \([Y/2,Y]\). Take \(h=3\lfloor Y^{1/4}/3\rfloor\) and \(z=(\log Y)/64\). The product of the primes up to \(z\) is at most \(Y^{1/16}\) for large \(Y\). Pigeonhole first by one residue class modulo this product and then by one of \(O(Y^{1/3})\) multiplicative intervals of relative width at most \(Y^{-1/3}\). The resulting pool contains more than \(2h\) primes. Select any \(h\) of \(2h\) such primes, put \(Q=\prod p_i\), \(q=Q^L\), \(N=dQ^{3L}\), and select \(h/3\) of them as neutral. Writing \(Q_T\) for the product of this subset, put \(s=s_0Q_T^{3L}\) and assign either orientation to each other prime. Keep the core and unit of \(P_0\). Then \(s/q=s_0(Q_T^3/Q)^L\to s_0\) uniformly because \(LhY^{-1/3}\to0\). All \(\binom{h}{h/3}\) sums are distinct and in the real window. Since \(\log N\asymp_m h\log Y\) and \(\log h\sim(\log Y)/4\), this gives the stated lower bound. [Fixed-field prime number theorem](https://msp.org/ant/2019/13-5/ant-v13-n5-p02-s.pdf)

Every new prime factor of each of \(U,V,W\) occurs to exponent \(3L\). At a core prime these extra factors in the surviving ratio are \(L\)-th powers and the original ratio reduces to \(-1\). At a new prime all surviving factors from \(U_0,V_0,W_0\), as well as \(-1\), are \(L\)-th powers by the fixed splitting. This assertion holds at both conjugate places and lifts to the full prime power because \(p\nmid L\). Therefore the indicated characters give exactly the values at \(-1\). The same argument for orders two and three gives the ordinary graph and matrix, including when \(m<3\) because \(18\mid L\). The genuine core word, tangent class and core ideal conditions are those of \(P_0\).

At a new neutral prime \(\Delta_s\bmod p=(4d/(3s_0))\prod_{j\notin T}p_j^{3L}\) is a nonzero square because \(L\) is even. At the other new primes it is \(-s^2/3\), a nonzero square. Hensel lifting gives both coordinates as units and realizes the specified flex by choosing the sign. Every such flex is locally \(18\)-divisible by the \(54\)-torsion condition and divisibility of the good formal kernel. The fixed rational point is locally \(18\)-divisible as well. At a small auxiliary prime outside the fixed exceptional set, the common residue class and \(3|T|=h\) give \(s/q\equiv s_0\bmod\ell\). Hensel lifting then gives the branch reducing to \(P_0\) and the same Kummer class. The finite exceptional places and infinity use the preceding continuity argument. The small-prime range follows from \(z\asymp\log\log N\).

Finally, there are at least \(\binom{2h}{h}\) different choices of \(q\). On the fixed twist, the number of represented primitive positive denominators \(q\le Y^{Lh}\) is \(O_d((1+Lh\log Y)^{r_d/2})\): the rational point has canonical height \(O_d(1+\log q)\), so its Mordell–Weil vector lies in a Euclidean ball of radius \(O_d(\sqrt{1+\log q})\). This polynomial bound lets us select an unoccupied \(q\) for all sufficiently large \(Y\). It does not exclude any of the candidate divisors counted above. [Height count on the fixed twist](residues.md#how-many-divisor-candidates-can-match-a-genuine-global-division-class)

## Genuine ninth-order rows and the height sphere at the same denominator

There are absolute \(c,C_0>0\) and infinitely many \(N=dq^3\) with the following simultaneous properties.

1. At least \(\exp(c\sqrt{\log N})\) distinct divisors \(s\) in \(N<s^3<4N\) admit a common orientation for the quadratic and cubic equations, the complete core ninth-division ideal rows, and the eighteenth-power residue tests of the factored terms at all split primes. For each such divisor, primitive local points with **exact sum \(s\)** at every \(p\mid6N\) and positive real coordinates have the localization of the **same genuine global class** \(\delta_{18}(O)=0\) on \(E_d\). At unspecified places the identity supplies this class without a prescribed sum.
2. All genuine primitive positive points at this denominator, in **every** Kummer class, satisfy \(P_d(q)\le C_0\).

The second assertion uses both the genuine ninth-order *core* restrictions and bridges in the Eisenstein quadratic graph before applying the height sphere to the *same* words. Each arithmetic step supplies a positive fraction of the fixed logarithmic weight. Omitting either block from this particular fixed-weight certificate leaves it below one half. The construction does not supply a positive global representation.

**Prime choices.** Start with the [effective three-prime variation](Effective%20variation%20of%20the%20higher%20rows.md). Write \(D=577\prod_{i=0}^m p_i\), with \(m=6j+2\), \(p_i\in[Y,Y(1+m^{-2})]\), \(m\asymp\log Y\). Put \(A=(m+1)\log Y\). For an absolute constant \(C\) large enough, the proof supplies \(d=D r_1r_2r_3\) with \(\log r_i=C\log D+O(1)\) and genuine core word-kernel dimension at most five. Indeed the \(m\)-by-\(m\) evaluation matrix is alternating and has fewer than nine kernel elements for a selected triple. Its nullity is even, so it is nonsingular. Choose \(C=2K-11/9\) for a sufficiently large fixed integer \(K\), and put \(e=18K\). Thus \(3(4+3C)=e+1\).

Preselect two fixed split primes \(\lambda_1,\lambda_2\). Also select two sets \(F=\{f_1,\ldots,f_{m+1}\}\), \(J=\{g_1,\ldots,g_{m+1}\}\) from the same \(Y\)-interval. At each \(\lambda_i,f_j\), require \(d,2,3,\sqrt{-3}\) to be eighteenth powers and all \(54\)-torsion of the Fermat curve \(E_1\) to be rational after reduction. Impose the same fixed splitting conditions at the \(g_j\), including those for both Eisenstein prime generators of 577, its eighteenth root, the self-edge quartic field, and \(\mathbb Q(\zeta_{216})\). The following choices give the required pairwise symbols.

* Choose the two fixed primes by complete splitting in the indicated fixed fields. Give the \(p_i,g_j\) a \(B=\mathbb Q(\zeta_9)\) generator congruent to one modulo \(\lambda_1\lambda_2\) as well as the old ray modulus. Both rational norms are then one modulo \(\lambda_1\lambda_2\).
* In the Smith selection retain the old sixth-symbol prescriptions on \(p_i\)-pairs. Between \(F\) and either old \(p_i\) or \(J\), and between \(p_i\) and \(J\), set all six eighteenth-symbol coordinates trivial. On pairs within \(J\) set all ninth symbols trivial. For consecutive \(g_j,g_{j+1}\) take the quadratic symbol negative at one of the three coordinates above the marked Eisenstein generator and positive at all other coordinates. For nonconsecutive indices take all quadratic symbols positive. The norms to the Eisenstein field now give precisely a path on those marked generators and its conjugate, with no edges between the two paths. Quadratic reciprocity supplies the reverse entries. The conjugate self-edges vanish by the quartic condition. The ninth and quadratic prescriptions are independent in the eighteenth-symbol coordinates. All these primes may be taken from one fixed Chebotarev pool with the six-sign marking. Shrink \(m/\log Y\) by a fixed factor to allow the additional \(2(m+1)\) choices and \(18^6\) colors. [Six-coordinate discrepancy](#prescribing-the-lifted-rows)
* In the last three prime pools require splitting in the degree-eighteen cyclic subfields of \(\mathbb Q(\zeta_s)\) for all \(s\in\{\lambda_1,\lambda_2\}\cup F\). This makes every \(r_i\) an eighteenth power at each such prime. Require also splitting in the sixth radicals of both Eisenstein generators over every \(g_j\); reciprocity gives trivial quadratic edges between \(J\) and the \(r_i\). The extra fields are abelian of bounded exponent over \(B\), their conductor norms are \(D^{O(1)}\), and their degrees after composition are at most \(D^{O(1)}\), since the logarithmic sizes of both additional products are \(A+O(1/m)\). In the effective proof the subgroup acting trivially on this enlarged abelian field still contains the same commutators. The bounded exponent, absolute degree of the common first-character field and logarithmic conductor bounds used in the prime count are preserved. The sufficiently large absolute \(C\) above is chosen for these enlarged bounds. [Effective Chebotarev and triangle count](Effective%20variation%20of%20the%20higher%20rows.md)

**The divisor sums.** Fix a sufficiently large absolute integer \(t\). Put \(G=\prod_{g\in J}g^3\) and take
\[
 q=6^t\lambda_1^{6a}\lambda_2^{6b}\prod_{g\in J}g\prod_{f\in F} f^{e/3},\qquad N=dq^3 .
\]
Choose \(a,b\ge1\) with
\[
 18(a\log\lambda_1+b\log\lambda_2)
       =2\log(dG)+\log(2^{6t}3^{6t-3})-\log2+o(1).
\]
Such exponents exist as \(m\to\infty\). The two logarithms have irrational ratio. For any fixed accuracy, a finite initial segment of multiples of one is dense to that accuracy modulo the other. For all sufficiently large targets the remaining multiple is positive. Applying this at successively higher accuracies gives the asserted \(o(1)\).

Assign every core prime and every \(g\in J\) the neutral digit and each \(\lambda_i\) a nonneutral digit. Give the neutral digit to exactly the \((m+1)/3\) primes of an arbitrary \(T\subset F\), and either nonneutral sign at the rest. Choose the factored terms with exterior values
\[
 U_0=2^{3t}3^{3t-1}dG,\qquad V_0=\sqrt{-3},\qquad W_0=-\sqrt{-3}.
\]
Then \(s=U_0\prod_{f\in T} f^e\) and \(s^3/N=2+o(1)\), uniformly in \(T\), by the narrow interval and \(3|T|=|F|\). These supports give \(\binom{m+1}{(m+1)/3}\) different sums. At each core prime and each \(g\in J\), \(V/W\) is minus an eighteenth power. At every \(f,\lambda_i\), whichever ratio is called for has the class of \(-1\) modulo eighteenth powers since its exterior factors and \(-1\) are eighteenth powers there. This continues to hold modulo the full split prime power by Hensel's lemma. Thus all these words meet the signed quadratic factor equations, the cubic equations, and both the order-nine and order-eighteen factor tests. The zero core word satisfies every genuine ramified ideal row. Moreover \(-V/W\) is already an eighteenth power in \(k\), since \(V_0/W_0=-1\) and all variable factors in \(V/W\) occur to exponents divisible by 18. Thus the tangent isogeny class is globally trivial on the specified factors. The nonsplit factors at \(2,3\) were included in \(U_0,V_0,W_0\). [Tangent isogeny formula](../../notes/Cassels%E2%80%93Tate%20constraints%20on%20primitive%20cube%20pairs.md#the-class-of-an-individual-representation)

**A single global class at the specified places.** Write \(L_0=\lambda_1^{9a}\lambda_2^{9b}\prod_{f\notin T} f^{e/2}\). Then \(N/s=3L_0^2\), whence
\[
                    \Delta_s=(4N/s-s^2)/3=4L_0^2-s^2/3 .
\]
At a split neutral prime it is the nonzero square \(4L_0^2\) modulo that prime. At a nonneutral prime it reduces to the nonzero square \(-s^2/3\). Lifting the square root gives primitive \(a',b'=(s\pm\sqrt{\Delta_s})/2\) with the exact sum. At a nonneutral prime the choice of sign gives the chosen flex. At any good prime \(f,\lambda_i\), \(d\) is locally a cube, so \(E_d\simeq E_1\) there. Every infinity flex in the reduction is \(18\)-divisible by the \(54\)-torsion condition, and the formal kernel is also \(18\)-divisible. At each \(g\in J\) the good reduction is the origin by neutrality. At a split core prime \(p\), pass to the totally ramified cubic extension containing \(\sqrt[3]d\); on the good curve \(E_1\), \([a':b':\sqrt[3]d\,q]\) reduces to the origin \([1:-1:0]\) by neutrality. Division by 18 is unique in the formal group. Twisted Galois descent consequently places its preimage on \(E_d(\mathbb Q_p)\). [Formal-group and reduction arguments](../../notes/auxiliary-larger-sieve.md)

At three, \(\Delta_s\) is a unit square by its congruence to \(4L_0^2\bmod3\). At two, \(\Delta_s/4\equiv L_0^2\bmod8\) and \((s\pm\sqrt{\Delta_s})/2\) are odd. At both primes \(d\) is a local cube: at three use \(d\equiv1\bmod9\), and at two use that \(d\) is odd. On \(E_1\) the local points approach \([1:-1:0]\) uniformly with \(t\), since their affine numerators are units, \(v_p(q)=t\), and \(v_p(s)\ge3t-1\). The subgroup \(18E_1(\mathbb Q_p)\) is open, so a single fixed \(t\) suffices for \(2,3\) and every parameter above. At the real place strict positivity follows from \(N<s^3<4N\); the real elliptic group is connected. This proves all the stated localizations of \(\delta_{18}(O)\).

**The upper bound.** For every genuine pair, the quadratic equations at the \(g\)-vertices say that the edges joining different colors have even degree. Indeed all exponents at \(J\) are odd, the \(f,\lambda_i\) exponents are even, and there are no quadratic edges from \(J\) to the core. The extra factors at \(2,3\) and the Eisenstein units are squares at the \(g\)-pivots, since \(2,3,\sqrt{-3}\) are squares there and \(1-\omega\) is associated to \(\sqrt{-3}\). Each of the two paths is a tree, whose only even subgraph is empty. Therefore every \(g\)-digit equals one common letter. [Quadratic bridge rule](../../notes/Eisenstein%20quadratic%20graph%20of%20a%20fixed%20fiber.md#which-branches-do-the-bridges-determine)

The logarithms of the core, the \(g\)-part, the \(f\)-part and the two fixed-prime powers of \(N\) are respectively \((1+3C)A+O(1)\), \(3A+O(1)\), \(eA+O(1)\) and \(2(4+3C)A+O(1)\). In particular \(\log N=(2e+1)A+O(1)\asymp m^2\). Fix one genuine core word, the common graph letter and the two digits at \(\lambda_1,\lambda_2\). There are at most \(3^5\cdot3\cdot9=3^8\) cells. The free logarithmic weight tends to \(e/(2e+1)<1/2\). Fixing the core and the two anchor digits alone pins only \((e-2)/(2e+1)+o(1)\) of the weight. Fixing the graph letter, the two anchors and the three large \(r_i\), while leaving the small core digits unassigned, pins \(e/(2e+1)+o(1)\). Thus the two arithmetic steps together take the fixed-coordinate proof past one half.

For actual distinct points \(P,Q\) in the cell let \(u_P,u_Q\) be the normalized Mordell–Weil vectors and keep just the free coordinates of the triangular vectors \(g(w)\). Subtracting the fixed-coordinate contribution from the height inequality gives the inner product of \((u_P,g_F(w_P))\) and \((u_Q,g_F(w_Q))\) at most
\[
      \sum_{f\in F}\frac{e\log f}{\log N}-\frac12+O(1/\log N)
       =-\frac{1}{2(2e+1)}+o(1).
\]
Their squared norms are at most two. Nonnegativity of the squared norm of their sum bounds the number of points in each cell by an absolute constant. This upper bound ranges over all represented points, regardless of their binary or ninth-order class. It proves the theorem. [Local height inequality on the sphere](geometry.md#when-does-a-convex-barycenter-give-a-logarithmic-power-bound)

The quadratic graph also excludes exponentially many different sums inside the same real window. Take the subsequence \(n=m+1=6Kj+3\). Keep exactly three interior, pairwise nonadjacent \(g\)-primes neutral and assign the other \(g\)-digits \(+1\). Increase the number of neutral \(f\)-primes from \(n/3\) to \(n/3+j\). The change in \(\log s\) has leading coefficient \(3(3-n)+ej=0\) on \(\log Y\), with error \(O(e/m)\). Hence all \(\binom n{n/3+j}\) sums still have \(s^3/N=2+o(1)\). Every \(g\)-term occurs to an exponent divisible by three, and at an active \(g\) the rational core \(d\) is a cube by the mutual sixth-symbol conditions. The fixed terms at the new pivots are cubes there. Thus these words pass the ordinary cubic equations and, because the core word is zero, all genuine ninth-division ramified ideal rows. They violate the quadratic path condition.

They also admit primitive points with those exact sums and the same local \(\delta_{18}(O)\) at every \(p\mid6N\). In the discriminant the term \(4L_0^2\) above acquires the factor \(\prod_{g\ \mathrm{active}}g^3\). At a neutral \(g\) its two neighbors are both active, so its two negative quadratic signs cancel. At all other neutral split primes each active \(g\) is a square by the cross prescriptions. The nonneutral discriminant remains \(-s^2/3\bmod p\). The \(g\)-primes split on \(E_1[54]\) and \(d\) is a local cube there, covering their nonneutral flexes as well. At two and three the extra \(g\)-product is one modulo eight and nine, respectively, so the same local square and formal-group checks apply. These claims concern the ordinary cubic equations, the genuine ideal rows and the local points. The failed quadratic equation is itself a factor-residue test.

One can likewise see where the genuine ideal rows first intervene on the same \(N\). Keep all \(g\)-primes neutral. Give the letter \(+1\) to any \(l=e\lfloor n/(2e)\rfloor\) of the \(n\) matched *core* primes \(p_i\), leaving all other core digits zero. Keep any fixed set of \(n/3+l/e\) neutral \(f\)-primes. The change in \(\log s\) relative to the original layer is \(O(e/m)\), since \(-l+e(l/e)=0\). All \(\binom nl\) distinct sums are in the strict window. The matched \(p_i\) have trivial quadratic and cubic symbols against one another, the other core primes and the multiplier primes, including the two fixed primes by the ray condition. The \(g\)-path is monochromatic. The fixed factors at a matched pivot have trivial quadratic contributions; for the cubic calculation \(2^{3t}3^{3t-1}\) and \(\pm\sqrt{-3}\) have the same cubic residue exponent, since \(2c_i(\sqrt{-3})=c_i(3)\). Thus the quadratic and ordinary cubic systems admit these words. At most \(3^5\) different core words pass the genuine ideal rows. This supplies exponentially many interval sums excluded at this step, in addition to those excluded by the quadratic graph or by the final geometric bound.
