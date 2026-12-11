# Power classes on the occupied Fermat cubic

Throughout \(n=dm^3\) with \(d\) positive and cube-free. Write \(E_d:A^3+B^3=dW^3\) with identity \(O=[1:-1:0]\), and \(K=\mathbb Q(\sqrt{-3})\). Every positive integral representation corresponds to a positive rational point \(Q=(a/m,b/m)\) on \(E_d\) with reduced common denominator dividing \(m\), including representations with a common factor. For affine coordinates \((x,y)\) put
\[
 s(Q)=x+y,\quad z(Q)=\frac{1+\sqrt{-3}(x-y)/(x+y)}2,\quad
 f(Q)=\frac{4d}{s(Q)^3}=4z(Q)\bar z(Q).
\]
Then \(f(Q)=4n/(a+b)^3\). The pair \(z,\bar z\) satisfies \(z+\bar z=1\). At every prime outside \(6n\) the two values are units. Finite collections of positive rational points on \(E_d\) become integral representations of a single integer by clearing their denominators.

## What exactly is exceptional about the cubic class?

### Takeaway

All \(f(Q)\) belong to the single rational cube class \([4d]\). The complex trace unit \(z(Q)\) also occupies one fixed cube class on all rational triples \(Q\in[3]E_d(\mathbb Q)\). On every fixed positive-rank twist, one such class already contains power-of-logarithm many genuine representations. Power classes of other prime exponents obey a different spacing bound.

### Cited findings

