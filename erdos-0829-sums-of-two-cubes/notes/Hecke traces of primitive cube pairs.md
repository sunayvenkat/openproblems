# Hecke traces of primitive cube pairs

Let \(P(N)\) count unordered positive coprime pairs \(a^3+b^3=N\). Write \(s=a+b\), \(Q=a^2-ab+b^2=N/s\) and \(K=\mathbb Q(\sqrt{-3})\). The Frey curve

$$
 E_{a,b}:Y^2=X^3+3abX+a^3-b^3
$$

has \(E[2]\) defined over \(K\), a unique nonidentity rational point of order two and discriminant \(-432N^2\). For a prime \(\ell\nmid6N\), let \(a_\ell(E)=\ell+1-\#E(\mathbb F_\ell)\). Modularity identifies these with good Hecke eigenvalues. A choice of order of \(a,b\) gives the same conductor \(C(N)\) for every pair. The mod-four result below holds for either order. [Fixed conductor, discriminant and nonisogeny](Frey%20curves%20on%20one%20cubic%20twist.md)

**Theorem 1.** Two positive primitive pairs at \(N\) have identical good Hecke traces modulo four if and only if the ratio of their sums \(a+b\) is a rational square. If the ratio is a nonsquare, the traces differ at a set of primes of natural density \(1/4\). In particular, every pair at square-free \(N\) has its own mod-four eigencharacter.

**Theorem 2.** For arbitrary \(N\), let \(e_p=v_p(N)\) and \(S=\{p\mid N:p\equiv1\bmod3\}\). If \(S\ne\varnothing\), all the pairs are separated by their good traces modulo \(2^k\), where

$$
 k=2+\max_{p\in S}v_2(e_p),\qquad 2^k\le 4\,\log N/\log7 .
$$

For each two distinct pairs the set of good primes that are inert in \(K\) and distinguish them at this precision has natural density at least \(1/4\) among all primes. When \(S\) is empty there is at most one pair.

**Theorem 3.** Let \(C_4(X)\) count unordered sets of two distinct primitive pairs at the same \(N\le X\) with identical good traces modulo four. Then, with absolute implied constants,

$$
 X^{1/3}\ll C_4(X)\ll X^{1/3}(\log(2X))^7 .
$$

More precisely, fix coprime \(1\le u<v\). The ratio \(s_2/s_1=(v/u)^2\) occurs for two distinct primitive positive pairs precisely when every prime dividing \(uv\) is \(1\bmod3\) and \(v/u<2^{1/3}\). For every such ratio, the number of distinct integers \(N\le X\) realizing it is \(\asymp_{u,v}X^{1/3}\).

## Good traces modulo four

Translate the rational two-torsion point to the origin of the affine model. The resulting equation is \(Y^2=X(X^2+AX+B)\), where \(A=3(b-a)\), \(B=3Q\), and \(A^2-4B=-3s^2\). At a split good prime all two-torsion is rational, so \(4\mid\#E(\mathbb F_\ell)\). At an inert good prime there is just one nonzero rational two-torsion point. The group has order divisible by four exactly when that point has a rational half. The doubling formula gives \(X^2=B\) for the coordinate of such a half. When \(B=b_0^2\), substituting \(X=\pm b_0\) leaves the two square tests \(A\pm2b_0\); their product is the nonsquare \(-3s^2\). Exactly one succeeds. Therefore

$$
 a_\ell(E)\equiv
 \begin{cases}
  \ell+1&\ell\equiv1\bmod3,\\
  \ell+\left(\frac{3Q}{\ell}\right)&\ell\equiv2\bmod3
 \end{cases}
 \pmod4 .
 \tag{1}
$$

For two pairs \(Q_1/Q_2=s_2/s_1\). If this is a nonsquare it defines a real quadratic field, independent of the imaginary quadratic field \(K\). The primes inert in both have density \(1/4\) and are exactly the distinguishing good primes. This proves Theorem 1 since \(s\mid N\) and \(s\) determines the unordered pair by \(3s(a-b)^2=4N-s^3\). The halving calculation also follows from the explicit formulae of Bekker and Zarhin. [Bekker and Zarhin, *The divisibility by 2 of rational points on elliptic curves*](https://arxiv.org/abs/1702.02255)

## Recovering prime factors of \(s\) at higher precision

For \(p\ne3\), \(\gcd(s,Q)\) is prime to \(p\), since \(Q\equiv3b^2\bmod s\). Every inert \(p\mid N\) divides \(s\) to exponent \(e_p\), because the norm factor \(Q\) has no primitive zero there. For \(3\mid N\), one has \(v_3(Q)=1\) and \(v_3(s)=e_3-1\). Thus \(s\) is determined by which primes in \(S\) divide it, each then occurring to its full exponent.

Fix \(p\in S\). The Frey curve has multiplicative reduction and Tate parameter of valuation \(2e_p\), since \(c_4=-144ab\) is a \(p\)-adic unit. Put \(j=2+v_2(e_p)\). Choose tame inertia \(\tau\) whose two-adic tame character is a unit. On \(E[2^j]\) one has

$$
 \rho_E(\tau)=I+2^{j-1}A_E,\qquad
 \overline A_E\in\operatorname{End}(E[2])
$$

where \(\overline A_E\) is nonzero nilpotent of rank one, with kernel the canonical \(\mu_2\) line in the Tate uniformization. Indeed the Tate basis consists of compatible roots of unity and roots of the Tate parameter. Roots of unity of two-power order and two-power roots of a unit lie in an unramified extension at \(p\). The valuation \(2e_p\) gives the displayed nonzero off-diagonal entry. The unramified quadratic twist in the nonsplit multiplicative case is trivial on inertia. In the Tate description the nontrivial element of \(\mu_2\) reduces to a smooth point, while the two classes represented by square roots of the Tate parameter reduce to the node. In the translated model the rational point \((0,0)\) is smooth exactly when \(p\nmid B\), equivalently \(p\mid s\). [Mazur and Rubin, *Selmer companion curves*, Proposition 2.2 and Definition 2.3](https://bpb-us-e1.wpmucdn.com/sites.harvard.edu/dist/a/189/files/2023/01/SELMER-COMPANION-CURVES.pdf#page=3)

For every \(g\in G_{\mathbb Q}\setminus G_K\), \(\bar\rho_E(g)=I+U_E\) where \(U_E\) is nonzero nilpotent of rank one with kernel the rational two-torsion line. For two such nilpotents \(U,A\) over \(\mathbb F_2\), \(\operatorname{tr}(UA)\) is zero when their kernel lines agree and one otherwise. For distinct lines choose their generators as a basis, in which \(U,A\) are the two opposite elementary off-diagonal matrices. Consequently

$$
 \operatorname{tr}\rho_E(g\tau)-\operatorname{tr}\rho_E(g)
 \equiv 2^{j-1}{\bf1}_{p\nmid s}\pmod{2^j}. \tag{2}
$$

If the two sums differ at \(p\), the difference of their traces changes by \(2^{j-1}\) between \(g\) and \(g\tau\). In the joint finite image modulo \(2^j\), right multiplication by \(\tau\) pairs the elements above the nontrivial automorphism of \(K\). At least one in every such pair distinguishes the traces. The distinguishing condition is conjugacy invariant, so Chebotarev yields the asserted density. Increasing the precision preserves each distinction. This proves Theorem 2.

The same Tate calculation explains the limit of residual level lowering here. For an odd auxiliary prime \(r\ne p\), the full \(E[r]\) is ramified at \(p\) whenever \(r\nmid e_p\), since its inertia entry is \(2e_p\bmod r\). For square-free \(N\) this retains every split bad prime distinct from \(r\) in the conductor of the residual representation. At \(r=2\) the entire residual representation factors through \(K\) and is common to the pairs.

The precision is unconditional. Under GRH the witnessing good prime can also be taken of size \(\ll(\log(2N))^2\) when \(s_2/s_1\) is nonsquare, or \(\ll(\log(2N))^{16}\) in general. In the first case use the biquadratic field above and adjoin \(\sqrt{\operatorname{rad}(6N)}\) to exclude the remaining bad primes. In the second case adjoin the same square root to the joint \(2^j\)-division field. Its degree \(d\) is \(O((2^j)^7)\) since the two matrices have the same cyclotomic determinant. It is unramified outside \(6N\). The standard local different bound \(v_p(\operatorname{disc})\le d(1+v_p(d))\) for a Galois field gives \(\log|\operatorname{disc}|\le d(\log(6N)+\log d)\). A lift of a distinguishing conjugacy class in the smaller field still distinguishes. The effective Chebotarev bound under GRH gives a prime \(\ll(\log|\operatorname{disc}|+d)^2\). [Bach and Sorenson, Theorem 5.1](https://www.ams.org/mcom/1996-65-216/S0025-5718-96-00763-6/S0025-5718-96-00763-6.pdf)

## A bound in terms of one Hecke algebra

For \(P(N)>0\), form the \(\mathbb Z_2\)-algebra generated by all good \(T_\ell\) on the weight-two newspace of level \(C(N)\) and trivial character. Localize at the common mod-two character of the Frey forms, obtaining a local algebra \(T\) with maximal ideal \(\mathfrak m\), residue field \(\mathbb F_2\), and relative cotangent dimension

$$
 t_N=\dim_{\mathbb F_2}\mathfrak m/(\mathfrak m^2+2T).
$$

Then for every \(j\ge2\),

$$
 P(N)\le
 2^{(j-1)t_N+\#\{p\in S:2^{\,j-1}\mid e_p\}}. \tag{3}
$$

Two lifts of a fixed \(\mathbb Z_2\)-algebra character modulo \(2^i\) to modulus \(2^{i+1}\) differ, after division by \(2^i\), by a derivation into the residual \(\mathbb F_2\). Such derivations are precisely the dual of the displayed cotangent space. There are at most \(2^{(j-1)t_N}\) lifts to modulus \(2^j\). Within a lift, (2) fixes membership in \(s\) at every \(p\in S\) except the indicated primes. The choices at the latter give at most the additional power of two in (3). In particular, \(t_N\le t\) implies \(P(N)\ll_t(\log(2N))^t\). On square-free inputs \(P(N)\le2^{t_N}\). The general size of \(t_N\), or the number of lifts occupied by rational Frey forms, is the outstanding restriction in this argument.

## Counting all coincidences modulo four

When \(s_2/s_1\) is square, write \(s_1=c u^2<s_2=c v^2\) with \(c\) a positive integer and \(\gcd(u,v)=1\). Let \(t_1,t_2\) be the two differences of cube bases. Subtracting \(4N=s_i^3+3s_it_i^2\) gives

$$
 (u t_1-v t_2)(u t_1+v t_2)=c^2(v^6-u^6)/3. \tag{4}
$$

Primitivity forces every prime dividing \(uv\) to be \(1\bmod3\) by the valuation rule above. The interval \(N<s_i^3\le4N\) gives \(v/u<2^{1/3}\) for two distinct pairs. In particular \(D=(v^6-u^6)/3\) is integral. For fixed \(u,v,c\), the nonzero product in (4) gives \(O(\tau(c^2)\tau(v^6-u^6))\) pairs of possible differences.

Set \(B=(4X)^{1/3}\). The divisor-average estimate of de la Bretèche and Browning for the fixed separable form \(F(v,u)=v^6-u^6\) gives

$$
 \sum_{1\le u<v\le Y}\tau(v^6-u^6)\ll
 Y^2(\log(2Y))^4 .
$$

Indeed their Theorem 1 with \(h=\tau\) has projective root count \(\gcd(6,p-1)\) at \(p>6\), equal to six or two according as \(p\equiv1\) or \(2\bmod3\). Mertens' formula in these two fixed progressions yields the exponent four in their Euler product. Take \(Y=\sqrt{B/c}\); then sum (4) using \(\sum_{c\le B}\tau(c^2)/c\ll(\log(2B))^3\), since \(\tau(c^2)\le \tau_3(c)\). This gives the upper bound in Theorem 3. [De la Bretèche and Browning, *Sums of arithmetic functions over values of binary forms*, Theorem 1](https://www.impan.pl/shop/en/publication/transaction/download/product/83099)

## Which square ratios occur

Fix admissible \(u,v\). Take positive coprime \(x,y\). Define four forms

$$
 A_\pm=v(2u^3xy\pm(x^2+Dy^2)),\qquad
 B_\pm=u(2v^3xy\pm(Dy^2-x^2)).
$$

They parametrize (4) up to rational scale. To see completeness, put \(x/y=(u t_1-v t_2)/c>0\), choosing \(t_1>0\). The other linear factor divided by \(c\) is \(Dy/x\). Solving for \(t_1,t_2\) gives the displayed forms. In an interval about \(x/y=\sqrt D\) all four are positive, since \(\sqrt D<u^3\). Conversely, \(A_->0\) gives a bounded closed interval away from zero containing all positive parameter values, by \(x/y+D/(x/y)<2u^3\).

There is a fixed congruence class of \((x,y)\) on which \(\gcd(A_+,A_-)=\gcd(B_+,B_-)=uv\) for all coprime parameters. Choose \(y\equiv1\) at the finite moduli below. At each \(p^a\parallel u\), impose \(v_p(x^2+Dy^2)=a\); at each \(p^a\parallel v\), impose \(v_p(Dy^2-x^2)=a\). Both congruences start with simple roots modulo \(p\) since \(-3\) is a square at \(p\) and \(p\nmid3D\). A lift of a simple root can have prescribed exact valuation \(a\). Impose \(x\) a unit at every prime dividing \(2D\). These conditions are compatible by CRT. Away from \(2uv\), a common divisor of either pair must divide \(xy\) and \(x^2\pm Dy^2\), so it divides both \(x\) and \(D\), which has been excluded. At two the four values are odd. At each \(p^a\parallel u\), the inner brackets in \(A_\pm\) have valuation \(a\), while those in \(B_\pm\) cannot both vanish modulo \(p\), as their sum \(4v^3xy\) is a unit. Interchanging \(u,v\) proves the same statement at \(v\).

Divide the four forms by \(uv\). Their common cube sum equals the integral separable sextic

$$
 F_0(x,y)=4xy\bigl(4u^6x^2y^2+3(x^2+Dy^2)^2\bigr)
 =\frac43xy\bigl(3x^2+(v^3-u^3)^2y^2\bigr)
             \bigl(3x^2+(v^3+u^3)^2y^2\bigr).
$$

In a compact cone inside the positive interval, the fixed CRT class contains \(\gg_{u,v}T^2\) coprime parameters of size at most \(T\), by ordinary Möbius inversion. They give \(0<F_0\ll_{u,v}T^6\). The two linear and two quadratic factors have six different projective roots. For a fixed integral binary form of degree six and nonzero discriminant, Stewart and Xiao's Lemma 2.4 shows that only \(o(T^2)\) integer parameters with \(0<|F_0|\ll T^6\) give a value with representations in more than one rational automorphism orbit. The automorphism group is finite since it acts on six distinct roots with finite scalar kernel. Thus \(\gg_{u,v}T^2\) distinct integers occur. [Stewart and Xiao, *On the representation of integers by binary forms*, Lemma 2.4](https://uwaterloo.ca/pure-mathematics/sites/default/files/uploads/documents/ontherep35.pdf#page=11)

For the reverse estimate, at arbitrary coprime parameters \(\gcd(A_+,A_-)\le 4u^3vD\), since a common divisor divides both \(4u^3vxy\) and \(2v(x^2+Dy^2)\), and \(\gcd(xy,x^2+Dy^2)=\gcd(x,D)\). A primitive realization therefore divides the raw forms by a bounded integer. On the positive parameter interval the cube sum is \(\asymp_{u,v}\max(x,y)^6\), also near its endpoints. All \(N\le X\) consequently arise from \(O_{u,v}(X^{1/3})\) parameters. This completes Theorem 3, including its absolute lower bound by taking \(u=31,v=37\).

For this ratio an explicit example is

$$
 14{,}145^3+1{,}231^3=9{,}187^3+12{,}717^3
 =2{,}832{,}011{,}508{,}016
 =2^4\cdot19\cdot31^2\cdot37^2\cdot73\cdot97 .
$$

The two gcds are one and their sums are \(16\cdot31^2\) and \(16\cdot37^2\). At the common conductor \(22{,}221{,}537{,}552\), the indicated orientation of the first curve and the orientation \((12717,9187)\) of the second give \(a_5=0,4\), respectively. Modulo eight this prime already separates the curves. As an independent finite check, direct point counting verified (1) for all 20,264 good combinations of a prime \(5\le\ell\le113\) and a coprime pair \(1\le a\le b\le50\).
