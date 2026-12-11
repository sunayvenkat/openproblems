# A two-sided elliptic height model at every place

There are arbitrarily large positive square-free represented integers \(d\), square-free multipliers \(m\) supported on split primes, rank-\(r\) lattices \(\Lambda\), and group homomorphisms
\[
   \iota_v:\Lambda\longrightarrow F_d(\mathbb Q_v),
   \qquad F_d:u^3+v^3=d,
\]
at **every** place \(v\) of \(\mathbb Q\), with the following properties. Write \(\phi(u,v)=(-uv,u^3)\) on \(E_d:Y^2-dY=X^3\). For \(z\ne0\), let \(W(z)\) be the product of the local denominator prime powers, i.e. the square root of the denominator ideal of the local abscissas \(X(\phi\iota_p z)\). This product is finite. Let \(\lambda_\infty\) be the archimedean Néron function of the origin on the fixed curve \(E_1\), evaluated after the real scaling of \(\phi\iota_\infty z\).

* A positive definite quadratic form \(H\) satisfies
  \[
     H(z)=\tfrac13\log d+\lambda_\infty(z)+\log W(z)+O(1)
     \qquad(0\ne z\in\Lambda)
     \tag{1}
  \]
  with an absolute additive bound, simultaneously on every multiple and every sum and difference. In particular the limit of the right side at \(kz\), divided by \(k^2\), is exactly \(H(z)\).
* The **entire** set \(W(z)\mid m\) is a signed set of shortest vectors. Choosing one sign for each leaves at least \(\exp(c\sqrt r)\) elements with both real Fermat coordinates positive and with distinct divisors \(W(z)\mid m\). Here \(\log d\asymp r^2\), \(\log m=r^{O(1)}\), and the actual cubic-isogeny Selmer dimension of \(d\) is at least \(r\).
* Every nonmarked vector, up to sign, has a designated prime outside \(m\) at exact depth one. These primes are distinct. For those vectors the error in (1) may in fact be bounded by \(C\exp(-cH(z)/\sqrt r)\).

The maps supply local points of one and the same rational cubic, with all group operations inside each completion. Both Fermat coordinates of every nonzero vector are ideles, being nonzero at every place and units at all but finitely many primes. The real points may all be chosen outside \(F_d(\overline{\mathbb Q})\). The scalar relation (1) approximates the height decomposition. The coordinate product formulas would recover actual integer pairs, as shown below.

Formula (1) is within an absolute constant of the sum of the genuine canonical local heights on \(E_1\) at **all** places. At a finite prime, let \(k_p\) be the common denominator exponent of \(u_p,v_p\) (zero if integral). The scaled abscissa is \(X'=-u_pv_p/d^{2/3}\). For \(p\mid d\), the two valuations are equal and nonpositive, since an unequal minimum would make \(v_p(d)\) a multiple of three. At other primes a pole of either coordinate forces equal poles. Thus \(\tfrac12\log^+|X'|_p=(k_p+v_p(d)/3)\log p\). This also identifies \(k_p\) with the formal depth counted on \(E_d\). The model \(E_1\) has good reduction except at three, so this naive local height is canonical at every other finite place. For uniformity of the bounded correction at three, observe that all cube roots of rational \(3\)-adic numbers lie, up to a factor in \(\mathbb Q_3\), in a single finite extension obtained from \(\mathbb Q_3^\times/\mathbb Q_3^{\times3}\), and on the fixed curve the local height difference extends continuously across the origin. This correction can instead be included in the residual below, giving the same exponential approximation for the genuine adelic sum at unmarked vectors.

## Starting lattice and prime levels

Use the [local cubic construction](local-elliptic-obstruction.md) with \(r\equiv1\bmod3\) prime, \(h=2\lfloor\sqrt r/4\rfloor-1\), \(J=3r^4\). Put \(b=(\log d)/3\), \(A=J\log Y\) and \(H(z)=(A+b)\|z\|_2^2/h\). The prime-selection exponent in that construction can be any sufficiently large fixed constant. We take \(A\ge r^{C_0}\) for a sufficiently large absolute \(C_0\), while \(A\) and \(\log m\) remain polynomial in \(r\). Its seed \(P_0=(a_0,b_0)\) has positive primitive integer coordinates, infinite order and cube sum \(d\).

