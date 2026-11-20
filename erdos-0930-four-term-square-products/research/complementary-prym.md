# Rational divisor classes on the complementary Jacobian of the two Pell conditions

Let \(T_m((u+u^{-1})/2)=(u^m+u^{-m})/2\), \(F_m(x)=5+4T_m(x)\), and \(F_2(x)=8x^2+1\). For odd \(r\ge7\), write \(C_r\) for \(y^2=F_r(x)\), \(D_r\) for \(z^2=F_2(x)F_r(x)\), and \(X_r\) for the simultaneous equations \(U^2=F_2(x),\ y^2=F_r(x)\), taking smooth projective models. Put \(B_r=\operatorname{Jac}(D_r)\). The Jacobian of \(X_r\) is isogenous over \(\mathbb Q\) to \(\operatorname{Jac}(C_r)\times B_r\). The genera are \((r-1)/2,(r+1)/2,r\), respectively. The two factors come from the two nontrivial positive-genus characters of the independent sign changes of \(U,y\). The map \(X_r\to D_r\), given by \(z=Uy\), is étale of degree two. The full equations describe an individual four-term square-product pair on the branch where the fundamental Pell trace is \(x=V_j\). [Pell reduction](evenindex.md) · [Luca and Walsh, §2](https://hrcak.srce.hr/file/27924)

## How much rank is already present before any new pair?

**Theorem.** Let \(\mathcal D_r\) consist of the integers \(d>1\) dividing either \(r-2\) or \(r+2\), and define
\[
 b(r)=\dim_{\mathbf F_2}\langle [\Phi_d(-2)]:d\in\mathcal D_r\rangle
 \quad\text{in }\mathbb Q^\times/\mathbb Q^{\times 2}.
\]
Then
\[
 \operatorname{rank}B_r(\mathbb Q)\ \ge\ b(r)\
 \ge\ \Omega(r-2)+\Omega(r+2),
\]
where \(\Omega\) counts prime factors with multiplicity. For every odd \(7\le r\le9999\), exact integer arithmetic gives
\[
 b(r)=\tau(r-2)+\tau(r+2)-2.
\]
These lower bounds hold even when neither square condition has any additional rational solution. In particular \(b(41)=4,\ b(43)=6,\ b(47)=7\). [Finite verification](complementary-prym.py)

**Descent.** Set \(h=2^{1/r}\), \(K_r=\mathbb Q(h)\), \(s=\sqrt{-2}\), \(L=\mathbb Q(s)\), \(\gamma_r=2(h+h^{-1})\), \(W=4x\) and \(g=(r-1)/2\). The degree-\(r\) polynomial \(f_r(W)=4^g F_r(W/4)\) is monic, with root \(-\gamma_r\). Its root field is all of \(K_r\), because \(h\) has odd degree \(r\) by Eisenstein and has degree at most two over \(\mathbb Q(\gamma_r)\). Consequently \(f_r\) is separable and irreducible, also for composite \(r\). Its roots differ from those of \(W^2+2\). The finite branch points thus have exactly two rational orbits. The description of two-torsion by subsets of branch points shows that \(B_r(\mathbb Q)[2]\) has dimension one. Equivalently rational two-torsion is identified with unions of orbits in the odd-degree finite branch locus, modulo complementation. [Schaefer, *2-descent on the Jacobians of hyperelliptic curves*](https://doi.org/10.1006/jnth.1995.1044)

The normalized equation is \(2Z^2=(W^2+2)f_r(W)\) with \(Z=2^gz\). Scaling the abscissa to \(2W\) gives a monic odd-degree model. Its usual descent homomorphism
\(\delta:B_r(\mathbb Q)/2B_r(\mathbb Q)\to (L^\times/L^{\times2})\times(K_r^\times/K_r^{\times2})\)
sends an ordinary affine point, based at infinity, to
\[
 \big([2(W-s)],\ [2(W+\gamma_r)]\big).
\]
On rational sums of conjugate points the formula is the product over the conjugates. Taking the rational norm of the first entry gives a homomorphism \(\mu\) with value \([W^2+2]=[2F_2(x)]\) at a rational affine point. At \(P_+=(1,9)\) we get \(\mu(P_+)=2\). [Schaefer's explicit map](https://arxiv.org/abs/1507.08325)

For each \(d\in\mathcal D_r\), take the rational sum \(A_d\) over the conjugate points \(x=(u+u^{-1})/2,\ z=F_2(x)\), where \(u\) runs through primitive \(d\)-th roots up to inversion, and subtract \((\varphi(d)/2)\infty\). These are points of \(D_r\) because \(r\equiv\pm2\bmod d\). Also \(F_2(x)=(2+u^2)(2+u^{-2})\). Since \(d\) is odd, squaring permutes the primitive roots, so
\[
              \mu(A_d)=[2^{\varphi(d)/2}\Phi_d(-2)].
\]
The \(\Phi_d(-2)\) are odd positive integers. Thus \(P_+\) and a suitable selection of \(b(r)\) of the \(A_d\) give \(1+b(r)\) independent classes already under \(\mu\). Subtracting the one rational two-torsion dimension proves the first rank inequality.

For the second, keep \(d=q^a\) for each prime power dividing \((r-2)(r+2)\). Put
\[
 M_{q,a}=\Phi_{q^a}(-2)=\frac{2^{q^a}+1}{2^{q^{a-1}}+1}.
\]
This is a nonsquare. A square would solve \((X^q-1)/(X-1)=Y^2\) with \(X=-2^{q^{a-1}}\), which the square case of the Nagell–Ljunggren theorem excludes. For distinct \(q\) the numerator gcd divides \(3\), by \(\gcd(2^m+1,2^n+1)=2^{\gcd(m,n)}+1\) for odd exponents. For fixed \(q\), a prime common to \(M_{q,a}\) and a preceding factor must divide \(q\), by reducing the geometric sum modulo \(2^{q^{a-1}}+1\). Such a prime is impossible for \(q\ne3\), since \(2^{q^{a-1}}+1\equiv3\bmod q\). The non-3 towers have all their factors prime to 3 as well, by the same sum modulo 3. Finally \(M_{3,1}=3\). For \(a\ge2\) one has \(v_3(M_{3,a})=1\) by the lifting-the-exponent identity and \(M_{3,a}\equiv1\bmod8\). Hence \(M_{3,a}\) has its own prime different from 3 to odd valuation. All these square classes are independent. The signed-base square-case theorem is stated explicitly in Bennett and Levin's Proposition 1. [Bennett and Levin, pp. 1–2](https://arxiv.org/pdf/1312.4037#page=1)

To verify the finite refinement, compute each \(\Phi_d(-2)\) by exact division in the factorization of \(2^d+1\) over odd divisors. Remove every prime factor dividing \(d\). For each odd \(5\le d\le10001\) the remainder is a nonsquare, by integer square root testing. Any prime \(l\) dividing this remainder has \(\operatorname{ord}_l(-2)=d\), since in characteristic \(l\nmid d\) the factors of \(X^d-1\) are separable and disjoint. In any square relation take the largest selected \(d>3\) and a primitive prime to odd valuation there. It cannot divide any earlier selected factor. The class at \(d=3\) is 3 and completes the verification. [Exact checks](complementary-prym.py)

There is an additional general lower bound
\[
 b(r)\ge 2^{\omega(r-2)}+2^{\omega(r+2)}-2-\omega(r^2-4).
\]
Indeed retain all squarefree \(d>1\) in \(\mathcal D_r\). Their number is the sum of the powers of two minus two, since \(r-2,r+2\) are coprime. Each has \(\Phi_d(-2)\equiv3\bmod8\): in the Möbius product, factors \(1-(-2)^e\) for \(e\ge3\) are 1 modulo 8, and the \(e=1\) exponent is \(1\) or \(-1\). If a prime \(l\mid d\) also divides this value, then \(d=l\,\operatorname{ord}_l(-2)\), since \(\Phi_d(X)\equiv\Phi_{d/l}(X)^{l-1}\bmod l\). Each prime factor of \(r^2-4\) can thus account for only one discarded \(d\). Every remaining value is nonsquare and all its primes have order \(d\). Those values are pairwise coprime and their classes independent.

It follows that the explicit quantity \(b(p)\) has the normal size
\[
                   b(p)=(\log p)^{\log 2+o(1)}
\]
in relative density among primes \(p\). Indeed \(\omega(p\pm2)\sim\log\log p\) in relative density by the shifted-prime normal-order theorem. Also \(\Omega(p\pm2)-\omega(p\pm2)=o(\log\log p)\) there. For the latter statement its mean is bounded: for prime powers \(q^k\le X^{1/3}\) with \(k\ge2\) apply Brun–Titchmarsh and sum the convergent series \(\sum 1/\varphi(q^k)\). For \(X^{1/3}<q^k\le X+2\), sum the trivial \(X/q^k+1\) using \(\#\{q^k\le t:k\ge2\}\ll\sqrt t\log(2t)\) and partial summation. This tail is \(o(\pi(X))\) before averaging. Markov's inequality gives the assertion. Finally \(b(p)\le\tau(p-2)+\tau(p+2)-2\le 2^{\Omega(p-2)}+2^{\Omega(p+2)}\). The two bounds give the stated normal size. The conclusion concerns \(b(p)\), which is a lower bound for the actual rank. In particular a uniformly bounded complementary rank is impossible even on a set of positive relative prime density. [Erdős's shifted-prime theorem](https://www.renyi.hu/~p_erdos/1935-08.pdf) · [Ford, §§2 and 6, including arbitrary fixed nonzero shifts](https://ford126.web.illinois.edu/sieve2023.pdf)

## What must an individual second pair add?

**Theorem.** Suppose \(V_j>1\), where \((3+\sqrt8)^j=U_j+V_j\sqrt8\), and \(F_r(V_j)=y^2\). If \(4V_j+\gamma_r\) is nonsquare in \(K_r\), then
\[
  \operatorname{rank}B_r(\mathbb Q)\ \ge b(r)+1.
\]
For a second pair on the fundamental even branch the nonsquare condition holds for every \(r>1\), allowing arbitrary unrelated \(j,r\). In that case
\[
  \operatorname{rank}\operatorname{Jac}(X_r)(\mathbb Q)\ \ge\ 3\omega(r)+b(r)+1 .
\]
Here \(\omega\) counts distinct prime divisors. At \(r=41,43,47\) the resulting necessary total ranks are \(8,10,11\). A single independent upper bound \( \operatorname{rank}B_r(\mathbb Q)\le b(r)\) would eliminate that exponent from this branch. [Proof of the global nonsquare input for a second pair](fourier-denominators.md) · [Rational rank from marked points on \(C_p\)](odd-jacobians.md)

Indeed \(Q=(V_j,U_j y)\) on \(D_r\) has \(\mu(Q)=2\), because \(8V_j^2+1=U_j^2\). Its second descent component divided by that of \(P_+\) is the class of \(4V_j+\gamma_r\), since \(4+\gamma_r=(2/h)(h+1)^2\) and \(2/h=h^{r-1}\) is square. Thus \(Q-P_+\) is nonzero modulo doubling and lies in the kernel of \(\mu\). It is independent of the preceding \(1+b(r)\) classes on which \(\mu\) is injective. This proves the claimed rank gain. For \(p\mid r\) and \(c=r/p\), the Chebyshev root formula gives
\[
 N_{K_r/K_p}(4V_j+\gamma_r)=2^{c-1}\bigl(4T_c(V_j)+\gamma_p\bigr).
\]
To see this take the product over the \(c\) possible images of \(h\) over \(h^c\). The monic polynomial with roots \(u+u^{-1}\), for \(u^c=h^c\), is \(2T_c(X/2)-(h^c+h^{-c})\), and \(c\) is odd. At every \(p\mid r\) the element on the right is a nonsquare for a second pair on this branch by the previously established global square bound and the lower cutoff for \(j\). [Global square bound and its mixed-pair corollary](fourier-denominators.md)

The maps \(C_r\to C_p\) given by \(x\mapsto T_{r/p}(x)\) account for the factor \(3\omega(r)\). Their joint norm map from \(\operatorname{Jac}(C_r)\) onto the product of these prime-level Jacobians is surjective. Indeed, using the second-kind Chebyshev polynomials for the differential basis, and writing \(x=(u+u^{-1})/2\), the pullbacks have numerators proportional to \((u^k-u^{-k})du/u\) with \(k=i r/p,\ 1\le i\le(p-1)/2\), and common denominator \(y\). The frequencies for different primes are disjoint, as \(i/p=i'/p'\) is impossible in this range. Hence the pullback on global differentials of the indicated product is injective. Each prime level has rank at least three because \(T_{r/p}(V_j)>1\) gives an additional rational point. The previous individual-index exclusions give \(p\ge41\). [Prime rank criterion](odd-jacobians.md) · [Exclusion through 37](class37.md)

## Does degeneration at the exponent prime exclude the remaining points?

At \(p\ge5\), the special fibre of \(D_p\), after semistable base extension, has an elliptic central component and one genus-\((p-1)/2\) tail, with no cycles in its dual graph. Indeed the \(p\) roots of \(F_p\) form a single cluster at \(-5/4\) with distinct children, as follows from their explicit Chebyshev coordinates. The other two branch points are the distinct roots of \(8x^2+1\). Neither collides with this cluster, since \(8(-5/4)^2+1=27/2\). Infinity is the remaining branch point. Thus the central component has, up to scaling, equation \(z^2=(8x^2+1)(4x+5)\). At the tail the normalized roots form an affine copy of \(\mathbb F_p\), so its model over the residue algebraic closure is \(z^2=X^p-X\). Its Cartier matrix is zero: the exponents in \((X^p-X)^{(p-1)/2}\) are \((p-1)/2\bmod(p-1)\), whereas \(pi-j\equiv i-j\) never has that residue for \(1\le i,j\le(p-1)/2\). On the elliptic component, with coordinates \(X=8x+10,\ Y=4z\), the model is \(Y^2=X^3-20X^2+108X\), and \((2,12)=3(18,36)\). These are the reductions of the abscissas \(-1,1\) with the indicated signs. This central relation concerns the reduced component. [Chebyshev root cluster](odd-jacobians.md) · [Dokchitser et al., published Theorem 1.11](https://doi.org/10.1007/s00208-021-02319-y)

There is a restriction for individual points. If \(F_{p^a}(V_j)=y^2,\ p\mid y,\ a\ge1\), then \(V_j\equiv-5/4\bmod p\) and necessarily \((6/p)=1\). This follows from \(T_{p^a}(x)\equiv x\bmod p\) at every rational residue, together with \(U_j^2=8V_j^2+1\). It removes both \(1093\) and \(3511\) from the ramified case for every power of either prime. The existing square calculation already forces \(p\) to be a base-2 Wieferich prime. In particular, throughout Dorais and Klyve's independently published search range \(p<6.7\cdot10^{15}\), an individual square with a balancing base and prime-power exponent satisfies \(p\nmid y\). The same restriction applies to a pair with indices \(2h,p^ah\) through \(T_h(t)=V_j\). [Previously established Wieferich implication](odd-jacobians.md) · [Dorais and Klyve's completed search](https://digitalcommons.cwu.edu/math/66/)

For \((j,3)=1\) there is an additional cubic residue condition. Fix square roots of 2 and 3 in \(\mathbb F_{p^2}\). Their quadratic characters coincide if \((6/p)=1\). In the split or norm-one torus of order \(p-(2/p)\) let \(\lambda=(\sqrt3-1)/\sqrt2\). When both roots are nonsquares, Frobenius sends \(\lambda\) to \(\lambda^{-1}\). Since \(\lambda^3=(3\sqrt3-5)/\sqrt2\), \(V_j\equiv-5/4\) gives \(\beta^j=\lambda^3\) or \(-\lambda^{-3}\), with \(\beta=3+\sqrt8\). Both possibilities are cubes in this torus. As \(3\nmid j\), so is \(\beta\).

For an arbitrary integer base \(v\) and arbitrary odd \(r=p^a c\) with \(p\nmid c\), put \(w=v_p(2^{p-1}-1)\). If \(p\mid F_r(v)\) and \(w\le a\), then
\[
 v_p(F_r(v))=w,\qquad
   F_r(v)/p^w\equiv -3(2^{p-1}-1)/p^w\bmod p.
\]
In fact \(T_c(v)\equiv-5/4\bmod p\). The derivative \(F_{p^a}'=4p^a U_{p^a-1}\) shows that changing the input by a multiple of \(p\) changes the value only modulo \(p^{a+1}\). For the \(k\)-th Taylor term this follows from \(v_p(k\,[Z^k]F_{p^a}(x+Z))\ge a\) and \(k-v_p(k)\ge1\). At input \(-5/4=(-2-1/2)/2\), the value factors as \(-(2^{p^a}-2)(2^{p^a+1}-1)/2^{p^a}\). Finally \((p^a-1)/(p-1)\equiv1\bmod p\), which gives the assertion by binomial expansion.

Consequently if \(3511^2\mid r\), a square \(F_r(v)=y^2\) always has \(3511\nmid y\), even at an arbitrary integer base. Here \(w=2\) and \((2^{p-1}-1)/p^2\equiv51\bmod p\), with \(-3\cdot51\) a nonsquare. The other known Wieferich prime illustrates the limitation. At \(p=1093,\ j=101,\ r=67p^2\), the genuine integer \(V_{101}\) gives \(F_r(V_{101})/p^2\equiv725\bmod p\), a nonzero square. Therefore the two simultaneous equations have a point over \(\mathbb Q_p\) at that exact positive integral abscissa, with \(v_p(y)=1\). None of these local conclusions establishes a new global block. [Exact calculations](complementary-prym.py)
