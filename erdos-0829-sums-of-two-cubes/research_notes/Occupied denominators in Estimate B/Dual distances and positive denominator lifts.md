# Dual distances and positive denominator lifts

Let \(d>0\) be cube-free and work in a torsion-free rational Mordell–Weil subgroup \(\Gamma\) of rank \(r>0\) on \(F_d:x^3+y^3=d\). Use \(h(P)=3\widehat h(P)\) as squared Euclidean length on \(V=\Gamma\otimes\mathbb R\), and \(W(P)\) for the reduced denominator. Put \(K_q=\{O\}\cup\{P\in\Gamma:q\mid W(P)\}\). This is a full lattice. The real period coordinate \(\alpha:\Gamma\to\mathbb R/\mathbb Z\) takes a positive point to \(I=(1/3,2/3)\), and takes each nonzero rational point to an irrational number. Choose any \(a\in V\) with \(\alpha(P)=\langle a,P\rangle\bmod1\). Changing the lift changes \(a\) by \(\Gamma^*\). [Denominator subgroups, the height and the positive arc](A%20positive%20point%20carrying%20a%20multiplier.md#a-finite-character-or-a-positive-common-multiple)

## The least positive height and a distance in the dual lattice

Define
\[
 L_q=\min\{\sqrt{h(P)}:P\in K_q,\ \alpha(P)\in I\},\qquad
 d_q=\operatorname{dist}(a,K_q^*).
\]
Both are positive and finite. For an absolute \(C\),
\[
                         1/3\ \le L_qd_q\le Cr.                         \tag{1}
\]
In particular one character \(\chi_q\) of \(\Gamma/K_q\) works at **all heights simultaneously**:
\[
 \|\alpha(P)-\chi_q(P\bmod K_q)\|_{\mathbb T}\le d_q\sqrt{h(P)}
                                      \le Cr\sqrt{h(P)}/L_q .
\]
If every finite character has error exceeding \(\eta\) somewhere in \(h(P)\le U\), there is a positive point carrying \(q\) with \(h(P)\le C^2r^2 U/\eta^2\). No factor involving the reduction index enters this estimate. For \(H=\max(3,\log(2dm^3))\), along a sequence the failure of polynomial-height positive transfer for \(m\) is equivalent to \(d_m=H^{-\omega(1)}\), since the descent rank is \(O(H)\). The nearest dual vector chooses the character independently of the desired accuracy and of the height cutoff.

Here is a proof. For a lattice \(K\) and real \(a\) set
\[
 b=\sup_{0\ne k\in K}\frac{\|\langle a,k\rangle\|_{\mathbb T}}{\|k\|}.
\]
One has \(b\le\operatorname{dist}(a,K^*)\le Crb\). For the second inequality use Poisson summation with \(\rho_s(L+x)=\sum_{u\in L+x}e^{-\pi\|u\|^2/s^2}\). If \(Y\in K\) has mass proportional to \(e^{-\pi s^2\|Y\|^2}\), then
\[
 \rho_s(K^*+a)/\rho_s(K^*)=\mathbb E\cos(2\pi\langle Y,a\rangle),
 \qquad \mathbb E\|Y\|^2\le r/(2\pi s^2).
\]
For the moment bound \(s^r\sum_{Y\in K}e^{-\pi s^2\|Y\|^2}\) is a positive constant times \(\sum_{x\in K^*}e^{-\pi\|x\|^2/s^2}\), increasing in \(s\). Differentiate. The ratio is therefore at least \(1-\pi r b^2/s^2\). On the other hand it is at most
\[
     2^{r/2}\exp[-\pi\operatorname{dist}(a,K^*)^2/(2s^2)].
\]
Indeed peel half the exponent off each translated term, use \(\rho_{\sqrt2s}(K^*+a)\le\rho_{\sqrt2s}(K^*)\) by Poisson, and use Poisson again for \(\rho_{\sqrt2s}(K^*)\le2^{r/2}\rho_s(K^*)\). Taking \(s^2=2\pi r b^2\) proves the claim (the case \(b=0\) is immediate). This is the point-to-lattice form of Euclidean transference; the Gaussian argument is included to specify the dimension dependence. [Fourier analysis on a flat torus](https://cims.nyu.edu/~regev/papers/embeddingtori.pdf)

Now take \(K=K_q\). For any \(0\ne k\in K\), put \(u=\|\alpha(k)\|_{\mathbb T}\). If \(u>1/3\), \(k\) is positive. Otherwise \(j=\lfloor1/(3u)\rfloor+1\) has \(1/3<ju<2/3\), and either sign has the same positivity. In both cases a positive multiple has length at most \(\|k\|/u\). Thus \(b\le1/L_q\). A minimizing positive point gives \(b\ge1/(3L_q)\). This proves (1). A nearest vector \(y\in K_q^*\) defines \(\chi_q(P)=\langle y,P\rangle\bmod1\). The last height assertion follows by testing it throughout the ball.

**Exact occupation cutoff.** The positive minimum also gives an exact test on every divisor:
\[
 q\text{ is occupied in }\Gamma\quad\Longleftrightarrow\quad
     L_q^2\le(\log d)/3+\log q+\tfrac1{12}\log(27/16).                \tag{2}
\]
At a positive point of denominator \(w\) the height lies between \((\log d)/3+\log w-(\log3)/4\) and \((\log d)/3+\log w+\log(27/16)/12\). At \(w\ge2q\) the lower endpoint strictly exceeds the cutoff. The upper endpoint at \(w=q\) gives the converse. Thus Estimate B counts the \(q\mid m\) meeting (2); the factor \(Cr\) in (1) does not resolve the additive gap in (2). [Exact positive height interval and the correction at three](../../notes/Four%20primitive%20points%20and%20their%20signed%20halves.md#an-exact-height-interval)

There is a directly checkable transfer criterion even if the known point carrying \(m\) is signed. Uniformly on the real circle away from \(O\), the difference between the normalized archimedean height and \((\log d)/3-\log\|\alpha(P)\|_{\mathbb T}\) is bounded by an absolute constant. Indeed scaling to \(F_1\) removes the twist term, and the logarithmic singularity cancels at \(O\). The finite correction at 3 is bounded as well. For every nonzero \(S\in K_m\) this gives
\[
 L_m^2\ll h(S)\exp\{2(h(S)-(\log d)/3-\log W(S))\}.
\]
Use the first positive multiple estimate in the proof of (1). In particular, if a positive witness of denominator \(q\mid m\) has reduction order \(k\) and \(k^2h(P)\le(\log d)/3+\log m+B\log H\), a positive common multiple has height \(O(H^{1+2B})\) for fixed \(B\ge0\). One uses \(S=kP\), whose denominator is divisible by \(m\). Thus failure of transfer forces a superlogarithmic height excess for **every** polynomial-height signed carrier, even when measured against its own larger denominator. [Real local height and its normalization](../../notes/Four%20primitive%20points%20and%20their%20signed%20halves.md#an-exact-height-interval)

## A small family of characters detects residues far from the height ball

Write \(A=\Gamma/K_m,\ J=|A|\). Fix \(R>0,\ \eta=1/100\). Assume a base character \(\chi_0\) approximates \(\alpha\) to within \(\eta\) on \(\|P\|\le R\). There exist \(O(1+\log J)\) characters, each approximating \(\alpha\) to within \(2\eta\) on that ball, with the following properties:

* Every residue with a positive lift of length at most \(R\) passes every test, where passing means that the character value lies in \(I_{2\eta}=[1/3-2\eta,2/3+2\eta]\).
* Every residue passing all tests has a signed rational lift of length at most \(CrR\). Equivalently, its least signed height is at most \(C^2r^2R^2\). The same representative must pass all the tests for a denominator profile to survive.

To prove this, sample \(y\in K_m^*\) with mass proportional to \(e^{-\pi s^2\|y\|^2}\), where \(s=1000\sqrt r R\). For \(\|y\|\le\eta/R\) add both characters \(\chi_0\pm\langle y,\cdot\rangle\) to the base test. They have the claimed accuracy. If the base value and both perturbed values on \(x\in A\) belong to \(I_{2\eta}\), then
\[
               \|\langle y,x\rangle\|_{\mathbb T}\le |I_{2\eta}|/2.
\]
Indeed lift all three phases into this interval of length \(w<1/2\). The two increments from the base are opposite modulo one, both of absolute value at most \(w\), so they are opposite over the reals. Their endpoints lie at most \(w\) apart.

If \(\operatorname{dist}(x,K_m)>2s\sqrt r\), the translated Gaussian bound in the preceding proof gives \(\mathbb E\cos(2\pi\langle y,x\rangle)\le 2^{r/2}e^{-2\pi r}<0.01\), using any lift of \(x\). Since \(\cos(\pi w)>0.38\), the chance of \(\|\langle y,x\rangle\|_{\mathbb T}>w/2\) exceeds \(1/4\). The chance of \(\|y\|>\eta/R\) is below \(1/100\) by the second moment bound. One sample thus removes any such residue with probability at least \(1/5\), counting long samples as no tests. With \(C'(1+\log J)\) independent samples a union bound over \(A\) proves the assertion. This gives \(O(H)\) tests since \(J\le4^{\omega(m)}m\). The signed lift can still have an extra denominator factor outside \(m\).

## One character versus simultaneous phases on a rational line

On \(\Gamma=\mathbb ZG\), write \(E=[\Gamma:K_m]\), \(\beta=\alpha(G)\), and \(B=R/\sqrt{h(G)}\ge1\). When \(E>100B\), take \(\chi_0(G)\) to be the nearest multiple of \(1/E\) to \(\beta\). For \(0\le j\le s=\lfloor\log_2(\eta E/B)\rfloor\) use the characters \(\chi_0(G)\pm2^j/E\) along with \(\chi_0\). Their errors on the ball are at most \(2\eta\). A passing residue \(v\bmod E\) has \(\|2^jv/E\|_{\mathbb T}\le w/2<1/4\) at every level. Doubling therefore causes no wrap between consecutive levels and \(\|v/E\|_{\mathbb T}\le(w/2)2^{-s}\). The least absolute integer representative is \(O(B)\). If \(E\le100B\) this conclusion already holds. Thus \(O(1+\log E)\) tests retain at most \(O(B)\) residues, even when \(E\) is enormous compared with the input height.

This distinction occurs on actual elliptic multipliers. For the positive-prime-index construction in the preceding note, \(E=E_T\) satisfies \(\log E\sim\kappa T\), \(\omega(E)=O(T/\log T)\), while \(H=O_G(T^3/\log T)\), and there is one profile for each divisor \(v\mid E\). Choose an integer \(a_0\) coprime to \(E\) within \(O(4^{\omega(E)})\) of \(E\beta\). Inclusion-exclusion counts units in an interval of length \(l\) as \(l\phi(E)/E+O(2^{\omega(E)})\), and \(E/\phi(E)\le2^{\omega(E)}\). This faithful single character approximates the real phase to \(E^{-1+o(1)}\) at \(G\), hence to that accuracy times \(B\) on the whole ball. On profile \(v\) its possible phases are exactly the primitive fractions with denominator \(E/v\). For \(1-o(1)\) of profiles \(\log(E/v)\sim(\log E)/2\) in probability, by the divisor variance estimate. Every sufficiently large denominator \(n\) has a numerator coprime to it in \([5n/12,7n/12]\), by the same count and \(4^{\omega(n)}=n^{o(1)}\). Thus this very accurate single character still accepts \(1-o(1)\) of the superpolynomially many profiles, even with the phase required in the interior of the positive arc. Testing simultaneous characters on a common residue cuts the count down to \(O(B)\). [Exact profiles, divisor variance and the occupied-generated examples](Finite%20reduction%20profiles%20on%20rational%20lines.md#sharp-maximum-of-the-local-count-on-occupied-generated-multipliers)

## Counting denominators using integral lifts of reduction characters

The following pointwise bound applies in either branch of the positive-transfer alternative. Choose finite characters \(\psi_i\) of \(A=\Gamma/K_m\), of orders \(n_i\). Lift each to \(y_i\in K_m^*\) and put \(f_i=n_i y_i\in\Gamma^*\). Write \(F:V\to\mathbb R^t\) for the map with rows \(f_i\) in the height metric, with singular values \(\sigma_1\ge\sigma_2\ge\cdots\), continued by zeros. Set \(B=\bigcap_i\ker\psi_i\) inside \(A\), \(b=\sum_{\ell\mid |B|}\dim_{\mathbb F_\ell}(B/\ell B)\). Redundant characters can be removed until \(t\le\log_2 |A|\), keeping \(B\) fixed: add a character only when it enlarges the subgroup generated in \(\widehat A\). Deleting rows cannot increase any singular value.

Put \(R^2=(\log d)/3+\log m+\log(27/16)/12\). Suppose \(R\sigma_{k+1}\le D\). For fixed \(k,D\) one has
\[
 D_{\Gamma}(m)\ \ll_{k,D}\
 (1+R\sigma_1)^k(1+t)^{\lfloor4(D+1)^2\rfloor}
 \sum_{j=0}^b[z^j]\prod_{p\mid m}(1+v_p(m)z).                      \tag{3}
\]
Here \(D_\Gamma\) counts denominators with positive witnesses in \(\Gamma\); take \(\Gamma\) containing all chosen witnesses for the full count. An empty map uses \(\sigma_1=0\). Consequently Estimate B holds whenever \(k,D,b\) are bounded and \(R\sigma_1\) is polynomial in \(H\). For \(k=0\) the last size assumption is unnecessary. The rational rank, the number of independent observed characters and the number of divisors of their orders can all be omitted from these hypotheses.

To prove (3), each witness gives an integer vector \(F(P)\) within distance \(D\) of the ball of radius \(R\sigma_1\) in the first \(k\) left singular directions. Cover that ball by \(O_k((1+R\sigma_1)^k)\) unit balls. Each enlarged ball of radius \(D+1\) containing integer vectors contains at most \(O_D((1+t)^{\lfloor4(D+1)^2\rfloor})\) of them. Subtract one such vector; the integral difference has squared norm at most \(4(D+1)^2\), bounding both the number of nonzero coordinates and their values. Knowing \(F(P)\) fixes all the phases \(F(P)_i/n_i\bmod1\), hence fixes a coset of \(B\). On that coset the affine intersection count for physical prime-power tests gives the last factor of (3). For bounded \(b\) it is \(O_b(H^b)\). [Proof of the affine coset count](Finite%20reduction%20profiles%20on%20rational%20lines.md#a-bound-using-one-cyclic-subgroup)

For example, if the order-scaled lifts are mutually orthogonal, all but \(k\) of them may have norms at most \(D/R\), irrespective of how many such characters occur. For \(k=0\) each occupied point then has at most \(\lfloor D^2\rfloor\) nonzero integral evaluations, directly by Bessel's inequality. Estimates that count every character independently miss this sparsity. No uniform singular-value or residual-width bound of this kind has been proved for arbitrary occupied inputs.

## A cube-root bound for off-line witnesses

Choose \(G\in\Gamma\) of infinite order, put \(g=h(G)>0\), \(C=\langle\rho G\rangle\le A=\Gamma/K_m\), \(E=|C|\), and \(n=\exp(A/C)\), with \(n=1\) for the trivial quotient. Suppose there is \(y\in K_m^*\) with
\[
             \langle y,G\rangle\equiv 1/E\bmod1,\qquad
             E\sqrt g\,\|y\|\le D .                                  \tag{4}
\]
The order of its character on the whole group can exceed \(E\). When \(E>1\), Cauchy–Schwarz gives \(D\ge1\). Write \(S_m(B)\) for the upper bound on the number of divisor profiles in any affine coset of a finite subgroup \(B\le A\), using the smaller of \(|B|\) and the truncated polynomial from (3) with \(b=v(B)\). Then
\[
 D_\Gamma(m)\ \ll\ S_m(A[n])\,(1+nD)^2
                       (1+\log m/g)^{1/3}.                             \tag{5}
\]
In particular if \([A:C]\) and \(D\) are bounded, the rank-one cube-root exponent holds for the **whole** occupied count in \(\Gamma\), with constants independent of rational rank, twist and \(E\). Indeed \(|A[n]|\le [A:C]\,|C[n]|\le [A:C]\,n\). For \(E=1\) the elementary coset bound alone suffices. On a single line the standard character has \(D=1\). Formula (5) allows \(\tau(E)\) to exceed every fixed power of \(H\).

For the proof, each physical level \(p^e\mid m\) passes on the line precisely at multiples of a first index \(j\mid E\). Give it weight \(\log p\) and let \(w_j\) be the combined weights. Thus \(\sum_j w_j=\log m\) and \(w_j\le\log W(jG)\le Cg j^2\), by the signed height lower bound and the absolute height gap. Write \(q_v=\gcd(m,W(vG))\) for \(v\mid E\); then \(\log q_v=\sum_{j\mid v}w_j\). This calculation permits arbitrary \(m\); some \(q_v\)'s can coincide.

For a positive witness \(P\), write \(\rho(nP)=i\rho G\). If this is nonzero, set \(v=\gcd(i,E)\). Its least absolute coefficient modulo \(E\) is at least \(v\), hence by (4)
\[
    gv^2\le gn^2E^2\|y\|^2 h(P)
          \le n^2D^2 h(P)\ll n^2D^2(g+\log q_v).
\]
Here \(W(P)\mid W(nP)\) by subgroup divisibility, so \(W(P)\mid q_v\), and \((\log d)/3+O(1)\ll g\) by the twist height gap. For each \(v\) all possible images \(\rho(nP)\) generate the same cyclic subgroup; a unit modulo \(\exp A\) takes each to one chosen generator and preserves every profile of \(\rho P\). The preimages under multiplication by \(n\) of that generator form a single coset of \(A[n]\). The zero image costs at most one further such coset.

For completeness set \(F_v=\sum_{j\mid v}w_j/g\) and \(K=C(1+nD)^2\ge1\) so that every retained \(v\) satisfies \(v^2\le K(1+F_v)\). Discard the \(O(\sqrt K)\) indices \(v\le\sqrt{2K}\). For the others, the contribution to \(F_v\) from \(j<v/L\) is at most \(C'v^2\sum_{k>L}k^{-2}\le C'v^2/L\). Take \(L=\lceil4C'K\rceil+1\). At least \(v^2/(4K)\) comes from the remaining indices \(j\ge v/L\). Each such \(j\) can be charged by at most \(L\) distinct multiples \(v\). Consequently the sum of \(v^2\) over the retained large indices is \(O(K^2\log m/g)\). The sum of squared distinct positive integers grows at least cubically in their number. This proves (5), in fact with \(O(\sqrt K+(K^2\log m/g)^{1/3}+1)\) as the factor multiplying \(S_m(A[n])\).

The same charging shows an extra feature of the simultaneous character test on the line. Apply its dyadic tests at the **profile's own** height budget in (2), rounding \(B=R/\sqrt g\) up to one if smaller, and using the same representative for all phases. Except for the profile contributed by the zero residue, each surviving \(q_v\) then has \(gv^2\ll g+\log q_v\). The entire surviving list already has size \(O((1+\log m/g)^{1/3})\), even though those tests only certify a signed height bound up to a constant factor. On an arbitrary growing-rank subgroup no proof of (4) with controlled residual multiplicity is available here.
