# Effective variation of genuine ninth-order rows on square-free cores

There are infinitely many square-free \(N\), all of whose \(h\) prime factors are \(1\bmod 72\), with
\[
 h\asymp\sqrt{\log N},\qquad
 \dim\ker(\text{genuine ramified ideal rows})\le5,\qquad
 P_N(1)\le20 .
\]
Here the kernel is taken in the ternary word space, and the rows in the bound are among the actual ninth-division ideal-class tests. The global Eisenstein quadratic graph is empty and the ordinary cubic residue matrix is zero. At least \(\binom{h-4}{(h-4)/3}=\exp(\Omega(h))\) different divisors give words passing these two lower tests in the strict positive window \(N<s^3<4N\). The construction proves an upper bound on genuine primitive pairs. It gives no positive lower bound on their number. [Ramified ideal rows and their variation](global.md#near-full-rank-of-the-genuine-higher-rows)

## The small prime factors and the abelian splitting conditions

Write \(k=\mathbf Q(\omega)\), \(B=\mathbf Q(\zeta_9)\), and \(G=\mathrm{Gal}(B/\mathbf Q)=\langle t,c\rangle\), where \(t\) generates \(\mathrm{Gal}(B/k)\) and \(c\) is complex conjugation. Fix \(p_*=577\). It is prime, is \(1\bmod72\) and \(10\bmod27\), and \((-3)^{144}=1\bmod577\). Thus it splits in the fixed quartic field used for the quadratic self-symbol. For small fixed \(c_0>0\) and arbitrarily large \(Y\), take \(m=6j+2\asymp c_0\log Y\), and select \(m+1\) distinct primes \(q_0,\ldots,q_m\) in \([Y,Y(1+m^{-2})]\). Their marked prime generators \(\eta_i\) in \(B\) can be made \(1\bmod 6^6p_*\), with the identical self and cross cubic profiles and the square cross residues of the matching construction. Require also complete splitting in the fixed Kummer fields of the sixth roots of both Eisenstein generators over \(p_*\) and the quartic and cyclotomic fields there. The modulus for the ray generators is imposed on the \(q_i\). In particular \(p_*\) is a cube locally at each \(q_i\), and each \(\eta_i\) is a local cube at the places over \(p_*\). [Matching local residues](global.md#near-full-rank-of-the-genuine-higher-rows)

For clarity, all fixed ray and splitting fields enter a single fixed rational Chebotarev condition. Mark the degree-one prime in \(B\) by a separate quadratic extension with its six independent radicals at a split prime outside those fixed fields, as in the linked construction. The fixed-field prime number theorem supplies \(\gg Y/(m^2\log Y)\) marked rational primes in the displayed interval. One of the nine possible cubic self profiles contains at least a ninth of the pool. The required cross profile has density \(6^{-6}\), and Smith's bilinear discrepancy for arbitrary subsets of this pool is \(O(Y^{2-1/20})\). If both sets have size at least \(Y^{99/100}\), the fraction of possible sources with fewer than \(6^{-6}/2\) times the target size as available neighbors is \(O(Y^{-3/100})\). This holds for every future set, so their union of exceptional fractions is \(o(1)\). Taking \(c_0\) small keeps all pools above \(Y^{99/100}\) after their successive factors \(6^{-6}/2\). The identical profile yields the prescribed reverse symbols by reciprocity. This proves the simultaneous selection for growing \(m\). [Smith, Definition 5.7 and Theorem 5.8](https://arxiv.org/pdf/2207.05674#page=40) · [Thorner and Zaman, fixed-field prime estimate](https://msp.org/ant/2019/13-5/ant-v13-n5-p02-s.pdf#page=2)

Put
\[
 D=p_*\prod_{i=0}^m q_i,\quad \pi_i=N_{B/k}\eta_i,\quad
 b_i=\frac{\eta_i/c\eta_i}{\eta_0/c\eta_0},\quad
 a_i=N_{B/k}b_i,\quad w_i=e_i-e_0\quad(1\le i\le m).
\]
Then \(\log D\asymp m^2\). Use \(X_v\) for the cubic Kummer character of \(v\) with target \(\mathbf F_3\), and set \(A_i=X_{a_i}\), \(B_i=X_{b_i}\). The \(A_i\) are independent and invariant as constant-target characters under all six conjugations. The norm identity gives \(\sum_{g\in G}B_i^g=2A_i\). The local profile construction places \(a_i,b_i\) in the required genus lift spaces. The choice \(p_*\not\equiv1\bmod27\) removes the ambiguous-unit exception. [Local lifts and commutator formula](global.md#near-full-rank-of-the-genuine-higher-rows)

Let \(E/\mathbf Q\) be the normal compositum over \(B\) of the following fields. Include \(\mathbf Q(\zeta_{72},\sqrt[4]{-3},\zeta_{27})\), the sixth radicals of the chosen Eisenstein generators at all prime factors of \(D\) and their conjugates, and the cubic radicals of all the conjugates of the \(a_i,b_i\). Include also, for every \(s\mid D\) prime, the cyclic cubic subfield of \(\mathbf Q(\zeta_s)\). Complete splitting of a rational prime \(r\) in this last field makes its residue a cube at \(s\), hence a cube in \(\mathbf Q_s^\times\) by Hensel lifting. Splitting in \(\mathbf Q(\zeta_{27})\) makes \(r\) a cube at three. This imposes the local hypotheses for variation without adjoining the entire field \(\mathbf Q(\zeta_D)\). The extension \(E/B\) is abelian of bounded exponent and is unramified outside \(6D\). Its degree is at most \(\exp(O(m))\) since there are \(O(m)\) bounded-degree generating fields. Its Hecke conductor norms over \(B\) are at most \(D^{C_1}\) for an absolute \(C_1\). At primes dividing \(D\) a ramified character is tame and has conductor exponent one. At two and three, every local character of bounded exponent \(e\) is trivial on a fixed deep principal-unit group, since this group consists of \(e\)-th powers by Hensel's lemma.

## A common first character gives a bounded-degree base

Let \(E_0\) be the \(m\times m\) matrix of genuine lift evaluations on the old core \(D\), in the bases \(A_i,b_j\) of the matching calculation. For every \(i,j\) fix a Heisenberg cochain \(f_{ij}\) unramified outside \(3D\) with
\[
 f_{ij}(uv)=f_{ij}(u)+f_{ij}(v)+ A_i(u)B_j(v).
\]
The cup-product and ramification arguments establishing existence, including the case of overlapping supports, are given in the linked proof. At a completely split rational prime \(r\) of \(E\), write \(T(r)_{ij}\) for the sum of its six Frobenius values on \(f_{ij}\). If \(r_1,r_2,r_3\) are distinct such primes and are pairwise sixth-power neutral, then the new genuine evaluation matrix on the \(w_i\) is
\[
       E_N=E_0+T(r_1)+T(r_2)+T(r_3),\qquad N=D r_1r_2r_3.             \tag{1}
\]
Indeed the local reciprocity proof of the variation identity takes \(X_{r_1r_2r_3}=X_{r_1}+X_{r_2}+X_{r_3}\) for the difference character. At the old primes this character is locally zero, at three the same local cube hypotheses hold, and each of the three new uniformizers has valuation one and contributes its own six-place trace. All other local invariants vanish. The resulting true rows restrict to \(-E_N\) on the \(m\) independent directions \(w_i\), up to the transpose convention. [Variation identity (8) and its ramification proof](global.md#near-full-rank-of-the-genuine-higher-rows)

Fix \(0\ne x\in\mathbf F_3^m\). Work with the **entire** row vector \(x^{\mathsf T}T(r)\). Put \(A_x=\sum_i x_iA_i,\ a_x=\prod_i a_i^{x_i}\) with arbitrary integer lifts of the exponents, and \(f_{xj}=\sum_i x_if_{ij}\). Each \((A_x,B_j,f_{xj})\) is a representation into the Heisenberg group of order 27. Form \(L_x\) by adjoining to \(E\) the normal closures over \(\mathbf Q\) of all these fields. The field \(K_x=B(\sqrt[3]{a_x})\) is Galois over \(\mathbf Q\), lies in \(E\), and has absolute degree at most 18. Indeed the kernel of \(A_x\) is invariant under \(G\). Write
\[
 H_x=\mathrm{Gal}(L_x/K_x),\qquad J_x=\mathrm{Gal}(L_x/E).
\]
The group \(H_x\) is abelian with uniformly bounded exponent. On \(G_{K_x}\) the first coordinate of every one of the six conjugates of every Heisenberg representation vanishes. The subgroup \(\{(0,b,f)\}\) is additive, even when the second character is nonzero. The remaining factor \(E/K_x\) is abelian of bounded exponent. Restricting to all of these generating fields embeds \(H_x\) into a product of the indicated abelian groups. The normal subgroup \(J_x\) embeds into a product of the central cubic groups, since \(E\) contains both abelian Kummer coordinates. In particular \(J_x\) has exponent three.

There is an absolute \(C_2\) with
\[
 D_{K_x}\,\max_{\chi\in\widehat H_x}N_{K_x/\mathbf Q}\mathfrak f_\chi
            [K_x:\mathbf Q]^{[K_x:\mathbf Q]}\le D^{C_2}.             \tag{2}
\]
The fixed exponent and the bounded local degrees of \(K_x\) give a uniform conductor exponent at all places over two and three by the same principal-unit argument. At the other ramified places the exponent is at most one. The product of the norms of the primes of \(K_x\) above \(D\) is at most \(D^{18}\). For the discriminant of \(K_x\) use its cubic extension of the fixed \(B\), with the identical bounded wild conductor and square-free tame support, and the conductor-discriminant formula. These arguments control the maximum conductor on the abelian subgroup without any dependence on the degree of \(L_x\).

The row-vector trace defines a conjugacy-invariant additive homomorphism \(\tau_x:J_x\longrightarrow\mathbf F_3^m\). Its image contains \(x^\perp\) for the standard dot product. In fact a commutator of two elements over \(B\) fixes \(E\). Its trace in component \(j\) equals \(2((x\cdot u)v_j-(x\cdot v)u_j)\), where \(u,v\) are their respective vectors of \(A_i\)-values. These vectors are arbitrary, by Kummer independence and Galois restriction. Taking \(x\cdot u=1\) and any \(v\in x^\perp\) produces \(2v\). Thus in \(J_x\) the proportion mapping to any particular target is at most \(3^{1-m}\). [Commutator calculation](global.md#near-full-rank-of-the-genuine-higher-rows)

## A conditional count of primes in fixed relative intervals

Fix \(\delta=1/100\). Write \(X=D^{C_3}\), where \(C_3\) is an absolute constant chosen sufficiently large below. Consider an interval \(I=[tX,(1+\delta)tX]\), where \(t\) is either 1 or \(\sqrt{2p_*}\). Let \(\mathcal R_I\) consist of its rational primes splitting completely in \(E\). For any fixed \(\eta>0\), choosing \(C_3\) large in terms of \(\eta\) gives, uniformly for \(0\ne x\) and \(v\in\mathbf F_3^m\),
\[
 \#\{r\in\mathcal R_I:x^{\mathsf T}T(r)=v\}
          \le (1+\eta)3^{1-m}|\mathcal R_I|.                         \tag{3}
\]

To prove this apply Thorner–Zaman's Theorem 1.4 to \(L_x/\mathbf Q\), using the **same abelian subgroup \(H_x\)** for each rational conjugacy class \(C\subset J_x\). Its relative asymptotic has main term
\[
 \frac{|C|}{[L_x:\mathbf Q]}F(T),\qquad
 F(T)=\operatorname {Li}(T)-\operatorname {Li}(T^\beta)
\]
if an exceptional zero \(\beta\) occurs, and \(F(T)=\operatorname {Li}(T)\) otherwise. The exceptional coefficient is the same for every such \(C\). The possible real Hecke character of \(H_x\) has order at most two and restricts trivially to \(J_x\), an elementary cubic group. No zero-free assumption or comparison of exceptional zeros for different \(x\) enters the calculation. By (2) the relative error on the two endpoints is
\[
 O\!\left(\exp(-c\log X/\log D)+\exp(-c\sqrt{\log X})\right)
\]
with absolute constants. For either choice of \(F\), its increment on \(I\) is \(\gg_\delta F((1+\delta)tX)\), uniformly in a possible \(\beta\). Indeed the derivative in the exceptional case is \((1-z^{\beta-1})/\log z\). Its numerator increases with \(z\), so the integral below \(tX\) is \(O(tX(1-(tX)^{\beta-1})/\log(tX))\), and the interval increment is \(\gg_\delta\) that expression. The harmless lower integration constant for \(\operatorname{Li}(T)-\operatorname{Li}(T^\beta)\) can equivalently be avoided by writing it as \(\int_{T^\beta}^{T}du/\log u\), giving the same upper bound for \(T\) large and \(\beta\ge1/2\). In the ordinary case use \(F'(z)=1/\log z\). Hence \(C_3\) makes the relative error in every interval count as small as required. Sum over the classes in a fiber of \(\tau_x\) and then over all classes in \(J_x\). The ratio is at most \((1+\eta)|\tau_x^{-1}(v)|/|J_x|\), proving (3). [Thorner and Zaman, Theorem 1.4 and equation (1-11)](https://msp.org/ant/2019/13-5/ant-v13-n5-p02-s.pdf#page=5)

We also need an absolute lower bound for the sizes of the three prime pools. The same theorem with \(L=E,\ H=\mathrm{Gal}(E/B)\), combined with the effective exceptional-zero bound in its Theorem 3.3, gives
\[
                  |\mathcal R_I|\gg X D^{-C_4}/\log X                \tag{4}
\]
for an absolute \(C_4\). Indeed the fixed-base conductor parameter is at most \(D^{O(1)}\), the degree of \(E\) is at most \(D^{O(1)}\), and the possible loss \(1-(tX)^{\beta-1}\) is \(\gg D^{-O(1)}\) from that zero bound. Enlarge the fixed \(C_3\) so that, for example, \(|\mathcal R_I|\ge X^{.99}\) for all sufficiently large \(D\). [Thorner and Zaman, Theorem 3.3](https://msp.org/ant/2019/13-5/ant-v13-n5-p02-s.pdf#page=15)

## Three mutually neutral final primes

Take \(\mathcal R_1\) from the interval with \(t=\sqrt{2p_*}\), and \(\mathcal R_2=\mathcal R_3\) from the interval with \(t=1\). Let \(V=\prod_i|\mathcal R_i|\). On two distinct primes \(r,s\) let \(W(r,s)\) indicate that both Eisenstein generators over \(r\) are sixth powers at a prime over \(s\); put \(W(r,r)=0\). The condition is unchanged by the choice of conjugate primes, by generator units on primes \(1\bmod72\), and by the exchange of the two rational primes by quadratic and cubic reciprocity. For \(S,T\) arbitrary subsets of the fixed-splitting primes up to \(O(X)\) one has
\[
 \left|\sum_{r\in S,\,s\in T}\bigl(W(r,s)-\rho\bigr)\right|
                  \ll X^{2-1/8},\qquad \rho=1/36.                    \tag{5}
\]
For the identity sixth-power color there is no orientation marker. The two Kummer coordinates above the source prime give group \((C_6)^2\). Its two inertia groups generate the whole group, proving the required zero mean on the fixed-field cosets after subtracting \(1/36\) on elements fixing \(k\). Smith's theorem applies over \(k/\mathbf Q\); the growing field \(E\) merely selects subsets. The diagonal costs \(O(X)\). [Smith, Theorem 5.8](https://arxiv.org/pdf/2207.05674#page=40) · [Tempering and identity-color estimates](residues.md#which-quadratic-graphs-and-cubic-matrices-occur-on-actual-primes)

For complex functions \(u_i\) supported on the three pools with \(|u_i|\le1\), telescoping the three edge factors gives
\[
 \sum_{r_1,r_2,r_3}\prod_i u_i(r_i)\prod_{i<j}W(r_i,r_j)
 =\rho^3\sum_{r_1,r_2,r_3}\prod_i u_i(r_i)+O(X^{3-1/8}).             \tag{6}
\]
For each difference fix the third vertex. Its two incident edge factors are then bounded functions of the two remaining vertices separately. Weighted (5) follows by decomposing the real and imaginary parts into positive and negative parts, and integrating the indicators of their level sets. Sum over the fixed vertex. This gives the same absolute error for every choice of the three weights.

Let \(Z(r_1,r_2,r_3)\) be the number of vectors in the left kernel of the formal matrix \(E_0+\sum_iT(r_i)\), defined on the whole product of pools. For a fixed nonzero \(x\), fixing the first two primes and applying (3) to the last bounds its unconditioned success probability by \((1+\eta)3^{1-m}\). Hence the unconditioned mean of \(Z\) is at most \(1+3(1+\eta)\). To insert the three edges write each row condition as
\[
 \mathbf1_{x^{\mathsf T}(E_0+\sum T(r_i))=0}
 =3^{-m}\sum_{y\in\mathbf F_3^m}
       e_3(x^{\mathsf T} E_0y)\prod_i e_3(x^{\mathsf T} T(r_i)y),
 \qquad e_3(t)=\exp(2\pi i t/3).
\]
Applying (6) costs \(O(X^{3-1/8})\) per \(x\), because the normalization cancels the number of \(y\)'s. The total weighted numerator differs from \(\rho^3\sum Z\) by \(O(3^mX^{3-1/8})=o(V)\). Indeed \(V\ge X^{2.97}\) by (4), while \(3^m=X^{o(1)}\). The number of accepted distinct triples is \(\rho^3V+o(V)\) by (6) with unit weights. Fix \(\eta=1/10\) in (3) and choose \(C_3\) sufficiently large for this fixed error. The conditional mean of \(Z\) is then at most \(4.3+o(1)\).

For each accepted triple the actual matrix \(E_N\) is alternating. In the notation of the lift pairing \(Q\), take \(U\beta_i=X_{b_i}\) on the final field. The operator \(T=1+t+t^2\) is self-adjoint and commutes with the skew-adjoint \(U\). The norm identity \(T X_{b_i}=X_{a_i}\) gives \(E_{N,ij}=Q(T\beta_i,U\beta_j)=-Q(T\beta_j,U\beta_i)\). The diagonal vanishes in characteristic three. An alternating matrix has even rank, and \(m=6j+2\) is even, so a singular \(E_N\) contributes at least nine vectors to the kernel. Thus the conditional proportion of nonsingular matrices is at least \(1-(3.3+o(1))/8>1/2\). Choose one such triple. [Self-adjoint norm and alternating evaluation pairing](global.md#near-full-rank-of-the-genuine-higher-rows)

## Kernel dimension and the divisor window

There are \(h=m+5\) prime factors of \(N\). The true rows have rank \(m\) on the span of the \(m\) independent directions \(w_i\), so their full kernel has dimension at most five. The zero word requires \(s=N\), outside the positive interval. Each remaining word and its negative have the same neutral support, and \(s\) determines at most one unordered pair via \(ab=(s^3-N)/(3s)\). Counting projective directions therefore gives \(P_N(1)\le(3^5-1)/2=121\).

The positive pairs give a cap in \(\mathrm{PG}(4,3)\). Indeed, three collinear directions would admit orientations for which their three words add to zero. Their slope roots \(-a_i/b_i\) would multiply to one modulo each prime dividing \(N\). Since \(N\) is square-free, \(N\) would divide \(\prod_i a_i+\prod_i b_i\). This integer is positive and is strictly less than \(\prod_i(a_i^3+b_i^3)^{1/3}=N\) by Hölder's inequality. Equality would require all three positive coordinate pairs to be proportional and hence identical. The largest cap in \(\mathrm{PG}(4,3)\) has 20 points, giving \(P_N(1)\le20\). [Primitive slope roots](../../notes/crt-lifts.md) · [Bartoli, Marcugini and Pambianco, classification of caps in \(\mathrm{PG}(4,3)\), Table 1](https://arxiv.org/pdf/1203.0986#page=3)

The pairwise construction makes every quadratic edge trivial, including all conjugate self-edges by the fixed quartic splitting. All ordinary cubic entries and the unit right side vanish as well. For every \(k_0=(m+1)/3\)-element subset \(S\subseteq\{0,\ldots,m\}\) choose exactly the neutral primes \(r_1\) and \(q_i\) for \(i\in S\). The other letters may be assigned either nonzero sign. Their distinct neutral divisors have
\[
  \frac{s^3}{N}=
  \frac{r_1^2}{p_*r_2r_3}
  \frac{\prod_{i\in S}q_i^3}{\prod_{i=0}^m q_i}
  \in
  \left[\frac{2(1+o(1))}{(1+\delta)^2},\
        2(1+\delta)^2(1+o(1))\right]\subset(1,4).
\]
The second factor is \(1+O(1/m)\) because \(3k_0=m+1\). Finally \(\log N=(1+3C_3)\log D+O(1)\asymp m^2\). This proves the stated quantitative separation for \(q=1\). The three final primes carry most of the logarithmic weight, so the existing projection onto these few primes already bounds the count on this particular family. The independent conclusion here is the rank bound on the genuine higher rows. No uniform rank or representation bound on arbitrary occupied inputs follows.