- On the Fermat cubic the functions obtained from linear forms through the nonreal infinity flexes give the dual three-isogeny Kummer character. The project's ternary descent controls its image across denominators, and its earlier product arguments control certain collections on cyclic subgroups via primitive primes. [Pure cubic descent comparison](../Ramified%20primes%20in%20the%20pure%20cubic%20descent.md) · [Cyclic subgroup product growth](../divisor-products.md) · [Cohen and Pazuki, degree-three descent](https://arxiv.org/pdf/0903.4963#page=5)
- The general finite-rank unit equation bounds the number of solutions exponentially in the multiplicative rank. It does not use the cubic norm restriction. [Beukers and Schlickewei, Theorem 1.1](https://webspace.science.uu.nl/~beuke106/s-units.pdf#page=1)

### Inferences

Let \(J,-J\) be the two nonreal infinity flexes, with the sign chosen so that \(z\) vanishes at \(J\). Tangency of the linear forms shows
\[
 \operatorname{div}z=3(J)-3(O),\qquad
 \operatorname{div}f=3(J)+3(-J)-6(O).
 \tag{1}
\]
Indeed both numerator and denominator in \(z\) are nonzero constant multiples of tangent forms at the corresponding points. The infinity flexes form the subgroup \(\{O,J,-J\}\). Under \(E_d\simeq\operatorname{Pic}^0E_d\), pullback by \([3]\) is multiplication by three. Thus \([3]^*((J)-(O))\) is principal over \(K\), and \(z([3]Q)=c_d g(Q)^3\) for a single \(c_d\in K^\times\). More generally, translation by \(T\) fixes divisor classes of degree zero, so \(z(Q+T)/z(Q)=c_T g_T(Q)^3\) over \(K\). The norm ratio \(f(Q+T)/f(Q)\) is already a rational cube. These are the exact exceptions in the ramified-cover argument below. [Silverman, Chapter III on the elliptic group and dual isogenies](https://www.math.ens.psl.eu/~obenoist/refs/Silverman.pdf)

Let \(R_1,\ldots,R_r\) be a basis of a fixed positive-rank free subgroup. For coefficients in \([1,N]^r\), a positive proportion of \(3\sum k_jR_j\) lie on the positive real arc. In a real circle parametrization one basis point alone gives an irrational rotation, and Weyl's criterion gives equidistribution for the box. Every denominator has logarithm \(O_{d,\Gamma}(N^2)\) by canonical height growth on the fixed curve. Clearing the denominators of those points gives \(n=dm^3\) with \(\log n=O_{d,\Gamma}(N^{r+2})\). At most two points yield the same unordered pair. Consequently along unbounded inputs a single fixed \(K\)-cubic trace class and a single rational cubic norm class together contain at least
\[
       c_{d,\Gamma}(\log n)^{r/(r+2)}
\]
genuine pairs, all in \(3\Gamma\). This lower bound applies also to a single smaller open subarc. [Height transfer on the fixed Fermat curve](<../../reports/Divisibility among cube representations.md>) · [Silverman, canonical heights, Chapter VIII.9](https://www.math.ens.psl.eu/~obenoist/refs/Silverman.pdf)

### Gaps

For a fixed trace cube class \(A\), one may write \(z=A u^3\) and \(\operatorname{Tr}_{K/\mathbb Q}(A u^3)=1\). With \(u\in K\) this is an affine plane cubic. Its projective homogenization permits variable denominators and has genus one. A bound for integral solutions of one fixed binary Thue equation \(F(X,Y)=1\) would require that \(u\) have bounded denominator in this parametrization. The actual representation gives \(q(Q)\mid m\), which allows all divisor denominators of \(m\). On \(3\Gamma\) the lower bound above witnesses unbounded occupancy in the trace cube class.

## How often can two elliptic translates occupy the same other power class?

### Takeaway

Fix a prime \(p\ne3\). Let \(u=f\) and \(k=\mathbb Q\), or \(u=z\) and \(k=K\). For a nontorsion \(T\in E_d(\mathbb Q)\), let \(q(T)>0\) be its reduced Fermat denominator. There is a constant \(C_p\), independent of \(d,T\), such that
\[
 \#\{Q\in E_d(\mathbb Q):u(Q),u(Q+T)\in k^\times,\
                 u(Q+T)/u(Q)\in k^{\times p}\}
 \ \le\ \operatorname{rad}(6pdq(T))^{C_p}.                         \tag{2}
\]
Thus on a fixed twist of rank \(r\), the number of actual representations occupying any one prescribed \(p\)-th-power class of either quantity is
\[
 \ll_{d,p}
 \left(\frac{\log(2n)}{1+\log\log(3n)}\right)^{r/2}.              \tag{3}
\]
The constant is uniform in the selected power class and the multiplier \(m\).

### Cited findings

- A smooth projective curve of genus \(g\ge2\) over a number field of degree \(D\) has at most \(c(g,D)^{1+\mathrm{rank}\,J(k)}\) rational points. [Dimitrov, Gao and Habegger, Theorem 1.1](https://arxiv.org/pdf/2001.10276#page=1)
- Tame Kummer covers of a smooth family with disjoint horizontal branch sections are smooth after normalization in the local situation described below. Good reduction gives unramified prime-to-residue-characteristic torsion. [Harbater and Stevenson, local smoothness argument](https://www2.math.upenn.edu/~harbater/AOF.pdf#page=9) · [Milne on reduction and division points](https://www.jmilne.org/math/CourseNotes/AV.pdf)

### Inferences

Take the smooth projective normalization \(Y_T:v^p=u(Q+T)/u(Q)\) over \(E_d\). By (1), the static and translated divisor supports are disjoint over \(\bar k\), since \(T\) is nontorsion and their differences belong to the infinity subgroup of order three. There is a valuation prime to \(p\), giving geometric irreducibility and total ramification there. For \(u=z\) there are four ramified points, so the genus is \(2p-1\). For \(u=f,\ p\ge5\) there are six, giving \(3p-2\). For \(u=f,\ p=2\) there are four and genus three. Every counted \(Q\) lifts to a \(k\)-point on \(Y_T\).

Let \(\ell\nmid6pdq(T)\). The smooth Fermat cubic over \(\mathbb Z_\ell\) and its infinity flexes have good, distinct reduction. After the unramified base change splitting those flexes, the six potential branch sections are disjoint because \(T\) does not reduce to the infinity subgroup. In primitive projective coordinates this last condition is exactly \(\ell\nmid q(T)\). Both the function in (1) and its translate have vertical valuation zero at the good fiber. For the ratio this also follows because translation preserves the vertical divisor. Outside the branch sections the cover is étale locally a root of a unit. At a branch section, a local equation is \(v^p=t^a U\) up to removal of a \(p\)-th power, with \(t\) a parameter and \(U\) a unit. Étale locally the unit has a \(p\)-th root. For \(p\nmid a\) the normalization is given by \(t=w^p\), smooth over the base. For \(p\mid a\) it is étale. This yields good reduction for \(Y_T\) and its Jacobian \(J_T\) outside the stated set.

For completeness, an abelian variety of bounded dimension over \(k=\mathbb Q\) or the fixed quadratic \(K\), good outside the primes dividing \(N\), has rational rank \(O_g(1+\log\operatorname{rad}(2N))\). Adjoin its two-torsion to \(k\). The field has degree bounded in terms of the dimension, is unramified outside \(2N\) and the fixed field discriminant, and its logarithmic absolute discriminant is \(O_g(1+\log\operatorname{rad}(2N))\). At primes larger than the degree of a normal closure the ramification is tame, and at the remaining finitely many rational primes bounded local degree gives bounded different exponent. Restriction of Kummer cohomology has kernel of bounded size because the splitting group and module have bounded sizes. The restricted classes lie in at most \(2g\) copies of squareclasses of even valuation off \(2N\). The \(S\)-unit rank is \(O_g(1+\omega(2N))\) and the logarithm of the class number is \(O_g(1+\log|\operatorname{Disc}|)\) by Minkowski. This proves the rank estimate. Applying uniform Mordell–Lang gives (2). [Milne, ideal classes and units](https://www.jmilne.org/math/CourseNotes/ANT.pdf) · [Uniform rational-point bound](https://annals.math.princeton.edu/2021/194-1/p04)

For the packing argument take any rank-\(r\) free subgroup with fixed basis \(R_j\). In any translated coefficient box of side \(N\), partition into boxes of side \(B\). For a nonzero difference vector \(t\) of sup norm \(\le B\), the shift \(T=\sum t_jR_j\) has \(\log q(T)\ll_{d,\Gamma}1+B^2\), uniformly in the translation of the original box. There are \(O_r((1+B)^r)\) possible shifts, so at most \(O_{p,d,\Gamma}((1+B)^r\exp(C_{p,d,\Gamma}B^2))\) ordered equal-class pairs with such short difference, even after summing over all possible power classes. In each small box a specified class contributes at most one plus its number of equal-class pairs. Take \(B=\max(1,\lfloor c_{p,d,\Gamma}\sqrt{\log(2N)}\rfloor)\) with sufficiently small \(c_{p,d,\Gamma}>0\). This gives
\[
 \sup_c\#\{Q\text{ in the translated box}:[u(Q)]_p=c\}
 \ll_{d,p,\Gamma} N^r/(\log(2N))^{r/2}.
\]
In particular a fixed-positive-density subset occupies \(\gg_{d,p,\Gamma}(\log(2N))^{r/2}\) different classes. Actual marks have \(\widehat h(Q)\le(\log n)/9+O(1)\) by transfer to the fixed Fermat cubic. The positive definite height form on a fixed basis places them in a box of side \(O_d(\sqrt{\log(2n)})\), up to finitely many torsion translates. This proves (3). [Height transfer](<../../reports/Divisibility among cube representations.md>)

A power saving holds directly for coefficient boxes when \(r\ge2\). For \(r\ge3\) and every fixed \(\delta<(r-2)/(4(r+2))\),
\[
  \sup_c\#\{Q\text{ in a translated box of side }N:[u(Q)]_p=c\}
     \ll_{d,\Gamma,p,\delta} N^{r-\delta}.                         \tag{3a}
\]
For \(r=2\) some \(\delta>0\) depending on the fixed data suffices. In particular the number of distinct classes on any fixed-density subset of such a box grows at least as \(N^\delta\).

Here is a proof. Take good rational primes \(\ell\in[X,2X]\) with \(\ell\equiv2\bmod3\), \(\ell\equiv1\bmod p\). Write \(\Gamma_\ell\) for the reduction of the fixed free subgroup. When \(r\ge3\), retain primes with \(|\Gamma_\ell|\ge X^{1/2+\kappa}\), where \(0<\kappa<r/(r+2)-1/2\). All but \(o(X/\log X)\) qualify. Indeed a smaller reduction yields a nonzero integer relation \(T=\sum b_iR_i\) reducing to \(O\) with \(\max |b_i|\ll_r X^{(1/2+\kappa)/r}\), by pigeonholing a box. The prime divides \(q(T)\), whose logarithm is \(O_{d,\Gamma}(1+\max|b_i|^2)\). Summing over the possible integer vectors gives \(O_{d,\Gamma}(X^{(1/2+\kappa)(1+2/r)}/\log X)\) bad primes. There are \(\gg_p X/\log X\) retained primes. When \(r=2\) use the CM reduction theorem of Akbary and Murty. For every \(\epsilon(x)\to0\) the global exceptional set with \(|\Gamma_\ell|<\ell^{1/2+\epsilon(\ell)}\) has density zero. Therefore some fixed \(\kappa>0\) leaves a positive proportion of the progression in every sufficiently large dyadic interval. If no such \(\kappa\) did, one could choose disjoint intervals going to infinity with a fixed positive proportion of all primes failing at thresholds \(1/j\), then use \(\epsilon=1/j\) on those intervals. The Fermat cubic has CM by the full Eisenstein ring. [Akbary and Murty, Theorem 1.3](https://www.cs.uleth.ca/~akbary/npr2.pdf#page=2)

For any subgroup \(H\subset E_d(\mathbb F_\ell)\) and any coset, the number of its points with \(f\)-value in a prescribed nonzero \(p\)-power coset of \(\mathbb F_\ell^\times\) is \(|H|/p+O_p(\sqrt\ell)\). To prove this, factor the separable isogeny \(\mathrm{Frob}-1\) as
\[
 E_d\longrightarrow E_d/H\xrightarrow{\psi}E_d .
\]
The second map has degree \(b=(\ell+1)/|H|\), rational kernel of size \(b\), and rational image \(H\). Indeed if \(\bar R\) is the image of \(R\) modulo \(H\), it is rational precisely when \(\mathrm{Frob}(R)-R\in H\). Surjectivity of the Lang isogeny supplies every such output. Pull the cover \(Y^p=f(Q)/c_\ell\) back by a translate of \(\psi\). Its geometric ramification survives the étale pullback, the prime-degree cover is geometrically integral, and Riemann–Hurwitz gives genus \(O_p(b)\). Hasse–Weil counts \(\ell+1+O_p(b\sqrt\ell)\) rational points. Away from the at most three zeros and poles of \(f\), each point in the allowed coset has \(pb\) preimages, and the discarded branches account for \(O_p(b)\) points. Divide by \(pb\). Adding the at most three branch points to the allowed set preserves the estimate. This last enlargement permits a uniform test even at \(\ell\) where the prescribed rational class has nonzero valuation modulo \(p\). Such points necessarily reduce to the divisor of \(f\), so any choice of local nonzero coset works there. The condition for a specified trace class implies the corresponding rational norm condition.

For two different retained primes the image of \(\Gamma\) in \(\Gamma_\ell\times\Gamma_{\ell'}\) is a subgroup surjecting onto both factors. Conditioned on the second coordinate, the first is uniform on a coset of a subgroup of index at most \(g=\gcd(\ell+1,\ell'+1)\). Indeed the two quotient groups across this subgroup have equal order. The conditional expectation of the first local test is \(1/p+O_p(gX^{-\kappa})\). The single-prime expectation is \(1/p+O_p(X^{-\kappa})\). The mean \(g\) over distinct retained pairs is \(O_p((\log X)^3)\), since \(\sum_{m,n\le2X+1}\gcd(m,n)\ll X^2\log X\) by summing over common divisors. Hence the variance of the average of the local tests, in the exactly uniform two-prime distributions, is \(O_p(X^{-\kappa}(\log X)^3+\log X/X)\).

To pass to an ordinary box, take a translate of the \(t\)-fold convolution of the uniform measure on \([-2N,2N]^r\), for fixed \(t\). It dominates \(c_{r,t}N^{-r}\) at every point of the target \(N\)-box centered at this translate. For example, restrict the first \(t-1\) summands to boxes of radius \(N/(4t)\). Modulo any period \(L\) the single box differs from uniform measure in total variation \(O_r(L/N)\) for \(L\le N\). The identity \(\nu^{*t}-U=(\nu-U)^{*t}\) on the finite group bounds the convolved error by \(O_{r,t}((L/N)^t)\). The pairwise reductions use a coordinate period \(L=\operatorname{lcm}(\ell+1,\ell'+1)\le(2X+1)^2\). Thus the variance bound acquires at most \(O_{r,t}((X^2/N)^t)\). Every desired point passes every local test, whereas their mean is \(1/p+o(1)\). Chebyshev bounds its probability by the variance times a constant. Choosing \(X=N^{1/2-\epsilon}\), then \(t\) sufficiently large and \(\epsilon>0\) arbitrarily small, proves (3a) for each \(\delta<\kappa/2\).

The box estimates measure occupancy before the individual denominator-divisibility gate is imposed. They improve the count of one class in a full coefficient box and imply class diversity there. For a single integer the corpus's whole-fiber estimate \(O_r((1+\log(m)/\log(2d))^{r/4})\) for \(r\ge3\), with separate estimates in ranks one and two, can be smaller than (3) or its box-sieve consequence. [Earlier fixed-rank whole-fiber estimates](../geometry.md)

A qualitative independence assertion uses the same divisors. Fix distinct \(T_1,\ldots,T_h\) in a torsion-free subgroup and any finite list of primes \(p\ne3\). For each nonzero exponent vector in \(\mathbb F_p^h\) the function \(\prod_i u(Q+T_i)^{e_i}\) has a ramification valuation prime to \(p\) because the translated supports are disjoint. Its \(p\)-root cover of the elliptic curve has genus greater than one. There are finitely many exponent vectors and primes. Faltings therefore shows that apart from finitely many \(Q\in E_d(\mathbb Q)\), each listed set of power classes \([u(Q+T_i)]_p\) is linearly independent. With \(h\) small real translations one may take \(Q\) in a real arc making all marks positive. [Faltings's finiteness theorem and its uniform version](https://arxiv.org/pdf/2001.10276#page=1)

### Gaps

The radical in (2) involves the denominator of the difference \(T\), which can have primes outside the original \(6n\). The proof of (3) fixes \(d\) and uses a basis of its rational Mordell–Weil lattice. It cannot be summed over an unrestricted number of occupied power classes. At \(p=3\), (1) makes the proposed covers unramified or split.

## How large can the actual power-class rank be in a single cyclic subgroup?

### Takeaway

Fix a cube-free twist and a nontorsion cyclic generator. For every \(p\ge5\), a single norm \(p\)-th-power class contains at most \(N^{o(1)}\) of the first \(N\) multiples, uniformly in the class. The trace class satisfies the same bound for \(p=2\). This gives \(O_{d,P,p,\epsilon}((\log n)^\epsilon)\) marks per class from the subgroup on each integral fiber. For any prescribed finite list of primes \(p\ne3\), some such fibers contain \(\gg_{d,P}(\log n)^{1/3}/(\log\log n)^{2/3}\) independent norm and trace classes simultaneously.

On any fixed positive-rank cube-free twist and inside a single prescribed nontorsion cyclic subgroup, there are also unbounded \(n=dm^3\) for which the affine dimension of the occupied norm classes modulo \(p\)-th powers is at least
\[
 c_{d,P}\,(\log n)^{1/5}/(\log\log n)^{4/5}
\]
simultaneously for every prime \(p\ge5\). For the trace \(z\) this holds simultaneously for all primes \(p\ne3\), even though the entire selected set occupies one complex cubic class. Allowing the twist and generator to vary improves the exponent to \(1/4\) and the logarithmic denominator to \(3/4\).

### Cited findings

- A real polynomial with a nonconstant irrational coefficient is equidistributed modulo one along the primes. A rational linear additive-character filter restricts to a fixed reduced arithmetic progression. [Rhin, introductory polynomial theorem and reference 4](https://www.numdam.org/item/SDPP_1972-1973__14_2_A4_0.pdf#page=2)
- At an odd unramified place of good reduction the elliptic formal logarithm is valuation-preserving in the first congruence subgroup. Thus multiplication by \(a\) raises its parameter valuation by exactly \(v_\ell(a)\). The absolute canonical height satisfies \(\widehat h(aP)=a^2\widehat h(P)\). [Silverman, formal groups IV.6 and elliptic heights VIII.9](https://www.math.ens.psl.eu/~obenoist/refs/Silverman.pdf)
- For fixed nonzero coefficients the generalized Fermat equation \(AX^\alpha+BY^\beta=CZ^\gamma\) has finitely many proper integral solutions whenever \(1/\alpha+1/\beta+1/\gamma<1\). [Darmon and Granville, Theorem 2](https://www.math.mcgill.ca/darmon/pub/Articles/Research/12.Granville/pub12.pdf#page=2)

### Inferences

There is a stronger result for a fixed finite set of prime exponents. In any fixed positive-rank twist choose a nontorsion \(P\in3E_d(\mathbb Q)\). On a sequence of \(n=dm^3\), at least
\[
       c_{d,P}(\log n)^{1/3}/(\log\log n)^{2/3}
 \tag{4a}
\]
individual occupied \(f\)-classes are linearly independent modulo every prime \(p\ne3\) in the prescribed finite set, and the same holds for \(z\) over \(K\). All these \(z\)'s lie in a single fixed cubic class.

Put \(S_0=\{\ell:\ell\mid6d\text{ or }v_\ell(f(P))\ne0\}\). At a prime \(\ell\nmid6d\), \(f(Q)\) is a nonunit precisely when \(Q\) reduces into the order-three infinity subgroup \(\{O,J,-J\}\), by (1) with no vertical component. If a prime is in the supports of \(f([i]P)\) and \(f([j]P)\), Bézout puts \([\gcd(i,j)]P\) in this reduced subgroup. Consequently the supports outside \(S_0\) of the \(f([\ell]P)\) at distinct prime indices \(\ell\) are mutually disjoint. A nonzero valuation of \(f\) at a place outside \(S_0\) implies a nonzero valuation on at least one of \(z,\bar z\), and a unit \(f\) there implies both are units by the trace-one identity.

For a fixed \(p\ne3\) only finitely many indices have all outside-\(S_0\) valuations divisible by \(p\). Such \(f([\ell]P)\) occupy finitely many rational \(p\)-classes. In each class, their common rational cubic class \([4d]\) makes every ratio a \(3p\)-th power. The resulting curve
\[
                         cX^{3p}=1+3Y^2
\]
has genus \(\lfloor(3p-1)/2\rfloor\ge2\). Faltings gives finitely many rational \(Y\). Each determines finitely many points on \(E_d\), and a nontorsion generator has distinct multiples. More quantitatively, the **number** of exceptional indices is at most \(\operatorname{rad}(6pd\prod_{\ell\in S_0}\ell)^{C_p}\). There are at most \((3p)^{|S_0|}\) possible supported exponent patterns modulo \(3p\), because outside \(S_0\) all valuations are multiples of both \(3\) and \(p\). Choose a positive supported \(3p\)-power-free model for each twist. Its smooth hyperelliptic curve has good reduction outside \(6pS_0\), as its polynomial \(cX^{3p}-1\) has distinct roots at good primes with both ends units. The bounded-degree Kummer estimate and uniform Mordell–Lang used for (2) apply. This bounds the number of exceptions without locating the last one.

For every sufficiently large prime index and every \(p\) in the chosen finite list, \(f([\ell]P)\) therefore has a private valuation nonzero modulo \(p\). The private primes can differ between \(p\)'s. Since \(f=4\operatorname{Norm}(z)\), at one place over such a prime the trace has nonzero valuation modulo \(p\), and all other marks have unit traces there. The two lists give linear independence over their respective \(\mathbb F_p\)'s. By linear prime equidistribution, \(h\asymp X/\log X\) primes \(\ell\in[X,2X]\) put \([\ell]P\) in any fixed open positive subarc. Clear their denominators simultaneously. The canonical-height upper bound gives \(\log n\ll_{d,P}\sum \ell^2\ll X^3/\log X\ll h^3(\log(2h))^2\). This proves (4a), and the number of representations makes \(n\) unbounded. Starting from a generator in \(3E_d(\mathbb Q)\) fixes the complex cubic trace class by (1).

The witness can be made primitive for every index \(A\ell\) with any fixed cofactor \(A\) prime to three and all sufficiently large primes \(\ell\). Define the rational function
\[
             F_A(Q)=\prod_{e\mid A} f([e]Q)^{\mu(A/e)}.            \tag{4a'}
\]
Write \(C=\{O,J,-J\}\). At a geometric point with order \(a\) modulo \(C\), terms can contribute only for \(a\mid e\mid A\). Since \(3\nmid A\), multiplication by \(e/a\) preserves whether \([a]Q\) is the identity or a nonidentity member of \(C\). All contributing orders of \(f\) are consequently the same, and their Möbius-weighted sum vanishes unless \(a=A\). There are points of exact quotient order \(A\) mapped to \(J\) by \([A]\): start with any point of exact order \(A\) and add the preimage of \(J\) in \(C\). At each of these \(F_A\) has order three, prime to \(p\ne3\). Hence each twist \(Y^p=F_A(Q)/c\) is a geometrically connected ramified cover of the elliptic curve and has genus at least two.

Enlarge a fixed set \(S_A\) to contain primes dividing \(6dpA\) and the numerator and denominator of \(f([A]P)\). Faltings on the finitely many twists whose \(p\)-classes are supported on \(S_A\) gives a witness \(w\notin S_A\) with \(v_w(F_A([\ell]P))\ne0\bmod p\) for all sufficiently large prime \(\ell\). At \(w\) the same Möbius cancellation holds for local valuations. Away from \(A\), each multiplier \(e/a\) is a \(w\)-adic unit and preserves depth at the reducing flex, giving the common order \(3t\) or \(-6t\) in (1). Thus the reduction of \([\ell]P\) has exact quotient order \(A\). The quotient order of \(P\) must be \(A\) or \(A\ell\) for \(\ell>A\). Order \(A\) would force \(w\) into the support of \(f([A]P)\), excluded in \(S_A\). The witness therefore has exact quotient order \(A\ell\) for \(P\), and \(v_w f([A\ell]P)\) equals the nonzero valuation of \(F_A([\ell]P)\) modulo \(p\). No smaller positive index can have nonunit \(f\) there.

For any fixed finite collection of such cofactors and prime exponents \(p\ne3\), take indices \(k=A\ell\in[X,2X)\) with \(kP\) in an open positive arc. The primitive witnesses separate all selected indices since none divides another. Prime equidistribution for each fixed \(A\) gives \(h\sim\lambda (X/\log X)\sum_A1/A\), with \(\lambda>0\) the arc measure. Distinct cofactors give distinct indices for sufficiently large \(X\). The harmonic sum over \(3\nmid A\) diverges, so a slowly increasing cofactor cutoff gives \(h\log X/X\to\infty\), ineffectively. The common integral input satisfies \(\log n\ll_{d,P}X^2h\). Since \(y/(\log y)^2\) is eventually increasing, the ratio of \(h\) to \((\log n)^{1/3}/(\log\log n)^{2/3}\) tends to infinity along the resulting inputs. All trace values still occupy one fixed cubic class when \(P\) is a rational triple.

There is a complementary upper bound for a whole cyclic subgroup. Fix \(d\), a nontorsion \(P\) and a prime \(p\ge5\). Let \(x_p\in(0,1/2)\) be the unique solution of \(x/(1-x)+x/(1-x^p)=1\), and put \(C_p=-\log x_p\). Uniformly in all rational \(p\)-th-power classes \(c\),
\[
 \log\max\!\left(1,\#\{1\le k\le N:[f([k]P)]_p=c\}\right)
 \ \le\ (C_p+o_{d,P,p}(1))\frac{\log N}{\log\log N}.            \tag{4b}
\]
This gives \(O_{d,P,p,\epsilon}((\log n)^\epsilon)\) positive representations per class from this subgroup in every integral fiber \(n=dm^3\), for every \(\epsilon>0\). It applies to the whole twist in rank one with trivial rational torsion. For the complex trace \(z\), (4b) is valid for every \(p\ne3\), including two. For rational \(f\) and \(p=2\), the proof applies after fixing \(v_3(k)\), with a constant allowed to depend on that valuation.

To prove this, the starting generator can be any nontorsion \(P\). The private-prime argument above used \(P\in3E_d(\mathbb Q)\) only to ensure that all the selected trace values share one cubic class. For each sufficiently large prime index \(\ell\), fix a good rational witness \(w_\ell\notin S_0\) with
\[
                  v_{w_\ell}(f([\ell]P))\ne0\bmod p.
\]
The \(w_\ell\) are pairwise distinct. The class of the reduction of \(P\) modulo the subgroup of rational infinity flexes at \(w_\ell\) has exact order \(\ell\). Also \(w_\ell>\ell\) for all sufficiently large \(\ell\). At an inert witness \(w_\ell+1\) is an even multiple of \(\ell\), hence at least \(2\ell\). At a split witness the infinity subgroup has order three, so \(3\ell\le\#E_d(\mathbb F_{w_\ell})\le(\sqrt{w_\ell}+1)^2\).

For a target \(c\), call \(\ell\) required if \(v_{w_\ell}(c)\ne0\bmod p\). Every required \(\ell\) divides every admissible \(k\), by the exact quotient order. Conversely, if \(\ell\mid k\) and \(\ell\) is not required, then \(w_\ell\mid k/\ell\). Indeed write \([\ell]P=D+V\) over the unramified local field splitting the flexes, with \(D\) its infinity flex of reduction and \(V\) in the first formal neighborhood of \(O\). If \(w_\ell\nmid k/\ell\), multiplying preserves the depth \(t=v_{w_\ell}(V)>0\) of a local parameter after subtracting the appropriate flex. The valuation of \(f\) before and after multiplication is \(3t\) or \(-6t\). Both multipliers are units modulo \(p\ge5\), and \(t\ne0\bmod p\) by the witness hypothesis. This contradicts a nonrequired index.

For a complex trace class, call an index required if its target class has a nonzero valuation modulo \(p\) at any place above \(w_\ell\). At a split witness the ordered valuation pair for \(z\) at the two conjugate places, when the reduction lies in the infinity subgroup, is \((3t,0),(0,3t)\), or \((-3t,-3t)\). At an inert witness its valuation is \(-3t\). Thus at least one is nonzero at unchanged depth for every \(p\ne3\), proving the same implication, even for \(p=2\). For rational \(f\) at \(p=2\) a witness with nonzero initial valuation reduces at a nonzero infinity flex. If \(3\nmid k\), this flex remains nonzero upon multiplying by \(k/\ell\). Apply this argument to \(3^aP\) for indices of fixed valuation \(a\).

Fix \(\sigma>0\), let \(L\) exceed all exceptional prime indices, and enlarge \(L\) to at least \(3^{1/\sigma}\). Direct the arrow \(\ell\to w_\ell\) on primes greater than \(L\). The arrows go strictly upwards and each prime has at most one predecessor. In the prime support of an admissible \(k\), every nonrequired large prime has its successor present, so it lies on a predecessor path ending at a required large prime. A terminal large prime on such a path cannot be small or continue indefinitely. In particular the greatest prime factor exceeding \(L\), whenever present, is determined by the class. Every required \(\ell>L\) contributes the mandatory Dirichlet weight \(a_\ell=\sum_{e\ge1}\ell^{-e\sigma}\le1/2\). The optional consecutive predecessor segment at that prime, terminating before any earlier required prime, contributes at most \(\sum_{j\ge0}(1/2)^j=2\). Treating the choices independently gives an upper bound even if paths are incompatible. Therefore
\[
 \sum_{k:\,[u([k]P)]_p=c} k^{-\sigma}
 \ \le\ \prod_{\ell\le L}(1-\ell^{-\sigma})^{-1}
\]
uniformly in \(c\), with the indicated restrictions on \(u,p\).

The same bound holds with the smaller cutoff \(L=\max(L_0,x_p^{-1/\sigma})\). Indeed an included nonrequired predecessor \(\ell\) forces the exponent of its successor \(w_\ell\) to equal \(-t_\ell\bmod p\), where \(t_\ell>0\) is the original depth of \([\ell]P\) at its reducing flex. The formal logarithm gives final depth \(t_\ell+v_{w_\ell}(k/\ell)\). At a class-zero witness this must vanish modulo \(p\), by the local valuation formulas. Since \(w_\ell>\ell\), this determines \(v_{w_\ell}(k)\) in one nonzero residue class. The last prime in a backwards segment, having no imposed predecessor, contributes at most \(a=x_p/(1-x_p)\). Each of the other primes has its exponent in one nonzero residue and contributes at most \(b=x_p/(1-x_p^p)\). Thus a required prime with a segment of \(j\) optional predecessors contributes at most \(ab^j\). Summing over \(j\) gives \(a/(1-b)=1\). This also applies when the segment stops just before an earlier required prime, as its additional constraint may be discarded in an upper bound.

For any \(\eta>0\) put \(\sigma=(C_p+\eta)/\log\log N\). The logarithm of the small-prime Euler product is \(O(L\log(1+1/\sigma))=o(\log N/\log\log N)\). Multiplying by \(N^\sigma\) and letting \(\eta\downarrow0\) proves (4b). In particular \(C_5=0.9646636\ldots\), \(C_2=\log(1+\sqrt3)\), and \(C_p\) decreases to \(\log((3+\sqrt5)/2)\). Taking \(3^{1/\sigma}\) as the cutoff already gives the simpler constant \(\log3\). For marks of one integer the bound \(|k|=O_{d,P}(\sqrt{\log(2n)})\) follows from the height identity. A positive-density subset of the first \(N\) multiples consequently occupies \(N^{1-o(1)}\) different \(p\)-classes. This cyclic conclusion concerns initial index intervals, whereas (3a) is uniform in box translation.

Two private rational primes per index give a sharper version of (4b) and a finite support description. Use the Weierstrass coordinates \(x_W=12d/s,\ y_W=36d(x-y)/s\) satisfying \(y_W^2=x_W^3-432d^2\). Write \(x_W=U/B^2,\ y_W=V/B^3\) in lowest terms. Thus
\[
 V^2=U^3-432d^2 B^6,\qquad \gcd(U,B)=\gcd(V,B)=1,\qquad
 f=x_W^3/(432d^2).
\]
Fix a finite prime set containing \(6dp\) and the support of \(f(P)\). If the valuations of \(B\) outside the set were all zero modulo \(p\), write \(B=cW^p\) for one of finitely many \(c\). The resulting generalized Fermat equation has signature \((2,3,6p)\). The same condition on \(U=cW^p\) gives signature \((2,3p,6)\). Both are hyperbolic for every \(p\ge2\). In the first case \(\gcd(V,U,W)=1\), and in the second \(\gcd(V,W,B)=1\). Theorem 2 of Darmon and Granville therefore leaves only finitely many possible rational points in each case. Nontorsion prime multiples beyond a fixed cutoff have both a prime in \(B\) and a different prime in \(U\) at which the corresponding valuation is nonzero modulo \(p\). The former reduces to \(O\). The latter reduces to \(J\) or \(-J\), where \(x_W\) has a simple zero. The corresponding formal depths equal \(v_q(B)\) and \(v_q(U)\), respectively. Both primes have exact quotient order \(\ell\) for \(P\) at scalar prime index \(\ell\), by the original quotient-order argument.

Give each sufficiently large \(\ell\) its two successors. All successors are distinct as \(\ell\) and the choice of witness vary, and each exceeds \(\ell\). For rational \(f\) with \(p\ge5\), or complex \(z\) with \(p\ne3\), a large prime index is required if at least one valuation in either of its two target rows is nonzero modulo \(p\). A nonrequired large prime occurring in an admissible \(k\) forces BOTH successors into \(k\), and gives each successor exponent one specified nonzero residue modulo \(p\). Consequently if the given target has \(r\) required large indices, all possible large prime factors lie in a fixed set of size at most \(2r-1\) when \(r>0\), and there are none when \(r=0\). In fact start from the \(r\) required vertices and add any large predecessor with both successors already present. The entire graph is a forest since the arrows are increasing and each vertex has at most one incoming arrow. Each addition merges two different components; there can be at most \(r-1\) additions. Every admissible support is in this closure by backwards induction from its greatest member. As a result, if \(r\) is bounded, a single target contributes at most \(O_{d,P,p,r}((1+\log N)^{\pi(L_0)+2r})\) indices up to \(N\), with \(L_0\) fixed above the exceptional index cutoff.

Let \(\widetilde x_p\in(0,1/2)\) satisfy \(a+b^2=1\) for \(a=x/(1-x)\) and \(b=x/(1-x^p)\). With cutoff \(L=\max(L_0,\widetilde x_p^{-1/\sigma})\), a support with \(j\) nonrequired large vertices imposes one exponent constraint on each of \(2j\) distinct successors among its \(r+j\) vertices. Its Dirichlet weight is at most \(a^{r-j}b^{2j}\). There are at most \(\binom rj\) possible optional subsets. Their total contribution is at most \((a+b^2)^r=1\). Thus (4b) also holds with \(C_p\) replaced by \(-\log\widetilde x_p\) for the two-witness cases above. The constants for \(p=5\) and \(p=2\) are \(0.8133589\ldots\) and \(0.8596526\ldots\), the second for complex traces. For the rational square class the one-witness statement at fixed \(v_3(k)\) remains as above.

The same argument gives a rank-sensitive bound for the union of all power classes in an arbitrary affine \(\mathbb F_p\)-space \(V\) of dimension \(b\). For each \(0<\sigma<1\),
\[
 \#\{1\le k\le N:[u([k]P)]_p\in V\}
 \ \ll_{d,P,p,\sigma} N^\sigma
 \exp\!\left(C_{p,\sigma}\frac{b^{1-\sigma}}{\log(2+b)^\sigma}\right),       \tag{4c}
\]
under the same restrictions as (4b). Project \(V\) onto the valuations above all \(w_\ell\) for \(\ell>L=\max(L_0,3^{1/\sigma})\). Choose at most \(b\) individual valuation coordinates determining this projection, by linear algebra on its finite-dimensional direction space. Their distinct underlying index primes are called pivots. For any prescribed image, the proof of (4b) counts the whole image fiber: only the set of nonzero large-prime valuation rows was used. Retain the factor at each pivot \(\ell\) where one of the selected entries is nonzero. At such a required pivot its whole segment has weight at most \(2/(\ell^\sigma-1)\le3\ell^{-\sigma}\), and all other required segments still have weight at most one. There are at most \(p^2-1\) nonzero entry patterns at a pivot, since even the split trace has only two places there. Summing over the pivot values therefore introduces at most
\[
 \prod_{j=1}^{b}\bigl(1+3(p^2-1)t_j^{-\sigma}\bigr),
\]
where \(t_j\) is the \(j\)-th prime. The estimate \(t_j\gg j\log(2j)\) bounds its logarithm by the exponent in (4c). The small-prime Euler product is constant for fixed \(d,P,p,\sigma\).

Consequently \(b\le(\log N)^{A+o(1)}\) for fixed \(A>1\) implies at most \(N^{1-1/A+o(1)}\) members in \(V\). Apply (4c) with any fixed \(\sigma>1-1/A\), then let \(\sigma\) decrease to \(1-1/A\). Conversely any \(N^\delta\) selected indices for fixed \(0<\delta<1\) have actual affine power-class rank at least \((\log N)^{1/(1-\delta)-o(1)}\). Unit representatives of these power classes need only satisfy the original Fermat cubic.

Fix \(P\in E_d(\mathbb Q)\) of infinite order. Let \(\theta\) be its irrational real group parameter modulo one, and take an open subinterval of the positive arc. Among the inert primes \(\ell\equiv2\bmod3\) in \([X,3X/2]\), a positive proportion have both
\[
    A_\ell=[\ell+1]P,\qquad B_\ell=[\ell(\ell+1)]P
\]
in this subarc. Indeed each nontrivial Fourier mode of \(((x+1)\theta,x(x+1)\theta)\), even after adding \(jx/3\) to enforce the progression by three additive characters, has an irrational leading coefficient. Apply Rhin and Weyl's criterion, the prime number theorem in the progression, and subtract the counting asymptotics at \(X\) and \(3X/2\). Discarding the fixed bad primes, there are \(h\asymp X/\log X\) suitable \(\ell\).

At any such inert \(\ell\), \(E_d(\mathbb F_\ell)\) has \(\ell+1\) points. Cubing permutes residues, giving \(\ell\) affine solutions and the sole rational point \(O\) at infinity. Thus \(A_\ell\) reduces to \(O\). In the local parameter \(t=W/A\) at \(O\), one has
\[
 B/A=-1+(d/3)t^3+O(t^6),\qquad s=(d/3)t^2+O(t^5).
\]
The leading coefficients of the poles of \(f\) and \(z\) of order six and three are \(\ell\)-adic units. Multiplication of \(A_\ell\) by \(\ell\) increases \(v_\ell(t)\) by exactly one. At another selected prime \(\ell'\), the integer \(\ell\) is coprime to \(\ell'+1\). Indeed \(\ell'+1\) is even and smaller than \(2\ell\). Multiplication by \(\ell\) then preserves whether the reduction is \(O\), and preserves formal depth there. Every other rational reduced point has both \(z,f\) units, since neither nonreal infinity flex is rational over the inert residue field. At the unique place of \(K\) over each inert prime, normalized by \(v_{\ell'}(\ell')=1\), this proves
\[
 v_{\ell'}(f(B_\ell)/f(A_\ell))=-6\mathbf1_{\ell'=\ell},\qquad
 v_{\ell'}(z(B_\ell)/z(A_\ell))=-3\mathbf1_{\ell'=\ell}.
 \tag{4}
\]
Every pair of norm values is in \([4d]_3\). Both \(A_\ell,B_\ell\) are rational triples since \(3\mid\ell+1\), so all the trace values lie in \([c_d]_3\) as well. Equation (4) proves the simultaneous affine-dimension bounds. The \(2h\) positive marks give distinct unordered representations because their positive multiple indices are distinct for large \(X\), and no two are negatives in the cyclic group. Clearing their denominators gives
\[
 \log n\ll_{d,P}\sum_{\ell}\big((\ell+1)^2+\ell^2(\ell+1)^2\big)
       \ll_{d,P}X^5/\log X .
\]
Thus \(\log n\ll_{d,P}h^5(\log(2h))^4\), yielding the asserted lower bound. The input integers are unbounded because their numbers of representations tend to infinity.

For the varying-twist version choose the first \(h\) odd primes \(\ell_i\ge5\), let \(q=\prod\ell_i\), set \(a=(q^3+1)/2,\ b=(q^3-1)/2\), and \(d'=(q^6+3)/4\). Then \(P=(a/q,b/q)\) lies on \(E_{d'}\). Each \(\ell_i\) is good, and the parameter \(q/a\) at \(O\) has valuation one. Hence \(P\) is nontorsion by the local formal logarithm. Use the points \(U=[3]P,\ U_i=[\ell_i]U\). The formal parameter at \(\ell_j\) of \(U_i\) has valuation \(1+\mathbf1_{i=j}\), giving (4) relative to \(U\). All these marks are positive for large \(h\). On the fixed real cubic after isotrivial scaling \(P\) is at group distance \(O(q^{-3})\) from the diagonal parameter \(1/2\), because \((a-b)/(a+b)=q^{-3}\) is a local analytic coordinate at the diagonal. Every multiplier \(3\) or \(3\ell_i\) is odd and at most \(3q\), so every point stays in a fixed neighborhood of the positive diagonal. The height of \(P\) is \(O(\log q)\) by transfer to the fixed cubic; this also bounds the added dependence on \(\log d'\). Passing to the cube-free core and clearing denominators therefore gives
\[
 \log n\ll(1+\textstyle\sum_i\ell_i^2)\log q
              \ll h^4(\log(2h))^3.
\]
All traces again have one cubic class since every selected point is a rational triple. This proves the second stated rate.

### Gaps

The upper bound (4b) controls one class for one fixed generator. Its threshold depends on the twist and generator through Faltings' theorem. The lower constructions give arbitrarily many occupied classes within one cyclic subgroup and one integral fiber, with a power-of-logarithm lower bound. The unrestricted problem still requires control of the number of such classes and uniformity as \(d\) and the subgroup vary.
