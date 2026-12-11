# Inert torsion and distinct heights at one multiplier

The common-divisor argument bounds the number of indivisible rational points for each divisor \(M\) used to test their complex multiples. Can the height inequality, the local elliptic groups and the independent-pair gcd estimate produce polynomially many choices of \(M\) covering all the points? The following construction separates that question from those three inputs. Its local homomorphisms take values in the actual groups of one cubic twist at **all primes of the multiplier**. Its lattice and heights are constructed. Realizing its marked vectors by global rational points on the twist would require additional arithmetic. [The common-divisor counting theorem, condition (4)](Common%20CM%20annihilators%20and%20distinct%20heights.md#a-different-scalar-and-different-primes-for-every-point)

**Theorem.** For arbitrarily large primes \(\ell\equiv2\pmod3\), there are a cube-free \(d\), a square-free \(m\) supported on good split primes of \(E'_d:y^2-dy=x^3\), a free rank-\(\ell\) lattice \(\Lambda\), and a positive quadratic height \(H\) on \(\Lambda_{\mathcal O}=\mathcal O\otimes\Lambda\), where \(\mathcal O=\mathbb Z[\omega]\), \(\omega^2+\omega+1=0\), with the following properties. Put \(b=(\log d)/3\) and \(t=\log(2d)\).

* At each \(p\mid m\) and each place of \(K=\mathbb Q(\omega)\) above it, a homomorphism into \(E'_d(\mathbb Q_p)\) respects the indicated CM action. The two maps agree on \(\Lambda\). Let \(W(Z)\) record, prime by prime, the largest formal depth attained at either place. For nonzero \(Z\), this integer is finite, \(b+\log W(Z)\le H(Z)+O(1)\), and \(H(\alpha Z)=N(\alpha)H(Z)\).
* For **all** pairs independent over \(K\),
\[
       \log\gcd(W(Z),W(Z'))\ll
                \ell^{-1/2}\big(H(Z)+H(Z')\big).                       \tag{1}
\]
  The implied constant is absolute. Even independent choices of the maximizing places for the two points are allowed.
* At the single \(n=dm^3\), at least \(\exp(c\sqrt\ell)\) indivisible marked vectors \(v\in\Lambda\) have distinct heights, \(W(v)\mid m\), and \(|H(v)-b-\log W(v)|\le1\). The logarithm of \(n\) is \(\ell^{O(1)}\), and \(\min_{Z\ne0} H(Z)/t\longrightarrow\infty\).
* Fix \(B\ge1\) and \(0<\rho\le1\). For any \(M\mid m\), at most \(O_{B,\rho}(1)\) marks admit some \(0\ne\alpha_v\in\mathcal O\) with
\[
 H(\alpha_vv)\le B(t+\log M),\qquad
 \log\gcd(M,W(\alpha_vv))\ge\rho\log M.                                 \tag{2}
\]
  Covering these heights by such tests therefore takes at least \(\exp(c'\sqrt\ell)\) different divisors, even when the divisors are chosen after seeing all the data.

## The lattice and the local maps

Use \(k=\lfloor\sqrt\ell/4\rfloor\), \(h=2k-1\), and \(J=3\ell^4\). In \(\mathbb Z^\ell\), let \(\Lambda_0\) have coordinate sum zero and power sums \(\sum_j j^a z_j\equiv0\pmod\ell\) for \(1\le a<k\), with \(0\le j<\ell\). Choose the largest common class of these power sums among the binary vectors of weight \(h\). Take one member \(y\), put \(\Lambda=\Lambda_0+\mathbb Zy\), and mark every member of the class. There are at least \(\binom\ell h/\ell^{k-1}\ge 2^h\sqrt\ell\) marks. The integer functional \(s(z)=\sum_j z_j/h\) is one at every mark, proving indivisibility. The squared Euclidean minimum of \(\Lambda\) is \(h\), attained precisely at the signed marks. For a nonzero vector of \(\Lambda_0\), if the positive and negative parts had common mass \(<k\), Newton's identities would give the same monic root polynomial for the two disjoint multisets of indices modulo \(\ell\). Thus its squared length is at least \(2k\). In other slices use \(\sum z_j^2\ge\sum |z_j|\ge h|s(z)|\), including the equality conditions. [Binary slice and lattice calculation](adaptive-clearing.md#a-divisor-model-satisfying-the-sharp-quadratic-height-comparison)

Choose \(J\) linear forms \(L_i\) on \(\Lambda/\ell\Lambda\) over \(\mathbb F_\ell\). None is a multiple of \(s\). Every nonzero residue is killed by at most \((1+1/(4h))J/\ell\) forms, and every independent pair by at most \(2J/\ell^2\). Independent uniform forms satisfy all conditions with positive probability. The two binomial means are \(3\ell^3,3\ell^2\). Chernoff bounds at the displayed thresholds cost \(\exp(-c\ell^2)\) per event, there are fewer than \(2\ell^{2\ell}\) such events, and the prohibited multiples cost at most \(J\ell^{1-\ell}\).

Choose \(d\) to be a product of \(2\ell\) distinct primes congruent to one modulo three in \([e^\ell,2e^\ell]\), using the prime number theorem for this fixed progression. Choose a prime \(r\) with \(\ell<r<2\ell\), set \(\zeta=\zeta_r\), and put \(L=K(\zeta,E'_d[\ell])\). Take \(J\ell\) distinct primes \(p_{i,a}\nmid 6d\ell r\) splitting completely in \(L\), with \(a\in\mathbb F_\ell\), such that
\[
          x\le\log p_{i,a}\le x+1/J,\qquad
                     \ell^2\le x\le\ell^{C}.                            \tag{3}
\]
An elementary uniform existence proof is given below. Write \(A=Jx\), \(m=\prod p_{i,a}\). Then \(b\asymp\ell^2\), \(\log m=\ell A+O(\ell)\).

The quotient \(\mathcal O/(\ell)\) is the **field** \(\mathbb F_{\ell^2}\). Extend \(f_{i,a}=L_i-as\) linearly to \(\Lambda_{\mathcal O}/\ell\Lambda_{\mathcal O}\) over this field. At \(p=p_{i,a}\) choose any nonzero \(T_p\in E'_d[\ell](\mathbb Q_p)\). This torsion space is one-dimensional over \(\mathcal O/(\ell)\). Thus the first-level image on the real lattice is the cyclic line \(\mathbb F_\ell T_p\), and its CM span is the entire group of order \(\ell^2\). In particular an Eisenstein scalar annihilating it is divisible by the integer \(\ell\) and costs at least \(\ell^2\) in height.

Here are the maps at all depths. For \(Z=(Z_j)_j=z+\omega w\) write \(B(Z)=\sum_j Z_j\zeta^j\in\mathcal O_{K(\zeta)}\). It is nonzero for every nonzero \(Z\), since \([K(\zeta):K]=r-1>\ell-1\). Choose one local value of \(\zeta\) at \(p\), and use each of the two local values of \(\omega\). At each resulting embedding \(\iota\) take
\[
        Z\longmapsto [f_{i,a}(Z)]_\iota T_p
                       +\log_{E,p}^{-1}\!\big(p\,\iota B(Z)\big).
                                                                         \tag{4}
\]
The subscript uses the CM action for that embedding. It gives the same torsion term for rational lattice vectors at both places. The formal logarithm identifies \(E_e(\mathbb Q_p)\) with \(p^e\mathbb Z_p\) for \(e\ge1\), since \(p\ge7\) is good. The action on the invariant differential is multiplication by the chosen value of \(\omega\), so (4) is \(\mathcal O\)-linear. Reduction is injective on \(E'_d[\ell]\). Thus the first kernel is precisely \(f_{i,a}(Z)=0\) at both places. Conditional on that equality, depth is \(1+v_p(\iota B(Z))\). On \(\Lambda\), the level-\(e\) quotient is cyclic of order \(\ell p^{e-1}\). Indeed \([\mathbb Z^\ell:\Lambda]\mid h\ell^{k-1}\), so the coefficient one at \(j=0\) gives surjectivity modulo \(p^{e-1}\) on \(\Lambda\). The first component is onto its order-\(\ell\) line and the orders are coprime. In particular the construction respects the full local elliptic group law and formal multiplication on this same twist. [Silverman, Chapters III, IV and VII](https://www.math.ens.psl.eu/~obenoist/refs/Silverman.pdf)

## Heights and intersections

Put \(Q(Z)=\sum_j |Z_j|^2=(\|z\|^2+\|w\|^2+\|z-w\|^2)/2\), an integer. Every nonzero \(Z\) has \(Q\ge h\), with equality precisely for units times marks, since at least two of the three rational vectors in this identity are nonzero. Give the lattice the height
\[
                  H(Z)=\frac{A+b}{h}Q(Z)
                        +\sum_{j=0}^{\ell-1}2^{j-\ell}|Z_j|^2 .
\]
The second term distinguishes the binary marks by their binary expansions, is less than one on each of them, and respects multiplication by every CM scalar. Let \(F(Z)\) sum the weights \(\log p\) of its first-level hits. Counting one place of maximal depth at each prime in the algebraic norm gives
\[
 0\le\log W(Z)-F(Z)
       \le\log|N_{K(\zeta)/\mathbb Q}B(Z)|
       \le 2(r-1)\log\Big(\sum_j(|z_j|+|w_j|)\Big)
       \ll \ell\log(2Q(Z)).                                             \tag{5}
\]
The inequality \(\sum(|z_j|+|w_j|)\le2Q(Z)\) follows coordinatewise for integers. The excess in (5) vanishes for \(Q\le2h\), because even the whole norm is smaller than the least label.

If \(s(Z)\ne0\) modulo \(\ell\), at most one rational symbol \(a\) per row can hit, giving \(F(Z)\le A+1\). For marks exactly one symbol hits in every row. For nonzero residue with \(s(Z)=0\), a hit requires \(L_i(Z)=0\). At least one real component is nonzero modulo \(\ell\), so all \(\ell\) symbols in those rows together have weight at most \((1+1/(4h))(A+1)\). At \(Q=h\) every vector is a unit times a mark, and its \(s\)-value is nonzero. For \(h<Q\le2h\) the extra height \((A+b)/h\) pays for the possible excess. Outside this ball for nonzero residue, the first weight plus \(b\) is at most \(3H/4\) for large \(\ell\), and (5) is at most \(H/4\). Finally nonzero vectors of zero residue have \(Q\ge\ell^2h\), and even the entire first weight \(\ell(A+1)\) plus \(b\) is at most \(3H/4\). This proves all single-vector bounds and the sharp comparison on the marks.

To prove (1), first assume the residues of \(Z,Z'\) are independent over \(\mathbb F_{\ell^2}\). If at least one \(s\)-value is nonzero, a shared symbol requires
\[
                L_i(s(Z')Z-s(Z)Z')=0 .
\]
The argument is a nonzero residue. Testing any nonzero rational component bounds the number of such rows by \(O(J/\ell)\), with at most one common symbol in each. If both \(s\)-values vanish, the rational components of the two residues together span at least two dimensions over \(\mathbb F_\ell\). Otherwise both would be complex multiples of a single real residue. Two independent components must now vanish under \(L_i\). There are at most \(2J/\ell^2\) such rows, each contributing at most \(\ell\) symbols. In both cases the common first weight is \(O(A/\ell)\).

If one residue is zero, its height is at least \(\ell^2(A+b)\), against a total first weight \(O(\ell A)\). Finally suppose the residues are nonzero and proportional. Every two-coordinate minor of the original vectors belongs to \(\ell\mathcal O\). Some minor is nonzero by independence over \(K\), so its complex absolute value is at least \(\ell\). Cauchy–Binet gives \(\sqrt{Q(Z)Q(Z')}\ge\ell\), whence \(H(Z)+H(Z')\ge2(A+b)\ell/h\). The first weight at either vector is \(O(A)\). The ratio in this case is \(O(h/\ell)\). At every vector, (5) costs at most \(O(\ell h/A)H(Z)\). Combining the cases proves (1).

In particular the qualitative estimate with right side \(\epsilon(H(Z)+H(Z'))+C_\epsilon t\) holds uniformly for every \(\epsilon>0\). For the finitely many smaller parameters the first mass is bounded and (5) grows only logarithmically in squared norm. To verify (2)'s counting assertion, write \(S=\log M\). Any qualifying mark forces \(B(t+S)\ge A+b\), hence \(S\gg_B A\gg t\) for large \(\ell\). Distinct marks are independent over \(K\), since they are different rational binary vectors of the same nonzero coordinate sum. For \(D\) qualifying marks, the sum of common hit weights over all ordered pairs, including the diagonal, is at least \(D^2\rho^2 S\) by weighted Cauchy–Schwarz on the prime labels. The diagonal contributes at most \(DS\), and (1) bounds each off-diagonal by \(O_B(\ell^{-1/2})S\). Thus \(D\le 2/\rho^2\) once \(\ell\) is large. Each mark qualifies individually at \(M=W(v)\) with \(\alpha_v=1\) and, for example, \(B=2,\rho=1\).

## Lifting the three denominator branches

There are only \(J\ell\) possible first-level primes at the marked vectors, all their depths being one. Since the marked heights are distinct, at most \(J\ell\) marks can own a prime absent from every strictly shorter mark. More generally at most \((1+J\ell)^u\) can own a tuple of at most \(u\) primes excluding all shorter marks. In this family \(U=\sum_{p\mid m}(\log p)/k_{p,1}=\log m/\ell=A+O(1)\), since each rational local image has order \(\ell\). All marks have \(H(v)\le b+U+1\), while the [unconditional pair bound](Counting%20heights%20by%20coincidences%20of%20three%20reductions.md#pair-coincidences-and-the-unconditional-endpoint) reaches \((b+U)/2\). Thus extending the coefficient all the way from one half to one, even up to a bounded additive error, requires more global information than the hypotheses of this model.

The homomorphisms on \(\Lambda\) lift at every label to homomorphisms into the original \(F_d(\mathbb Q_p)\). They can arrange that **each of the three infinity flexes accounts for one third of the logarithmic denominator of every mark**, with absolute error at most one. Indeed \(\phi:F_d\to E'_d\) is an isogeny of degree three with these flexes as its kernel. All three are rational over \(\mathbb Q_p\) at our labels. The image in (4) on \(\Lambda\) lies in \(E'_d[\ell]+\widehat E'_d(p\mathbb Z_p)\). Multiplication by three is invertible on both the finite torsion and the formal summand. Composing its inverse with the dual isogeny gives a homomorphic lift. A first-level hit in this lift reduces to the identity flex, and its formal depth is preserved since the isogeny has unit differential at \(p\).

Partition the \(J\) rows into three equal classes and assign them the coefficients \(c=0,1,-1\). At each label choose one of the two nonidentity kernel points \(T\). Add \([c s(z)]T\) to the lift of \(z\in\Lambda\). For a marked \(v\), exactly one label hits in each row, and at that prime the reduction on \(F_d\) is the prescribed flex \([c]T\); agreement through the formal depth is unchanged. By (3) the total weight in each class lies in \([A/3,(A+1)/3]\), while \(\log W(v)\in[A,A+1]\). In particular remembering which local cube root occurs at a denominator prime is compatible with the expected one-third weight at the rational infinity branch. The construction still supplies only local coordinates.

The divisor obstruction persists even with the free second rational point from the [two-point CM criterion](Common%20CM%20annihilators%20and%20distinct%20heights.md#allowing-a-second-rational-point-to-help-at-the-primes). Specifically allow, for each mark \(v\), any \(w\in\Lambda\) and \(\alpha,\beta\in\mathcal O\) with \(\alpha/\beta\notin\mathbb Q\); test (2) with \(R=\alpha v+\beta w\) in place of \(\alpha_vv\). For a fixed \(M\) these witnesses occupy \(O_{B,\rho}(1)\) lines over \(K\). If there is a witness, it is nonzero by independence of the two coefficient columns over \(\mathbb Q\) and \(v\ne0\). Its height is at least \(A+b\), so \(S\gg_B A\); selecting just one witness per \(K\)-line in (1) and applying the same weighted Cauchy–Schwarz proves the line count. The real and imaginary coefficient vectors of every element of one such line lie in the same rational plane, since multiplication by an element of \(K\) mixes just these two vectors. The nonsingular coefficient matrix puts \(v\) in that plane. The marks have squared lattice norm \(h\) and every nonzero lattice vector has squared norm at least \(h\). Disjoint disks of radius \(\sqrt h/2\) in a disk of radius \(3\sqrt h/2\) bound their number in each plane by nine, also for a line. Thus even arbitrary nonreal two-point combinations still require exponentially many different \(M\) in this model.

## Enough split primes of comparable logarithms

Here is a uniform argument for (3) using polynomial values. The Galois field \(L/\mathbb Q\) has degree \(N\le 2(r-1)|\mathrm{GL}_2(\mathbb F_\ell)|\ll\ell^5\). It has a primitive integral generator whose conjugates have absolute values \(\le R\) with \(\log(2R)\le\ell^{O(1)}\). To see this, the affine coordinates of its nonzero torsion points have absolute logarithmic heights \(O(t)\): scale \(X,Y\) by \(d^{2/3},d\) to the fixed curve \(E'_1\), on which torsion abscissas have bounded height by the canonical-height comparison. The curve equation gives the same height bound for the ordinates. Include these coordinates, \(\zeta\) and \(\omega\) in a generating list. Each algebraic number \(u\) in it can be multiplied by the leading coefficient of its primitive integral minimal polynomial to make it integral. The Mahler measure identity bounds that coefficient and every \(\max(1,|\sigma u|)\) by \(\exp(Nh(u))\). The resulting list of \(O(\ell^2)\) integral generators still separates every pair of embeddings. A linear combination with integer coefficients between \(0\) and \(N^2\) separates all pairs at once: each equality rules out at most a fraction \(1/(N^2+1)\) of the grid. This proves the claimed generator bound.

Let \(f\) be its monic minimal polynomial, and put \(B_0=6d\ell r\,|f(0)|^2|\operatorname{disc}f|\). The chosen generator is nonzero and its roots have size at most \(R\), hence \(\log(2B_0)\le\ell^{O(1)}\) by the Vandermonde formula. Each \(p\mid B_0\) has \(v_p(f(B_0 j))=v_p(f(0))\) for every integer \(j\). For \(p\nmid B_0\), at most \(N\) residues satisfy \(f(B_0 j)=0\bmod p^e\) at each depth, by simple-root lifting. If such a prime divides some value, it splits completely in \(L\). Indeed it avoids the polynomial discriminant, and its linear factor gives a degree-one prime of this Galois field.

Choose \(T=\lceil\exp(\ell^{C_0})\rceil\) with a fixed \(C_0\) so large that \(\log(2B_0R)+N^2=o(\log T)\). The sum of \(\log |f(B_0j)|\) over \(T/2<j\le T\) is \(\gg NT\log T\), using the product over the conjugate roots; individually these logs are \(O(N\log T)\). The fixed primes dividing \(B_0\) contribute at most \(T\log|f(0)|=o(T\log T)\). For \(p\le T^u\) outside \(B_0\), sum the root-lifting count \(N(T/p^e+1)\) up to \(e\log p\ll N\log T\). The total weighted contribution is at most
\[
       NT\sum_{p\le T^u}\frac{\log p}{p-1}
          +O(N^2 T^u\log T)
       \ll u NT\log T+O(NT+N^2T^u\log T).
\]
Here \(\sum_{p\le y}(\log p)/(p-1)\ll 1+\log y\) follows by partial summation from Chebyshev's upper bound. Fix a sufficiently small absolute \(u>0\). At least \(cNT\log T\) weight remains from larger primes. Each such prime divides at most \(N(T^{1-u}+1)\) values, and each value contributes \(O(N\log T)\). There are therefore \(\gg T^u/N\) distinct split primes with logs between \(u\log T\) and \(O(N\log T)\). Partition this interval into \(O(1+JN\log T)\) bins of width at most \(1/J\). This is polynomial in \(\ell\), while \(T^u/N\) exceeds every such polynomial. One bin supplies (3). The proof uses no hypothesis on zeros of zeta functions.

## A genuine reduction displaying the inert line

At \(d=1729\) and \(p=271\), take \(P=(1,12)\) on the Fermat curve. After changing the ordinate of \(E'_d\) by \(-d/2\), the image \(\phi P\) is \((259,85)\). Its nonzero multiples are \((259,85),(106,87),(106,184),(259,186)\) in order. With \(\omega=28\bmod271\), its CM rotation has abscissa \(206\bmod271\) and is outside this order-five group. They span all 25 points of the five-torsion. Thus even a genuine positive point can have a rational cyclic reduction whose CM span has the square of its order. The theorem above realizes the whole stipulated pattern locally. Whether one global Mordell–Weil group can realize enough of those local maps with the required heights is the remaining restriction. [Exact finite-field calculation](../code/check_829_cm_annihilator.py)
