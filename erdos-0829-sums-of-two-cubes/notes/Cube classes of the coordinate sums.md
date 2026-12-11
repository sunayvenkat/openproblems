# Cube classes of the coordinate sums

For an unordered positive representation \(a^3+b^3=N\), write \(s=a+b\) and \(t=|a-b|\). At the same \(N\) the integer \(s\) determines the pair, since \(3s\,ab=s^3-N\). Group the pairs by the image of \(s\) in \(\mathbb Q^\times/\mathbb Q^{\times3}\).

Three facts hold. The primitive count in any one class has upper coefficient \(0.10026\) on the scale \(\log N/\log\log N\). For the count including common factors, different occupied cube classes give different Galois characters on a fixed abelian threefold. Two pairs even in the same cube class can change which factor contains \(p\) at \(\gg\log N/\log\log N\) distinct primes \(p\equiv1\bmod9\). The bounds below leave open the total number of pairs at an arbitrary integer.

## An upper bound within one class

Write \(N=dq^3\) with \(d\) cube-free. Let \(h_d=\omega(d)\), let \(h_3\) count the primes \(p\equiv1\bmod3\) whose exponent in \(N\) is a positive multiple of three, and let \(M_c\) count the primitive pairs with \(s\) in a fixed cube class \(c\). Then

\[
 \log\max(1,M_c)\le(0.10026+o(1))\frac{\log N}{\log\log N},
\]

uniformly in \(c\). Here and below logarithms are natural.

Indeed \(\gcd(s,a^2-ab+b^2)\mid3\) for a primitive pair. For \(p\ne3\) all of \(p^{v_p(N)}\) occurs in one of the two factors. At an inert prime it occurs in \(s\). At three the exponent in \(s\) is fixed by \(N\), since \(v_3(a^2-ab+b^2)=1\) whenever \(3\mid N\). At a split prime whose exponent is nonzero modulo three, \(c\) determines which factor contains \(p\). Thus there are at most \(2^{h_3}\) possibilities for \(s\).

There is a second independent bound. The product-kernel estimate charges \(A<0.060696\) per real rank dimension and \(B<0.19103\) per unrestricted split prime. Whenever its neutral status is fixed a split prime costs at most \(0.00687\). This follows from the binary-sign calculation with ball radius \(17/20000\) in the mod-four argument. Its only hypothesis on this coordinate is that either its neutral letter is forced or its two nonneutral letters are allowed. The rank is at most \(2h_d+2\), and each of the bounded errors in the projection estimate is uniform. Hence, for every \(\epsilon>0\),

\[
 \log\max(1,M_c)\le (0.1283+\epsilon)h_d+
                      (0.19103+\epsilon)h_3+O_\epsilon(1).
\]

