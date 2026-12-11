# Divisor sums determine both elliptic rotations

Two representations of the same integer as a sum of positive cubes determine an integer \(C\) supported entirely on primes \(1\bmod3\). It records the two possible orientations of the representations and has an exact formula in their coordinate sums and common gcd. On a squarefree input \(n\), each pair has a rotation modulus \(\gg n^{1/6}\) in at least one orientation. We construct squarefree inputs with boundedly many prime factors and boundedly many representations for which one genuine pair rotates modulo **every** eligible split prime up to \(c\log n\). In a different direction, a large binary fiber forces the same multiplicity at many squarefree sums of three positive cubes. An upper bound on that ternary exceptional set would settle Erdős 829 even if cubic-twist ranks grow. This upper bound remains conjectural. [Erdős problem 829](https://www.erdosproblems.com/829)

## The two orientations have an exact product

Let \(U(n)\) count unordered positive pairs \(A^3+B^3=n\), and put \(H=\log(2n)\). Counting orders doubles \(U(n)\) except for a diagonal pair, which is counted once. Allowing a zero coordinate adds two ordered pairs at a positive cube. Choose distinct unordered positive pairs, divide their four coordinates by their common gcd \(g\), and denote the resulting rows by \((a,b),(c,e)\). Write
\[
       N=n/g^3,\qquad s=a+b,\qquad t=c+e,\qquad d_0=\gcd(s,t).
\]
Both \(s,t\) divide \(N\) and lie in \((N^{1/3},(4N)^{1/3}]\). Each determines its unordered row, since \(3sab=s^3-N\).

Let \(Q(x,y)=x^2+xy+y^2\). Define \(\kappa^-\) as the gcd of \(Q(a,c),Q(b,e),|ab-ce|\), divided by its gcd with 3. Define \(\kappa^+\) by swapping \(c,e\). For \(p\ne3\), \(p^\ell\mid\kappa^-\) precisely when \(p\equiv1\bmod3\) and, for a nontrivial cube root \(\zeta\in\mathbb Z_p\),
\[
                   (c,e)\equiv(\zeta a,\zeta^{-1}b)\pmod {p^\ell}.
\]
Indeed some coordinate is a unit. Its quadratic forces its partner to differ by a primitive cube root, then \(ab\equiv ce\) supplies the other congruence. Conversely a rotation implies all three divisibilities. At 3 the quadratic involving a unit has valuation at most one. These facts also cover a common factor in either individual row. [Oriented gcd criterion](<Prime collisions across cube representations.md>)

**Theorem 1.** Put \(\alpha=2\) if \(N\equiv2,7\bmod9\), and \(\alpha=1\) otherwise. Then
\[
 \boxed{\quad C_{ij}:=\kappa^-\kappa^+
     =\frac{N/\operatorname{lcm}(s,t)+d_0(s+t)}{3^\alpha}
     =\frac{N+st(s+t)}{3^\alpha\operatorname{lcm}(s,t)}.\quad}           \tag{1}
\]
Consequently \(C_{ij}\asymp N^{1/3}d_0\) with absolute constants and \(\gcd(C_{ij},d_0)=1\). Formula (1) uses pairwise normalized sums throughout. Subtracting \(3ab=s^2-N/s\) and its counterpart for \(t\) also gives
\[
                     ab-ce=3^{\alpha-1}\frac{s-t}{d_0}\,\kappa^-\kappa^+ .
\]
On a squarefree input \(g=1\) for every pair, and \(\max(\kappa^-,\kappa^+)\ge\sqrt{C_{ij}}\gg n^{1/6}\).

**Proof.** For \(p\ge5\) work in the unramified field \(\mathbb Q_p(\zeta)\) with \(v(p)=1\). The two nontrivial rotations of the first row give coordinate sums \(T_1,T_2\) which are roots of \(T^2+sT+N/s\). Thus
\[
                (t-T_1)(t-T_2)=F_s(t)=t^2+st+N/s.
\]
For either rotation \((X,Y)\), let \(T=X+Y,\ E=X-Y,\ D=c-e,\ b_0=v(t-T)\). The sum of its matching depths with the two orientations of \((c,e)\) is
\[
 \min(b_0,v(D-E))+\min(b_0,v(D+E))=b_0-\min(v(t),v(T)).                 \tag{2}
\]
To check (2), if a row has a unit coordinate, its sum has valuation either zero or \(v(N)\). This follows from its three linear factors \(a+b,\zeta a+\zeta^2b,\zeta^2a+\zeta b\), at most one of which can vanish modulo \(p\). For a row whose two coordinates are nonunits, all three sums have valuations strictly between zero and \(v(N)\). When \(v(t)\ne v(T)\), the right side of (2) is zero. If one sum is a unit then \(b_0=0\). If both are nonunits of different valuations, exactly one row has a unit coordinate, so no coordinatewise match is possible.

It remains to consider equal sum valuations and \(b_0>0\). Subtract \(4N=t^3+3tD^2=T^3+3TE^2\) to get
\[
           3t(D-E)(D+E)=-(t-T)(t^2+tT+T^2+3E^2).
\]
If \(t,T\) are units and one difference is a unit, the other has valuation at least \(b_0\). If both differences are nonunits, \(E=0\bmod p\) and the last bracket is a unit, so their valuations add to \(b_0\). If \(v(t)=v(T)>0\), both rows must have a unit coordinate, the common valuation is \(v(N)\), and \(D,E\) and the bracket are units. At most one of \(D\pm E\) is a nonunit, and the two valuations sum to \(b_0-v(N)\). This proves (2).

Summing its correction over the two rotations gives \(\sum_i\min(v(t),v(T_i))=(v(t)-v(s))_+\). For a first row with a unit this follows from the three factor valuations just described. Otherwise the second row has a unit, \(v(t)\) is zero or \(v(N)\), and \(v(T_1)+v(T_2)=v(N)-v(s)\). For each orientation at most one rotation matches to positive depth. At an inert prime no rotation can match a unit coordinate over \(\mathbb F_p\). Therefore the product of the two moduli has the same \(p\)-valuation as \(F_s(t)d_0/t=N/\operatorname{lcm}(s,t)+d_0(s+t)\) at every \(p\ge5\).

The last integer is odd. For \(N\) odd, both sums are odd. For \(N\) even, both sums are even and a row with a unit at 2 has sum of valuation \(v_2(N)\). At 3, if \(3\mid N\), both sums are multiples of 3, and the larger sum valuation is \(v_3(N)-1\). Indeed for a unit row \(v_3(a^2-ab+b^2)=1\), whereas factoring out \(3^b\), \(b\ge1\), from a nonunit row leaves its sum valuation at most \(v_3(N)-2b\). Thus the displayed integer has valuation one. If \(3\nmid N\), both sums are units and
\[
                         4F_s(t)=(2t+s)^2+3(a-b)^2.
\]
For \(N\equiv\pm1\bmod9\), one coordinate in each row is divisible by 3 and \(s\equiv t\bmod3\), giving valuation one. For \(N\equiv\pm2\bmod9\), both differences are multiples of 3, so \(s^3\equiv4N\equiv t^3\bmod27\). The units \(s,t\) then agree modulo 9, giving \(v_3(2t+s)=1\) and valuation two. This accounts for exactly \(3^\alpha\). Finally at every \(p\ge5\) dividing \(d_0\), the normalized row having a unit coordinate supplies the full \(p\)-part of \(N\) in its sum. Thus \(N/\operatorname{lcm}(s,t)\) is a unit there. The comparability follows from the real window for \(s,t\). \(\square\)

## A large fiber forces large multiplicative ranks

For a list of \(M\ge2\) representations, fix a vertex \(i\) and put \(L_i=\operatorname{lcm}_{j\ne i} C_{ij}\). Let \(\rho_i\) be the multiplicative rank of these \(C_{ij}\), namely the rank over \(\mathbb Q\) of their prime-valuation vectors. Write \(\rho_{(\beta)}\) for the \(\lceil\beta M\rceil\)-th smallest rank. Uniformly on all inputs,
\[
 \frac1M\sum_i\log L_i\ge(\tfrac12-o(1))M\log M-\tfrac13\log n,\qquad
                   M\log(2M)\ll_\beta H(1+\rho_{(\beta)}).                \tag{3}
\]
Here \(0<\beta\le1\) is fixed and \(o(1)\to0\) with \(M\). For squarefree \(n\), let \(n_-\) be the product of its prime factors \(2\bmod3\), and \(P^+(n)\) its largest prime factor. The stronger bound is
\[
      M\bigl(\log(2M)+\log n_-+\log P^+(n)\bigr)
                         \ll_\beta H(1+\rho_{(\beta)}).                    \tag{4}
\]

Write \(n=dm^3\), \(d>0\) cube-free. On \(F_d:x^3+y^3=d\) set \(P_i=(A_i/m,B_i/m)\), fix either orientation of each pair, and put \(f(P)=(x+y)^3/d,\ \mathcal F=\prod_{i<j}f(P_i-P_j)\). Negation swaps coordinates. The positive arc is strictly concave, so the third point of the chord through \(P_i,-P_j\) lies outside it. Thus \(0<f(P_i-P_j)\le1\). For a reduced difference \((u/w,v/w)\), \(f=(u+v)^2/(u^2-uv+v^2)\), of nonnegative valuation at 3. Every inert prime has \(v_pf=2v_p(d)+6v_p(w)\). For \(p\nmid d\), the smooth cubic has \(p+1\) residue points and each equal-reduction pair contributes at least six. Cauchy's inequality gives at least \((M^2/(p+1)-M)/2\) such pairs. At \(p\mid d\) every pair already contributes at least two. Since \(\sum_{p\le M,\ p\equiv2(3)}\log p/(p+1)\sim\frac12\log M\), the inert contribution to \(\log\mathcal F\) is at least \((3/2-o(1))M^2\log M\). [Full valuation argument](<Prime collisions across cube representations.md>) · [Selberg, PNT in fixed progressions](https://doi.org/10.4153/CJM-1950-007-5)

For a split \(p\), pass to the good model \(F_1\) after adjoining \(\sqrt[3]n\). The nontrivial rotations translate by the two nonidentity infinite flexes. At a given congruence depth the occupancies \(b_0,b_1,b_2\) of one three-element orbit contribute the score
\[
       S=2\sum_i {b_i\choose2}-\sum_{i<j}b_i b_j
              =\tfrac12\sum_{i<j}(b_i-b_j)^2-\sum_i b_i.
\]
Its valuation coefficient is three divided by the ramification index \(e_p\). Indeed \(f\) has a zero of order six at the identity flex and a pole of order three at each other flex. The negative score per level is at most the number of marks with a partner on a different branch. For a pair at pole depth \(\ell=e_p(-v_pf)/3\), put \(\theta^3=N\). The projective minors \(\theta(a-c'),\theta(b-e')\) of the rotated rows have valuation at least \(\ell\) in uniformizer units. Thus \((-v_pf)_+\le v_p(N)+3v_p\kappa_{ij}\). Charging each incident mark once per occupied level, and using \(\log\mathcal F\le0\), gives the first inequality of (3) for the oriented \(\kappa_{ij}\). Each divides \(C_{ij}\), so their lcm lower bound transfers. [Transfer at primes dividing \(n\), equation (5a)](<Prime collisions across cube representations.md>)

On a squarefree input every row has unit coordinates at \(p\mid n\). Each inert such \(p\) contributes at least \(M(M-1)\log p\), because every pair has \(v_pf\ge2\). At a split \(p\mid n\), all marks reduce to one orbit of the three infinite flexes at the first level. Here the ramification index is three and the first score equals \((3/2)\sum_i(b_i-M/3)^2-M\). At deeper levels any further negative contribution at a vertex costs at most \(3\max_j v_p\kappa_{ij}\). Indeed use the two charts \(Z/Y,\ Z/X\) with \(Z=\sqrt[3]n\). Comparing two suitably rotated unit rows at depth one, their common depth is one plus three times the minimum \(p\)-adic valuation of their coordinate differences. A pair on the same branch at depth one cannot contribute negatively at a deeper level.

At any single chosen split input prime, reverse each nonneutral row as needed so all nonneutral labels coincide. Reversal interchanges the two nontrivial roots \(-a/b\bmod p\). At most two branches are now occupied, giving \(\sum_i(b_i-M/3)^2\ge M^2/6\). This choice preserves every \(C_{ij}\). At the other split input primes \(S\ge-M\). Average the two inert lower bounds, and retain the score at the largest split input prime. If the largest prime is inert its contribution is already in \(\log n_-\). The product formula now gives
\[
 M^2\bigl(\log(2M)+\log n_-+\log P^+(n)\bigr)\ll MH+\sum_i\log L_i .
\]

For the upper estimate on each \(L_i\), restrict its valuation matrix to \(\rho_i\) independent prime rows and choose a column basis of maximum absolute determinant on them. Cramer's rule bounds all expansion coefficients by one in absolute value. As all entries are nonnegative, the coordinate maxima are bounded by the sum of that basis. Hence \(\log L_i\le \rho_i\max_{j\ne i}\log C_{ij}\ll\rho_i H\), by (1). Applying the lower estimates just to the bottom \(\lceil\beta M\rceil\) vertices proves (3) and (4). The multiplicative rank in this step is computed from the full orientation-independent integers.

In fact the ranks can be computed using only the original divisor sums \(S_i=A_i+B_i\). Define
\[
        B_{ij}=\frac{n}{\operatorname{lcm}(S_i,S_j)}
                       +\gcd(S_i,S_j)(S_i+S_j)=3^\alpha g^2 C_{ij}.
\]
The last equality follows by scaling \(S_i=gs,\ S_j=gt\). In particular, \(\kappa^-\mid B_{ij}\) and \(B_{ij}\ll n^{2/3}\). Applying the same lcm lower bound and determinant upper bound to the integers \(B_{ij}\) gives (3) for their own ranks and lcms. The squarefree improvement (4) also transfers. A polynomial bound for the median rank of these explicit entries on represented divisor sums is therefore equivalent to Erdős 829.

## One genuine pair can account for every small prime

Let \(p_*(n)\) be the least split prime \(p\nmid6n\) for which the products \(A_iB_i\bmod p\) of **all** unordered positive representations are distinct. Distinct sums give distinct products, by \(3AB=s^2-n/s\), which is strictly increasing in \(s>0\). Excluding the primes in \(6n\prod_{i<j}|A_iB_i-A_jB_j|\) therefore gives
\[
                        p_*(n)\ll (1+U(n)^2)\log(2n)
\]
by the prime number theorem in the progression \(1\bmod3\). Even bounded \(U(n)\) and bounded \(\omega(n)\) permit the full logarithmic scale.

**Theorem 2.** For each \(\epsilon>0\) and all sufficiently large \(X\), at least \(\gg_\epsilon X^{1/3-\epsilon}\) squarefree integers \(n\asymp X\) have \(2\le U(n)\ll1\), \(\omega(n)\ll1\), and \(p_*(n)\asymp_\epsilon\log n\). A single pair at each \(n\) has squarefree \(\kappa^-\) divisible by every split prime \(p\le c_\epsilon\log n\) outside \(6n\), with \(\gcd(\kappa^-,n)=13\) and \(\kappa^+=1\). This gives \(\gg_\epsilon H/\log H\) external primes in one edge, each to depth exactly one. The construction also makes this pair coincide coordinatewise at every inert prime \(5\le p\le c_\epsilon\log n\). Thus the same lower bound holds if one searches over all good primes.

The order \(H/\log H\) is sharp for the number of distinct prime factors on one edge. Indeed \(\kappa^-\le C_{ij}\ll n^{2/3}\), and any integer with \(v\) distinct prime divisors is at least \(v!\).

**Construction.** Start with the coordinate differences \(D-A=4z,\ B-E=z\) of the \(1729\) identity. Equality of the two cube sums becomes \((B+E)^2-4(A+D)^2=21z^2\). Set the two factors on the left to \(2u^2\) and \(42(u+4r)^2\), respectively. This gives \(z=2u(u+4r)\) and the rows below, recovering \(1729\) at \((r,u)=(0,1)\). Choose \(T\) a small fixed multiple of \(X^{1/6}\), and integers \(r,u\in[T,2T]\).
\[
\begin{array}{ll}
 A=u^2+26ru+84r^2, & B=12u^2+88ru+168r^2,\\
 D=9u^2+58ru+84r^2,& E=10u^2+80ru+168r^2.
\end{array}
\]
Set \(F_1=A+B,\ F_2=D+E,\ F_3=u^2+6ru+12r^2\), and
\[
 K=13u^2+98ru+196r^2,\quad L=7u^2+54ru+108r^2,\quad z=2u(u+4r).
\]
Polynomial multiplication gives
\[
\begin{gathered}
 A^3+B^3=D^3+E^3=7F_1F_2F_3,\qquad D-A=4z,\quad B-E=z,\\
 Q(A,D)=KL,\qquad Q(B,E)=4KL,\qquad AB-DE=-3zK .
\end{gathered}
\]
The rows are distinct even after interchange. Impose \((r,u)\equiv(0,1)\bmod(2\cdot3\cdot7\cdot13)^2\). For primitive parameters, \(\gcd(L,3z)=1\). Indeed \(L( r,0)=108r^2,\ L(r,-4r)=4r^2\), and \(L\) is a unit at 2 and 3. Also \(3\nmid K\). Once \(n=7F_1F_2F_3\) is squarefree the rows have common content one, so \(\kappa^-=K\). The prescribed small-prime conditions give \(v_7(n)=v_{13}(n)=v_{13}(K)=1\).

At \(u=1\), the discriminants in \(r\) of \(F_1,F_2,F_3,K\) are respectively \(-108,-108,-12,-588\), with \(-588=-3\cdot14^2\). The three absolute pairwise resultants of the \(F_i\) are drawn from \(\{36288,4032\}\), with prime factors \(2,3,7\). Those of \(K\) against \(F_1,F_2,F_3\) are \(40768,40768,1600\). Each split prime \(p\le y=c_\epsilon\log X\) outside \(7,13\) consequently has a simple root of \(K(r,1)\) away from the \(F_i\). Fix a lift modulo \(p^2\) where \(v_p(K)=1\). At each inert \(5\le p\le y\) instead take \((r,u)\equiv(1,p)\bmod p^2\). Here \(v_p(z)=1\) and \(F_1,F_2,F_3,K\) are units because their values at \((1,0)\) are \(252,252,12,196\). The rows then coincide modulo \(p\) and the product difference has valuation one. The Chinese remainder theorem combines the conditions into one class modulo \(q_0=\exp(O(y))\).

**Squarefree values in that class.** We give the estimates because the modulus grows with \(X\). There is an absolute \(\delta>0\) small enough for the dimension-eight lower-bound sieve to remove primes up to \(T^\delta\) at level \(T^{1/3}\). Choose \(c_\epsilon\) so small that \(q_0\le T^\eta\) with \(\eta<\min(1/10,\delta/4,\epsilon)\). For squarefree \((b,q_0)=1\), the count with \(b\mid F_1F_2F_3K\) is
\[
 \rho(b)(T/q_0)^2/b^2+
            O\!\left(\rho(b)\{T/(q_0b)+1\}\right).
\]
Here \(\rho\) is multiplicative and \(\rho(p)\le1+8(p-1)\), since there are at most eight lines of zeros through the origin modulo \(p\). The unprescribed local densities are below one, and their complementary product to \(T^\delta\) is \(\gg(\log T)^{-8}\). Summing the remainder to \(T^{1/3}\) costs at most \(T^{o(1)}(T^{4/3}/q_0+T^{2/3})\). The sieve leaves \(\gg(T/q_0)^2/(\log T)^8\) points. [Fundamental lemma of the sieve](https://pub.math.leidenuniv.nl/~evertsejh/Fundamental%20Lemma.pdf#page=3)

Nonprimitive surviving parameters have a common prime \(p>T^\delta\), costing \(O(T^{2-\delta}+T\log T)\) even in the whole box. For a primitive pair with \(p^2\) dividing one form, each simple projective root modulo \(p\) gives one index-\(p^2\) lattice by Hensel lifting. There are at most two per form for \(p>T^\delta\). Each lattice contains \(O(1+T^2/p^2)\) primitive vectors in the box. If all its vectors in a disk of radius \(O(T)\) are collinear, there are at most two primitive ones. Otherwise its second successive minimum is \(O(T)\), and the product of its two minima is comparable to \(p^2\), giving the bound by counting lattice translates. Since each form is \(O(T^2)\), the sum over \(T^\delta<p\ll T\) is \(O(T+T^{2-\delta})\). Both losses are smaller than the sieve lower bound. The resultants rule out a prime dividing two distinct \(F_i\) outside the prescribed small primes. Thus \(n\) and \(K\) are both squarefree. The unprescribed prime factors of both are at least \(T^\delta\), hence bounded in number.

Squarefreeness gives \(\gcd(F_1,F_2)=1\). Since \(n\equiv1729\equiv1\bmod9\), (1) gives \(3\kappa^-\kappa^+=7F_3+F_1+F_2=3K\). Thus \(\kappa^+=1\), and the resultants and fixed classes give \(\gcd(K,n)=13\). For each \(n\) the pair \(F_1,F_2\) has at most \(\tau(n)^2=O(1)\) possibilities. At fixed positive values these two quadratic forms cut out two distinct smooth projective conics, with at most four intersection points by Bézout. This gives the asserted number of distinct \(n\). Each positive representation determines a distinct divisor sum of \(n\), so \(U(n)\le\tau(n)=O(1)\). Every good prime up to \(y\) has the two displayed rows colliding, which proves the lower bound for the separating prime. \(\square\)

For a small check of the polynomial construction before imposing the sieve congruences, \(r=9,u=79\) gives
\[
 n=3478952744080723=7\cdot13\cdot127\cdot883\cdot1867\cdot182599 .
\]
Its complete positive fiber consists of \((31531,151068)\) and \((104211,132898)\). The rotation moduli are \(166687=19\cdot31\cdot283\) and \(1\). The least good split prime separating their products is \(37\). The verifier enumerates all divisor sums, checks the polynomial identities, and tests the rotations independently. [Exact verification script](../code/verify-divisor-classes.py)

## The squareclasses seen from one representation

There is also information in the individual sign. Write \(P_i=(a_i/W_i,b_i/W_i)\) in lowest terms on \(F_d\), and \(R=P_i-P_j=(u/w,v/w)\). Let \(Q_R=u^2-uv+v^2\). For a split prime \(p\) put \(t_{ip}=v_p(d)+3v_p(W_i)\). If \(t_{ip}>0\), the two primitive numerators are units there and \(\sigma_{ip}=a_i/b_i\bmod p\) is a cube root of \(-1\). Set
\[
 I_{ij}=\prod_{\substack{p\equiv1\ (3),\,t_{ip}t_{jp}>0\\
                         \sigma_{ip}\ne\sigma_{jp}}}p^{\min(t_{ip},t_{jp})}.
\]
Then
\[
                  Q_R=3^{\mathbf 1_{3\mid dw}}I_{ij}(\kappa^-)^3.          \tag{5}
\]
All prime factors of \(I_{ij}\) divide \(dW_i\). The exponents in \(I_{ij}\) and \(\kappa^-\) can both be positive at the same prime.

To see the local correction, scale to \(F_1\). In a unit chart the parameter \(Z/X\) measures distance to the infinity flex with the specified label. A mark with \(t_{ip}>0\) has depth \(t_{ip}/3\) using \(v(p)=1\). A difference at a nonidentity flex contributes three times its depth to \(v_p(Q_R)\), by \((u+v)Q_R=dw^3\). For two affine reductions the depth is \(v_p\kappa^-\). A mixed affine and infinite pair stays affine. Equal infinity labels give the identity flex. Distinct labels of unequal depths give their minimum after the unique nonidentity rotation aligns them, and the two normalized rows then have different contents. For equal positive depths \(t_{ip}=t_{jp}=t\), use their common normalized \(Z=\theta\), \(v_p(\theta)=t/3\), and rotated unit rows \((a,b),(c',e')\). Put \(h=\min(v_p(a-c'),v_p(b-e'))=v_p\kappa^-\), allowing \(h=0\). The two projective minors involving \(\theta\) have minimum valuation \(t/3+h\). The remaining minor has valuation at least \(t+h\), since \((a/b)^3-(c'/e')^3=N(b^{-3}-e'^{-3})\) and cubing is étale on the common unit residue. This proves (5) at split primes. Coprimality excludes inert factors of \(Q_R\), and \(Q_R=(u+v)^2-3uv\) gives its exact 3-part. [Formal groups and good reduction, Chapters IV and VII](https://doi.org/10.1007/978-0-387-09494-6)

Write \(Q_R=Bk^2\) with \(B\) positive and squarefree. Set \(x=k/w>0,\ y=(u-v)/(u+v)\). The identities for \(Q_R\) give a genus-two curve and a complementary elliptic quotient
\[
 3y^2=4B^3x^6/d^2-1,\qquad
 (X,Y)=(-3/x^2,9y/x^3),\quad Y^2=X^3+108B^3/d^2 .
\]
At fixed \(d,B\) this map on differences is injective. From \(X\) recover positive \(x\), then \(y\), and the sum of the two rational coordinates is the positive cube root of \(4d/(1+3y^2)\). The displayed point is nontorsion except for \(R=(1,1)\) at \(d=2\). For \(Y^2=X^3+c,\ c>0\), reduction at good inert primes, with group order \(p+1\), bounds rational torsion order by six using the prime number theorem in fixed progressions. A rational 3-torsion point has \(X=0\), since the other division-polynomial root satisfies \(Y^2=-3c\). Rational 6-torsion requires \(c\) both square and cube, reducing to \(c=1\), whose six points have negative abscissa only at \((-1,0)\). Thus torsion at \(X<0\) requires \(y=0\), giving precisely the indicated possible exception.

If \(r_B\) is the rational rank of this complementary elliptic curve, the number of leaves at one anchor in this squareclass is at most
\[
                C_0\left(1+C_0\sqrt{H/(1+\log(dB))}\right)^{r_B}           \tag{6}
\]
with an absolute \(C_0\). Indeed the secant on \(F_d\) through two marked points, with one negated, gives homogeneous coordinates \(O(n^{4/3})\) for \(R\). Its third intersection is a linear combination of the two integer representatives \([A_i:B_i:m]\), \([B_j:A_j:m]\), with coefficients \(O(n)\) from the cubic restricted to the secant. Scaling to the fixed curve \(y^2=x^3+1\) shows the canonical height is \(O(H)\). For the minimum let \(c_0\) be the sixth-power-free integer in the class of \(108B^3d^4\). Every \(p\ge5\) dividing \(dB\) divides \(c_0\), since \(3v_p B+4v_p d\not\equiv0\bmod6\). For a nontorsion rational point on the \(c_0\)-model write \(X_0^3/c_0=U/V\) in lowest terms. Each \(p\mid c_0\) divides the nonzero integer \(UV(U+V)\). When \(p\nmid UV\) one must have \(v_p(c_0)=3\), and the square \(Y_0^2=c_0(U+V)/V\) forces \(p\mid U+V\). Thus \(h(U/V)\ge\frac13\log(\operatorname{rad}(c_0)/2)\). On the fixed curve the canonical height equals \(h(U/V)/6+O(1)\), and \(\operatorname{rad}(dB)^3\ge dB\). Northcott gives a positive minimum for the remaining bounded range, since all points are defined over extensions of degree at most six. Packing the resulting Euclidean lattice proves (6). An unrestricted application still needs to control how many squareclasses occur at the anchor. [Heights and Mordell–Weil lattices, Chapter VIII](https://doi.org/10.1007/978-0-387-09494-6)

Even the scalar test at a genuine squarefree representation can leave \(\exp(cH/\log H)\) candidate sums. Take \(n=a^3+(a+1)^3=s_0(a^2+a+1)\), \(s_0=2a+1\). Choose \(2h\) primes \(1\bmod72\) in \([L,1.2L]\), \(L\asymp h\log h\), and pair adjacent primes \(q_j<p_j\). Write \(D=\prod p_jq_j\). Prescribe \(v_{p_j}(s_0)=v_{q_j}(a^2+a+1)=1\) by simple lifting, and \(a\equiv0\) modulo all primes up to a fixed large \(Z\). This gives a progression of modulus \(\asymp_Z D^2\). Take \(A=D^{20}\) and sample \(A\le a\le2A\) in it.

A positive proportion give squarefree \(n\). The two factors have no common prime outside 3. Apart from the prescribed primes there are at most three roots modulo \(p^2\), so \(Z<p\le A^{2/3}\) cost at most \(O(T_0/Z+A^{2/3})\) of the \(T_0\asymp_Z A/D^2\) choices. For a larger squared prime factor, \((2a+1)^2-4kp^2=-3\) with \(k\ll A^{2/3}\). For each nonsquare \(k\), the integer \(2a+1+2p\sqrt k\) generates one of at most two ideals of norm three in \(\mathbb Q(\sqrt k)\). Generators within the relevant real range differ by units, whose successive positive magnitudes have ratio at least the golden ratio by their integral traces and norms. This gives \(O(\log A)\) choices per \(k\), uniformly. Square \(k\) gives only boundedly many by factoring \(-3\). The remaining loss is \(o(T_0)\).

For each subset of pairs put \(U=\prod p_j,\ V=\prod q_j,\ s=s_0 V/U\). These are distinct divisors of \(n\). The sum of the selected gaps \(\log(p_j/q_j)\) is at most \(\log(1.2)\), so \(5/6\le V/U\le1\), and all \(s\) lie in the positive real window. Substitute \(s,s_0\) into (1) to obtain the candidate scalar \(B(s)\). Directly,
\[
                 3V B(s)=s^2+s_0s+n/s_0=\frac{(2s+s_0)^2+3}{4}.
\]
The right side is divisible by \(V\), is odd, and has 3-adic valuation one because \(s\equiv s_0\bmod3\). Its other prime factors are split, by the quadratic residue criterion for \(-3\). Thus all \(2^h-1\) new divisor candidates pass this test, with \(h\gg H/\log H\). A genuine row also requires \((4n-s^3)/(3s)\) to be an integer square.

## A rank-independent reduction to three positive cubes

Write \(r_3(k)\) for the number of unordered positive triples of cubes summing to \(k\), with repetitions allowed. For some absolute \(\eta>0\) put
\[
 \mathcal A_\eta(X)=\{X/8\le k\le X:\ k\text{ squarefree and every }p\mid k
                                       \text{ satisfies }p>X^\eta\}.
\]
**Theorem 3.** For each fixed \(\epsilon>0\), every positively represented \(n\), and all sufficiently large \(X\ge n^{2+\epsilon}\),
\[
 \#\{k\in\mathcal A_\eta(X):r_3(k)\ge U(n)\}
                   \gg_\epsilon \frac{X^{2/3}}{n^{1/3}(\log X)^2}.           \tag{7}
\]
The threshold in \(X\) depends only on \(\epsilon\). All these ternary representations are primitive.

**Proof.** Put \(T=X^{1/3},\ \theta=\sqrt[3]n,\ V=T/\theta\), and take integers \(T/2\le t\le3T/4,\ V/8\le u\le V/4\). Every \(k=t^3+nu^3\) is in the target interval. Each pair \(A^3+B^3=n\) yields the triple \(t,uA,uB\), where \(t\) is strictly largest. This preserves all \(U(n)\) pairs for each \(t,u\). Squarefreeness of \(k\) implies primitivity even when \(A,B\) have a common factor. Positive representation implies \(n\) is a noncube by Fermat's theorem in exponent three.

For fixed \(u\) the polynomial \(t^3+nu^3\) has at most one root modulo each inert prime and at most three at each split prime. It has one at 3, and one at primes dividing \(nu\). The PNT in fixed progressions bounds the sieve dimension by two, uniformly in \(n,u\). The product of the surviving local densities down to \(z=T^{\eta_0}\) is \(\gg(\log T)^{-2}\). The summed remainder to level \(T^{1/2}\) is \(O(T^{1/2}(\log T)^{O(1)})\) per \(u\), since the error for a squarefree modulus \(b\) is \(O(3^{\omega(b)})\). For a sufficiently small fixed \(\eta_0>0\), the lower-bound sieve therefore leaves \(\gg TV/(\log T)^2\) pairs. [Iwaniec, lower-bound sieve](https://www.impan.pl/shop/publication/transaction/download/product/102606?download.pdf=#page=4)

Pairs with \(p>z\) dividing both \(t,u\) or both \(t,n\) cost \(O(TV(1+\omega(n))/z)\) in total. Any remaining \(p^2\mid k\) has \(p\nmid3nu\) and gives \(t\equiv\xi u\bmod p^2\) for one of at most three roots of \(\xi^3\equiv-n\). In coordinates \((t,\theta u)\) this is a lattice of determinant \(\theta p^2\) and shortest length \(\gg p^{2/3}\). Indeed \(t^3+nu^3\) is a nonzero multiple of \(p^2\) at every nonzero vector, including those with negative coordinates. In an \(O(T)\)-square a planar lattice with shortest length \(\lambda\) and determinant \(D\) has \(O(1+T/\lambda+T^2/D)\) points, by counting lines parallel to a shortest vector. Summation over \(z<p\le T^{3/2}\) costs \(O(T^{3/2}+TV/z)\). For \(X\ge n^{2+\epsilon}\) all losses are \(o(TV/(\log T)^2)\).

To pass to distinct \(k\), the algebraic integer \(t+u\theta\) in \(\mathbb Q(\theta)\) has norm \(k\). As \(k\) is squarefree, there are at most \(3^{\omega(k)}\) integral ideals of that norm. All these generators lie between \(k^{1/3}\) and \(4^{1/3}k^{1/3}\) in the real embedding. Two generating the same ideal have ratio a norm-one unit in this interval of ratios. Its other conjugates have absolute value \(r^{-1/2}\) for real value \(r\), because the pure cubic field has one real embedding. Thus all such ratios have bounded absolute height and degree at most three, giving an absolute bound on their number by Northcott. The choices for each \(k\) are \(O_\eta(1)\), since its least prime factor exceeds \(X^\eta\) with \(\eta=\eta_0/3\). This proves (7). \(\square\)

The scale in (7) also occurs with growing multiplicity. Elkies and Rogers exhibit eleven independent points on a curve 3-isogenous to \(F_d\) for \(d=13293998056584952174157235\). On any such fixed twist with \(r\) independent points \(P_i\), the box \(\sum_i j_iP_i,\ 1\le j_i\le J\), has \(\gg J^r\) points on a fixed positive arc disjoint from its negative. This follows by irrational rotation in one coordinate on the real circle, uniformly in the remaining translate. Each height is \(O(J^2)\), so the lcm \(m\) of all their denominators has \(\log m=O(J^{r+2})\). Consequently \(U(dm^3)\gg J^r\). Take \(J\) a sufficiently small constant times \((\log X)^{1/(r+2)}\) in (7). For every \(\epsilon>0\) and all sufficiently large \(X\), at least \(X^{2/3-\epsilon}\) squarefree targets in \(\mathcal A_\eta(X)\) have \(\gg_\epsilon(\log X)^{11/13}\) unordered positive triples. Mahler's classical large-multiplicity examples include twelfth powers, a different family of targets. [Elkies–Rogers, §5](https://arxiv.org/pdf/math/0403116#page=10) · [Maynard on three positive cubes](https://doi.org/10.1112/jlms.70554)

## What would settle every input

A quantitative hypothesis about a different representation function suffices. Suppose for fixed \(a,\delta,C>0\) and all sufficiently large \(X\) that
\[
 \#\{k\in\mathcal A_\eta(X):r_3(k)>(\log X)^C\}
                  \ll X^{2/3}\exp\{-a(\log X)^\delta\}.                    \tag{8}
\]
For any represented \(n\), take \(X=\exp(H^L)\) with \(L>\max(1,1/\delta)\). Then (7) exceeds (8), so \(U(n)\ll H^{LC}\) on every input. A fixed power saving \(O(X^{2/3-\delta})\) in (8) preserves the exponent \(C\) by taking \(X=n^A\), \(A>\max(2,1/(3\delta))\). Estimate (8) is a proposed quantitative hypothesis. The published fixed-target conjectures on signed sums of three cubes have different quantifiers. [Browning–Wilsch, Conjecture 1.1 and §§5–6](https://doi.org/10.1007/s00029-025-01074-1) · [Booker–Sutherland, §2](https://research-information.bris.ac.uk/files/268996955/e2022377118.full.pdf#page=5)

There is a full conditional answer under a published conjecture. Assume Pasten's weak logarithmic-error Conjecture 2.3 for the single Fermat cubic \(F_1\), its origin divisor, and degree bound three. His Theorem 3.3 gives a constant \(B_3\) bounding the rank of \(F_1\) over every number field of degree at most three. The points \([A:B:\sqrt[3]n]\) lie on \(F_1\) over \(\mathbb Q(\sqrt[3]d)\) and have canonical height \(O(H)\). Northcott on this fixed curve gives uniformly bounded torsion and a uniform positive lower bound on nonzero canonical height in degree at most three. Euclidean packing gives \(R(n)\ll H^{B_3/2}\) for the ordered count, including the convention that allows zero. The previous split-support theorem also gives \(R(dm^3)\ll_{B_3}(1+\omega_{1\bmod3}(m))^{B_3+2}\) under the same conjecture. [Pasten, Conjecture 2.3 and Theorem 3.3](https://arxiv.org/html/1805.11205v2#S3) · [Cube sums with restricted split primes](<Cube sums with restricted split primes.md>)

Unconditionally, (3) reduces Erdős 829 to an upper bound of fixed logarithmic power on the median multiplicative rank of the \(B_{ij}\) built from actual represented divisor sums. The converse follows since each row has at most \(U(n)-1\) entries. Both this rank estimate and the alternative ternary upper tail (8) remain open. Theorem 2 shows that one genuine pair can contribute \(\gg H/\log H\) distinct external primes even on squarefree inputs with boundedly many representations.