The lattice \(\Lambda\subset\mathbb Z^r\) has minimum squared length \(h\). Its signed shortest vectors are exactly the binary weight-\(h\) vectors in the selected power-sum class and their negatives. Indeed \(e(z)=\sum z_i/h\) is integral. At \(e=0\) the Craig-lattice minimum is at least \(h+1\). Otherwise \(\sum z_i^2\ge\sum|z_i|\ge h|e(z)|\), with equality at \(h\) only in the binary slice and its negative. The existing homomorphisms at the primes of \(m\) are kept. Write \(F_0(z)\) for their first-level log weight. For a mark \(F_0=A+O(1)\), with no higher levels. For \(z\notin r\Lambda\), \(F_0(z)\le(1+1/(4h))(A+1)\), and in \(r\Lambda\) it is at most \(r(A+1)\). The combined logarithm of their higher levels is \(O(r\log(2r\|z\|_2))\). These are the estimates in the [construction of the lattice and norm bound](adaptive-clearing.md#a-divisor-model-satisfying-the-sharp-quadratic-height-comparison). The original construction also tests the candidate discriminants at the prime factors and all primes up to a growing threshold. Those same integer tests have local witnesses. The all-place denominator construction allows the coordinate sum of its own local point to vary from place to place.

## Algebraic linear forms available at every prime

Take a totally real multiquadratic field \(K\) generated by square roots of \(s\) distinct small primes, choosing \(16(r+1)\le 2^s<32(r+1)\). Its Galois group is \((\mathbb Z/2)^s\). The decomposition group \(D\) of a rational prime has at most eight elements because the square-class group of \(\mathbb Q_p\) has order four for odd \(p\) and eight for \(p=2\). Thus \(L_D=K^D\) has degree at least \(r+1\) and embeds in \(\mathbb Q_p\). There are \(O(r^3)\) possible \(D\) since each is generated by at most three elements. For each \(D\) choose \(r\) nontrivial square-root monomials \(\alpha_{D,i}\) from the characters trivial on \(D\). They and \(1\) are rationally linearly independent. All their conjugates have logarithmic size \(O((\log(2r))^2)\), even using Bertrand's bound for the first \(s\) primes. Write
\[
    B_D(z)=\sum_{i=1}^r z_i\alpha_{D,i}.
\]
For each \(p\), fix the corresponding local embedding and denote its value by \(B_p(z)\). Every linear form is integral and irrational at each nonzero integer vector in the sense that \(B_p(z)\notin\mathbb Q\). Across **all** primes,
\[
     \sum_p v_p(B_p(z))\log p
     \le\sum_D \log|\operatorname{Norm}_{L_D/\mathbb Q} B_D(z)|
     \ll r^{C_1}(1+\log(2T)),\qquad T=\|z\|_2 .
     \tag{2}
\]
The norm bound follows by multiplying the bounds at the \(O(r)\) archimedean embeddings in each field. The use of several fields ensures a local embedding even at ramified primes.

For the real homomorphism choose a rational angle \(\theta_0\) in the positive Fermat arc. Put \(\theta(z)=\theta_0 e(z)+\sum_j t_jz_j\bmod1\), with independent \(t_j\) uniform in \([-c/h,c/h]\). Choose \(c>0\) small so that every positive mark stays in a fixed closed positive subarc. For any fixed \(z\ne0\), conditioning on all but one nonzero coefficient gives
\(\Pr(\|\theta(z)\|_{\mathbb R/\mathbb Z}<\delta)\ll h\delta\). Taking \(\delta=(C h r(2+T))^{-4r}\) and summing over lattice vectors shows that a single choice satisfies \(-\log\|\theta(z)\|\ll r\log(3rT)\) for all \(z\ne0\). Almost surely none of the countably many nonzero images belongs to the countable set \(F_d(\overline{\mathbb Q})\). Take a choice with both properties, which in particular is injective. The real isogeny has trivial real kernel, and on the fixed curve the local height equals \(-\log\|\theta\|+O(1)\) near the origin and is continuous elsewhere. Thus \(\lambda_\infty\) is bounded below absolutely and bounded on the marks. [Silverman, local heights, Chapter VI](https://www.math.brown.edu/johsilve/ATAECHome.html)

## Denominator contributions at the remaining primes

First treat every prime \(p\mid 6d\) and every \(p\le C h^2\), with \(C\) a sufficiently large absolute constant. Their number and the sum of their logarithms are polynomial in \(r\). Let \(Q_0=\phi P_0\), let \(N_p\) be the order of \(Q_0\) modulo the second formal subgroup of \(E_d(\mathbb Q_p)\), and write its nonzero formal logarithm as
\(\log_{E_d}(N_pQ_0)=p^{c_p}u_p\), with \(u_p\in\mathbb Z_p^\times\). Send \(z\) to
\[
   [e(z)]P_0+\widehat\phi\!\left(\exp_{E_d}(p^2u_p B_p(z))\right),
\]
where \(\widehat\phi\) is the dual isogeny. The formal logarithm is an isometry on the second formal group for all \(p\). If \(N_p\nmid e(z)\), the image under \(\phi\) has depth at most one. Otherwise its formal logarithm, divided by \(u_p\), is
\[
          (e(z)/N_p)p^{c_p}+3p^2 B_p(z).
\]
This is nonzero. If the two summands have different valuations, or \(e(z)=0\), the depth is at most \(2+v_p(3)+v_p(B_p(z))\). If the valuations agree and \(e(z)\ne0\), then \(c_p\log p\le (2+v_p(3))\log p+\log|\operatorname{Norm} B_D(z)|\). Also \(|e(z)/N_p|\le |e(z)|\ll\sqrt r T\). Taking the norm of the last displayed algebraic integer now bounds the depth times \(\log p\) by \(r^{O(1)}(1+\log(2T)+\log p)\). Thus all these primes together cost \(r^{O(1)}(1+\log(2T))\) at every vector. They cost zero on the marks since \(e=\pm1\), the seed has integral \(\phi\)-coordinates, and the perturbation is in the second formal group. [Silverman, formal logarithm and reduction, Chapters IV and VII](https://www.math.ens.psl.eu/~obenoist/refs/Silverman.pdf)

At each other good \(p\nmid m\) use the group \(G_p=\phi(F_d(\mathbb F_p))\simeq\mathbb Z/a_p\times\mathbb Z/b_p\), with \(a_p\mid b_p\), \(a_pb_p\asymp p\), and \(a_p\mid p-1\). These facts follow from Hasse, the degree-three kernel and the Weil pairing. The finite group order is prime to \(p\). Indeed \(E_d\) has rational three-torsion, and for \(p\ge7\) the only possible positive multiple of \(p\) in its Hasse interval is \(p\). At the inert primes the order is also directly \(p+1\). Every finite group element used below therefore has a prime-to-\(p\) torsion lift on \(F_d(\mathbb Q_p)\). [Weil pairing and reduction](https://www.math.ens.psl.eu/~obenoist/refs/Silverman.pdf)

For each of the \(r\) ambient coordinates select its image independently, uniform in the small factor and uniform in \(\{1,\ldots,\lfloor b_p/(2h)\rfloor\}\) in the large one. Since \(b_p\gg\sqrt p\), the interval is nonempty here. Every positive mark lies outside the kernel, since its \(h\) selected residues have a sum strictly between zero and \(b_p\). For \(z\ne0\), let \(g=\gcd(z_1,\ldots,z_r)>0\). The probability of a hit in the small factor is \(\gcd(a_p,g)/a_p\). Conditioning on all but a nonzero coordinate \(z_j\) in the large factor, the solutions in the interval are in one residue class modulo \(b_p/\gcd(b_p,z_j)\), or there are no solutions. Hence the probability of a hit in both factors is
\[
   \ll (T+h)\gcd(p-1,g)/p. \tag{3}
\]

For \(p>P_0=(C(2+r))^{8(r+2)}\), condition on maps which send all nonzero vectors of length at most \(t_p=p^{1/(4(r+2))}\) outside the three classes \(O,(0,0),(0,d)\). This event has probability at least \(1/2\), since (3) also bounds the probability of any specified class by the same interval count, using \(g\le T\), and the bound \((1+2t_p)^r\) for the size of the ball. Thus (3) still holds up to a factor two. Keep the choices independent between primes. At \(z\) only primes \(p\le P(T)=\max(P_0,T^{4(r+2)})\) can contribute. The expected first-level sum is
\[
 \ll (T+h)\tau(g)\log^2(2P(T))\ll r^{C_2}T^2 .
\]
For the first bound use \(\gcd(p-1,g)=\sum_{j\mid(p-1,g)}\varphi(j)\), and sum \(1/(1+kj)\) for \(1\le k\le P(T)/j\), replacing \(\log p\) by \(\log P(T)\). For the second use \(\tau(g)\le2\sqrt T\) and \(\log P(T)\ll r\log(3rT)\).

There is one realization in which this first-level sum is at most \(H(z)/(1000h)\) simultaneously for all nonzero \(z\in\Lambda\). Each independent summand is between zero and \(M_T=\log P(T)\). If their sum is \(F\), then \(\mathbb E\exp(F/M_T)\le\exp((e-1)\mathbb EF/M_T)\), by convexity on \([0,1]\). With \(A\ge r^{C_0}\) sufficiently large, the probability of exceeding the proposed bound is at most \(\exp(-cAT^2/(h^2 r\log(3rT)))\). On dyadic shells these probabilities sum to less than one, even after counting all integer vectors by \((1+4T)^r\).

Realize these ordinary maps by the sum of the chosen torsion lifts on \(F_d\), plus \(\exp_{F_d}(pB_p(z))\). At good \(p\nmid3\), \(\phi\) is an isomorphism on formal groups. Thus a hit has denominator depth \(1+v_p(B_p(z))\), and other vectors have depth zero. Formula (2) controls all deeper levels, including after the replacements below.

## Filling the remaining height

Process all unsigned unmarked vectors in order of increasing Euclidean length, breaking ties arbitrarily. At step \(i\), write \(x=ku\) with \(u\) primitive in \(\Lambda\), \(k\ge1\), and \(T=\|x\|_2\). Construct a cyclic kernel \(K_i\) meeting \(\mathbb Z u\) in \(k\mathbb Z u\), and containing no vector off that line of length below \(B_i=100hi^2T\). To do so, choose an integral homomorphism \(\ell:\Lambda\to\mathbb Z\) with \(\ell(u)=1\), and impose \(\ell=0\bmod k\). Take a prime \(q>\max(k,2T B_i,(1+2B_i)^r)\) within twice this bound after rounding. Impose a second linear congruence mod \(q\) using an ambient functional annihilating \(u\). For each nonparallel vector of length below \(B_i\), some nonzero minor with \(u\) has absolute value \(<q\), so a uniformly random such functional annihilates that vector with probability \(1/q\). A union bound gives the desired functional. The combined quotient embeds in the cyclic group of order \(kq\), with order exactly \(k\) on the distinguished ray.

We shall assign a new prime with log weight near the residual
\[
  w_i=H(x)-b-\lambda_\infty(x)-\log W_{\rm current}(x).
\]
Here the current system includes the initially chosen maps at every prime and the replacements already made. For all sufficiently large \(r\),
\[
             cH(x)/h\le w_i\le H(x)+C . \tag{4}
\]
The upper bound uses the absolute lower bound for \(\lambda_\infty\). For the lower bound, each previous auxiliary first-level weight is at most \(H(x_j)+C\). If \(x\) is off the ray of \(x_j\) and is hit by that kernel then \(T\ge B_j\), so its weight is at most \(2 H(x)/(100hj^2)^2\), giving a total cost below \(H(x)/(1000h)\). For a primitive unmarked \(x\) there are no previous rays parallel to \(x\), and its squared length is at least \(h+1\). The bound on \(F_0\) therefore leaves at least \(c'H(x)/h\) after subtracting \(b\). For \(k\ge2\), previous auxiliary first-level weights on the same ray cost at most
\[
       \sum_{j\mid k,\ j<k}(H(ju)+C)
       \le (\pi^2/6-1)H(x)+O(k).
\]
If \(x\notin r\Lambda\), the initial first levels in \(m\) cost at most \((1+1/(4h))(A+1)\le0.26H(x)\), using \(H(x)\ge k^2(A+b)\). If \(x\in r\Lambda\), primitivity of \(u\) gives \(r\mid k\), and that cost is at most \(r(A+1)\le 2H(x)/r\). In both cases there is a fixed proportional margin. Apart from the bounded fraction in the probabilistic estimate, all other costs (the archimedean term, small primes and deeper layers including auxiliary primes) are \(r^{O(1)}(1+\log(2T))\). Increasing \(C_0\) absorbs them into the margins uniformly for \(T\ge\sqrt h\). This proves (4) by induction.

For a new prime choose \(p\equiv-1\bmod \operatorname{lcm}(3,kq)\) with
\[
         w_i-O(e^{-w_i/100})\le\log p\le w_i.
\]
For the uniform prime estimate, take \(X=e^{w_i}\), \(h'=X^{99/100}\), \(Q=\operatorname{lcm}(3,kq)\). Thorner–Zaman's Theorem 1.1 applies to an arbitrary reduced residue class. Its (1.2) with exponent \(1/2\) and its (1.7) give \(\lambda\gg Q^{-1/2}\), including the case of an exceptional zero. The elementary bounds \(i\le(1+2T)^r\) and \(\log Q\ll r^2\log(3rT)\le\sqrt{w_i}\) follow from (4) for sufficiently large \(C_0\). Uniformly throughout this range, \(\lambda h'/\varphi(Q)\gg X^{0.99}\exp(-3\sqrt{\log X}/2)>X^{0.95}\) for large \(X\). This exceeds the threshold \(X^{32/37+1/25}\), using the more restrictive of the theorem's two values of \(\theta\) and taking \(\epsilon=1/25\). Its relative error is \(O(\exp(-c(\log X/\log\log X)^{1/3}))\). Thus each reduced class has \(\gg X^{0.9}/\log X\) primes in \((X-X^{0.99},X]\). This count exceeds \(i\), so earlier replacements can be excluded. Also \(-\log(1-X^{-1/100})\le2X^{-1/100}\), giving the displayed logarithmic accuracy. The prime exceeds \(d,P(T)\) and \(|\operatorname{Norm} B_D(x)|\) for every \(D\). [Thorner and Zaman, Theorem 1.1 and (1.2), (1.7)](https://arxiv.org/html/2108.10878#S1.SS1)

At this inert prime \(F_d(\mathbb F_p)\) has order \(p+1\) (cubing is bijective), is cyclic (the small invariant divides \(\gcd(p+1,p-1)=2\), and there is just one nontrivial rational two-torsion point), and \(\phi\) has trivial rational reduction kernel. Use a torsion lift of order \(kq\) to realize the chosen cyclic quotient and add \(\exp_{F_d}(pB_p(z))\). This replaces a background prime where the previous map gave zero denominator at every vector of length \(\le T\). The new prime contributes exactly \(\log p\) at \(x\), because \(p\) exceeds the relevant norm. It contributes nothing to previously processed vectors or to the marks, by the construction of \(K_i\). For any later vector the remaining background first levels can only decrease, which justifies their use in (4). Higher levels from all good background and replacement primes together still satisfy (2).

Every vector is fixed after finitely many steps. At an unmarked vector the final error is at most \(C e^{-w_i/100}\), as claimed. At a mark the archimedean height stays bounded, the only denominator primes are the original primes in \(m\), and their weight is \(A+O(1)\). This proves (1) and the full multiplier fiber assertion.

For completeness, the Fermat coordinates at each vector \(z\ne0\) are nonzero ideles. The nonzero formal logarithm in each good-prime map gives local points of infinite order. In the small-prime construction, multiplying by \(N_p\) gives a formal logarithm equal to \(u_p\) times a nonzero irrational algebraic number. The real map is injective. Thus no coordinate is zero. At large good primes outside the replacements the background avoids the origin and both axis images at every fixed vector. For a replacement belonging to \(ku\), any reduction to one of these three-torsion points has zero component modulo its auxiliary \(q>3\). A fixed nonparallel \(z\) is excluded from that congruence once \(B_i>\|z\|_2\). If \(z=ju\) on the same primitive ray, the reduction has order \(k/\gcd(k,j)\), which divides three only for the finitely many \(k\mid3j\). Therefore both coordinates are units almost everywhere.

This gives a precise global condition beyond the model. Write the two components of a marked local point as \((u_v,v_v)\). Every \(m u_p,m v_p\) is \(p\)-integral, and their finite-valuation products \(A_1=\prod_p p^{v_p(m u_p)}\), \(A_2=\prod_p p^{v_p(m v_p)}\) are positive integers. The two multiplicative product formulas for these coordinates would give \(m u_\infty=A_1\) and \(m v_\infty=A_2\). The real Fermat equation would give \(A_1^3+A_2^3=dm^3\), with distinct positive real configurations yielding distinct integer pairs. This step converts local data to a positive integer representation and fails for the transcendental real coordinates in the construction.

## Arbitrarily small uniform error in the full local-height sum

For each fixed \(B>0\), the example can be chosen so that the **sum of the genuine canonical local heights at all places** differs from one quadratic form by \(O(\exp(-r^B))\) at every nonzero vector, including all marks. The bounds \(\log m=r^{O_B(1)}\) and \(\exp(c\sqrt r)\) marks still hold.

In the prime selection for \(m\), narrow the common interval by the factor \(\exp(-2r^B)\). This costs at most \(O(r^B)\) in the logarithm of the number of pigeonhole cells. Taking \(\log Y\) to be of a sufficiently large fixed polynomial order in \(r\), as permitted in the initial prime selection, retains the required primes and gives \(F_0(z)=A+O(\exp(-2r^B))\) on every mark. Restrict each real perturbation to \([-c e^{-2r^B}/h,c e^{-2r^B}/h]\). Its loss in the simultaneous lower bound on \(\log\|\theta(z)\|\) is polynomial in \(r\), since the small-ball calculation permits \(\delta=e^{-3r^B}(C h r(2+T))^{-4r}\). The smoothness of the fixed real local height near \(\theta_0\) gives the same archimedean height on the marks to error \(O(e^{-2r^B})\).

At three the bounded correction to the naive local height is constant on cosets of a sufficiently deep formal subgroup, uniformly in cube-free \(d\). Indeed the finitely many local cube classes admit representatives of the same \(3\)-adic valuation, so all necessary changes of scale between \(E_d\) and the representative curves are by units. Work in one finite extension also giving the fixed \(j=0\) curve \(E_1\) good reduction. In good coordinates the local height is \(\tfrac12\log^+|x_{\rm good}|\) up to a normalization constant. The difference from the original naive height is continuous (including at the origin) with values in a translate of a discrete subgroup of \(\mathbb R\), since both abscissas lie in the one fixed local field. On each of the finitely many compact local groups it is therefore constant on cosets of an open subgroup. In the small-prime formula replace \(3^2\) by \(3^j\) at three, for a sufficiently large fixed \(j\). Then this correction is identical at the seed and every mark, using its evenness for the negative marks. This fixed change leaves the estimates above valid. [Silverman, potential good reduction and the local height formula](https://www.math.brown.edu/johsilve/ATAECHome.html)

Add the seed's correction at three and \(\lambda_\infty(\theta_0)\) to the coefficient \(A+b\) in \(H\). These are bounded shifts, so the strict margins in (4) persist. Subtract the actual correction at three when computing every residual. At unmarked vectors the short-interval prime still gives error \(O(e^{-cH(z)/h})\), bounded by \(O(e^{-r^B})\) after increasing \(C_0\). At the marks the two preceding approximations give the same uniform bound.