The primes counted in \(h_d\) and \(h_3\) are disjoint. Set \(H=\log N\). Those below \(H/(\log H)^3\) contribute \(o(H/\log H)\) even with weight three. Above this cutoff, \((h_d+3h_3)\) restricted to these primes is at most \(H/(\log H-3\log\log H)\). With \(u=0.1283,\ v=0.19103,\ l=\log2\), maximize the smaller of \(lz\) and \(u(1-3z)+vz\) over \(0\le z\le1/3\). The maximum is \(ul/(l+3u-v)<0.100259\). This gives the claimed rounding. [Product-kernel parameters and rank inequality](ternary%20projections%20for%20primitive%20cube%20pairs.md#prime-weights-and-the-real-height) · [Binary-sign estimate](Bounds%20within%20one%20mod-four%20trace%20class.md#odd-exponents-reduce-the-number-of-local-labels)

## Different cube classes give independent points

The following construction also counts pairs with a common factor. Over the fixed field \(K=\mathbb Q(\zeta_9,\sqrt3)\), take the smooth genus-four curve \(C:y^2=x^9-1\), its elliptic quotient \(f:C\to E,\ (x,y)\mapsto(x^3,y)\), and the point \(O\) at infinity. Put \(A=\ker(f_*:\operatorname{Jac}(C)\to E)^0\). This abelian variety has dimension three since \(f_*f^*=[3]\). Every positive pair with \(a\ge b\) gives the point

\[
  Z_s=\left((4N/s^3)^{1/9},\ \sqrt3\,t/s\right)\in C(\overline{\mathbb Q}),
  \qquad
  V_s=\alpha(Z_s),\quad
  \alpha(Z)=(3-f^*f_*)[Z-O]\in A .
\]

We take the positive real root. The curve equation follows from \(4N=s^3+3st^2\). The map takes values in the connected kernel since it is the image of a connected variety containing zero.

Let \(\tau(x,y)=(\zeta_9 x,y)\), and write \(\sigma=\tau^3\). On \(\operatorname{Jac}(C)\), \(f^*f_*=1+\sigma+\sigma^2\), including over the branch points by multiplicity. These endomorphisms preserve \(A\). Thus \(\Phi_9(\tau)=1+\tau^3+\tau^6=0\) on \(A\). Since \(\Phi_9\) is irreducible and \(A\ne0\), \(\tau\) gives an action of \(\mathbb Q(\zeta_9)\) on its rationalized Mordell–Weil groups over extensions of \(K\).

The image curve \(X=\alpha(C)\) has normalization \(C\). Indeed its pulled-back holomorphic differentials include nonzero multiples of \(dx/y,x\,dx/y,x^3dx/y\). These three are killed by the trace under \(\sigma\), and \(3-f^*f_*\) acts as three on them. The ratio of the first two gives the function \(x\) on the normalization of \(X\). The corresponding intermediate function field between \(\overline{\mathbb Q}(x)\) and its quadratic extension \(\overline{\mathbb Q}(C)\) must be the latter, because a rational curve cannot carry these regular differentials. In particular \(X\) contains no positive-dimensional translate of an abelian subvariety, and the fixed finite morphism \(C\to X\) has an absolute bound on every fiber size.

For any set of the pairs at \(N\), let \(L\) be the compositum over \(K\) of the fields obtained by adjoining their positive \(x_s=(4N/s^3)^{1/9}\). Its Galois group \(G\) is abelian of exponent dividing nine, since \(K\) contains the ninth roots of unity. The elements \(V_s\) in \(A(L)\otimes\mathbb Q\) are eigenvectors over \(\mathbb Q(\zeta_9)\). Their characters are

\[
         \chi_s(g)=g(x_s)/x_s .
\]

In fact the \(y\)-coordinate lies in \(K\), and \(\alpha\) commutes with \(\tau\) on the Jacobian. Two characters agree exactly when \(s_1/s_2\) is a rational cube. Indeed their quotient is trivial exactly when \(x_{s_1}/x_{s_2}=(s_2/s_1)^{1/3}\) lies in \(K\). The field \(K\) is abelian over \(\mathbb Q\). A real cube root of a positive rational noncube generates a nonnormal cubic field and cannot lie in \(K\).

Let \(r_c\) be the dimension over \(\mathbb Q(\zeta_9)\) of the span of the \(V_s\) in class \(c\), \(R=\sum_c r_c\), and \(r_*=\max_c r_c\) (zero for an empty set). The sum is direct by the character calculation. Uniform Mordell–Lang for the fixed curve \(X\subset A\) gives, for absolute constants \(C_0,C_1>1\),

\[
 \#\{\text{pairs in the chosen set}\}
 \ \le\ C_0\left(1+\sum_{c:r_c>0} C_1^{r_c}\right)
 \ \le\ C_0(1+R C_1^{r_*}).
\]

To apply the theorem in one class take the subgroup generated over \(\mathbb Z[\tau]\) by the actual images. Its integral rank is \(6r_c\). The bound on fibers of \(\alpha\) incurs only an absolute factor. All torsion images across all classes together contribute an absolute number since the same theorem applies to the full torsion subgroup at rank zero. At a fixed \(N\) the points \(Z_s\) are distinct. Moreover each \(Z_s\) determines the slope \(a/b\), so only finitely many *primitive* pairs over all \(N\) have torsion image. [Gao, Ge and Kühne, uniform Mordell–Lang, Theorem 1.1′](https://arxiv.org/html/2105.15085v4#S1.SS1)

In fact every unequal positive pair has nontorsion image, as proved below. Choosing one such pair from each occupied cube class therefore always gives linearly independent points over \(\mathbb Q(\zeta_9)\). For square-free \(N>2\) all the represented divisors \(s\) have distinct cube classes, so the number of pairs is **exactly** the complex-multiplication rank \(R\) of their span. One may use the explicit ambient field \(K((4N)^{1/9},\,p^{1/3}:p\mid N)\), since it contains every \(x_s\). An absolute fixed logarithmic-power bound on the Mordell–Weil rank of \(A\) in those fields would settle the square-free case. At general \(N\), the displayed bound gives a fixed logarithmic power if \(R\ll(\log(2N))^B\) and \(r_*\ll\log\log(3N)\) uniformly. These rank estimates remain open.

### Every unequal positive pair has nontorsion image

First, every torsion point of \(A(K(x_s))\) has order dividing \(162\). At \(p=17,53\) the curve \(C\) has good reduction and the \(p^2\)-power Frobenius on its Jacobian is multiplication by \(-p\). To see this, \(18\mid p+1\), and the Hermitian curve \(U^{p+1}+V^{p+1}=1\) over \(\mathbb F_{p^2}\) covers \(C\) by \(x=U^{(p+1)/9},\ y=\sqrt{-1}\,V^{(p+1)/2}\). The Hermitian curve is maximal over this field, so its Jacobian has Frobenius \([-p]\), which descends to the quotient Jacobian. This identity restricts to \(A\). Independently, the exact characteristic polynomial at both primes is \((T^2+p)^4\). The residue degree of \(K\) divides two at both primes, since inversion acts on \(\zeta_9\) and \(\sqrt3\) is at most quadratic. The Kummer extension \(K(x_s)/K\) is cyclic of degree dividing nine. Its residue fields at \(p\) therefore embed in \(\mathbb F_{p^{18}}\). Prime-to-\(p\) torsion injects under good reduction, so its exponent divides \(p^9+1\). Now \(\gcd(17^9+1,53^9+1)=162\). The two cross residues are \(53^9+1\equiv3\bmod17,\ 17^9+1\equiv39\bmod53\), which exclude the residue characteristics themselves. [Garcia and Tafazolian, maximal curves and Frobenius, Lemma 2.7](https://www.impan.pl/shop/en/publication/transaction/download/product/81908#page=4) · [Exact Frobenius check](../code/check_829_cube_classes.gp)

The point \(Z_s\) depends only on the ratio \(a/b\), so divide by the coordinate gcd. For a primitive pair let \(Q=a^2-ab+b^2\). We have \(\gcd(s,Q)\mid3,\ 2\nmid Q,\ v_3(Q)\le1\). If \(Q>3\), choose a prime \(p\ge5\) dividing \(Q\). At a place above \(p\), \(x_s^9=4Q/s^2\) has positive valuation and \(Z_s\) reduces to a point with \(x=0\). This point is fixed by \(\sigma\). Its image under \(2-\sigma-\sigma^2\) in the reduced Jacobian is zero. The torsion exponent \(162\) is prime to \(p\), so if \(V_s\) were torsion it would already be zero in characteristic zero.

For \(a>b\), however, \(V_s\ne0\). Otherwise \(2Z_s\) and \(\sigma Z_s+\sigma^2Z_s\) would be linearly equivalent. The point \(Z_s\) has \(x_s>0,\ y_s>0\), and a divisor \(2Z_s\) at such a point on \(C\) has a unique effective representative. For example, a function with only a pole of order \(j=1\) or 2 at \(Z_s\), multiplied by \((x-x_s)^{j-1}dx/y\), would give a meromorphic differential with a single simple pole of nonzero residue. The other two points have different \(x\)-coordinates, proving the contradiction.

The only unequal primitive positive pair with \(Q\le3\) is \((2,1)\). Here \(x_s^9=4/3,\ y_s^2=1/3\). At \(p=181\) take \(x_s=36,\ y_s=11,\ \zeta_3=48\) in the residue field. The choice among ninth roots or of the sign of \(y_s\) preserves the vanishing of all the relevant multiples, by the commuting curve automorphisms. On the Jacobian,
\((1-\sigma)V_s=3[Z_s-\sigma Z_s]\). Cantor addition gives the monic first Mumford polynomial of \(486[Z_s-\sigma Z_s]\) as \(x^4+100x^3+16x^2+7x+105\) in \(\mathbb F_{181}[x]\). This class is nonzero, while torsion would give \(162V_s=0\). The certificate includes the polynomial arithmetic and a group-order check. This handles the small pair and completes the proof for every unequal positive pair. [Finite-field certificate](../code/check_829_cube_classes.gp)

### Two primitive pairs are independent even within one cube class

At every \(N>2\), the two images attached to any two different unordered primitive pairs are linearly independent over \(\mathbb Q(\zeta_9)\). Only the case of equal characters needs proof.

First, two proportional nontorsion images would have a *rational* proportionality factor. To see this, let \(k_0=\mathbb Q(\sqrt3)\) and let \(T\) be the finite set of primes dividing \(2N\). All \(Z_s\) and \(V_s\) are defined over the real field \(L_0=k_0(p^{1/9}:p\in T)\). The map from positive rational numbers modulo ninth powers to \(K^\times/K^{\times9}\) is injective. Indeed, if a ninth root lies in \(K\), so does the positive real ninth root. For a positive rational non-ninth-power this generates a nonnormal extension. If some prime valuation is coprime to three its real radical has degree nine by that valuation, and if all valuations are multiples of three the issue reduces to a real cube root of a noncube. In both cases some conjugate is nonreal. Kummer theory now gives \([K L_0:K]=9^{|T|}\), whereas \([L_0:k_0]\le9^{|T|}\). Equality forces linear disjointness over \(k_0\). Every automorphism of \(\mathbb Q(\zeta_9)/\mathbb Q\) extends to \(K L_0\) fixing \(L_0\), since \(k_0\cap\mathbb Q(\zeta_9)=\mathbb Q\). It fixes both points and conjugates the scalar. Nontorsion therefore forces the scalar to belong to \(\mathbb Q\).

The two sums \(s_i\) are distinct. Their reduced ratio is strictly between \(4^{-1/3}\) and \(4^{1/3}\), and thus cannot be a power of a single prime. Only split primes can change factors, since the exponent in \(s_i\) at three or at an inert prime is fixed. At least one changing prime is \(p\ge13\), since seven is the only smaller split prime. Its exponent \(e=v_p(N)\) is a positive multiple of three by the common cube class.

At such a \(p\), the pair with \(p\mid s_i\) reduces to infinity on \(C\), whereas the other reduces to a point with \(x=0\). Both have image zero on the reduced Jacobian. Use the coordinates of the formal group logarithm on the three differentials \(\eta_j=x^jdx/y,\ j=0,1,3\), with \(v_p(p)=1\). The logarithm on \(V_s\) is three times the primitive of \(\eta_j\) based at the relevant residue-disk center. Indeed \(3-f^*f_*\) pulls each differential back to \(3\eta_j\), and the chosen center maps to zero. In the disk at \(x=0\) a center has \(y_0^2=-1\), and \(1/y=(1-x^9)^{-1/2}/y_0\). Here \(v_p(x)=e/9\). The three logarithm coordinates have respective valuations \((j+1)e/9\).

At infinity use \(x=z^{-2}\), choosing the sign with \(y=z^{-9}(1-z^{18})^{1/2}\) after a local extension if needed. Now \(v_p(z)=e/9\), and integrating \(-2z^{6-2j}(1-z^{18})^{-1/2}dz\) gives valuation \((7-2j)e/9\). In both expansions the leading integration denominator is a unit. Later terms indexed by \(m\ge1\) have integral binomial coefficients at this odd prime and gain at least \(me\), respectively \(2me\), before division by \(9m+j+1\), respectively \(18m+7-2j\). These gains exceed the possible denominator valuations for \(p\ge13,e\ge3\). Thus all displayed valuations are exact.

A rational proportionality factor would give the same difference of valuations on all three coordinates of the logarithm. Instead, taking the point at infinity minus the point at zero gives the three differences \(2e/3,e/3,-e/3\). This proves independence. In particular the two pairs in the example below generate rank two over the complex multiplication field in a *single* character space.

## How many primes can change factors between two pairs?

Fix an integer \(a\ge1\). There are arbitrarily large \(N=dq^3\), \(d\) cube-free, with two different unordered coprime positive pairs whose sums have the same rational cube class. For at least \(c_a\log N/\log\log N\) different primes \(p\) the first sum is divisible by \(p\) and the second is prime to \(p\). At least as many primes have the reverse behavior. Every marked prime has \(v_p(N)=3,\ p\equiv1\bmod9\), and \(d\) is a cube modulo \(p\). The reduction of the Fermat cubic \(F_d:X^3+Y^3=dZ^3\), with its rational flex as origin, has full \(3^a\)-torsion at each of them.

Choose \(2k\) distinct primes splitting completely in the fixed Galois field generated by \(\zeta_9\) and the \(3^a\)-torsion of \(F_1\). The prime number theorem for totally split primes gives \(2k\) such primes in \([x,(1+\epsilon)x]\) for \(x=O_a(k\log(2k))\) and any fixed \(0<\epsilon<4^{1/9}-1\), for all sufficiently large \(k\). Put alternate primes in the products \(u,v\), the smaller prime of each successive pair going into \(u\). Then

\[
  1<v/u=\prod_{j=1}^k p_{2j}/p_{2j-1}
        \le p_{2k}/p_1<4^{1/9}.
\]

Write \(U=u^3,\ V=v^3,\ D=uv\). Seek sums \(UZ,VZ\) and differences \(T_1,T_2\). The equality of the two cube sums is the smooth conic

\[
        3U T_1^2-3V T_2^2=(V^3-U^3)Z^2 .
\]

It has an integral point \(P=(U A_0+2V^2,V A_0+2U^2,3B_0)\) in the coordinate order \(T_1,T_2,Z\), where \(A_0^2+3B_0^2=4UV\). To get \(A_0,B_0\), choose an Eisenstein integer of norm \(D\) and cube it, then write it as \((A_0+B_0\sqrt{-3})/2\). This follows from unique factorization, since every prime in \(D\) splits. The product \(UV=D^3\) is nonsquare, so \(B_0\ne0\). Substitution verifies the point. At \(Z=1,\ T_2=0\) there is a real point with \(0<T_1<U\) since \(V^3<4U^3\). An open interval on the conic gives four positive coordinates.

At \(p\mid u\), prescribe \(Z=1,\ T_1=6\). Then \(T_2^2\equiv-V^2/3\bmod p\), a nonzero square, so the conic has the required \(p\)-adic point by Hensel lifting. At \(p\mid v\) prescribe \(Z=1,\ T_2=6\) instead and lift the other unit square. At \(p=2,3\) take \(Z=T_1=1\) and \(T_2^2=(U-(V^3-U^3)/3)/V\). This is \(1\bmod8\) at two, since \(U,V\) are odd, and \(1\bmod3\) at three, since \(U,V\equiv1\bmod9\). These again give local points.

The local requirements are projective neighborhoods. At the marked primes they ask for a unit \(Z\) after primitive normalization and \(T_i/Z\equiv6\bmod p\) for the indicated \(i\). At two all three coordinates are odd, and at three \(Z\) is a unit. They can be realized together in the real interval by a rational point of height \(D^{O(1)}\). Here are the uniformity details.

* Projecting through \(P\) parametrizes the conic by three integral binary quadratics of height \(D^{O(1)}\). Explicitly, if \(Q\) is the ternary form and \(B\) its symmetric bilinear form, the parametrization at \(W=(x,y,0)\) is \(Q(W)P-2B(P,W)W\). It has no base point since \(P_Z\ne0\) and a smooth conic contains no line. The two forms \(T_1,Z\) have no common projective zero, as the conic equation would also give \(T_2=0\). Their resultant \(R_0\ne0\) has size \(D^{O(1)}\). For a primitive local parameter the common valuation of the three raw coordinates is at most \(v_p(R_0)\), by the homogeneous Bézout identities for the two forms.
* At each \(p\mid6D\) use a primitive local parameter over the specified local point. Congruence of both parameter coordinates modulo \(p^{1+v_p(R_0)}\) preserves the required projective residue after division by the common power of \(p\). The product \(M\) of these moduli is at most \(6D|R_0|\). Chinese remaindering gives both parameter coordinates modulo \(M\).
* In one of the two parameter charts \((x:y)=(z:1)\) or \((1:z)\) with \(|z|\le1\), the positive locus contains an interval of length \(D^{-O(1)}\). Indeed its boundary lies among the real roots of the forms \(Z,UZ\pm T_1,VZ\pm T_2\) and the endpoints of the chart. These have bounded degree and polynomial height. Distinct roots of their square-free product have separation \(D^{-O(1)}\), by the discriminant formula and the ordinary root bound (taking a square-free part in fixed degree preserves polynomial height). Approximate a vector of length \(D^{O(1)}\) in the direction of the interval midpoint by two integers in the required residue classes. Rounding each component incurs error at most \(M\), so a sufficiently long vector stays in the interval. Dividing its coordinates by their integer gcd preserves their projective residues, since one coordinate is a unit at every marked place.

Take a primitive integral triple from this parameter and choose its sign with \(Z>0\). The integer coordinates of the two pairs are \((UZ\pm T_1)/2\) and \((VZ\pm T_2)/2\). They have opposite parities within each pair, since both sums are odd. At three both sums are units. At \(p\mid uv\) the chosen difference is a unit in the pair with sum divisible by \(p\), and the other sum is a unit. At any remaining odd prime dividing both coordinates of the same pair one would have \(p\mid Z,T_i\). The conic gives \(p\mid T_j\) as well, contradicting primitive normalization. Thus both pairs are coprime.

At \(p\mid u\), writing \(u'=u/p\), the common \(N=UZ((UZ)^2+3T_1^2)/4\) gives

\[
 N/p^3\equiv (u')^3 Z^3\cdot (3/4)(T_1/Z)^2
             \equiv (3u' Z)^3\ne0\bmod p .
\]

The same calculation holds at \(p\mid v\). This proves the exact valuation and the local cube condition on \(d\), since \(N/p^3=d(q/p)^3\). The curve \(F_d\) is therefore isomorphic to \(F_1\) at these good primes. Its torsion assertion follows from the choice of split primes. The sums have ratio \((v/u)^3\), and precisely the primes of \(uv\) switch their divisibility of the two sums. Finally \(N\le D^{O(1)}\), \(\log D=O_a(k\log(2k))\), and \(D^3\mid N\). It follows that \(k\gg_a\log N/\log\log N\). [Conic parametrization for ratios of sums](Occupied%20quadratic%20characters%20on%20square-free%20cube%20sums.md#the-conic-and-its-square-free-values) · [Chebotarev density theorem, MIT lecture notes](https://math.mit.edu/classes/18.785/2021fa/LectureNotes28.pdf)

In the following 77-digit example the sums are in ratio \((20701/19729)^3\), where \(19729=109\cdot181\) and \(20701=127\cdot163\). The first two marked primes divide the first sum, and the other two divide the second. All four have exponent three in \(N\), and \(N/p^3\) is a nonzero cube modulo each.

~~~
N = 39298590948183288478041167308363765516455966778899582778609345656144325923975
(11934445089063696379132828, 33501004274744453266213847)
(30715736185239197204053976, 21771485561196370298168599)
~~~

The example has exactly these two unordered positive pairs, even allowing common factors. The certified factorization yields 4,096 possible primitive sums, six in the required interval, and two pass the square test. Checking all 48 possible coordinate gcds gives the full count. The infinite-family theorem guarantees the two specified pairs at each constructed integer. A uniform bound on the number of distinct choices made by all represented pairs remains open. [Exact example, exhaustive counts and finite-field certificate](../code/check_829_cube_classes.gp)
