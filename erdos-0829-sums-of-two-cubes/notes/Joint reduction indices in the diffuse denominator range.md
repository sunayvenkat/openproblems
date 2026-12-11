# Joint reduction indices in the diffuse denominator range

Write \(n=dm^3\) with \(d>0\) cube-free. On \(F_d:u^3+v^3=d\), use the rational infinity flex as origin, the reduced common denominator \(q(P)\), and the height \(h(P)=3\widehat h_{F_d}(P)\). For a chosen family put \(l=\operatorname{lcm}_P q(P)\) and \(H=\log(2dl^3)\). Estimate B asks for an absolute power of \(H\) bounding the number of distinct denominators. The unrestricted estimate remains open.

## The two counts at denominator one

Let \(P_d(q)\) count unordered coprime positive pairs with cube sum \(dq^3\). In the full unordered representation fiber at \(n\), let \(k\) count pairs and \(k_0=P_d(1)\). Reducing the two summands by their common factor gives the exact identities

\[
 k-k_0=\sum_{\substack{q\mid m\\q>1}} P_d(q),\qquad
 D_d(m)=\mathbf1_{P_d(1)>0}+D_d^+(m),\qquad
 D_d^+(m)=\sum_{\substack{q\mid m\\q>1}}\mathbf1_{P_d(q)>0}.
\]

For example, \(1729\) has two primitive pairs at \(q=1\). At \(43489\cdot7^3\) the pairs \((31,246)\) and \((103,240)\) both have \(q=7\). They contribute one to \(D_d^+\) and two to \(k-k_0\). If counting distinct canonical heights, the denominator-one heights form a set of size at most \(P_d(1)\). A height occurring at two denominator levels contributes once to their union. The proofs below may choose one witness for each occupied denominator.

## A reciprocal-index bound

For \(g\mid l\) and a rational subgroup \(\Gamma\) containing the witnesses, put

\[
 K_g=\{O\}\cup\{P\in\Gamma:g\mid q(P)\},\qquad I_g=[\Gamma:K_g].
\]

