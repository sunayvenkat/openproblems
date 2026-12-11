# Two Kummer quotients on a composite Fermat cover

## Does the primitive factor see both original groups?

### Takeaway

Yes. For every prime \(p\ge5\) a single mark on the primitive factor of \(\operatorname{Jac}(X^{3p}=1+3Y^2)\) simultaneously tests ordinary division by \(p\) on the rational Fermat elliptic curve and ordinary division by \(3\) on the prime-degree Jacobian. The equivalences hold for all integral linear combinations and arbitrary common divisors.

### Cited Findings

- Pullback and norm on Jacobians are dual with respect to the canonical polarizations. Connected cyclic étale covers obtained from torsion line bundles give the criterion used below to prove injectivity. [Milne, *Jacobian Varieties*, §§6 and 9](https://www.jmilne.org/math/xnotes/JVs.pdf)
- The original rational Fermat point is \(T_s^-=(12n/s,36n(a-b)/s)\) on \(E_n^-:v^2=u^3-432n^2\), and the prime-degree mark is \(R_s=[((4n/s^3)^{1/p},(a-b)/s)-\infty]\) on \(J_p\). The original report proves their nontorsion for \(a>b>0\) and the rank obstruction from varying cube classes. [Previous report, Theorems 1, 3 and 4](<../../reports/Divisor constraints for cube sums.md>)

### Inferences

Let \(C_e\) be the smooth projective curve \(x^e=1+3y^2\), \(J_e=\operatorname{Jac}(C_e)\), and \(E=C_3\), with identity at the unique infinity. Write \(J=J_{3p}\). The maps \(f:C_{3p}\to E,\ (x,y)\mapsto(x^p,y)\) and \(h:C_{3p}\to C_p,\ (x,y)\mapsto(x^3,y)\) have deck generators \(\sigma_p:x\mapsto\zeta_p x\) and \(\sigma_3:x\mapsto\omega x\), respectively, where \(\omega=\zeta_3\). Let \(P_p=\ker f_*, P_3=\ker h_*, A=P_p\cap P_3,\ \pi_p=1-\sigma_p,\ \pi_3=1-\sigma_3\). Both prime-degree covers ramify totally over the points with first coordinate zero. Their pullbacks are injective: a nonzero element in the pullback kernel would be torsion of order the prime degree, and its connected étale cyclic cover would factor the original cover, impossible by ramification. Duality gives connectedness of both norm kernels.

The two norms \(N_p=f^*f_*, N_3=h^*h_*\) commute and \(N_pN_3=0\), since the full cyclic quotient is the \(y\)-line. Injectivity of the pullbacks and surjectivity of the norms now give \(f_*h^*=h_*f^*=0\). The intersection \(A\) is connected. For \(x\in A\), \(px=(p-N_p)x\) lies in the connected image \((p-N_p)P_3\subseteq A\), and \(3x\) lies in \((3-N_3)P_p\subseteq A\). Bézout concludes. The joint norm \(J\to E\times J_p\) is surjective since its composition with the two pullbacks is \(([p],[3])\).

The genus of \(C_e\) is \((e-1)/2\). The holomorphic differentials \(x^{l-1}dx/y\), \(1\le l\le(3p-1)/2\), and their conjugates show that \(H^1(A,\mathbb Q)\) contains precisely the primitive \(3p\)-th cyclotomic characters, each once. Thus \(A\) has dimension \(p-1\) and \(\mathcal O=\mathbb Z[\zeta_{3p}]\) acts on it. The degrees of \(\pi_p,\pi_3\) on \(A\) are \(p^2,3^{p-1}\), respectively, by taking cyclotomic norms. The geometric kernels contain \(f^*E[p]\) and \(h^*J_p[3]\), respectively, by the vanishing cross norms and the deck actions. The degrees give equality.

Put \(z=\sqrt[3]{4n}\), \(L_p=\mathbb Q(\zeta_p,q^{1/p}:q\mid2n)\), and \(K=L_p(\omega,z)\), using positive radicals at the real place. If \(\gamma_s=4n/s^3,\ y_s=(a-b)/s\), the point \(Q_s=(\gamma_s^{1/(3p)},y_s)\) lies in \(C_{3p}(K)\): both \(\gamma_s^{1/3}=z/s\) and \(\gamma_s^{1/p}\) lie in \(K\), and \(\gcd(3,p)=1\). Set
\[
 S_s=[Q_s-\infty],\qquad W_s=(1-\sigma_p)(1-\sigma_3)S_s\in A(K),\qquad T_s=f_*S_s .
\]
For any integer coefficients \(c_s\) the claimed tests are
\[
 \sum c_sW_s\in\pi_p A(K)\iff\sum c_sT_s^-\in pE_n^-(\mathbb Q),\qquad
 \sum c_sW_s\in\pi_3 A(K)\iff\sum c_sR_s\in3J_p(L_p).                    \tag{1}
\]
To see the first test over \(K\), write \(S=\sum c_s S_s\) and \(S'=(1-\sigma_3)S\in P_3\). Choose \(V\) over \(\overline{\mathbb Q}\) with \(pV=f_*S'\). Then \(S'-f^*V\in A\) and \(\pi_p(S'-f^*V)=\pi_pS'\). Thus the Kummer cocycle for the high point is the negative pullback of that for \(f_*S'=(1-\omega')\sum c_sT_s\), where \(\omega'\) is the order-three automorphism induced on \(E\). Its difference from the identity has degree three and hence acts invertibly modulo \(p\). Interchanging \(f,p\) with \(h,3\) gives the second test over \(K\), since \(1-\zeta_p'\) has degree \(p\) on \(J_p\) and acts invertibly modulo three. These equalities are assertions of ordinary divisibility by \(p,3\) on the two lower varieties.

### Gaps

A first isogeny division on \(A\) has degree \(p^2\), whereas ordinary multiplication by \(p\) has degree \(p^{2(p-1)}\) there. Equation (1) determines the first isogeny layer. Further layers require additional information.

## Do these tests descend, and when are the marks independent?

### Takeaway

The radical extension gains neither a \(p\)-torsion point on \(E\) nor a three-torsion point on \(J_p\). All off-diagonal primitive marks are individually \(\pi_p\)-indivisible when \(p>C\sqrt{\log(2n)}\). At separating primes \(p\asymp\log n/\log\log n\) their span has rank exactly \(2(p-1)M_*\), where \(M_*\) counts positive unordered off-diagonal representations.

### Cited Findings

- At a good auxiliary prime, the elliptic Frobenius characteristic polynomial is \(X^2-a_\ell X+\ell\), and Frobenius is a similitude of the Weil pairing with multiplier \(\ell\). [Silverman, *The Arithmetic of Elliptic Curves*, Chapters III and V](https://www.math.ens.psl.eu/~obenoist/refs/Silverman.pdf), [Milne, *Abelian Varieties*, Weil pairings and good reduction](https://www.jmilne.org/math/CourseNotes/AV.pdf)
- The coordinate-sum separation theorem excludes rational \(p\)-th-power ratios at every \(p>(1/3+\epsilon)\log(2n)/\log\log(2n)\) for sufficiently large \(n\). [Previous report, Theorem 2](<../../reports/Divisor constraints for cube sums.md>)

### Inferences

The extension \(K/\mathbb Q\) is Galois, and \(K/\mathbb Q(\zeta_{3p})\) has odd degree dividing \(3p^{\omega(2n)}\). In coordinates \((u,v)=(3x,9y)\), \(E\) is \(v^2=u^3-27\). Choose a good prime \(\ell\equiv2\bmod3,\ \ell\equiv1\bmod p\) away from \(6np\) by Dirichlet. Cubing permutes residues, so \(a_\ell=0\). On \(E[p]\) its Frobenius square acts as \(-\ell=-1\) and fixes \(\mathbb Q(\zeta_{3p})\). Raising this element to the odd degree above fixes \(K\) and still acts as \(-1\). Hence \(E[p](K)=0\).

For \(J_p[3]\) choose a good \(\ell\equiv-1\bmod p,\ \ell\equiv1\bmod3\) away from \(6np\). The order-\(p\) rotation has characteristic polynomial \(\Phi_p\), so after extending \(\mathbb F_3\) its eigenspaces for the nontrivial \(p\)-th roots are lines. The pairing is perfect between each pair of inverse eigenlines and Frobenius exchanges them. In a paired basis its matrix has zeros on the diagonal and determinant \(\ell\) by the Weil pairing. Its square is therefore \(-\ell=-1\) on every pair. As before an odd power of this Frobenius square fixes \(K\). Thus \(J_p[3](K)=0\), and the same holds for the two corresponding isogeny kernels on \(A\).

The isomorphism from the fixed \(E\) to \(E_n^-\) over \(\mathbb Q(z)\) sends \((u,v)\mapsto(z^2u,z^3v)\) and sends \(T_s\) exactly to \(T_s^-\). Every \(p\)-division in \(K\) of a rational point on the twist is unique and hence rational by Galois invariance. A three-division in \(K\) of a point of \(J_p(L_p)\) is likewise unique and lies in \(L_p\). This proves (1) over the claimed original fields.

The canonical height on the fixed \(E\) satisfies \(\widehat h=\tfrac12 h(u)+O_E(1)\). Here \(u=3z/s\) and \(3h(u)=h(108n/s^3)\le\log(108n)\). Northcott gives an absolute positive lower bound for nontorsion heights over all fields of degree at most three. Every off-diagonal \(T_s^-\) is nontorsion by the earlier report. Its rational \(p\)-division would map back to \(\mathbb Q(z)\); consequently it is indivisible for \(p>C\sqrt{\log(2n)}\). By (1), so is \(W_s\) under \(\pi_p\). Such \(W_s\) are nontorsion since \(\pi_p\) has zero kernel on the finite \(K\)-rational torsion subgroup.

Take \(F'=\mathbb Q(\zeta_{3p},z)\), a field of degree prime to \(p\). On \(W_s\), \(\operatorname{Gal}(K/F')\) acts by the \(p\)-th-root character of \(\gamma_s\), up to the same automorphism of \(\mu_p\) for every \(s\). Indeed \((\gamma_s^{1/(3p)})^3=\gamma_s^{1/p}\), with cubing invertible on \(\mu_p\). The norm to \(\mathbb Q\) shows \(\mathbb Q^\times/\mathbb Q^{\times p}\to F'^\times/F'^{\times p}\) injective. Different \(p\)-classes of \(s\) therefore give distinct characters, making their nontorsion marks independent over \(\mathbb Q(\zeta_{3p})\). This proves the rank claim.

The rational cube class can be retained in the field of definition. Let \(F_0=\mathbb Q(\zeta_{3p})\), \(K_b=L_p(\omega)\) and suppose \(4n\) is not a cube. A positive rational \(\gamma\) has a cube root in \(K\) precisely when \([\gamma]\) belongs to the three-element subgroup generated by \([4n]\) in \(\mathbb Q^\times/\mathbb Q^{\times3}\). Indeed \(K/F_0(z)\) has \(p\)-power degree, so a degree-three radical with \(\mu_3\) present must already lie in \(F_0(z)\). Since the generator sends \(z\) to \(\omega z\), its three one-dimensional eigenspaces in \(F_0(z)\) are \(F_0,F_0z,F_0z^2\). Finally \(F_0\) contains no irrational positive real cube root of a rational: an abelian field’s real subfield is totally real, and the cube has only one real root. Applied to \(\gamma/(4n)^j\) this proves the assertion.

On \(\operatorname{Gal}(K/K_b)\) the actual \(W_s\) all transform under the same nontrivial order-three character, since the abscissas of their underlying points satisfy \(x(Q_s)^p=z/s\). The inverse cube class transforms under its inverse. Equivalently work on the rational twist
\[
                4nX^{3p}=1+3Y^2,\qquad X=s^{-1/p},\quad Y=y_s .
\]
Rescaling \(X\) by \((4n)^{1/(3p)}\in K\) identifies the primitive Jacobian of this twist over \(K_b\) with the designated cubic eigenspace of \(A(K)\) (using Galois descent, with the sign of the eigencharacter fixed by this explicit rescaling). The \(p\)-quotient now has the rational point \(X^p=1/s\) on \(4nU^3=1+3Y^2\). Since the earlier ambient counterexample has pairwise distinct rational cube classes, at most one of its marks has the designated class. A primitive mark from a cube root outside \(K\) cannot give an unintended nonzero \(K\)-point either: its nontrivial cubic deck group fixes a descended point only in \(A[\pi_3](K)=0\). [Earlier explicit counterexample](<../../reports/Divisor constraints for cube sums.md>)

### Gaps

In the unrestricted problem the fields and the new factor grow with \(p,n\). High rank alone gives no contradiction. No upper bound for the rank of this designated cubic eigenspace at the needed scale follows from the torsion classifications or descent identities.

## How deep is the saturation of the actual subgroup?

### Takeaway

For a separated list of \(M\) individually \(\pi_p\)-indivisible marks, put \(\Gamma=\bigoplus_s\mathcal O W_s\) and \(k=\dim_{\mathbb F_p}\langle[T_s^-]\rangle\) in \(E_n^-(\mathbb Q)/p\). Then
\[
 [\{x\in A(K):\pi_p x\in\Gamma\}:\Gamma]=p^{2(M-k)}.                         \tag{2}
\]
If \(m_3\) counts the \(s\) with \(R_s\in3J_p(L_p)\), the analogous \(\pi_3\) index equals \(3^{(p-1)m_3}\). The indices multiply for \(\pi_p\pi_3\).

### Cited Findings

- Paired three-isogenies on the rational Fermat elliptic curve bound its rank by \(O(1+\omega(d_0))\), where \(n=d_0t^3\) with \(d_0\) cube-free. [Cohen–Pazuki, Proposition 2.2](https://arxiv.org/pdf/0903.4963#page=5), [preceding descent proof](<../../reports/Divisor constraints for cube sums.md>)
- The canonical-height lattice has ordinary Euclidean balls and the above degree-three height gap. [Silverman, Chapter VIII.9](https://www.math.ens.psl.eu/~obenoist/refs/Silverman.pdf)

### Inferences

In (1) one can keep coefficients in \(\mathcal O\). In the \(p\)-test the coefficient action on \(E[p]\) sets \(\sigma_p=1\) and \(\sigma_3=\omega'\). In the three-test it sets \(\sigma_3=1\) and sends \(\sigma_p\) to a primitive \(p\)-rotation. The prefactors \(1-\omega'\), respectively \(1-\zeta_p'\), are invertible in the corresponding residual rings.

For (2), the domain \(\Gamma/\pi_p\Gamma\) has size \(p^{2M}\), since \(\mathcal O/\pi_p\mathcal O\simeq\mathbb Z[\omega]/p\). The images of the marked classes and their \(\omega'\)-multiples in \(E(K)/p\) span an \(\mathbb F_p\)-space of dimension exactly \(2k\). Indeed a relation \(\sum_s(a_s+\omega'b_s)T_s=0\bmod p\) and its complex conjugate show \((\omega'-\bar\omega')\sum b_s T_s=0\bmod p\). The difference has norm three and is a unit modulo every \(p\ge5\), including the split case. The \(T_s\) are real. Each of the two rational-coefficient sums therefore vanishes modulo \(p\), and its \(p\)-division descends to \(\mathbb Q\) on the twist as proved above. This gives image size \(p^{2k}\). The kernel of \(\Gamma/\pi_p\Gamma\to A(K)/\pi_p A(K)\) is isomorphic to the quotient in (2) because \(A[\pi_p](K)=0\).

For the three-test the residual ring is \(D=\mathbb Z[\zeta_p]/3\), a product of finite fields. Distinct \(p\)-characters separate the nonzero \(D[R_s]\) in \(J_p(K)/3\): the character projectors have invertible group order and all nontrivial differences of \(p\)-th roots are units modulo three. For a single \(s\) its annihilator in \(D\) is stable under the full cyclotomic Galois group since every absolute conjugate of \(R_s\) is a rotation. That Galois group permutes the finite-field factors transitively. The annihilator is therefore zero whenever \([R_s]\ne0\), giving \(3^{p-1}\) image elements for each nonzero mark. The same kernel computation proves the second index. Bézout for the coprime ideals \((\pi_p),(\pi_3)\) gives the product assertion.

Write \(r_*\) for the rational rank of the group generated by the \(T_s^-\), and \(I\) for its index in its saturation in the rational free Mordell–Weil group. For \(H=\log(2n)\), its canonical-height lattice has minimum bounded below absolutely after mapping to the fixed degree-three curve. Hadamard’s inequality gives a sublattice of covolume at most \((C\sqrt H)^{r_*}\) using independent marks. Disjoint balls of fixed radius give saturation covolume at least \((c/\sqrt{r_*})^{r_*}\). Thus \(\log I\ll r_*\log(2+r_*H)\ll H\), by the three-descent rank bound and \(\omega(d_0)\ll H/\log H\). A fixed sufficiently large interval \([c_0H,2c_0H]\) contains a separating prime \(p\nmid I\) by the prime number theorem, hence \(k=r_*\). Already some separating \(p\asymp H/\log H\) satisfies \(k\ge r_*-O(\log H)\) by \(\sum_p(r_*-k_p)\log p\le\log I\) from the invariant factors. Here \(k_p\) is the marked dimension at \(p\ge5\), for which rational \(p\)-torsion vanishes. [Prime number theorem](https://kskedlaya.org/ant/chap-primes-in-ap.html)

A nontrivial example is \(p=5,\ n=35\cdot18162^3\), with pairs \((54486,36324)\) and \((59347,8693)\). On \(E_{35}^-\) their points are \(T=(84,252)\) and \(3T=(1009/9,25327/27)\). Modulo 29 this curve has 30 points, \(T=(26,20)\), and the addition law gives \(6T=(27,19)\ne0\). Hence \(T\) and \(3T\) are both indivisible by five. The sums have ratio \(90810/68040=1009/756\), and hence different fifth-power classes. Their two primitive marks span an absolute-rank-16 module, their first \(\pi_5\)-saturation has index **25**, and \(2W_1+W_2\) is a nonzero actual \(\pi_5\)-multiple paired with the nonzero rational multiple \(5T\). [Exact rational multiples in the previous example](<../../reports/Divisibility among cube representations.md>)

A first primitive division shrinks the canonical height by the exact factor \((p-1)/(2p)\) on a rational signed sum \(W\) of distinct characters. Let \(V_s=(1-N_p/p)(1-N_3/3)S_s\) in the rational Mordell–Weil group. Its Galois conjugates are rotations since both projectors are rational. Within its \(\sigma_p\)-orbit the off-diagonal height pairings all equal \(-\widehat h(V_s)/(p-1)\), by cyclotomic Galois symmetry and \(\sum_{a=0}^{p-1}\sigma_p^a=0\) on \(A\). Distinct character spaces are orthogonal by averaging the height pairing over \(\operatorname{Gal}(K/F')\). Now \(W_s=\pi_p\pi_3 V_s\), and \(\pi_3\bar\pi_3=3\). Therefore \(\widehat h(\pi_p V_s)/\widehat h(V_s)=2p/(p-1)\). The regular-simplex calculation \(\pi_p^{-1}=-\sum_{a=0}^{p-1}a\sigma_p^a/p\) gives \(\widehat h(\pi_p^{-1} V_s)/\widehat h(V_s)=(p+1)/12\). Together these identities yield
\[
 \frac{\widehat h(\pi_p^{-1}W)}{\widehat h(W)}=\frac{p-1}{2p},
 \qquad
 \frac{\widehat h(\pi_p^{-2}W)}{\widehat h(W)}=\frac{p^2-1}{24p}.
\]
The identities hold in \(A(K)\otimes\mathbb Q\). Equation (1) decides when the first division is actual. The second displayed factor exceeds one for \(p\ge29\). [Earlier regular-simplex height calculation](<../../reports/Divisor constraints for cube sums.md>)

For each fixed coefficient vector \(c\), if \(p>C\sqrt H\sum|c_s|\), the first test in (1) holds exactly when \(\sum c_s T_s^-=0\) for \(n\) neither a cube nor twice a cube. The triangle inequality in the canonical-height norm and the absolute degree-three minimum exclude every nonzero \(p\)-multiple in that range; the rational twist has trivial torsion on these inputs. In particular, a single genuine rational elliptic relation can supply first-layer primitive divisibility at every prime.

**Finite differences bound every deeper layer.** Put \(\pi=\pi_p,\ \mathcal R=\mathcal O/\pi\simeq\mathbb Z[\omega]/p\), and write \(v_s=[T_s^-]\) in the \(\mathbb F_p\)-span \(V\) of the marked rational classes. At each \(q\mid2n\), choose \(g_q\in\operatorname{Gal}(K/F')\) sending \(q^{1/p}\) to \(\zeta_pq^{1/p}\) and fixing the other prime radicals. The independent rational prime classes stay independent over the prime-to-\(p\) extension \(F'\), so Kummer theory gives these elements. Their actions on \(W_s\) have exponent
\[
 a_{s,q}=3^{-1}v_q(4n)-v_q(s)\pmod p.
\]
For \(c_s\in\mathcal O\) and \(D=\sum c_sW_s\in\pi^j A(K)\), apply \(t<j\) operators \(g_{q_i}-1\), allowing repetitions. On each mark divide their product by \(\pi^t\). Each factor \((\zeta_p^a-1)/\pi\equiv-a\bmod\pi\), and cancellation is valid because \(A[\pi](K)=0\). The resulting point is still a \(\pi\)-multiple. The rational first test now shows that for every polynomial of total degree \(<j\),
\[
       \sum_s \bar c_s F(a_s)\,v_s=0
       \quad\text{in }V\otimes_{\mathbb F_p}\mathcal R.                       \tag{3}
\]
For ordinary integer coefficients this is just a relation in \(V\). The scalar extension in (3) is faithful also for split \(p\), by the complex-conjugation argument proving (2).

For the separated individually indivisible marks, define \(\Gamma_j=\{x\in A(K):\pi^j x\in\Gamma\}\), with \(\Gamma_0=\Gamma\). Let \(r_j\) be the \(\mathbb F_p\)-rank of the columns \(v_s\otimes(a_s^\alpha)_{|\alpha|<j}\). Mapping \(x\mapsto\pi^j x\bmod\pi\Gamma\) sends \(\Gamma_j/\Gamma_{j-1}\) injectively into the kernel of this matrix over \(\mathcal R\). Thus
\[
            [\Gamma_j:\Gamma_{j-1}]\le p^{2(M-r_j)},\qquad r_1=k.             \tag{4}
\]
The first inequality is equality for \(j=1\). If the \(v_s\otimes(1,a_s)\) are independent, then \(\Gamma_2=\Gamma_1\). Successive cancellation gives \(\Gamma_j=\Gamma_1\) for all \(j\ge1\). Affine independence of the \(a_s\) suffices when every \(v_s\ne0\), because affine functions selecting one point at a time force each residual coefficient to vanish. More generally the same conclusion at depth \(j-1\) holds as soon as \(r_j=M\). Distinct labels have polynomial separators of degree at most \(M-1\) by multiplying one affine factor for each competitor.

An explicit bound using the divisor of a mark holds when \(p>\max_q v_q(n)\). The represented \(s\)'s form an antichain of divisors: their ratio in decreasing order is \(<4^{1/3}<2\). Put \(d_s=\min(\Omega(s),\Omega(n/s))\), where \(\Omega\) counts primes with multiplicity. For fixed \(s\) apply the product of
\[
    g_q-\zeta_p^{\,3^{-1}v_q(4n)-e},\qquad q\mid n,\quad 0\le e<v_q(s).
\]
A surviving mark \(t\) has \(s\mid t\) and hence \(t=s\). The value on \(W_s\) is \(\pi^{\Omega(s)}\) times a unit, because each exponent difference is nonzero modulo \(p\) and \((1-\zeta_p^i)/(1-\zeta_p)\) is a cyclotomic unit. Using \(v_q(s)<e\le v_q(n)\) instead leaves only \(t\mid s\), at cost \(\Omega(n/s)\). Each product preserves \(\pi^j A(K)\). Since \(\mathcal R\to A(K)/\pi A(K)\), \(b\mapsto b[W_s]\), is injective, repeated cancellation gives
\[
       c_s\in\pi^{\max(0,j-d_s)}\mathcal O .
\]
Consequently the full \(\pi\)-saturation is contained in \(\bigoplus_s\pi^{-d_s}\mathcal O W_s\) in the rational Mordell–Weil group. This also gives the elementary full-index upper bound \(p^{2\sum_s d_s}\).

**Exact saturation in a fixed cube class.** Fix a positive-rank cube-free twist \(E_d\), \(p=5\), and a nontorsion rational \(P\) with nonzero class modulo five. Take the positive prime multiples \([\ell]P\) with \(\ell\le X,\ \ell\ne5\). There are \(\asymp X/\log X\) of them by equidistribution on the real elliptic circle along primes. For \(f(Q)=4d/(x+y)^3=1+3((x-y)/(x+y))^2\) in affine coordinates, its divisor support on \(E_d\) consists of the three infinity flexes, an order-three subgroup. Outside the bad primes and the fixed primes where \(3P\) reduces to zero, no prime can occur in the supports of \(f([\ell]P)\) and \(f([\ell']P)\) at distinct primes \(\ell,\ell'\). Otherwise both reduced multiples would be in that subgroup, giving the same property for \(P\) by Bézout. Enlarge the fixed prime set, if necessary, to contain the support of one chosen positive multiple \(P_0=[u]P\) with \(5\nmid u\).

Only finitely many of the positive \([\ell]P\) have all valuations outside this fixed set divisible by five. Their norm values would have only finitely many rational fifth-power classes and already have fixed cube class \([4d]\), hence only finitely many fifteenth-power classes. Each class gives rational points on a fixed genus-seven curve \(bU^{15}=1+3Y^2\), finite by Faltings. The coordinate \(Y\) recovers the positive rational Fermat pair, so only finitely many indices occur. Each remaining prime multiple thus has its own valuation nonzero modulo five and absent at the other chosen marks and at \(P_0\). The exponent vectors at these \(h\asymp X/\log X\) multiples together with \(P_0\) form an affine simplex after clearing denominators. All low classes are nonzero multiples of \([P]\), so \(M=h+1,\ k=1,\ r_2=M\). The common cube sum \(n=dm^3\) has \(H=\log(2n)\ll_{d,P} X^3/\log X\), since clearing costs at most the sum of the \(O_{d,P}(\ell^2)\) logarithmic denominator heights. The resulting unbounded inputs therefore satisfy
\[
 h\gg_{d,P}\frac{H^{1/3}}{(\log H)^{2/3}},\qquad
       [\Gamma_\infty:\Gamma]=[\Gamma_1:\Gamma]=5^{\,2h}.
\]
Thus arbitrarily many independent actual marks can acquire an arbitrarily large first saturation index while every subsequent index is exactly one, within the very same rational cube class. In the two-mark example above the same criterion proves that **25 is the full \(\pi_5\)-saturation index**. [Fixed-twist construction and divisor calculation](<slice.md>) · [Prime equidistribution](https://www.numdam.org/item/SDPP_1972-1973__14_2_A4_0.pdf#page=2) · [Faltings’s finiteness theorem and its uniform form](https://arxiv.org/pdf/2001.10276#page=1)

### Gaps

Even when \(k\ll M\), the index in (2) spreads over \(2(p-1)M\) rational lattice dimensions. Its geometric mean per dimension is at most \(p^{1/(p-1)}\), tending to one at separating primes. A comparison using this first index alone gives no pointwise upper bound. Conditions at further isogeny depths or a lower bound on the covolume that uses the geometry of these particular integral marks remain necessary for such an argument.
