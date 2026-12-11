# Exact ternary fibers and the least taxicab input

## Can exact positive binary fibers be transferred with a uniform coefficient?

### Takeaway

Yes. Put \(n=dm^3\) with \(d\) cube-free, \(H=\log(3n)\), \(L=\log(3d)\), and \(r=\operatorname{rank}F_d(\mathbb Q)\). The multipliers \(u\) for which every unordered positive row at \(nu^3\) is the scaling by \(u\) of a row at \(n\) have natural density \(\gg[(1+r)(1+\log(H/L))]^{-1}\), with an absolute constant. This gives an exact ternary transfer in the same \(X^{2/3}/\log X\) normalization as the previously obtained inclusion.

### Cited Findings

- The existing project already identifies the forbidden-denominator divisibility set and proves qualitative positive natural density and a cofinite-in-density set of admissible multiplier primes with restrictions on exponents. [Earlier multiplier-density proof](../mixed-multiplier-density.md)
- Cubic twists of the Fermat curve have uniform canonical-height lower bounds of order \(\log(3d)\). Their rational rank is \(O(1+\omega(d))\) by rational 3-isogeny descent. [Jedrzejak, §2](https://doi.org/10.1017/S0004972700034997) · [Bhargava–Elkies–Shnidman, §2](https://arxiv.org/abs/1610.05759) · [Existing descent verification](<../../reports/Divisor constraints for cube sums.md>)
- The rough squarefree transfer gives the large-square lattice estimate and an absolute bound for repeated norms used below. [Prior report, Theorem 1](<../../reports/High multiplicities in cube sums.md>)

### Inferences

Let \(U(n)\) count unordered pairs of positive integers and \(\mathcal B_n\) be the denominators \(b>1\) of positive rational points on \(F_n:x^3+y^3=n\), with denominators taken in primitive integral projective coordinates. The exact multipliers are precisely those divisible by no \(b\in\mathcal B_n\). For a positive row \([a:c:b]\) the map to \(F_1\) gives the point \([a:c:b\sqrt[3]n]\) of logarithmic projective height at most \(\log b+H/3\). The hyperplane divisor is \(3(O)\). For the lower canonical-height estimate there is an elementary check on the isomorphic cube-free model \(F_d\). Any primitive integral \([a:c:w]\) there has \(\gcd(a,c)=1\), hence on scaling to \(F_1\) the finite places contribute zero and the archimedean height is at least \((\log d)/3\). The fixed height comparison gives \(\widehat h\ge(\log d)/9-O(1)\), with Northcott for bounded \(d\). The torsion count is bounded. Euclidean packing therefore bounds the number \(N_n(V)\) of individual positive points of denominator at most \(V\) by
\[
                   C(1+C\sqrt{(H+\log V)/L})^r.
\]

Set \(\lambda=(1+r)(1+\log(H/L))\), \(Y=\exp(C_0\lambda)\). Choose \(C_0\) absolutely large. Then \(N_n(V)\le V^{1/4}\) for all \(V\ge Y\). At \(\log V=C_0\lambda\) this follows by \(r\ll L\) and taking logarithms. For larger \(\log V\) the quotient \(\log(2+(H+\log V)/L)/\log V\) decreases. Partial summation yields \(\sum_{b>Y,\ b\in\mathcal B_n}1/b\ll Y^{-3/4}\). In \([V/8,V/4]\) with \(V\ge Y^{C_1}\), the one-dimensional lower sieve gives \(\gg V/\log Y\) integers with least prime factor \(>Y\). Those divisible by any remaining forbidden \(b\) cost \(O(VY^{-3/4})\). Among these rough integers the ones with \(\varphi(u)/u<1/2\) cost \(O(V/Y)\), since \(1-\varphi(u)/u\le\sum_{p\mid u}1/p\) and \(\sum_{p>Y}1/p^2\ll1/Y\). The surviving exact multipliers prove the lower proportion in every such interval. The same denominator tail proves existence of the natural density by periodic approximation. [Fundamental lemma](https://pub.math.leidenuniv.nl/~evertsejh/Fundamental%20Lemma.pdf#page=3)

An explicit elementary subfamily requires no heights. If \(u\) has only primes \(2\bmod3\) and its least prime exceeds \((4n)^{1/6}\), then \(u\) is exact, even with arbitrary exponents. In a row at \(nu^3\) divide both coordinates by their common gcd with \(u\), leaving \(a^3+c^3=nw^3\). At every \(p\mid w\), both coordinates are units. The Eisenstein norm \(a^2-ac+c^2\) is a unit at this inert prime. Hence \(w^3\mid a+c\le w(4n)^{1/3}\), forcing \(w=1\). This makes the inert-prime constraint explicit in the earlier denominator argument.

Write \(e(n)=\prod_{p\mid n,\ 3\mid v_p(n)}p,\ E=e(n)/\varphi(e(n))\), and \(T=X^{1/3}, V=T/n^{1/3}\). Use the same box \(T/2<t\le3T/4,\ V/8<u\le V/4\). Sieve the single variable \(t\) for each surviving \(u\). For \(p\nmid u\) the local zero density is \(\nu_p/p\), with \(\nu_p=\#\{s^3=-n\bmod p\}\), and for \(p\mid u\) it is \(1/p\). The change at those \(p\) loses at most \(\varphi(u)/u\) in the lower Euler product. At \(u=1\) this product differs from the two-variable product of the preceding report by bounded factors, since their good-prime densities differ by \(O(1/p^2)\). Consequently the lower product at \(z=X^\eta\) is \(\gg1/(EL\log X)\). The one-variable sieve errors per \(u\) sum to \(T^{1/3+o(1)}\) at level \(T^{1/3}\), since each squarefree modulus \(l\) has at most \(3^{\omega(l)}\) forbidden classes. Require \(\eta>0\) small and absolute.

After sieving, remove square divisors \(p^2\mid t^3+nu^3\) with \(p>z\) by the previous lattice argument over *all* multipliers. This costs \(O(T^{3/2}/\log T+TV(1+\omega(n))/z)\). Finally each squarefree rough \(k\) arises \(O_\eta(1)\) times by counting the ideals \((t+u\sqrt[3]n)\) and the bounded-height ratios of their positive generators. Hence
\[
 \#\{k\in \mathcal A_\eta(X):\exists\,t,\ t^3>k/2,\ \mathcal R(k-t^3)=u\,\mathcal R(n)\}
   \gg \frac{X^{2/3}}{n^{1/3} EL\lambda\log X}.                           \tag{1}
\]
Here \(\mathcal R(n)\) is the full positive unordered fiber, \(u\) is existential and \(u\,\mathcal R(n)\) scales both coordinates. It suffices that \(V\ge Y^{C_1}\) and \(X\ge C n^2(EL\lambda)^6\). In fact the second condition implies the first after adjusting its absolute constant: \(r\ll1+\omega(d)\ll L/\log(2L)\) gives \(\lambda\ll H/\log(2H)\), by splitting at \(L=\sqrt H\), while \(X\ge n^2\) gives \(V\ge n^{1/3}\). The finitely many smaller \(n\) can be included by an absolute enlargement of \(C\). The shape is preserved with all internal coordinate gcds. The condition \(t^3>k/2\) guarantees every residual row fits below \(t\).

### Gaps

An upper bound on how often a high-multiplicity fiber occurs at a specified integer does not follow from (1) alone. Exact transfer gives a quantitative inverse test below.

## What observable on rough targets measures the least input with \(j\) representations?

### Takeaway

Let \(T_j=\min\{n:U(n)\ge j\}\). A finite-scale statistic computable from rough squarefree three-cube targets determines \(T_j\) up to powers of its logarithm. Its logarithm recovers \(-\frac13\log T_j\) with absolute error \(O(\log\log(3T_j))\), uniformly for \(X\ge(3T_j)^{C_2}\). An upper tail of stretched-exponential form for this statistic at fixed levels is equivalent to the unrestricted Erdős bound.

### Cited Findings

- Nontrivial pure cubics \(K\) have quadratic resolvent \(E_0=\mathbb Q(\sqrt{-3})\) and \(\zeta_K(s)=\zeta(s)L_{E_0}(s,\chi)\), for the cubic Hecke character of \(K E_0/E_0\). The preceding report gives the short-period-cell bound in the Eisenstein principal ideal ring. [Artin induction, Proposition 3.1](https://link.springer.com/article/10.1007/s00222-025-01373-6) · [Prior cell argument](<../../reports/High multiplicities in cube sums.md>)
- The number-field Mertens theorem identifies the fixed-field residue factor. The elementary estimates below also hold on varying fields and at finite observation scales. [Garcia–Lee, Theorem 1](https://arxiv.org/pdf/2007.10313#page=2)

### Inferences

For \(k\in\mathcal A_\eta(X)\) and an integer \(t\) with \(k/2<t^3<k\), enumerate the nonempty \(t\)-packet of positive triples. Let \(g\) be the joint gcd of **all** smaller coordinates of those triples. Its normalized residual is \(a(k,t)=(k-t^3)/g^3\). Dividing all pairs by \(g\) gives exactly \(\mathcal R(a)\): any missing row would scale to a row at \(k-t^3<t^3\), which would have appeared in the packet. In particular \(a\) has aggregate gcd one. Count every \(k\) at most once within each residual bucket, even when more than one \(t\) qualifies. Set
\[
 F_\eta(j;X)=\frac{\log X}{X^{2/3}}\max_{a\ge1}
  \#\{k\in\mathcal A_\eta(X):\exists\,t,\ k/2<t^3<k,\
                a(k,t)=a,\ |\mathcal R(k-t^3)|\ge j\}.
\]
The maximum is taken separately in each observation window \(X\), and is zero if empty.

There are absolute \(c,C,C_2>0\) such that
\[
 \frac{c}{T_j^{1/3}\log^C(3T_j)}
       \le F_\eta(j;X)\le
 \frac{C\log^C(3T_j)}{T_j^{1/3}}\qquad(X\ge(3T_j)^{C_2}).                \tag{2}
\]
The upper bound holds for every \(X\) sufficiently large, including \(X\) below this threshold. The lower bound already holds at the sharper near-quadratic onset \(X\ge C T_j^2(EL\lambda)^6\), evaluated at \(n=T_j\). For this bound \(T_j\) exists by denominator clearing on any positive-rank twist. Its entire fiber has joint gcd one by minimality. For every \(k\) supplied by (1) the gcd is exactly the multiplier \(u\), so its normalized residual is \(T_j\). Also \(EL\lambda\ll\log^C(3T_j)\).

For the upper bound, any witness for bucket \(a\) gives \(k=t^3+au^3\) with \(u=g,\ 1\le t\le X^{1/3},\ 1\le u\le(X/a)^{1/3}\). For each \(u\) apply the upper sieve in \(t\) to this full interval. Compared with the product for \(u=1\), the local factors can increase by at most \(f(u)=\prod_{p\mid u}(1+C/p)\). At \(2,3\) the zero density is unchanged and at larger primes this follows from \(\nu_p\le3\). Divisor expansion gives \(\sum_{u\le V}f(u)\ll V\prod_p(1+C/p^2)\ll V\), uniformly even for small \(V\). The one-variable remainder \(T^{1/3+o(1)}\) per \(u\) is \(\ll T/\log X\).

For the base local product put \(L_a=\log(3\operatorname{core}(a))\) and \(E_a=e(a)/\varphi(e(a))\). The base density compared to the zeta factors has \(1+O(1/p^2)\) at good primes, exactly one at totally ramified \(p\mid a\), and upper factor \((1-1/p)^{-2}\) at the remaining bad primes. The product of \(\zeta_{K,p}(1)\) for \(p\le z=X^\eta\) is comparable with absolute constants to \(\zeta_K(\sigma)\) for \(\sigma=1+1/\log z\). For \(p\le z\) bound the change by \(\sum (1/p-p^{-\sigma})=O(1)\). For \(p>z\) Chebyshev and partial summation give \(\sum p^{-\sigma}=O(1)\). All higher local powers have bounded log sum.

Here is an effective lower bound \(\zeta_K(\sigma)\gg(\log z)/L_a^2\). Write \(Q=N\mathfrak f\le27\operatorname{core}(a)^2\). The Eisenstein disk estimate gives a partial character sum \(O(Q+\sqrt{xQ})\) through norm \(x\). Summing the weight \((\log NI)/(NI)^s\) absolutely up to \(Q\), and by partial summation above \(Q\), gives \(|L'_{E_0}(s,\chi)|\ll\log^2(2Q)\) uniformly for real \(1\le s\le2\). For \(M=K E_0\), abelian factorization gives \(\zeta_M(s)=\zeta_{E_0}(s)|L_{E_0}(s,\chi)|^2\ge1\), and \(L_{E_0}(s,\chi)=\zeta_K(s)/\zeta(s)>0\) for real \(s>1\). Thus \(L(1+\epsilon,\chi)\gg\sqrt\epsilon\) for \(0<\epsilon\le1\). Taking \(\epsilon_0=c/\log^4(2Q)\) with sufficiently small \(c\), the derivative bound supplies \(L(s,\chi)\gg1/\log^2(2Q)\) for \(1\le s\le1+\epsilon_0\). Above that interval positivity already gives the conclusion. This proves the bound without GRH, Siegel zero estimates or Brauer–Siegel.

It follows uniformly for every contributing \(a\) that its normalized bucket mass is at most \(C a^{-1/3}E_a^2 L_a^2\). Such a bucket forces \(U(a)\ge j\) and hence \(a\ge T_j\). Bounding the logarithms and maximizing this eventually decreasing bound proves (2). Any maximizing residual is at most \(T_j\log^{C'}(3T_j)\), by inverting the same inequality and enlarging constants.

In particular,
\[
 -\log F_\eta(j;X)=\tfrac13\log T_j+O(\log\log(3T_j))
\]
uniformly throughout the range of (2). Either \(\liminf_{X\to\infty} F_\eta(j;X)\) or its limsup can be used at fixed integer \(j\). For either choice, a bound \(\ll\exp(-c j^\delta)\) for some \(c,\delta>0\) and every sufficiently large \(j\) is **equivalent** to \(U(n)\ll\log^B(3n)\) for some \(B\). Indeed \(T_j\) having stretched-exponential lower growth is equivalent to the latter bound, and the two sides of (2) transport the growth in both directions. The exposed observable and its finite-scale estimate distinguish this from the previous sufficient condition on the **total** mass, whose level two is infinite. This does not prove the upper tail at unbounded \(j\).

### Gaps

No known upper theorem supplies the stretched-exponential decay in \(j\) in (2). The natural scale \(T_j^{-1/3}\) is a two-sided result about the ternary observables. Using a bound on \(T_j\) as the input to prove the necessary decay would be circular for the unrestricted binary problem.

## Can the exact transfer occur at genuine primes? Can three signed quadratic identities force three positive rows?

### Takeaway

Every fixed positive binary fiber occurs *without extra smaller-coordinate rows* at \(X^{2/3-o_n(1)}\) genuine primes in \([X/2,X]\). In addition **no squarefree real binary sextic admits three quadratic decompositions that are simultaneously positive and distinct at one real parameter**. This rules out the entire quadratic-parameter mechanism from the level-two lower bound at level three.

### Cited Findings

- Heath-Brown and Moroz count distinct primes in a shrinking square of side \(\Delta=Y(\log Y)^{-c}\) after a fixed scalar progression and integral translate. Their local factors are independent of the progression off its modulus. At primes of the modulus with every value a unit, \(\Gamma(p)=0\). [Theorem 2, equations (2.35), (2.36) and (3.1)](https://ora.ox.ac.uk/objects/uuid%3Af9bbed32-c170-427e-b683-8fd72a426827/files/m98f5c889f0f41496bdbd5f3cfca2b711#page=15)
- Reznick obtains an additional polynomial representation by the secant operation on the Fermat cubic and classifies binary sextics admitting many complex quadratic decompositions. [Reznick, Theorems 5.6 and 7.3](https://arxiv.org/pdf/2002.00888#page=20)

### Inferences

For fixed represented \(n\), choose an integer \(L_0>\sqrt[3]n\). Fix \(B\) sufficiently large in terms of \(n\), \(Q_B=\prod_{p\le B}p\), and a residue \(t_0\bmod Q_B\) making \(t_0^3+n\) a unit. This is possible locally even at two and three. Apply the prime theorem to the homogeneous cubic \((x+L_0 y)^3+n y^3\) after the progression
\[
               u=1+Q_B y,\qquad t=t_0+Q_B(x+L_0 y).
\]
No prime divides all values. On a normalized shrinking square \(Y<x,y\le Y+\Delta\) the theorem gives \(\gg c(n)\Delta^2/\log Y\) distinct prime values. The leading constant can be taken independently of \(B\) in these *normalized* coordinates. In the displayed HBM formulas, at \(p\mid Q_B\) the unit value has \(\Gamma(p)=0\), and each formerly existing factor \(1-\Gamma_0(p)\) is replaced by one, with the additional factor \((1-p^{-2})^{-1}\ge1\). Elsewhere the factors are unchanged. The implied onset and shrinking exponent may depend on the fixed progression.

No forbidden \(b\le B\) divides \(u\). For the remaining forbidden denominators write \(\delta_B=\sum_{b>B,\ b\in\mathcal B_n}1/b\). The same packing estimate, with \(n\) fixed, gives
\[
   \delta_B\ll_n (\log(2B))^{r/2}/B,\qquad
   \#\{b\in\mathcal B_n:b\le x\}\ll_n(1+\log x)^{r/2}.
\]
For each \(b>B\) coprime to \(Q_B\), its divisibility costs at most \(\Delta/b+1\) possible \(y\). Only \(b\le O(Q_BY)\) occur. Therefore at most \((\delta_B+o(1))\Delta\) slots are bad, with \(B,n\) fixed as \(Y\to\infty\).

For fixed \(y\), sieve \(x\) over its interval of length \(\Delta\). The previous one-variable upper sieve applies off \(Q_B\); erasing the base factors at its primes costs \(\ll(\log(2B))^C\). This bounds prime outputs in that row by \(\ll_n(\log(2B))^C f(u)\Delta/\log Y\), up to an error \(O(\Delta^{1/2+o(1)})\), uniformly in \(y\). On the progression \(u=1+Q_By\), \(\sum_y f(u)^2\ll\Delta+o(\Delta)\), with absolute leading constant: write \(f^2=1*h\) with \(h(l)\ge0\) supported on squarefrees and \(h(l)\le C_3^{\omega(l)}/l\). Each \(l\) coprime to \(Q_B\) costs at most \(\Delta/l+1\); the two parts sum to \(O(\Delta)\) and \(O((\log(Q_BY))^{O(1)})\), respectively. Cauchy now bounds the prime outputs lost to all bad \(y\) by
\[
      O_n\big((\log(2B))^C\sqrt{\delta_B}\big)\,\Delta^2/\log Y
        +o_{n,B}(\Delta^2/\log Y).
\]
Choose \(B\) first to make its leading constant smaller than half the HBM constant. Positivity and \(t^3>k/2\) follow from \(t/u>\sqrt[3]n\) for large \(Y\). Center the box at a scale giving leading value \(3X/4\); all primes then lie in \([X/2,X]\). This gives the exact prime transfer with the stated fixed-input exponent.

**Three positive quadratic rows are impossible.** Suppose \(F\) is a squarefree real homogeneous binary sextic, and represent it as \(f_i^3+g_i^3\) by real quadratic forms. Treat rows up to interchange. Reznick's Theorems 5.5–5.6 and (1.10), (1.12) classify the case of at least three decompositions over \(\mathbb C\). With exactly three, the decompositions are simultaneously equivalent to the three in (1.10), which are related by the secant operation by Theorem 7.3. With more than three, \(F\) is complex-projectively equivalent up to scalar to \(Q_1=x^6+y^6\) or \(Q_2=xy(x^4-y^4)\). These equivalences allow different cube-root phases on individual summands, so the real arguments below are needed. [Reznick, Theorems 5.5–5.6, equation (5.6) and Theorem 7.3](https://arxiv.org/pdf/2002.00888)

For a secant-related triple, regard each real row as a point \(P_i\) on \(F_F:x^3+y^3=F(t,1)\) over \(\mathbb R(t)\). The independent coordinate changes \((x,y)\mapsto(\omega^a x,\omega^b y)\) have linear part a CM unit and translation part a flex. This follows either from the infinity flexes and the invariant differential \(dx/y^2\), or directly from the automorphisms of the pointed elliptic curve. Swapping is negation. Common changes of parameter and scale preserve the group law. The complex secant identity therefore yields \(\sum c_iP_i=0\) modulo torsion with \(c_i\in\{\pm1,\pm\omega,\pm\omega^2\}\).

Conjugation gives the conjugate relation on the same real \(P_i\). Over \(\mathbb Q\), expanding coefficients in \(1,\omega\) produces the two separate real relations modulo torsion (subtract the conjugates and invert \(\omega-\omega^2\) after tensoring with \(\mathbb Q\)). If the coefficient vectors are not all proportional over \(\mathbb Q\), those two relations are independent and the real \(P_i\) span rank at most one. All have the same nonzero height: on \(C:w^3=F(t,1)\) each map \([f_i:g_i:w]\) to \(F_1\) has degree two since \([f_i:g_i]\) has degree two and the Fermat map to \([x:y]\) has degree three. Equality of heights also follows from the quadratic coordinate degrees. Torsion in \(F_F(\mathbb R(t))\) is trivial: after adjoining \(w\) torsion maps from \(C\) into the constant torsion are constant, and deck invariance fixes just the three infinity flexes. Only the identity flex is real. Equal-height points of a one-dimensional rational span thus differ at most by sign, contradicting distinct unsigned rows. Otherwise \(c_i\) are one common CM unit times signs. This gives a genuine relation \(\pm P_1\pm P_2\pm P_3=O\). At a real specialization of positive cube value, the corresponding signed rows are collinear. Negation interchanges coordinates and preserves positivity. The graph \(y=(N-x^3)^{1/3}\) is strictly concave on \(0<x<N^{1/3}\), so three distinct unsigned rows cannot all be positive.

For the \(Q_1\) orbit, (5.6) gives four decompositions. There is a distinguished row of two squares of linear forms, and the other three are exactly the secant triple (specialization \(\lambda=i\) and the change stated after (5.6)). Any simultaneous positive triple omitting the distinguished row has just been excluded. If the distinguished row is real and positive at one parameter, choose real linear coordinates expressing its summands as \(a x^2,b y^2\), \(a,b>0\). Thus \(F=a^3x^6+b^3y^6\). Substitute \(u=2^{-1/6}\sqrt a\,x,\ v=i2^{-1/6}\sqrt b\,y\) in Reznick (5.6) for \(2u^6-2v^6\). Each other summand has coefficients proportional by the common real factor \(2^{-1/3}\) to \(\omega^h a,\ \pm i\sqrt{ab},\ \omega^{-h}b\), \(h\in\{0,1,2\}\). A cube-root phase making the first and last coefficients real forces \(h=0\) and phase one, leaving the middle coefficient imaginary. The distinguished positive row then has no second real companion.

For \(Q_2\), the six projective roots \(0,\infty,\pm1,\pm i\) are the vertices of a regular octahedron on the Riemann sphere. The holomorphic symmetry group consists of its 24 rotations. Indeed the affine stabilizer of infinity preserves the centroid of the other five points, hence fixes zero and has at most four elements; the 24 rotations already act. A real form transports complex conjugation to an antiholomorphic symmetry with a fixed circle. Composing it with ordinary conjugation is holomorphic, so it is an orthogonal reflection preserving the octahedron. In the axes through opposite vertices its matrix is a signed permutation. A reflection has trace one and has either two or four fixed vertices, by checking a diagonal matrix or a transposition with one positive fixed coordinate. Thus any real form has two or four simple real roots. All real roots of a real sum \(f^3+g^3\) belong to \(s=f+g\), because the other factor is strictly positive except at a common real zero, impossible for squarefree \(F\). Four roots exclude even one real row. With two roots, all choices of \(s\) are proportional to their common quadratic. Of the other two conjugate root pairs, \(h=f+\omega g\) must contain one root from each, and \(\bar h\) takes the others. Up to conjugation there are only two partitions. For each, \(h,\bar h\) are linearly independent and \(s=-\omega h-\omega^2\bar h\); parallel \(s\) therefore fixes their coefficients up to common real scale. Replacing the partition by its conjugate corresponds to swapping \(f,g\) (and the corresponding phase). The fixed \(F\) fixes the remaining real scale. There are at most two real rows. This proves the claimed positive-row obstruction in every complex orbit.

Consequently no genuine rational conic of ordered, pairwise-distinct equal-sum rows can meet the strictly positive locus of the projective three-row collision variety. A rational conic with a rational point is parametrized by quadratics. If its sextic has repeated roots and is not a cube, Reznick Theorem 5.7 already gives at most one honest decomposition. If it is a scalar times a cube, every row is constant up to the common scaling, since a rational map from the parameter line to a fixed smooth Fermat cubic is constant. This yields a single projective configuration. Across any noncube sextic, a common proportional summand in two different decompositions would give a rational map from the parameter line to a smooth diagonal cubic by subtracting the identities, and likewise cannot yield two genuinely different decompositions.

### Gaps

The prime theorem gives no uniform one-logarithm lower coefficient or polynomial onset for varying \(n\). The two-sided quantitative test above is proved on rough squarefree targets. Signed identities, bounds on individual fixed cubic surfaces, and the aggregate sixth moment do not presently yield a pointwise answer for all \(n\).