Here \(O\in\Gamma\) and \(K_1=\Gamma\). These are finite-index subgroups. On \(E'_d:Y^2-dY=X^3\) the isogeny \(\phi(u,v)=(-uv,u^3)\) identifies each prime-power test with reduction into a formal subgroup. We use \(\log q(W)\le h(W)-\tfrac13\log d+O(1)\) for nonzero \(W\), with equality up to \(O(1)\) for positive \(W\). The constants are absolute. [Height and subgroup formulas](geometry.md)

**Theorem.** Assume the ordinary fourfold Vojta hypothesis in the [pair-proximity theorem](pair-proximity-and-division.md). Fix \(0<\rho\le1\). Let \(S\) be a finite set of distinct positive witnesses up to interchange, with

\[
 T\le\log q(P)<2T,\qquad T\ge\max(1,\tfrac13\log d).
\]

Independently for each \(P\in S\), choose any \(g_P\mid q(P)\) with \(\log g_P\ge\rho T\). Then

\[
                   \sum_{P\in S}\frac1{I_{g_P}}\ll_\rho 1.             \tag{1}
\]

In particular the number for which **some** such divisor has index at most \(Z\) is \(O_\rho(Z)\) in the shell. This works for composite indices and arbitrary prime powers, even when every witness uses a different set of primes. The same conclusion holds on replacing \(I_{g_P}\) by the number of cosets of \(K_{g_P}\) occupied by \(S\).

**Proof.** First fix any integer \(D\ge1\) with \(\log D\le cT\), where \(c\ge1\) is fixed. Let \(B\subset S\) consist of points with \(\log\gcd(D,q(P))\ge\rho T\). Color \(B\) using the pair-proximity theorem with parameter \(\epsilon=\rho^2/(6c)\). In each of its \(O_{\rho,c}(1)\) colors, two distinct points have \(\log\gcd(q(P),q(P'))\le 3\epsilon T\), since \(\tfrac13\log d+\log\max(q(P),q(P'))\le3T\).

If a color has size \(b>0\), let \(n_{p,e}\) count its denominators divisible by \(p^e\), running over all levels \(p^e\mid D\), \(e\ge1\). For \(D=1\) the class is empty. Otherwise weighted Cauchy–Schwarz gives

\[
 \frac{b^2\rho^2 T}{c}
 \le \sum_{p^e\mid D} n_{p,e}^2\log p
 \le 2bT+3\epsilon b(b-1)T.
\]

The diagonal uses \(\log q(P)<2T\). The off-diagonal term counts common levels. Hence \(b\le4c/\rho^2\), proving \(|B|\ll_{\rho,c}1\). This applies to any integer \(D\), including a denominator of a signed point.

Write \(M=|S|>0\). For \(U\ne V\in S\), \(W=U-V\ne O\) satisfies \(h(W)\le(\sqrt{h(U)}+\sqrt{h(V)})^2\ll T\). Use \(D=q(W)\) in the preceding bound. There are at most \(C_\rho\) targets \(P\) for which \(U\equiv V\pmod{K_{g_P}}\), because each such \(g_P\) divides both \(q(W)\) and \(q(P)\).

For a fixed target let \(a_{P,C}=|S\cap C|\) over the cosets \(C\) of \(K_{g_P}\). Counting the ordered triples \((P,U,V)\), including the diagonal \(U=V\), gives

\[
  \sum_{P\in S}\sum_C a_{P,C}^2
     \le M^2+C_\rho M(M-1).
\]

Each inner sum is at least \(M^2\) divided by the number of occupied cosets, and hence at least \(M^2/I_{g_P}\). Division proves (1).

There are \(O(\log(2+H))\) dyadic shells. The same fourfold hypothesis bounds the initial range \(\log q=O(1+\log d)\) by \(O(1)\) positive points for growing \(d\), using the common \(\tfrac13\log d\) in pair proximity. Bounded \(d\) in that initial range gives finitely many pairs directly. Thus the portion with \(Z\le H^A\) above has size \(O_{\rho}(1+H^A\log(2+H))\). In particular this argument would close B if every remaining witness admitted such a divisor for fixed \(A,\rho\). Qualitative Vojta supplies the coloring used in (1). Existence of the divisors is a separate arithmetic question. [Silverman on Vojta and generalized gcds](https://arxiv.org/abs/math/0407415)

### An unconditional criterion for distinct denominators

For an occupied \(q>1\) put \(G_q=\Gamma/K_q\) and \(b(q)=\sum_{\lambda\mid |G_q|}\dim_{\mathbb F_\lambda}G_q[\lambda]\), summing over primes of the **reduction group order**. For each fixed \(b\ge0\), the number of occupied \(q\mid l\) with \(b(q)\le b\) is at most

\[
 \sum_{j=0}^b\ \sum_{\substack{U\subseteq\{p:p\mid l\}\\|U|=j}}
                  \prod_{p\in U}v_p(l)\ \ll_b (1+\log l)^b.             \tag{2}
\]

Indeed, retain a minimal subcollection of the tests \(p^{v_p(q)}\) whose kernels intersect in \(K_q\). For every retained test there is an element passing all the other retained tests and failing this one. In \(G_q\), mapped injectively into the product of the retained local quotients, these elements have disjoint single-coordinate supports. Take a multiple of each with prime order. Those with order \(\lambda\) are independent in \(G_q[\lambda]\). This bounds the number of retained tests by \(b(q)\), including the empty collection when \(K_q=\Gamma\). The chosen collection determines \(q\) among occupied denominators. Equal collections give equal kernels, and a witness of each exact denominator then passes the other's tests for every prime power of that denominator. Mutual divisibility gives equality. Counting choices proves (2) since \(\sum_{p\mid l}v_p(l)\le\log_2 l\). This covers bounded total primary rank even with unbounded reduction-group exponents.

## Many good split primes with bounded joint index on a genuine saturated plane

**Construction.** There is a sequence of cube-free twists with families of \(k\ge H^{1/2-o(1)}\) distinct positive denominators, in pairwise different rational directions in a saturated rank-two subgroup \(\Gamma\\). There are sets \(\mathcal Q\) of good split primes common to **all** the denominators such that

\[
 \frac{|\mathcal Q|}{\log\log H}\longrightarrow\infty,\qquad
 I_{\prod_{p\in\mathcal Q}p}(\Gamma)\le72.
\]

For every fixed \(A,C>0\) and \(\eta,\theta>0\), eventually every marked denominator and every distinct pair satisfy

\[
 d^C<q_i<l^\eta,\qquad
 H^A<\gcd(q_i,q_j)<\max(q_i,q_j)^\theta .
\]

The index bound also gives an absolute bound on the joint image after adjoining the Eisenstein action. The common pool has vanishing relative logarithmic weight in each marked denominator.

**Two sections.** Put \(s=x^6-4\) and

\[
 A=s+6x^3,\quad B=xs,\quad C=s-6x^3,\quad D=x(s+12),\qquad F=A^3+B^3=C^3+D^3 .
\]

The identity follows by expanding \(A^3-C^3=D^3-B^3\) and using \(s+4=x^6\). At \(x=2\) the pairs are \(12(9,10)\) and \(12(1,12)\). At \(x=0\) both pairs equal \((-4,0)\). Also \(F(1)=0\) and \(F'(1)=729\).

Take \(M\) to be the product of the primes \(p\equiv1\pmod3\) in \([y,2y]\), for \(y\to\infty\). Choose a prime \(u\in(M^2,2M^2)\). Put \(a=M\lfloor 2u/M\rfloor\), \(b=a-u\), \(x=a/b\). Then \(a,b\asymp u\), \(x=2+O(M^{-1})\), and \(\gcd(a,b)=1\) because \(u\nmid a\). Indeed, \(a/M<u\) and \(u\nmid M\). Write the positive integer \(N=b^{21}F(x)=d h_0^3\) with \(d\) cube-free. The simple root at one gives \(v_u(N)=1\), since \(a-b=u\) and \(u\nmid 729b\). Thus \(u\le d\ll u^{21}\). Dividing the degree-seven homogeneous coordinate pairs by \(h_0\) gives sections \(P,Q\in F_d(\mathbb Q)\) at this parameter.

Both slope maps \([A:B]\), \([C:D]\) have degree seven. For the first, the possible finite common roots would have \(x=0\) or \(s=0\), and neither works. For the second, \(s=-12\) and \(C=0\) would give \(x^3=-2\) and \(x^6=-8\) simultaneously. At infinity the degree-seven denominators have nonzero leading term. On the fixed cubic \(F_1\), the map \([X:Y:Z]\mapsto[X:Y]\) pulls back a point to a divisor linearly equivalent to \(3O\). Scaling to \(F_1\) preserves the slope. Functoriality of heights now gives \(h(P)=7\log u+O(1)=h(Q)+O(1)\). The global lower height bound gives \(h(W)\ge\tfrac13\log d-O(1)\) for every \(W\ne O\), so these large twists have trivial rational torsion. If \(P,Q\) were dependent, their heights would be integer squares times the height of a generator on their rational line. Bounded difference would force equal squares, so \(P=\pm Q\). Their limiting coordinate pairs at \(x=2\) exclude both equalities. [Height comparison on the fixed cubic](geometry.md)

Let \(\Gamma\) be the saturation of \(\mathbb ZP+\mathbb ZQ\) in the rational group. A planar lattice of minimum length \(\lambda_1\) has area at least \(\sqrt3\lambda_1^2/2\), by a reduced basis. The area spanned by \(P,Q\) is at most \(\sqrt{h(P)h(Q)}\). Thus the saturation index is at most \(14\sqrt3+o(1)<25\). For each \(p\mid M\), the two homogeneous pairs reduce to \((-4b^7,0)\), and \(p\nmid 6N\). On \(E'_d\) both images reduce to \((0,d)\), a point of exact order three by its tangent line. The simultaneous image of \(\mathbb ZP+\mathbb ZQ\) is therefore cyclic of order three. Passing to its saturation multiplies the order by at most 24. At any chosen places above these split primes, adjoining \(\omega\) to the rational image \(L\) gives \(L+\omega L\), of size at most \(|L|^2\).

**Positive points and their lcm.** Write \(X=\log M\), \(J=\lfloor e^{\sqrt X}\rfloor\), \(K=\lfloor J/\log J\rfloor\). Use points \(R_{i,j}=3(iP+jQ)\) with \(J\le i<J+K\), with \(j\) a prime in \([K/2,K]\), and \(j\nmid i\). Keep the positive points. The primitive coefficient pairs \((i,j)\) give pairwise different rational directions. All retained denominators are divisible by \(M\).

There are \(k\gg K^2/\log K\) retained points. To see positivity uniformly, identify the scaled real curves with the fixed circle \(F_1(\mathbb R)\). In that group the two sections vary smoothly near \(x=2\). Their distances from their values \(P_*,Q_*\) at \(x=2\) are \(O(M^{-1})\), so replacing them there in all the displayed combinations costs \(O(J/M)=o(1)\). The point \(P_*\) has infinite order. On \(E'_{1729}\) its image before real scaling is \((-90,729)\), and the slope used to double it is \(-24300/271\). The doubled abscissa has denominator \(271^2\), which persists on the integral short model under \(X'=4X, Y'=8Y-4d\). Nagell–Lutz excludes torsion. Rotation by \(3P_*\) therefore visits any fixed compact subarc of positive length strictly inside the positive quadrant with positive limiting frequency, uniformly in the starting translate. This follows by summing each nonconstant Fourier mode as a geometric series. In each row \(j\) we keep \(\gg K\) indices, even after deleting the at most three multiples of \(j\). The prime number theorem gives \(\gg K/\log K\) rows.

Put \(Y=J^2 X\). The triangle inequality and its reverse in the height norm give \(h(R_{i,j})\asymp Y\), because \(i\ge J\), \(j\le K=o(J)\), and \(h(P),h(Q)\asymp X\). Thus positive points have \(\log q(R_{i,j})\asymp Y\). Every nonzero difference has height \(O(K^2X)\), giving

\[
 X\le\log\gcd(q_i,q_j)\ll K^2 X=o(Y)\qquad(i\ne j)
\]

by the subgroup property. In particular all marked denominators are distinct. Cauchy–Schwarz on the prime-power levels of their **actual** lcm gives

\[
 \frac{(\sum_i\log q_i)^2}{\log l}
 \le \sum_{i,j}\log\gcd(q_i,q_j)\ll kY+k^2K^2X .
\]

Consequently \(\log l/Y\gg (1/k+K^2/J^2)^{-1}\to\infty\), whereas \(\log l\le O(kY)\). Since \(k=J^{2-o(1)}\), we have \(H\le J^{4+o(1)}\), giving the claimed lower bound for \(k\). Also \(\log d\asymp X=o(Y)\) and \(\log H=O(\sqrt X)=o(X)\). The prime number theorem in the fixed progression gives \(|\mathcal Q|\asymp X/\log X\) for \(\mathcal Q=\{p:p\mid M\}\). Finally \(\log M/\log q_i\asymp J^{-2}\), which explains how this example meets (1).

All points are within \(O(K\sqrt X)\) of \(3JP\), whose norm is \(\asymp J\sqrt X\). At least half lie in one dyadic height shell for large \(y\). They form a clique in the intermediate-gcd graph there. In the spanned plane the usual shell cover at fixed \(0<\theta\le1\) has \(O_\theta(1)\) balls, so some ball contains \(\gg_\theta k\) members of this clique. Thus even on a saturated plane, a uniform bound \(\chi_{\mathrm{ball}}\ll H^B\) for these covers requires \(B\ge1/2\).

## Joint indices in the Craig and inert-torsion model

In the project's [inert-torsion construction](Inert%20torsion%20and%20distinct%20heights%20at%20one%20multiplier.md), write \(V=\Lambda/\lambda\Lambda\) for the residual space at the inert prime \(\lambda\), and \(s\) for the linear form equal to one on the binary marks. A mark \(v\) selects one prime in row \(j\), with first-level kernel \(\ker(L_j-L_j(v)s)\). The construction ensures that no nonzero residue is killed by all the \(L_j\). Therefore

\[
 w\text{ passes all tests for }v
 \quad\Longleftrightarrow\quad L_j(w-s(w)v)=0\ \text{for all }j
 \quad\Longleftrightarrow\quad w\in\mathbb F_\lambda v .
\]

In particular distinct marks have distinct denominators, since \(s(v)=1\) and different binary vectors are incongruent. In the **saturated span of the marks** of rank \(r\), reduction modulo \(\lambda\) injects into \(V\). The joint index at the entire marked denominator is exactly \(\lambda^{r-1}\). The rank here is at least \(c\sqrt\lambda\) because some \(r\) coordinate projections distinguish all binary vectors in their rational span, and there are at least \(\exp(c'\sqrt\lambda)\) marks.

One can even arrange maximal index \(\lambda^b\) for **every** choice of \(b\le\lfloor r/6\rfloor\) primes from any one marked denominator. Before choosing the forms, restrict them to the dimension \(r-1\) subspace of the saturated residual span on which \(s=0\). They remain independent uniform random functionals there. For \(b_0=\lfloor r/6\rfloor\), the probability of linear dependence for a given \(b_0\)-tuple is at most \(2\lambda^{b_0-r}\), by exposing its rows successively. With \(3\lambda^4\) rows the probability of any such failure is at most \(2\cdot3^{b_0}\lambda^{5b_0-r}=o(1)\). This event of simultaneous independence is compatible with the original high-probability requirements. Subtracting any multiple of \(s\) preserves these restrictions.

The marked heights lie in \([U,U+1]\) with squared lattice minimum at least \(U\to\infty\). In the [shell cover used for Estimate B](Estimate%20B%20mixed-scale%20closure,%20prime-support%20decoupling,%20and%20lattice-subgroup%20barriers.md), the ball diameter for shell lower endpoint \(T_0\) is \(\sqrt{\theta T_0}/2<\sqrt U\) whenever the shell contains a mark. Thus every covering ball holds at most one mark and \(\chi_{\mathrm{ball}}=1\) for this set. The original pairwise gcd estimate and the lcm Cauchy–Schwarz inequality above give \(\log l/\log q_v\to\infty\) also for the actual lcm. The model therefore has superpolynomially many distinct diffuse denominators with both this coloring and maximal index growth on the indicated subcollections. Its marked vectors and heights are abstract.

What remains for the fourfold argument is the part of a genuine high shell in which **every** divisor carrying a fixed positive fraction of a witness's log denominator has large joint index. Equation (1) controls the complementary part with an absolute logarithmic exponent for every fixed polynomial index cutoff. The construction on the saturated plane shows why a bound based only on the number of common primes loses the relevant weight.
