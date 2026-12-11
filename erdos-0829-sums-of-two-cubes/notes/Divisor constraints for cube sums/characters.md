# Cyclotomic characters of representations with arbitrary common divisor

## Which marked points supply independent rank?

### Takeaway

For \(H=\log(2n)\), a cyclotomic degree \(m=2^k\asymp H/\log H\) separates all positive unordered representations by character. All but \((1+\omega(n))\exp(O(\log H/\log\log H))\) produce nontorsion points in distinct character spaces. This conclusion is unconditional.

### Cited findings

- In a finite-rank subgroup of \((\mathbb C^\times)^2\), the equation \(u+v=1\) has at most \(2^{8r+8}\) solutions, where \(r\) is the rank. [Beukers and Schlickewei, Theorem 1.1](https://webspace.science.uu.nl/~beuke106/s-units.pdf#page=1)
- Good reduction makes the prime-to-residue-characteristic torsion of an abelian variety unramified. [Milne, *Abelian Varieties*, Chapter IV, Theorem 3.5](https://www.jmilne.org/math/CourseNotes/AV.pdf#page=147)

### Inferences

For \(a^3+b^3=n\), choose \(a\ge b>0\), put \(s=a+b\), \(y_s=(a-b)/s\), and \(\gamma_s=4n/s^3=1+3y_s^2\). Each \(s\mid n\) determines its pair. On the smooth projective model of \(C_m:x^m=1+3y^2\), write \(P_s=(\gamma_s^{1/m},y_s)\), using the positive root. Set \(d=\varphi(m)=m/2,\ F=\mathbb Q(\zeta_m),\ L=F(p^{1/m}:p\mid2n),\ G=\operatorname{Gal}(L/F)\). Let \(\rho(x,y)=(\zeta_m x,y),\ \tau=\rho^d,\ A=\operatorname{im}(1-\tau)\subset J(C_m)\), and \(R_s=[P_s-\tau P_s]\). Then \(gR_s=\chi_s(g)R_s\) under the action of \(\mathbb Z[\zeta_m]\), with \(\chi_s(g)=g(x_s)/x_s\).

The \(d-1\) regular differentials \(x^{l-1}dx/y\), \(1\le l<d\), show that \(\dim A=d/2\). The primitive order-\(m\) eigenvalues occur once each in \(H^1(A,\mathbb C)\), so \(F\) acts with multiplicity one, \(\mathbb Z[\zeta_m]\) acts integrally, and \(\pi=1-\zeta_m\) has degree two.

If two characters agree, \((t/s)^{3/m}\in F\) is positive real. All its conjugates are real because \(F/\mathbb Q\) is abelian, and are among the two real \(m\)-th roots of a rational. Its square is rational. Since three is odd, every valuation of \(t/s\) is divisible by \(d=m/2\). The integral \(s\)'s in one character thus have the form \(s=s_0u^d\) for one \(d\)-power-free integer \(s_0\). The positive band \(n\le s^3\le4n\) confines \(u\) to an interval of length \(O(n^{2/(3m)}/m)\). Take the first power of two at least \((2/3+\epsilon)H/\log H\), for any fixed \(\epsilon>0\), and \(m\ge8\). For large \(n\) this length is less than one. Alternatively \(m>2\max_p v_p(n)\) gives separation from the valuations alone.

At a prime \(p\ge5\), inertia acts on \(x_s\) by some nontrivial root \(\eta\) precisely when \(m\nmid v_p(\gamma_s)\). Indeed \(F/\mathbb Q\) is unramified at \(p\). A fractional valuation \(v_p(x_s)\) forces ramification. Otherwise remove an \(m\)-th power of a uniformizer from \(\gamma_s\). Its remaining unit has an \(m\)-th root over an unramified extension by separability over the residue field and Hensel's lemma. The curve has good reduction there, since \(m\) is a power of two and \(x^m-1\) has distinct roots modulo \(p\). For a torsion \(R_s\), at a prime with nontrivial inertia the prime-to-\(p\) part is fixed by inertia and annihilated by \(1-\eta\), which divides two in \(\mathbb Z[\zeta_m]\). Two distinct such primes imply \(2R_s=0\). For \(y_s\ne0\), \(2P_s\sim2\tau P_s\) would give the hyperelliptic degree-two pencil with a ramified fiber at \(P_s\), although its abscissa is not a branch value. The diagonal \(y_s=0\) has \(\gamma_s=1\).

For \(e_p=v_p(n)\) put \(T=\{p\ge5:2e_p\ge m\}\). Outside \(T\cup\{2,3\}\) a nonzero valuation \(e_p-3v_p(s)\) is never a multiple of \(m\). If at most one good prime yields nontrivial inertia, all nonzero valuations of \(\gamma_s\) are therefore supported on \(\{2,3\}\cup T\cup\{p\}\) for one \(p\mid n\), or on this set without \(p\). In \(\mathbb Q(\sqrt{-3})\) the two numbers \((1\pm\sqrt{-3}y_s)/2\) sum to one and have product \(\gamma_s/4\). At every place outside this set their valuations are both zero, by the sum and product identities. The unit-equation bound therefore gives \((1+\omega(n))\exp(O(1+|T|))\) possible \(y_s\). Now \(\sum_{p\in T}\log p\le 2H/m=O(\log H)\), so \(|T|\ll\log H/\log\log H\) by the factorial lower bound on a product of distinct primes. For \(m>2\max e_p\), \(T=\varnothing\). Independently, at most \(m^2(1+(m-1)\omega(n))\) rational \(m\)-power classes of \(\gamma_s\) are ramified at at most one good prime, by choosing exponent residues at 2, 3 and one more prime.

The nontorsion survivors are independent over \(F\) by character orthogonality. Thus if \(M\) of them survive, \(\operatorname{rank}_{\mathbb Z} A(L)\ge dM\).

### Gaps

The separation scale is sharp for the divisor and size constraints alone. For large \(m=2^k\), take a continued-fraction convergent \(v/u\) to \(\sqrt2\) with \(C\sqrt m\le u\ll C\sqrt m\), possible by its bounded partial quotients. Put \(s=(\sqrt2u)^m,\ t=v^m\). A large fixed \(C\) makes \(s/t\) close enough to one that the intervals \([s^3/4,s^3]\) and \([t^3/4,t^3]\) overlap in length \(\gg s^3\). Choose a multiple \(n\) of \(\operatorname{lcm}(s,t)\le st\) in this overlap. Then \(\log n\sim(3/2)m\log m\) and \((t/s)^{3/m}\in F\), so these two candidate divisors have the same character. Their square conditions are unverified.

## How many congruences test actual division?

### Takeaway

Let \(\Gamma=A(L)/A(L)_{\rm tors}\) and saturate the **\(F\)-linear** span of the marks in \(\Gamma\), obtaining \(\Lambda\). If \(h=\omega(2n)\), then \(D=\dim_{\mathbb F_2}(\Lambda/\pi\Lambda)^G\ll h^2+mh+m\log(2m)\). Modulo \(\pi^j\), all signed subset sums have at most \(D\binom{h+j}{j-1}+j\) bits of variation, including actual torsion.

### Cited findings

- We use inflation–restriction, the bound by \(S\)-units and the class group for quadratic characters unramified outside \(S\), and finite-module Nakayama. [Milne, group cohomology](https://www.jmilne.org/math/CourseNotes/CFT.pdf) · [Milne, ideal classes and units](https://www.jmilne.org/math/CourseNotes/ANT.pdf) · [Nakayama’s lemma](https://stacks.math.columbia.edu/tag/00DV)

### Inferences

Since \(\pi\) is defined over \(F\) and has degree two, \(A[\pi]=\mathbb F_2\) with trivial absolute Galois action. In \(A(L)/\pi A(L)\to\Gamma/\pi\Gamma\) the kernel is \(T_0/\pi T_0\) for \(T_0=A(L)_{\rm tors}\), of size \(|T_0[\pi]|\le2\). Passing to invariants costs at most \(\dim H^1(G,\mathbb F_2)\le h\), and saturation injects \(\Lambda/\pi\Lambda\) into the free quotient. Kummer theory embeds the actual mod-\(\pi\) group in \(H^1(L,\mathbb F_2)\), with classes unramified away from the primes above \(6n\). Restriction from \(F\) onto the invariant classes has cokernel of dimension at most \(\dim H^2(G,\mathbb F_2)\le h(h+1)/2\). In fact \(G\) is an abelian two-group requiring \(h'\le h\) generators, and the product resolution or Künneth formula gives dimension \(h'+\binom{h'}2\). A descended class is unramified outside \(6n\) since inertia is unchanged there. The base-field squareclass dimension is \(\ll d(1+h)+\log |\mathrm{Cl}(F)|\). The cyclotomic discriminant has \(\log|\Delta_F|\ll m\log m\). Minkowski gives ideals of norm \(\le 2^d\sqrt{|\Delta_F|}\) representing every class. Counting ideals up to \(X\) by \(\sum_{k\le X}\tau_d(k)\le X(1+\log X)^{d-1}\) shows \(\log|\mathrm{Cl}(F)|\ll m\log(2m)\).

Complete \(\mathbb Z[\zeta_m]\) at \(\pi\). The DVR-linear dual of \(\Lambda\) has \(D\) group-ring generators by Nakayama and duality of invariants and coinvariants modulo \(\pi\). For \(h\) generators \(g_l\), write \(\chi_i(g_l)=1+\pi b_{il}\). In \(\prod_l(1+\pi b_{il})^{e_l}\), a multi-index of degree \(t<j\) needs just \(j-t\) bits in a row, since the residue field is \(\mathbb F_2\). Summing gives \(\sum_{t<j}(j-t)\binom{h+t-1}{t}=\binom{h+j}{j-1}\). The actual group adds at most \(j\) bits because \(|T_0/\pi^jT_0|=|T_0[\pi^j]|\le2^j\). More marks than the resulting bit count force a signed \(\pi^j\)-divisible sum by comparing subsets, and using only nontorsion survivors makes this sum nontorsion.

### Gaps

The group-ring bound controls existence of a divisible sum. It does not force a small number of nonzero coefficients. At the separation scale the printed \(D\) is \(O(H^2/(\log H)^2)\), using \(h\ll H/\log H\).

## At what depth can a cyclotomic division decrease height?

### Takeaway

All the marks already agree modulo \(\pi^2\) up to one common two-torsion point. For any signed combination of distinct-character marks, the first attainable height decrease by inverting a generator of \((\pi)^j\) is at \(j=d/2=m/4\).

### Cited findings

- The canonical height of the Jacobian polarization is Galois invariant, quadratic and invariant under automorphisms of the curve. [Milne, *Abelian Varieties*](https://www.jmilne.org/math/CourseNotes/AV.pdf)

### Inferences

Let \(B=(1,0)\) and \(U=\sum_{i=0}^{d/2-1}\rho^{2i}\). Then \((1+\tau)U=0\) on \(J\): the norm for \(\langle\rho^2\rangle\) factors through the Jacobian of \(u^2=1+3y^2\), a genus-zero conic. Hence \(U(J)\subset\ker(1+\tau)^0=A\) and
\[
 R_s-R_B=(1-\rho^2)U[P_s-B]\in\pi^2 A(L).
\]
The ideal \((1-\zeta_m^2)\) is \((\pi)^2\), and \(R_B\) has order two as a difference of distinct Weierstrass points. After adjoining \(\sqrt{-3}\), use the \(\rho\)-fixed \(B_0=(0,\sqrt{-1/3})\) and eliminate that correction. In the original field, for \(j\ge3\) one may test instead \(U[P_s-B]\) to depth \(j-2\), along with subset parity, giving at most \(D\binom{h+j-2}{j-3}+(j-2)+1\) bits sufficient to force the original division. The transformed marks remain character vectors modulo torsion.

For every \(\beta\in F\) and distinct-character combination \(V=\sum c_sR_s\) with \(c_s\in\mathbb Q\),
\[
 \widehat h(\beta V)= d^{-1}\operatorname{Tr}_{F/\mathbb Q}(\beta\bar\beta)\,\widehat h(V).
\]
On a single mark the quadratic form in \(\beta\) is invariant under \(\zeta_m\), hence a sum of multiples of \(|\sigma\beta|^2\) over conjugate embedding pairs. Since every absolute Galois conjugate of \(R_s\) is \(\rho^a R_s\), all multiples coincide. Cross terms vanish after averaging over \(G\), because \(\rho\) acts isometrically and the character quotients are nontrivial.

The power basis is orthonormal for the normalized trace form. For \(1\le j\le d\) and \(\beta\in\pi^{-j}\mathcal O_F\) of exact \(\pi\)-valuation \(-j\), the coefficient parity vector of \(2\beta\) has exact root multiplicity \(d-j\) in \(\mathbb F_2[X]/(X+1)^d\). A word of exact multiplicity \(t\) has weight at least \(2^{\mathrm{popcount}(t)}\). Write \(P=P_0+X^{d/2}P_1\). If \(t<d/2\), apply induction to \(P_0+P_1\), whose weight is at most the combined weight. Otherwise \(P_0=P_1\), and induction doubles the weight bound at \(t-d/2\). Thus the normalized trace norm is at least \(2^{\mathrm{popcount}(d-j)}/4=d/(4\cdot2^{\mathrm{popcount}(j-1)})\). This is at least one when \(j<d/2\). At depth \(d/2\), \((1-i)^{-1}\) attains \(1/2\). Already \(\pi^{-1}=(1+\cdots+\zeta_m^{d-1})/2\) attains \(m/8\), an increase for \(m>8\).

### Gaps

A fixed-degree alternative assumes uniformity for the genus-three twists \(\gamma u^8=1+3y^2\). For \(m=8\) a character accounts for at most two rational eighth-power classes, because \(F\cap\mathbb R=\mathbb Q(\sqrt2)\). In each class the distinct marked sums give different rational abscissas \(u\) on one such twist. Thus the conjecture bounds repetitions at fixed \(m\), including arbitrary common divisors. A proof still needs to exclude large collections of occupied classes all of whose forced divisible sums have long support.
