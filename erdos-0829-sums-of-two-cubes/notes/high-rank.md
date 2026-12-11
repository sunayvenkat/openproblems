# A conditional rank-independent bound for primitive sums of cubes

## What does ordinary Vojta imply on this family?

### Statement

Assume Vojta's height conjecture with empty boundary for rational points on one fixed smooth projective fourfold over \(\mathbb Q\), specified below. For positive cube-free \(a\), write each solution to \(x^3+y^3=a\), \(x,y\in\mathbb Q_{>0}\), in reduced common denominator \(q\). Suppose a finite set \(S\) of such points has denominators at most \(Q\), each divisible by \(g\), and for some fixed \(\eta>0\)
\[
 \log a+3\log g\ \ge\ \eta(\log a+3\log Q).
\]
Then \(|S|\le C_\eta\), with an absolute constant depending on \(\eta\) and the fixed conjectural inequality. No restriction on the Mordell–Weil rank occurs. We count ordered pairs. The special case \(a=1\), where a coordinate might vanish if allowed, is harmless.

The following specializations clarify the scope.

- Taking \(g=Q=m\) gives a uniform constant for the number of **primitive positive integral** solutions \(u^3+v^3=N\), for every \(N=am^3\). Indeed primitiveness of \((u,v)\) forces the common denominator of \((u/m,v/m)\) to equal \(m\).
- Taking \(g=1,\ Q\le a^B\) gives a constant \(C_B\) for **all positive rational** solutions across the entire indicated denominator window on \(E_a\). This includes every integral representation when \(N\) is cube-free, and every representation of \(am^3\) when \(m\le a^B\).
- The individual-density conclusions in the main research and the two conditional bounds above have different hypotheses. The present result uses a conjectural height inequality. [Vojta's inequality as stated in Conjecture 5 of Silverman](https://arxiv.org/pdf/math/0407415#page=8)

### The fixed algebraic variety

Let \(E\) be the Fermat cubic \(U^3+V^3=W^3\) over \(\mathbb Q\), and let \(H\) be its reduced degree-three hyperplane divisor \(W=0\). Write \(Y=E^k\), \(k=4\), and \(B=H^k\), a reduced zero-dimensional subscheme. The group scheme \(\mu_3\) acts diagonally by simultaneous multiplication of the affine coordinates of all factors by the same cube root of unity. Each nontrivial element fixes precisely \(B\). Over an algebraic closure the local parameter \(W/U\) at any point of \(H\) transforms by the same scalar on each factor. The representation on the normal space at any point of \(B\) therefore has equal weights on every coordinate.

Blow up \(B\) in \(Y\), writing \(\rho:\widetilde Y\to Y\) and \(D\) for the sum of the \({3^k}\) exceptional components over \(\overline{\mathbb Q}\). Let \(X=Y/\mu_3\) and let \(\widetilde X=\widetilde Y/\mu_3\), with maps \(\pi:\widetilde Y\to\widetilde X\) and \(f:\widetilde X\to X\). All are defined over \(\mathbb Q\). The variety \(\widetilde X\) is smooth. Indeed, in a blowup chart the coordinate ratios are invariant under scalar multiplication and the one remaining coordinate \(z\) transforms by a primitive cube root. The invariant coordinates are those ratios and \(z^3\). The map \(\pi\) has ramification index three along \(D\) and is unramified away from it. Equivalently this is the blowup resolution of the cyclic quotient singularity of type \(\frac13(1,\ldots,1)\), with exceptional normal bundle \(\mathcal O_{\mathbb P^{k-1}}(-3)\). [Druel's description of scalar quotient singularities](https://druel.perso.math.cnrs.fr/textes/proj_flat.pdf)

The blowup formula and Riemann–Hurwitz give, up to linear equivalence over the algebraic closure,
\[
 K_{\widetilde Y}\sim(k-1)D,\qquad
 K_{\widetilde Y}\sim\pi^*K_{\widetilde X}+2D,\qquad
 \pi^*K_{\widetilde X}\sim(k-3)D .
\]
Here \(K_Y\sim0\) since \(Y\) is abelian. The coefficient is positive already at \(k=4\). This ordinary Vojta height condition can therefore see simultaneous proximity to the fixed-point locus. The projective equal-sums variety itself is birational to \(Y/\mu_3\). Its canonical class is torsion as a rational divisor before resolving the scalar quotient singularities. In particular, naive smooth-complete-intersection adjunction fails to show that these equal-sums varieties are of general type.

### The two height estimates

For a positive point of \(E_a\) write \(x_i=U_i/q_i,\ y_i=V_i/q_i\) in reduced common denominator, and let \(\alpha=\sqrt[3]{a}\). At every \(p\mid a\) the valuations of \(x_i,y_i\) coincide and are nonpositive. Otherwise the valuation of \(x_i^3+y_i^3\) would be a multiple of three, or at least three. At primes in \(q_i\) the valuations coincide and are negative by the same unequal-valuation test. Thus \(\gcd(U_iV_i,aq_i)=1\), apart from the excluded zero coordinates. The tuple of scaled points
\[
 P_i=[U_i:V_i:q_i\alpha]\in E(\overline{\mathbb Q})
\]
maps to \(X(\mathbb Q)\). In fact every Galois automorphism changes \(\alpha\) by the same cube root of unity for each \(i\). The tuple lies outside \(B\) and hence gives a unique point on each blowup, denoted \(\widetilde P\) upstairs and \(R\in\widetilde X(\mathbb Q)\) downstairs.

For the sup-norm Weil function of the divisor \(H\), at a place over \(p\) the nonarchimedean maximum of these three coordinates is \(1\). At every archimedean place their maximum is \(|q_i\alpha|\), since the rational coordinates are positive and \(\max(x_i,y_i)\le a^{1/3}\). It follows that the finite local height of \(P_i\) at \(H\) is \((v_p(q_i)+v_p(a)/3)\log p\), and the archimedean local height is zero. The ideal of \(B\) on \(E^k\) is the sum of the pullbacks of the individual ideals of \(H\). Its local Weil function is the minimum of the \(k\) local Weil functions, up to bounded terms whose global contribution is \(O(1)\). Blowup pulls back this ideal to \(\mathcal O(-D)\). Normalizing over places of the common number field and summing gives
\[
 h_D(\widetilde P)=\tfrac13\log a+\log\gcd(q_1,\ldots,q_k)+O(1).
\]
The use of a fixed ideal and fixed hyperplane Weil functions absorbs all model-dependent local constants, also at \(3\). This proof requires no good-reduction assertion at that prime. By the line bundle computation and functoriality of heights,
\[
 h_{K_{\widetilde X}}(R)
  =(k-3)\left(\tfrac13\log a+\log\gcd(q_1,\ldots,q_k)\right)+O(1).
\]
This is a height of a \(\mathbb Q\)-rational point downstairs, so the varying pure cubic field introduces no discriminant term. [Silverman's greatest-common-divisor height on blowups](https://arxiv.org/pdf/math/0407415#page=5)

Let \(A_0\) be ample on \(X\). Denote the exceptional divisor of the resolution \(f\) by \(D_X\), taking its reduced geometric components. The scalar quotient calculation gives \(-D_X\) relatively ample on the blowup resolution. For a sufficiently large fixed \(M\), use the ample \(A=Mf^*A_0-D_X\) on \(\widetilde X\). Since \(D_X\) is effective, its global height is bounded below outside its support, and
\[
 h_A(R)\le M h_{A_0}(f(R))+O(1)
 \ll_k 1+\sum_{i=1}^k \left(\tfrac13\log a+\log q_i\right).
\]
For the final comparison, pull \(A_0\) back to \(E^k\), where a fixed multiple of the standard product polarization dominates it. Each ordinary projective height \(h([U_i:V_i:q_i\alpha])\) is exactly \(\frac13\log a+\log q_i\) by the same local-coordinate computation.

### Uniformity of the exceptional set

Vojta predicts that for each \(\epsilon>0\) there is a **fixed** proper closed subset \(Z\subsetneq\widetilde X\) such that \(h_K(R)\le\epsilon h_A(R)+O_\epsilon(1)\) off \(Z\). Fix \(\eta\), and choose \(\epsilon\) sufficiently small in terms of \(\eta\), \(k\), and the ample-height constant. The two inequalities show that every ordered \(k\)-tuple from \(S\) maps into \(Z\) whenever \(\log a+3\log Q\) exceeds a constant depending on \(\eta\). For the bounded remaining heights Northcott applies, since the degrees of individual \(P_i\) are at most three. One can also enumerate the bounded possibilities for \(a,q_i,U_i,V_i\).

After inverse image under the finite \(\pi\) and proper image under \(\rho\), the closed set \(Z\) gives a fixed proper closed subset \(Z'\subsetneq E^k\). Properness follows by dimension. If \(T\subset E(\overline{\mathbb Q})\) is the set of scaled representation points, its Cartesian power \(T^k\) is contained in \(Z'\). There is a uniform bound for \(|T|\) depending only on \(Z'\). For an elementary proof, choose a sufficiently ample line bundle \(L\) on \(E\) and a nonzero section \(s\) of \(L^{\boxtimes k}\) vanishing on \(Z'\). Such a section exists after taking a fixed high power by projectivity. If \(|T|>\deg L\), restriction \(H^0(E,L)\to\bigoplus_{P\in T}L_P\) is injective, since a nonzero section has just \(\deg L\) zeros counted with multiplicity. Its \(k\)-fold tensor product stays injective over the algebraic closure and identifies with restriction of \(H^0(E^k,L^{\boxtimes k})\) to \(T^k\). This contradicts the choice of \(s\). The uniform bound on \(|S|=|T|\) follows.

## Which general multipliers does this already handle?

### The primitive case needs only qualitative Lang–Vojta

There is a separate proof for \(q_1=\cdots=q_k=m\), using the qualitative Lang–Vojta conjecture that \(S\)-integral points on a fixed log-general-type variety are not Zariski dense. Let \(V=\sum_i\operatorname{pr}_i^*H\) on \(Y\), an ample divisor, and let \(\Delta\) be the sum of its reduced strict boundary transforms downstairs on \(\widetilde X\). Every center of the blowup belongs to exactly one infinity divisor from each factor. Thus \(\rho^*V-kD\) is the effective strict boundary upstairs. The finite quotient is unramified at the generic point of every such component. Consequently
\[
 \pi^*(K_{\widetilde X}+\Delta)=\rho^*V-3D
 = (1-3/k)\rho^*V + (3/k)(\rho^*V-kD)
\]
up to linear equivalence. This is big for \(k\ge4\). The strict boundary has normal crossings geometrically. Locally upstairs it consists of coordinate hyperplanes in an ordinary point blowup, and the scalar group action changes only the exceptional local parameter. The quotient coordinates described above preserve the strict normal crossings. It follows that \(\widetilde X\setminus\Delta\) is of log general type.

For good primes outside a fixed finite \(S\), primitive tuples are integral on this open model. Away from \(am\), all factors are away from infinity. At \(p\mid am\), all \(k\) local parameters \(W_i/U_i\) at the respective infinity points have the same positive valuation \(v_p(a)/3+v_p(m)\). Their ratios on an upstairs blowup chart are therefore all units. This places the special fiber point on the exceptional divisor and outside every strict boundary component. The fixed models have good reduction outside finitely many primes, including the tame quotient and blowup construction after excluding \(3\). Properness of \(\widetilde X\) and this avoidance show that the rational tuple is \(S\)-integral downstairs, with the same \(S\) for every \(a,m\). Lang–Vojta gives a fixed proper closed exceptional set, and the tensor-product grid argument gives a uniform bound for primitive representations of every \(N\). [Qualitative conjecture and comparison with Abramovich's quadratic-twist construction](https://doi.org/10.4064/aa161-4-3)

Fix \(\delta>0\) and an integer \(s\ge1\). Count only those representations of \(N=am^3\) for which at most \(s\) distinct prime powers in the reduced \(q\mid m\) contribute at least \(\delta\log q\) to \(\log q\). Under the same fourfold conjecture their number is \(O_{\delta,s}((1+\log m)^s)\), uniformly in \(a\), \(m\), and the rank.

For \(q>1\), choose these prime powers \(p^{v_p(q)}\) with any deterministic tie-breaking rule and record \(p\) and \(j\) with \(2^j\le v_p(q)<2^{j+1}\). All points with a given tuple of bins have denominators divisible by \(g=\prod p^{2^j}\) and \(\log g\ge(\delta/2)\log q\). The conditional theorem bounds that whole class uniformly. The number of available individual bins is at most \(\sum_{p\mid m}(1+\lfloor\log_2 v_p(m)\rfloor)\le\Omega(m)\le\log m/\log2\), so the number of tuples of up to \(s\) bins is \(O_s((1+\log m)^s)\). The \(q=1\) class is covered separately by the theorem.

### Large reduced denominators, with arbitrary prime support

Write \(N=am^3\), \(a\) cube-free, and \(b=\frac13\log a\), \(H=b+\log m\). For each fixed \(0<\theta\le1\), the same ordinary Vojta conjecture implies
\[
 \#\{P\in E_a(\mathbb Q):x(P),y(P)>0,\ q(P)\mid m,\
                  b+\log q(P)\ge\theta H\}\ll_\theta1. \tag{1}
\]
In particular this bounds all points with \(q(P)\ge m^\theta\), including denominators spread across many primes. More generally, any nonempty set \(T\) of distinct positive points with \(q(P)\mid m\) and \(b+|T|^{-1}\sum_{P\in T}\log q(P)\ge\theta H\) has bounded size.

For \(H>0\), take four independent uniform points of \(T\), allowing repetitions. For every \(1\le j\le v_p(m)\), place weight \(\log p\) on a bin whose frequency is \(f_{p,j}=|T|^{-1}\#\{P:p^j\mid q(P)\}\). Add one bin of weight \(b\) and frequency one. The weights sum to \(H\). For \(G=b+\log\gcd(q(P_1),\ldots,q(P_4))\) independence and Jensen's inequality give
\[
 \frac{\mathbb E G}{H}
 =\frac{b+\sum_{p,j}(\log p)f_{p,j}^{\,4}}H
 \ \ge\left(\frac{b+|T|^{-1}\sum_{P\in T}\log q(P)}{H}\right)^4
 \ \ge\theta^4.
\]
Since \(0\le G/H\le1\), at least the fraction \(\theta^4/(2-\theta^4)\) of the ordered tuples have \(G/H\ge\theta^4/2\). The height estimates above send every such tuple into a single proper closed \(Z'_\theta\subset E^4\), provided \(H\) exceeds a constant depending on \(\theta\). Indeed \(h_K=G+O(1)\) and \(h_A\ll1+4H\), so one fixed sufficiently small \(\epsilon\) in Vojta works for the whole collection of tuples.

Choose a nonzero product section of \(L^{\boxtimes4}\) vanishing on \(Z'_\theta\), with \(D=\deg L\). If \(M=|T|\), such a section vanishes on at most \(4DM^3\) tuples of the scaled \(T^4\). For the inductive proof in \(k\) variables, expand the section against a basis of \(H^0(E,L)\) on the last factor and choose a nonzero coefficient section on \(E^{k-1}\). At most \((k-1)DM^{k-2}\) fibers of the grid can vanish identically by induction. Each remaining fiber has at most \(D\) zeros. The base case is the degree bound on a curve. Combining the two counts gives \(M\le4D(2-\theta^4)/\theta^4\). The scaled points are distinct because the scaling map on each twist is injective. At bounded \(H\) the integral data \(a,m,q,U,V\) range over finite sets. This covers \(H=0\), and \(m=1\) or \(a=1\) also cause no difficulty. For \(\theta>1\) the combined condition in (1) is empty whenever \(H>0\).

A further consequence is the rank-independent conditional estimate
\[
 \log\max(1,R(n))=o\!\left(\frac{\log n}{\log\log n}\right)
 \qquad(n\longrightarrow\infty). \tag{2}
\]
Here \(R(n)\) counts ordered nonnegative representations. Axial solutions add at most two. For fixed \(0<\theta<1/2\), (1) bounds the positive points with \(q\ge m^\theta\). Every fixed smaller denominator \(q\mid m\) contributes \(O(1)\) points by the primitive theorem applied to \(aq^3\). In fact \((q x(P),q y(P))\) is primitive. A common prime divisor would divide \(a\) to order at least three if it did not divide \(q\), and would contradict the reduced denominator if it did.

It remains to bound the number of divisors \(q\le m^\theta\). Put \(K=\log m/\log\log m\) for large \(m\). For fixed \(0<\eta<1\), the full divisor count on primes \(p\le(\log m)^{1-\eta}\) is \(\exp(o(K))\), since there are at most \((\log m)^{1-\eta}\) such primes and each has \(O(1+\log m)\) exponent choices. Larger primes occur in \(m\) with total multiplicity at most \(K/(1-\eta)\); in \(q\) they have total multiplicity at most \(\theta K/(1-\eta)\). Label each copy of each prime and represent an exponent by the initial segment of its copies. The large-prime part of \(q\) thus injects into the subsets of at most \(\theta K/(1-\eta)\) elements of a set of size \(\lfloor K/(1-\eta)\rfloor\). The binary entropy estimate and then \(\eta\downarrow0\) give
\[
 \log\#\{q\mid m:q\le m^\theta\}
   \le (H_{\rm bin}(\theta)+o_\theta(1))K,\qquad
 H_{\rm bin}(t)=-t\log t-(1-t)\log(1-t).
\]
Let \(\theta\downarrow0\). When \(m\to\infty\), the function \(x/\log x\) is eventually increasing and \(m^3\le n\), permitting comparison with \(\log n/\log\log n\). For bounded \(m\), the fixed-denominator result bounds every fiber. This proves (2). Its rate is ineffective here because the degree of \(Z'_\theta\) is unspecified.

## Which information is still missing for the full conjecture?

**Divisors with little intersection.** Let \(\ell\) tend to infinity through primes, index \(\ell^2\) distinct comparable rational primes \(p_{uv}\) by \((u,v)\in\mathbb F_\ell^2\), and take \(m=\prod_{u,v}p_{uv}\). The primes may be selected in \([\ell^3,2\ell^3]\) for all sufficiently large \(\ell\), by the prime number theorem. For each polynomial \(f\) of degree at most \(d=\lfloor\sqrt\ell\rfloor\), set \(q_f=\prod_{u}p_{u,f(u)}\). Then \(\log q_f\asymp\ell\log\ell\), while any distinct \(f,g\) give \(\log\gcd(q_f,q_g)\ll d\log\ell\). There are \(\ell^{d+1}\) different divisors and \(\log m\asymp\ell^2\log\ell\). These exceed every fixed power of \(\log m\), although the common divisor of any two or more distinct members carries a vanishing fraction of their logarithm. The example consists of divisors only. Proving that all arithmetic families of representation denominators avoid this pattern needs extra information.

**Why unrestricted VC dimension also fails.** Fix a positive-rank cube-free twist and a non-torsion rational point \(P\). For distinct primes \(\ell_1,\ldots,\ell_s\), Everest, Ingram and Stevens give a primitive denominator prime \(p_j\) of \(\ell_jP\). The preimage of the formal-group reduction kernel at \(p_j\) in \(\mathbb ZP\) is exactly \(\ell_j\mathbb ZP\). For any prescribed subset of indices choose a congruence class \(k\) that is \(0\bmod\ell_j\) on the subset and \(1\bmod\ell_j\) elsewhere. Every point \(kP\) in that class has the given pattern. There is one with positive summands by density of the arithmetic progression of multiples in the connected real elliptic curve. The finitely many selected points have a single common denominator multiplier. Thus the sets of primes dividing denominators already shatter arbitrarily large families on one curve. Any restriction on shattering must control the cost in \(\log m\). [Primitive divisor theorem](https://arxiv.org/abs/math/0703553)

**Why the height lattice alone cannot resolve cube-free \(N\).** The previous height and subgroup-counting bounds, specialized to \(m=1\), have no prime-power subgroups from \(m\). A model using only those inequalities can declare all shortest vectors of a lattice to be represented, with \(q=1\). Normalize its minimum squared length to \((\log a)/9\). The main lower- and upper-height inequalities hold for those vectors. One may set \(q(w)=1\) when using the required upper bound for other vectors. Barnes–Wall lattices of dimension \(r=2^h\) have \(\prod_{j=1}^h(2^j+2)\) shortest vectors, which is superpolynomial in \(r\). Taking \(a\) to be the product of the first \(r\) primes gives \(\log a=O(r\log r)\), so this abstract information permits more than every fixed power of \(\log a\). This constructs no elliptic curve. The fourfold proof uses arithmetic at primes of \(a\), information missing from that abstract estimate. [Nebe and coauthors on the Barnes–Wall kissing number](https://www.math.rwth-aachen.de/~Gabriele.Nebe/papers/BW.pdf)

**Earlier work and scope.** Abramovich gave conditional uniformity results for stably integral elliptic points. A related conclusion on the minimal quadratic twist family \(Dy^2=x^3+Ax+B\) follows from Lang–Vojta. That equation and stable integrality impose different integral conditions from \((u,v)\in\mathbb Z_{>0}^2\) on the Fermat cubic. Silverman gives conditional elliptic denominator gcd estimates away from exceptional proper subsets. The argument above applies the height inequality over the rational quotient and uses a Cartesian power to control its exceptional subset. I have not established priority for these consequences. The full Erdős upper bound for diffuse multipliers and unbounded ranks remains open, even in the present conditional argument. [Abramovich](https://arxiv.org/abs/alg-geom/9505038) [Conceição, Theorem 1.2](https://doi.org/10.4064/aa161-4-3) [Silverman](https://arxiv.org/abs/math/0407415)

