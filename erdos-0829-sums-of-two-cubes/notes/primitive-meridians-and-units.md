# Multiplicative independence for three primitive sums of two cubes

Fix an integer \(N>0\). For each unordered positive primitive representation choose an orientation \(a^3+b^3=N\) and write

\[
  s=a+b,\qquad z=(a+\zeta b)/s,\qquad
  u=z\bar z=N/s^3,\qquad v=z/\bar z,
  \qquad \zeta^2+\zeta+1=0.
\]

**Theorem.** If three unordered representations are distinct, the six Eisenstein numbers \(z_i,\bar z_i\), \(1\le i\le3\), are multiplicatively independent modulo roots of unity. This holds for every choice of orientations and includes the ramified prime three. More generally, among the ordered \(k\)-tuples from \(M\) different unordered primitive representations, at most \(\exp((\log3+o(1))k^2)M^{k-1}\) give a multiplicative dependence. Here the \(o(1)\) concerns \(k\to\infty\), and the estimate is uniform in \(N\). Both claims are unconditional.

## The two valuation matrices

At \(p^e\parallel N\), \(p\equiv1\pmod3\), fix one prime ideal of \(\mathbb Z[\zeta]\) over \(p\). Exactly one of the linear factors \(s,a+\zeta b,a+\bar\zeta b\) has valuation \(e\) there. Primitivity and the fact that the pairwise differences are unit multiples of \(b(1-\zeta)\) prove this. The valuations of \(z,\bar z\), divided by \(e\), are respectively \((-1,-1),(1,0),(0,1)\). Thus the symmetric valuation of \(u\) has symbol \(-2\) or \(1\), and the antisymmetric valuation of \(v\) has symbol \(0,1,-1\). Its support is exactly the complement, among the split primes of \(N\), of the set dividing \(s\). At an inert prime the valuation of \(u\) is \(-2e\) and \(v\) is a unit. If \(3\mid N\), then \(e=v_3(N)\ge2\), \(v_3(s)=e-1\), \(v_3(u)=3-2e\), and \(v\) is a unit at the unique prime over three. Primes outside \(N\) contribute zero. Units in the Eisenstein ring are roots of unity. [Factorization and the three local branches](divisor-products.md#a-multiplicative-restriction-visible-at-each-prime)

The \(2k\) numbers are independent modulo torsion exactly when the \(k\) symmetric columns and the \(k\) antisymmetric columns each have rational rank \(k\). In fact \(u_i\) and \(v_i\) are products and quotients of \(z_i,\bar z_i\), and the inverse transformation exists after tensoring the multiplicative group with \(\mathbb Q\). Conjugation fixes each \(u_i\) and inverts each \(v_i\), so the two rational linear spaces meet only at zero. Reversing a representation preserves \(u_i\) and inverts \(v_i\) modulo a root of unity.

**The symmetric columns for three points.** The sums \(s_i\) are distinct, because \(s_i\) and \(N\) determine \(a_ib_i\). All \(0<u_i<1\), since both coordinates are positive. At split primes every column value is one of the two endpoints \(-2e,e\). At inert and ramified primes every column has the same nonzero value. Any two columns agree with nonzero value in at least one row. If there are only split primes, use \(s_is_j\le (4N)^{2/3}<N\) for \(N>16\). Each \(s_i\) contains either the entire prime power or none, so at least one prime divides neither of these two sums. If an inert or ramified prime occurs its row works directly. The integers \(N\le16\) have no triple of distinct unordered pairs.

In a dependence the coefficients must have both signs, by \(\log u_i<0\). Two proportional columns therefore have positive ratio, and their common nonzero row forces ratio one, contrary to distinct sums. With three nonzero coefficients orient the relation as \(U_3=A U_1+B U_2\) for the valuation columns, where \(A,B>0\). At a row agreeing for the first two columns, the third must have the same sign and hence the same value, so \(A+B=1\). In every split row the third entry is an endpoint. Its expression as a strict convex combination forces the other two entries to equal it. All three columns would coincide. This proves rank three.

**The antisymmetric columns for three points.** Their supports are distinct by the description above, since at nonsplit primes the valuations of \(s_i\) are fixed. An empty support would give \(a_i^2-a_ib_i+b_i^2\in\{1,3\}\), whose positive coprime solutions have \(N=2\) or \(9\). In a triple all columns are therefore nonzero and no two are proportional. In any dependence all three coefficients are nonzero. Join two indices when exactly those two columns have nonzero symbols in some row. A row with just one nonzero symbol is impossible. With at most one edge, the two endpoints of that edge have identical supports, or all three supports coincide if no edge occurs. Thus the graph is connected. Each edge forces its two coefficients to have equal absolute value because its symbols are \(\pm1\). Swap coordinates as necessary to obtain the sum of the three signed columns equal to zero. Now every split row has zero or two nonzero entries. Hence at each split prime \(p^e\parallel N\) exactly three or one of the \(s_i\) contain \(p^e\).

The rational number \(s_1s_2s_3/N\) is an integer with even valuation at every \(p\ne3\). At three its valuation, if \(3\mid N\), is \(2e-3\). It lies strictly between 1 and 4, because \(N^{1/3}<s_i\le(4N)^{1/3}\), with equality above only at equal coordinates. A square is impossible. The only remaining case is

\[
        v_3(N)=2,\qquad s_1s_2s_3=3N.
\]

For the chosen orientations put \(J= a_1a_2a_3+b_1b_2b_3\). At a split prime the residue \(-a_i/b_i\) modulo \(p^e\) is the cube root of unity whose exponent is its signed antisymmetric symbol, after choosing a local generator. Their product is one. At inert primes the roots are all one. At three they are one modulo \(3^{e-1}\). Thus \(N/3\mid J\), and strict Hölder for three distinct positive representations gives \(0<J<N\). The options are \(J=N/3,2N/3\). [The projective-root argument and its Hölder bound](crt-lifts.md#a-symmetric-cap-and-its-arithmetic-origin)

Let \(h_i=(a_i-b_i)/s_i\), and let \(e_j\) be their elementary symmetric functions. Expansion gives \(J/N=\frac34(1+e_2)\). Also
\(\prod_i(1+3h_i^2)=64/27\), by \(N=s_i^3(1+3h_i^2)/4\). The real and imaginary parts of \(\prod_i(1+i\sqrt3 h_i)\) are \(1-3e_2\) and \(\sqrt3(e_1-3e_3)\). The first option for \(J\) gives real part \(8/3\), exceeding the absolute value \(8/\sqrt{27}\). The second gives \(e_2=-1/9\) and \(e_1-3e_3=\pm4/9\). Reverse all three pairs if necessary to take the plus sign.

The rational numbers \(x_i=3h_i\) are thus three roots of

\[
          x^3-Lx^2-x-3L+4=0,\qquad L=x_1+x_2+x_3.
\]

For one root \(x\), one has \(L=(x^3-x+4)/(x^2+3)\). The other two roots being rational makes the discriminant of the quotient quadratic a rational square. This is equivalent to

\[
                    y^2=-3x^4+4x^3-2x^2+4x+13.
\]

At \(x\ne-1\) the birational coordinates \(X=(1-x)/(1+x)\), \(Y=(y/(1+x)^2-1)/2\) give \(Y^2+Y=X^3+X^2+X\). This is Cremona 19a3. Its rational point group has rank zero and order three, with points \(O,(0,0),(0,-1)\). Thus the only possible root values are \(x=1,-1\), the latter also allowing the omitted quartic point. Every \(|h_i|=1/3\), so \(s_i^3=3N\) for all three and the unsigned pairs are identical. This contradicts distinctness and finishes the proof. [Cremona’s rank and torsion data](https://github.com/JohnCremona/ecdata/blob/master/allcurves/allcurves.00000-09999#L24) · [LMFDB equation and Mordell–Weil group for 19a3](https://www.lmfdb.org/EllipticCurve/Q/19a3/)

## Dependences in higher arity

For the symmetric test each row of its valuation matrix is proportional to an element of \(\{-2,1\}^k\), including the common nonsplit row. For the antisymmetric test the row patterns belong to \(\{-1,0,1\}^k\). A deficient matrix in either test has a row basis of length at most \(k-1\). There are at most \(k(2^k)^{k-1}\) possible ordered bases to test in the first case, and \(k(3^k)^{k-1}\) in the second. For any such span choose one nonzero integer annihilator \(c\) with \(\|c\|_\infty\le(2\sqrt k)^k\). Indeed choose a full-rank minor, set one free coordinate to its determinant, and solve by Cramer's rule, with the remaining free coordinates zero. Hadamard gives the bound, and rank zero permits a unit vector.

For that annihilator there is one equation \(\prod u_i^{c_i}=1\) or one of six equations \(\prod v_i^{c_i}=\epsilon\), \(\epsilon\in\mu_6\). On the slope line \(t=a/b\) these are fixed rational functions in separate variables, with \(u(t)=(t^2-t+1)/(t+1)^2\) and \(v(t)=(t+\zeta)/(t+\bar\zeta)\). Fix all coordinates other than any one index with \(c_i\ne0\). There are at most \(2|c_i|\) possible values of the remaining coordinate by the degree of its nonconstant rational function. Multiplication by \(M^{k-1}\) and summation over the bases give the theorem. This argument counts actual multiplicative dependences of any coefficient size, because the finite row alphabet always supplies a bounded annihilator when a dependence occurs.

## An exact small-support consequence

Let \(s_+\) be the number of distinct primes \(p\equiv1\bmod3\) dividing \(N\). For each representation let \(A\) consist of the split primes dividing \(a^2-ab+b^2\). Distinct unordered pairs have distinct \(A\). The family of these sets is an intersecting antichain if \(N>16\). Indeed nested distinct sets make the two sums \(a+b\) distinct multiples of one another, while the ratio of these sums is at most \(4^{1/3}<2\). Disjoint sets would make the product of the two sums divisible by \(N\), since every split prime power would occur in at least one, every inert prime power occurs in both, and \(2(e-1)\ge e\) at three. This contradicts \(s_i s_j\le(4N)^{2/3}<N\). The small \(N\) are checked directly.

In particular \(s_+\le2\) permits at most one unordered positive primitive representation. If \(s_+=3\), there are at most two except possibly when \(N=9p^a q^b r^c\) for three distinct split primes. To see this, any intersecting antichain of three subsets on a three-element ground set consists of the three two-element sets. Thus each split prime power occurs in exactly one of the three sums. The product of the sums divided by \(N\) is a square integer if \(3\nmid N\), and is \(3^{2e-3}N_-^2\) if \(3^e\parallel N\), where \(N_-\) is the inert part. Its strict bounds \(1<s_1s_2s_3/N<4\) give exactly the stated exception. In that exception three pairs require \(s_i=3u_i\), where \(u_1,u_2,u_3\) are the three individual split prime powers, and \(4u_j u_k-3u_i^2\) must be a square for each cyclic permutation. The two-pair bound is achieved by \(1729=7\cdot13\cdot19=1^3+12^3=9^3+10^3\).

## What fundamental group is available for Chabauty?

For \(k\ge2\), the rank-independent conditional primitive proof uses the fixed open variety obtained from \(E^k\), \(E:U^3+V^3=W^3\), by blowing up the tuples of flexes \(H^k\), quotienting by simultaneous \(\mu_3\), and removing the strict transforms of the \(3k\) coordinate infinity divisors. Call this open \(U_{\rm all}\). It is simply connected over \(\mathbb C\). More generally let \(U_C\) retain just the open exceptional divisors at a nonempty set \(C\subset\{0,1,2\}^k\) of flex tuples. Its entire geometric topological fundamental group is abelian, and is computable from \(C\). Thus even before all the exceptional divisors have been added, higher nonabelian unipotent Chabauty on this open supplies only abelian data. This statement refers to these opens and their geometric fundamental groups. [Primitive fiber-product construction](high-rank.md#the-primitive-case-needs-only-qualitative-langvojta)

Indeed the slope quotients \(t_i=U_i/V_i\) realize \(E/\mu_3=\mathbb P^1\), branched at the three roots \(r_h=-\zeta^h\), all with the same positive meridian monodromy after choosing a generator. Put \(B=\mathbb P^1\setminus\{r_0,r_1,r_2\}\). Before restoring exceptional divisors the open \(V=(E\setminus H)^k/\mu_3\) is a connected unramified Galois cover of \(B^k\) with deck group \(D=(\mathbb Z/3)^k/\langle(1,\ldots,1)\rangle\). Write \(F=\pi_1(B^k)=\prod_i F_i\). Choose the standard meridians \(m_{i,0},m_{i,1},m_{i,2}\) in \(F_i\) with product one. Any two generate the free group \(F_i\). The covering subgroup \(G=\pi_1(V)\) is the kernel of \(F\to D\) sending each \(m_{i,h}\) to the class of the \(i\)-th coordinate vector.

The kernel of \(G\to\pi_1(U_C)\) is the normal subgroup generated by the meridians of the restored divisors. This follows by filling a null-homotopy transversely to their smooth open parts and deleting small disks at its intersections. Likewise every loop can be moved away from a complex divisor, so this map is surjective. At \(c=(c_1,\ldots,c_k)\) the relevant based meridian is

\[
                      w_c=(m_{1,c_1},\ldots,m_{k,c_k})\in G.
\]

Choose product paths to small disks about the designated roots, then turn once around all the roots simultaneously. Locally the base coordinates at the roots are cubes of the elliptic coordinates. The blowup records their nonzero ratios, and the radial coordinate after quotient is the cube of an elliptic radial coordinate. The lifted simultaneous turn bounds a transverse disk at the restored divisor, with multiplicity one. This works on every sheet. The subgroup generated by these meridians normally in \(G\) is also normal in \(F\). Indeed all deck transformations, represented by independent coordinate scalars modulo their diagonal, act on \(U_C\): each flex point is fixed by every scalar and the blowup respects these actions. Hence it equals the normal closure of the \(w_c\), \(c\in C\), in \(F\). [Meridians on restoring divisors, Lemma 1.12](https://riemann.unizar.es/~jicogo/papers/zar-pairs.pdf)

The quotient by even one \(w_c\) with all its \(F\)-conjugates is abelian. In that quotient \(m_{i,c_i}\) equals a product of elements in the *other* factors, so it commutes with its entire factor. This meridian and any other meridian generate \(F_i\), whose image is therefore abelian. Different factors already commute. It follows that, with

\[
 \Lambda=\bigoplus_{i=1}^k\mathbb Z^3/\mathbb Z(1,1,1),\qquad
 v_c=\sum_{i=1}^k e_{i,c_i},
\]

the exact group is \(\ker(\Lambda/\langle v_c:c\in C\rangle\to D)\). In particular its rational rank is \(2k-\dim_{\mathbb Q}\langle v_c:c\in C\rangle\). When all centers are restored, subtract two relations varying only one label. All three meridians in each factor become equal, and their common class has order dividing three. Any one \(w_c\) identifies the diagonal vector with zero. The quotient of \(F\) is therefore exactly \(D\), and \(\pi_1(U_{\rm all})=1\). The geometric étale and unipotent fundamental groups on the full open are trivial as well by comparison. [The geometric unipotent fundamental group in the effective Chabauty–Kim method](https://www.cambridge.org/core/journals/compositio-mathematica/article/weight-filtrations-on-selmer-schemes-and-the-effective-chabautykim-method/A391EA4920805ABACBC623766F79EFA3)

The rational part for a partial open is detected by explicit regular units. For integers \(n_{i,h}\) with \(\sum_h n_{i,h}=0\) for each \(i\), the function \(\prod_{i,h}(t_i-r_h)^{n_{i,h}}\) has order \(\sum_i n_{i,c_i}\) at the exceptional divisor over \(c\). The conditions that these sums vanish for every \(c\in C\) give the full dual rational vector space to the group just computed. The resulting functions have independent divisors on the compactification whenever their coefficient vectors are independent. Conversely any nonconstant regular unit must have a nonzero boundary order and hence gives a nonzero winding number on a meridian. The full open has only constant regular units. Its smooth proper compactification also has trivial Albanese, since its first rational cohomology injects into that of the open. Any map from the open to an abelian variety extends across a smooth compactification, and any map to a semiabelian variety must consequently factor through a translate of a torus. Thus all maps from the full open to a semiabelian variety are constant.

**An exact primitive example.** Hollerbach's four positive coprime pairs at \(N=2\,724\,248\,230\,569\,896\,697\,541\) have an elliptic relation \(P_1+P_2=P_3+P_4\). Use the order \((10230894,11824693),(8518752,12818077),(3515718,13891669),(13039368,7975069)\). For a split prime \(p\mid N\) choose the smaller of the two primitive cube roots modulo \(p\), and assign letter \(h\) by \(a_i+\zeta^h b_i\equiv0\bmod p\). Include both the resulting pattern and its conjugate. In the basis \(e_0=(1,0), e_1=(0,1), e_2=(-1,-1)\) in each coordinate, the following patterns give an \(8\times8\) determinant equal to 81:

| Prime | Pattern | Prime | Pattern |
| --- | --- | --- | --- |
| 7 | 1221 | 61 | 0101 |
| 7 | 2112 | 73 | 1120 |
| 19 | 2020 | 73 | 2210 |
| 19 | 1010 | 139 | 2100 |

Read down the left pair and then the right pair for the sign of the determinant. The ten prime divisors are \(7,19,61,73,109,139,409,547,661,2053\). Their patterns and conjugates give 18 distinct patterns. At all of them the four digits obey \(c_1+c_2-c_3-c_4=0\bmod3\), either by direct reduction or by the elliptic character. Since \(e_h=e_0+h(e_1-e_0)\bmod3\), the row span modulo three has dimension at most four. Thus the lattice index is divisible by \(3^4\), and the exhibited minor makes it exactly 81. As \(|D|=27\), the partial open retaining only the visited centers has fundamental group \(\mathbb Z/3\) and has no rational unipotent quotient. The eight numbers \(z_i,\bar z_i\) have full multiplicative rank eight, as is also seen from the same rank-eight rows by invertible basis changes in each coordinate. [Original positive pairs](https://oeis.org/A003825/a003825.html) · [Exact factorization and group-law certificate](secants.md#infinitely-many-genuine-parallelograms-with-four-positive-coprime-pairs)

These calculations give multiplicative independence for every triple and for most fixed-length tuples. A proof that a fixed positive power of \(M\) is necessary for the rank of the antisymmetric valuation matrix of the *entire* fiber would imply an absolute logarithmic power bound, since its rows are supported on the split primes of \(N\). The results here leave this rank growth open.

## An unsigned product equality in a rank-three family

There are \(\gg(\log X)^{3/2}\) distinct \(N\le X\) with three different unordered positive primitive representations for which

\[
                    (a_1+b_1)(a_2+b_2)(a_3+b_3)=3N .
\]

One example is \(N=36\,848\,138\,663\,889\). Its pairs are \((33193,6518),(27401,25342),(27154,25625)\). Their sums are \(3U,3V,3W\), with

\[
  (U,V,W)=(13237,17581,17593)=(7\cdot31\cdot61,\ 17581,\ 73\cdot241).
\]

These three integers are pairwise coprime and \(N=9UVW\). Thus the unsigned equality survives positivity and primitivity. Every such equality requires \(v_3(N)=2\), as follows from the common 3-adic valuation of the three sums and \(3\mid N\). The latter divisibility follows because if \(3\nmid N\) then \(3\) divides none of the sums. This construction leaves the three-split-prime exceptional case above open.

**The parameter curve.** Seek integral solutions with pairwise coprime positive \(U,V,W\) and

\[
 T_1^2=4VW-3U^2,\qquad T_2^2=4UW-3V^2,\qquad T_3^2=4UV-3W^2 .
\]

Then the first candidate pair is \(((3U+T_1)/2,(3U-T_1)/2)\), and the other two come from cycling the variables. Each sum of cubes is \(9UVW\). The seed has \((T_1,T_2,T_3)=(26675,2059,1529)\). Subtracting the first two equations gives \((T_1-T_2)(T_1+T_2)=(V-U)(4W+3U+3V)\). Fix \(k=(T_1-T_2)/(V-U)=17/3\). On this fiber \(T_1-T_2=k(V-U)\) and \(T_1+T_2=(4W+3U+3V)/k\), which recover both \(T_1,T_2\) linearly. Put

\[
 x=\frac W{U+V},\qquad y=\frac{V-U}{U+V},\qquad z=\frac{T_3}{U+V}.
\]

The projective fiber \(C\) is the intersection of the homogenizations of

\[
 22831 y^2=f(x)=-324x^2+4716x-2133,\qquad
 22831 z^2=g(x)=-68169x^2-4716x+24964 .
\]

Indeed \((k^2+3)y^2=8x-3-(4x+3)^2/k^2\) and \(z^2=1-y^2-3x^2\). The two quadratics are separable and coprime. Their discriminants and resultant reduce to \((7,5,8)\) modulo \(11\), and to \((15,2,8)\) modulo \(19\). The double square-root cover of the \(x\)-line is connected and branched at four points, with inertia two at each. Riemann–Hurwitz gives genus one. There is good reduction at both primes, where counting the square roots for each projective value of \(x\) gives 10 and 28 points respectively. Independently flipping \(y,z\) gives four rational points over the seed, and reduction bounds the torsion order by two. This already proves positive rank. [Silverman, *The Arithmetic of Elliptic Curves*, Chapter VII](https://www.math.brown.edu/johsilve/AECHome.html)

**Three independent points.** The morphism \((x,y,z)\mapsto(x,22831yz)\) has degree two from \(C\) to the smooth quartic \(Y^2=f(x)g(x)\). Both curves have rational points, so their Jacobians are isogenous over \(\mathbb Q\). The binary quartic invariants are \(I=121790800805481081\) and \(J=82304715222439296514460262\). The Jacobian is \(Y^2=X^3-27IX-27J\). The change of variables \((X,Y)=(306^2X'-23409,306^3Y'+306^2\cdot153X')\) gives the integral model with Weierstrass coefficients \([1,-1,0,-375052914,-2706729634420]\). Its three points are

\[
 (22709,686362),\quad (29495,3433405),\quad
 (478164603569/21390625,\ 26738000110409753/98931640625).
\]

At the three good primes below, reduce these points and multiply by one third of the finite group order. The table gives their multiples of the indicated order-three generator.

| \(p\) | Group order | Generator | Three multiples |
| --- | --- | --- | --- |
| 29 | 30 | \((3,1)\) | \(0,0,1\) |
| 47 | 42 | \((26,8)\) | \(1,2,1\) |
| 61 | 60 | \((19,48)\) | \(1,1,0\) |

The determinant of the last column's three row vectors is \(-1\), and the good reduction at \(11\) has order \(10\), excluding rational three-torsion. Thus these points are independent modulo torsion. PARI/GP 2.17.4 gives matching lower and upper ranks of three on applying \(\mathtt{ellrank}\) to the displayed minimal model. The lower bound for the number of integers uses only the three explicit points and the finite-field check. [Fisher, binary quartic Jacobian, Section 2](https://doi.org/10.1007/s40993-022-00376-z) · [PARI, elliptic-curve functions](https://pari.math.u-bordeaux.fr/dochtml/html/Elliptic_curves.html#ellrank)

**Primitivity and the count of different integers.** The map \(C\to\mathbb P^2\) with coordinates \([U:V:W]\) has no base point. In fact no two coordinate sections have a common geometric zero. If \(U=V=0\), the linear equations for \(T_1,T_2\) give \(T_1=2W/k\), while \(T_1^2=4VW-3U^2=0\). If \(U=W=0\), then \(T_1=(k^2+3)V/(2k)\) and the same square is zero. Interchanging \(U,V\) handles \(V=W=0\). All coordinates, including \(T_3\), would vanish in each case. Consequently outside a fixed finite set of primes no two of the primitive integral coordinates \(U,V,W\) have a common factor. This follows by spreading out the disjoint zero loci on the proper curve. At the remaining primes impose the open projective residue conditions of the seed, including at \(2,3\) that \(U,V,W\) all be units. All three \(T_i\) are integers because their squares are integers, and they are odd by their equations. Each displayed pair is coprime. An odd prime dividing both coordinates would divide \(3U\) and \(T_1\). At a prime dividing \(U\) this contradicts \(T_1^2=4VW-3U^2\) and pairwise coprimality. At three \(T_1\) is a unit because \(V,W\) are units. Two cannot divide both since \(3U\) is odd. The same applies to the other pairs. A small real interval about the seed keeps all pairs positive and distinct.

For precision about multiplicities, use the seed as origin of \(C\) and take a rank-three lattice in \(C(\mathbb Q)\). For a point \(P\) in the indicated real and finite neighborhoods use the primitive positive coordinates \(U(P),V(P),W(P)\) and \(N(P)=9U(P)V(P)W(P)\). The three positive coordinates are comparable there. The pullback of a line under \(C\to\mathbb P^2\) has degree four, as these sections are linear forms on the complete intersection of two quadrics in \(\mathbb P^3\) and have no common zero. The height relation gives

\[
 \log N(P)=12\widehat h(P)+O\!\left(1+\sqrt{\widehat h(P)}\right).
\]

Indeed the height of a degree-four divisor differs from \(4\widehat h(P)\) by a degree-zero divisor height and \(O(1)\), and a degree-zero height is a fixed height pairing plus \(O(1)\). Let \(Z\) be the finite union of the geometric zeros of \(U,V,W\). There is a constant \(C_0\) such that whenever \(P'-P\notin Z-Z\),

\[
 \log\gcd(N(P),N(P'))\le C_0\bigl(1+\widehat h(P'-P)\bigr).
\]

To see this, pass to a fixed field splitting \(Z\). Away from finitely many places the sections of \(Z\) are disjoint and the local valuation of the primitive homogeneous product \(UVW\) is the depth of \(P\) at the met section times its multiplicity. That multiplicity is at most four since each coordinate has degree four and two coordinate zero sets are disjoint. If the two integers have common valuation \(e\), then at any place above it the group difference is at depth at least \(e/4\) from one of the points of \(Z-Z\), by the formal group law. At the finitely many remaining primes shrink the seed neighborhoods to keep all three coordinate valuations fixed, at bounded cost. The sum of the nonnegative local depths at any fixed difference is at most its translated global canonical height plus \(O(1)\), by the ordinary \(x\)-coordinate height bound. Sum over the finite symmetric difference set and use the quadratic height pairing. This is the same local argument as for the four-pair pencils, with the possible contact multiplicity included here. [Local difference estimate and normalized places](counting%20the%20four-pair%20parameters.md#repeated-integer-values-force-a-large-parameter-difference) · [Silverman on heights, Chapter VIII](https://www.math.brown.edu/johsilve/AECHome.html)

Pass to a finite-index sublattice to enforce all imposed finite neighborhoods, the real identity component, and exclusion of the finitely many nonzero rational differences in \(Z-Z\). In a coefficient box of side \(\eta R\) centered at \((R,0,0)\), all parameters have \(\widehat h(P)\asymp R^2\) and all differences have height \(O(\eta^2R^2)\). Choose a fixed sufficiently small \(\eta>0\). The two height estimates prove injectivity of \(P\mapsto N(P)\) on admissible parameters in the box for large \(R\). A positive proportion of the box meets the real neighborhood, by equidistribution of multiples of one nontorsion direction on the identity circle, uniformly under translation. Taking \(R=c\sqrt{\log X}\) with sufficiently small \(c>0\) proves the asserted lower count. The family makes no square-freeness claim for \(N/9\).

Using the computed upper rank as well, the order \((\log X)^{3/2}\) is sharp within this pencil. Every positive primitive equality has \(\gcd(U,V,W)=1\). In fact \(3\nmid UVW\) by \(v_3(N)=2\), each split prime power of \(N\) occurs in exactly one of the three sums, and an inert prime would occur in all three, contradicting their product equality. The positive sums each lie between \(N^{1/3}\) and \((4N)^{1/3}\). Consequently \(\log N=3h([U:V:W])+O(1)\) on the whole positive locus. An integer \(N\le X\) from this pencil therefore has at least one parameter of canonical height \(O(\log(2X))\). A rank-three height lattice contains \(O((\log(2X))^{3/2})\) such points.

## Simultaneous deficiencies of the norm and phase matrices

Let \(M\) be the number of unordered positive primitive pairs at \(N\). For \(k\) *distinct* such pairs let \(r_+,r_-\) be their symmetric and antisymmetric valuation ranks. If both are less than \(k\), the number of ordered tuples with these two ranks is

\[
                  O_k\bigl(M^{\,\min(r_+,r_-)-1}\bigr).
\]

For the union over all simultaneous deficiencies one may take \(\exp((\log6+o(1))k^2)M^{k-2}\). The loss of a further dimension comes from the exact equation between the complex phase and its norm. It is uniform over \(N\).

Choose one orientation per unsigned pair. Set \(\beta=(1+i\sqrt3\,(a-b)/(a+b))/2\) and \(w=\beta/\bar\beta\). The two ranks are the multiplicative ranks modulo roots of unity of the \(u_i=\beta_i\bar\beta_i\) and of the \(w_i\). There are exact rational identities

\[
                \beta=\frac w{1+w},\qquad
                u=\frac w{(1+w)^2}.
\]

Both \(u\) and the chosen \(w\) distinguish the unsigned pairs, since \(N/u=(a+b)^3\) determines their sum. Each pair of distinct \(u_i\) is multiplicatively independent; each pair of distinct \(w_i\) has the same property. These pair assertions follow from the two-column arguments above whenever a tuple with \(k\ge3\) exists. Smaller deficient cases have no distinct tuples with both ranks below \(k\), apart from a bounded one-point fiber.

For fixed \(k\) there are finitely many possible rational spans of valuation rows because their entries, upon row normalization, come from a fixed alphabet. Prescribing the phase row span therefore places \((w_1,\ldots,w_k)\) on one of finitely many translates of a torus \(T\) of dimension \(r_-\). Indeed its saturated relation lattice is determined by that span, and its character constants lie in \(\mu_6\). Over \(\overline{\mathbb Q}\) write \(w_i=\eta_i t^{b_i}\) in torus parameters. No \(b_i\) is zero and no two \(b_i\) are proportional, by the pair independence just proved. Each divisor \(1+w_i=0\) is reduced on the torus and has no component in common with \(1+w_j=0\) for \(j\ne i\), since the underlying characters are nonproportional. For any fixed nonzero norm relation with coefficients \(c_i\), the product \(\prod_i (w_i/(1+w_i)^2)^{c_i}\) has nonzero valuation at a component with \(c_i\ne0\). It is nonconstant, so the norm equation cuts out a proper subset of \(T\).

Project onto \(r_-\) independent coordinate characters \(w_j\). This is finite and surjective, being a translation of an isogeny of tori. The image of that proper subset lies in the zero set of a nonzero Laurent polynomial. On the \(M^{r_-}\) Cartesian product of available phases there are \(O_k(M^{r_--1})\) such zeros by successive univariate root counting. The bounded-degree projection also bounds the number of lifts. Finiteness of all the row spans and character constants makes the implied constant independent of \(N\).

For the reverse bound start from the analogous norm torus \(u_i=\xi_i t^{b_i}\) with dimension \(r_+\). Again all characters are pairwise nonproportional. Each \(1-4u_i\) has an unshared component of multiplicity one on this torus, so their square classes in its function field are independent. The cover adjoining \(w_i\), roots of \(w_i^2+(2-1/u_i)w_i+1=0\), is thus irreducible and finite. Indeed these monic equations give a free module of rank \(2^k\) which is a field after passage to the generic point. Its Galois group independently interchanges each \(w_i\) and \(w_i^{-1}\). If a fixed nonzero phase relation \(\prod_iw_i^{d_i}=\epsilon\) held identically, flipping one index with \(d_i\ne0\) would give \(w_i^{2d_i}=1\), contrary to its nonconstant norm coordinate. This equation cuts out a proper subset. Projecting onto \(r_+\) independent norm coordinates and counting the grid as before proves \(O_k(M^{r_+-1})\).

For the stated explicit \(k\)-dependence it suffices to take one nonzero annihilator of each matrix, with coefficient bounds \((2\sqrt k)^k\) from the row-basis argument above. Fix a pair of indices \(i\ne j\) with \(c_i d_j\ne0\), possible because neither annihilator has support one. Hold the other \(k-2\) variables fixed. The resulting phase equation is a union of one-dimensional torus cosets. If one selected phase exponent is zero, the other variable has boundedly many possible phase values and the independent norm constraint determines the remaining variable up to bounded multiplicity. If both selected phase exponents are nonzero, parametrize a component by \(w_i=At^m,w_j=Bt^n\) with coprime nonzero \(m,n\). A constant norm product there requires both norm exponents nonzero and equality of the supports of the divisors \(1+At^m=0\), \(1+Bt^n=0\). These sets have \(|m|,|n|\) elements, so \(|m|=|n|=1\). Their equal root then forces \(w_j=w_i\) or \(w_j=w_i^{-1}\), giving identical unsigned pairs. All remaining components give only isolated solutions. After clearing denominators the two equations have degrees \(O((2\sqrt k)^k)\), so Bézout bounds their isolated solutions by \(\exp(O(k\log k))\). The numbers of possible two row bases are respectively \(k2^{k(k-1)}\) and \(k3^{k(k-1)}\). Accounting for the six roots of unity proves the claimed rate. The two grid bounds concern fixed-length dependences. They leave the unrestricted pointwise logarithmic bound open.

## A four-point exclusion for even square-free inputs

For every even \(N\) prime to three, **any four distinct unordered positive primitive pairs give multiplicative rank at least seven among their eight Eisenstein factors**. For any \(N\) prime to three this conclusion also holds if the ratio of the larger to the smaller summand in each of the four pairs is at most two. In particular these conclusions apply whenever the indicated \(N\) is square-free and admits the required representations.

Let \(A_i\) again be the split prime divisors of \(a_i^2-a_ib_i+b_i^2\). Any three of these sets have a common prime if \(3\nmid N\) and three distinct pairs exist. Otherwise \(N\mid s_1s_2s_3\), since every split prime power is in at least one of the sums and every inert prime power is in all. But \(1<s_1s_2s_3/N<4\). Its integer value could only be two or three. Three is absent from all \(s_i\), and if \(2\mid N\), the quotient has 2-adic valuation \(2v_2(N)\ge2\). This rules out both. The same gives a common prime for every subset of the four of size at most three.

In a four-column symmetric dependence both signs occur. Write the two sides with positive coefficients. Each side uses at most three indices and so has a common split row where all its normalized symbols are \(+1\), the largest entry. Comparing at that row bounds the coefficient sum on that side by the sum on the other. Interchanging sides gives equality. The result is an equality of convex combinations of vertices of a binary cube, after recording only the split rows and changing coordinates from \(-2,1\) to \(0,1\). The four vertices are distinct. One vertex cannot be a convex combination of other vertices, so two points occur on each side. If one of the two segments has coefficients other than \(1/2,1/2\), a differing coordinate fixes the matching weights on the other side. Every coordinate then pairs the two larger-weight endpoints and pairs the smaller ones, contradicting distinctness. Thus the dependence is exactly \(U_1+U_2=U_3+U_4\) for an ordering of the valuation columns. Equivalently \(s_1s_2=s_3s_4\).

For an antisymmetric dependence take integer coefficients of gcd one. In each split row the number of nonzero symbols at indices with odd coefficient is even. A single odd coefficient is ruled out by nonempty support, two by distinct supports, and three by the common prime just proved. All four coefficients are odd. Thus every row uses zero, two, or four of the supports. Form the graph on the four indices whose edges are the rows using exactly two. An isolated vertex would have support contained in each of the other three, contrary to the intersecting antichain property. If the graph were disconnected with two components of size two, the endpoints in each component would have equal supports. Hence the graph is connected, and each edge forces its two coefficient magnitudes to be equal. All four magnitudes are one.

Suppose now both matrices are deficient. Reorder according to the symmetric product equality. Orient the pairs, conjugating \(\beta_i\) if needed, so that the antisymmetric dependence has signs \(+,+,-,-\). Then \(B=\beta_1\beta_2/(\beta_3\beta_4)\) has norm one and \(B/\bar B=B^2\) is a root of unity. Thus \(B\in\mu_6\). We can use \(\beta=-\zeta(a+\zeta b)/(a+b)\), up to conjugation. At \(1-\zeta\), every such \(\beta\) or its conjugate is \(-1\) in the residue field, because \(3\nmid s_i\). So \(B\in\mu_3\). The value \(B=1\) is impossible. If \(\beta_i=(1+i t_i)/2\) with \(t_i\) real, the real and imaginary parts of \(4\beta_i\beta_j\) give \(t_it_j\) and \(t_i+t_j\). Its complex value determines the unordered pair of oriented factors and hence the unsigned pairs. [Two-factor recovery](divisor-products.md#a-multiplicative-restriction-visible-at-each-prime)

For even \(N\) both entries of every primitive pair are odd. After canceling the equal denominators \(s_1s_2=s_3s_4\), all four numerators \(-\zeta(a+\zeta b)\), and their conjugates, reduce to \(1\) in \(\mathbb Z[\zeta]/2=\mathbb F_4\). The three elements of \(\mu_3\) have distinct reductions there. This forces \(B=1\), a contradiction. For arbitrary \(N\) prime to three, put \(\theta_i=|\arg\beta_i|\in[0,\pi/3)\). Any simultaneous deficiency requires a signed sum of the \(\theta_i\) equal to \(2\pi/3\), since \(B\) must be a nonidentity cube root and the sum has magnitude less than \(4\pi/3\). A coordinate ratio at most two gives \(\theta_i\le\pi/6\), with equality only for the unsigned pair \((1,2)\) when primitive. Four distinct such angles therefore have sum strictly less than \(2\pi/3\), proving the second assertion.

In fact for each \(N\) prime to three with four or more pairs, a subset of size at least \(M/7\) has this seven-factor independence for **every** quartet. Each \(\theta_i/\pi\) is irrational, since otherwise \(w_i\) would be a root of unity despite its nonempty valuation support. For the integers \(m\equiv1\bmod6\), the multiples \(m\theta_i\) are individually equidistributed modulo \(2\pi\). The expected proportion within \((-\pi/6,\pi/6)\) is \(1/6\). Averaging over \(m\) gives a single choice with at least \(M/7\) points there. A signed four-angle equality giving a nonidentity cube root would persist on multiplication by this \(m\), but four angles in the stated open interval have signed sum of magnitude strictly below \(2\pi/3\). This argument uses only the individual equidistributions.
