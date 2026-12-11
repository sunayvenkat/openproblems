# Tangent residues of primitive cube pairs

Write \(F(a,b)=a^3+b^3=N>2\), with \(0<a\le b\), \((a,b)=1\), and \(H=N^{1/3}\). Both \(a\) and \(b\) are units modulo \(N\). Two exact local labels are

$$
       r=-a/b\bmod N,\qquad z=b^2/a\bmod N .
$$

They satisfy \(r^3=1,\ a=z r^2,\ b=-zr\) modulo \(N\). The label \(z\) also has an explicit integer lift. For \(s=a+b\), choose \(a\bar a\equiv1\bmod s\). Then \(z\equiv (N/s)\bar a+b-a\bmod N\), since \(b^2-a(b-a)=N/s\).

## How many pairs can share prescribed residues?

**Theorem.** Let \(L,K,B\) be pairwise coprime divisors of \(N\), all prime to three. Prescribe \(r\bmod L\), \(z\bmod K\), and both \(r,z\bmod B\). The number of pairs in this class satisfies

$$
 \#\ll \log(2N)\left(1+
          \frac{N^{1/9}}{L^{2/9}K^{1/3}B}\right).                    \tag{1}
$$

The bound is \(O_\epsilon(1)\) whenever \(L^2K^3B^9\ge N^{1+\epsilon}\). An inert prime power supplies its left label automatically. The total number of occupied classes remains relevant when (1) is used on the full primitive fiber.

At the right label alone there is a statement including the prime three. For every \(m\mid N\), each \(z\bmod m\) occurs at most

$$
 C\log(2N)(1+H/m)                                                     \tag{2}
$$

times, and \(O_\epsilon(1)\) times if \(m\ge N^{1/3+\epsilon}\).

**Proof of (1).** Fix \(t\ge2\), take the degree-at-most-\(t\) basis \(a^i b^j\) with \(0\le i\le2,\ i+j\le t\) modulo \(a^3+b^3-N\), and evaluate it on \(n=3t\) distinct input points. The sum of its degrees is \(S=3t(t+1)/2-1\). Write \(R=n(n-1)/2\). The resulting integer determinant has the divisor

$$
                         L^{t^2} K^{3t(t-1)/2} B^R.                  \tag{3}
$$

At \(p^e\mid L\), lift the prescribed slope to a root \(\rho^3=-1\) in \(\mathbb Z_p\), so \(g=a-\rho b\in p^e\mathbb Z_p\). In variables \(g,b\), the cubic equation has leading term \(3\rho^2gb^2\) under lexicographic order with \(b\) first. Its coefficient is a unit. The normal monomials are the pure \(b^j\), \(0\le j\le t\), and \(g^i\), \(g^ib\), with \(i\ge1\) and total degree at most \(t\). Division preserves total degree. Their total \(g\)-exponent is \(t^2\), giving the first factor. [Local change of basis and original archimedean determinant](heights-and-units.md#cubic-determinant-at-the-selected-primes)

At \(p^e\mid B\) there is one affine residue pair. At \(p^e\mid K\) there are at most three, since \(r^3=1\bmod p^e\) and \(a,b\) are recovered modulo \(p^e\) from \((r,z)\). Each residue lies at a smooth point of the cubic modulo \(p\). For \(v\) points in one such disk, any evaluation determinant of \(v\) integral polynomial functions of the coordinates is divisible by \(p^{e\binom v2}\). Indeed, center at one of the actual points and solve formally for one coordinate in terms of the other using a unit partial derivative. The evaluation functions have integral power series in a parameter in \(p^e\mathbb Z_p\). Expanding their determinant requires distinct powers, whose exponents sum to at least \(\binom v2\). Separate the disks by Laplace expansion in their row blocks. For three disk sizes with sum \(3t\), the smallest possible sum of the three binomial coefficients is \(3\binom t2\). This proves (3).

On the real arc put \(a=Hu,\ b=H(1-u^3)^{1/3}\), \(0<u\le2^{-1/3}\). The normalized coordinates extend holomorphically with a uniform bound to a fixed neighborhood of the closed interval. On a subinterval of length \(\ell\), divided differences, Cauchy's inequalities and the Vandermonde determinant give the upper bound \(H^S(C\ell)^R\) for an absolute \(C\). In detail, the derivative divided by \(j!\) of a normalized monomial of degree \(w\) is at most \(C_0^w\rho^{-j}\), with \(\rho\) fixed. Hadamard contributes \(n^{n/2}\), whose \(R\)-th root is bounded. A sufficiently small absolute multiple of \((L^{t^2}K^{3t(t-1)/2}B^R/H^S)^{1/R}\) for \(\ell\) forces the determinant to vanish. A second curve of degree at most \(t\) then contains all points in that interval. Its equation is nonzero in the indicated basis, so Bézout bounds the count by \(3t\). Shorter lists already satisfy that bound. Since \(S/R=1/3+O(1/t)\), \(t^2/R=2/9+O(1/t)\), and \(3\binom t2/R=1/3+O(1/t)\), taking \(t=\lceil\log(2N)\rceil\) gives (1). For the fixed-margin result use \(t\) sufficiently large in terms of \(\epsilon\). [Bombieri and Pila, archimedean determinant method](https://people.maths.ox.ac.uk/pila/Ovals.pdf)

For (2) use instead the actual points \((X,Y)=(-ab,a^3)\) on \(Y^2-NY=X^3\). Modulo \(m\) they are \((z^2,z^3)\). At each \(p\mid m\) this point is smooth. In characteristic two use the \(X\)-derivative, and in characteristic three use the \(Y\)-derivative. For \(n\ge3\) use the monomials \(X^iY^j,\ j\in\{0,1\}\), of pole weights \(2i+3j\le n\). Their distinct weights are \(0,2,3,\ldots,n\), of total \(S=(n-1)(n+2)/2\). The local divisor is \(m^R\), with \(R=n(n-1)/2\). The same analytic bound applies, using the real normalized coordinates \(X/H^2,Y/H^3\). A nonzero linear combination has at most \(n\) zeros, since only the point at infinity is a pole, of order at most \(n\). This gives \(O(n(1+H^{1+2/n}/m))\), hence (2) and its fixed-margin form.

### A different common modulus for every pair

For any \(M\ge2\) of the oriented primitive pairs put \(g_{PQ}=\gcd(N,z_P-z_Q)\). There is an absolute pointwise estimate

$$
 \frac{1}{\binom M2}\sum_{P<Q}\log g_{PQ}
 \le \log\!\left(\frac{N^{1/3}}{2^{4/3}}\right)
       +O\!\left(\frac{\log(2N)}{M}\right).                            \tag{4}
$$

In particular a geometric mean at least \(\alpha N^{1/3}\), for any fixed \(\alpha>2^{-4/3}\), gives \(M=O_\alpha(\log(2N))\). The prime factors contributing to \(g_{PQ}\) may vary with each pair.

To prove this, retain \(n=M\) points on \(E:Y^2-NY=X^3\), except that if their elliptic sum is the origin remove one point. The retained sum is nonzero. The evaluation determinant of the pole-weight basis \(0,2,\ldots,n\) of \(L(nO)\) is nonzero: a section vanishing at all \(n\) points would make the sum of their divisors minus \(n(O)\) principal, equivalent to zero group sum. The case \(n=1\) uses the constant function. [Elliptic curves and divisor classes, Silverman, Chapter III](https://www.math.brown.edu/johsilve/AECHome.html)

The product of the \(g_{PQ}\) over retained pairs divides this integer determinant. At each prime dividing \(N\), group the rows by \(z\bmod p\) and use Laplace expansion across these groups. In one residue disk choose the same smooth local coordinate for all rows. The determinant in that group has its full Vandermonde product as a factor over \(\mathbb Z_p\). For integral power series this follows first for monomials by the alternating-polynomial identity, then by taking limits. Two rows matching \(z\bmod p^j\), for \(j\le v_p(N)\), agree in both affine coordinates modulo \(p^j\). Thus their local parameter difference provides the asserted power of \(p\). Distinct points in one smooth disk have distinct local parameters.

For the real bound, \(X\in[-D,0]\) with \(D=(N/2)^{2/3}\), and \(0<Y\le N/2\). Replace \(X^i\) and \(X^iY\) in each of the two blocks of the square evaluation determinant by \(p_i(X)\) and \(p_i(X)Y\). Here \(p_i\) is the monic Chebyshev polynomial of degree \(i\) for \([-D,0]\), with \(p_0=1\). This triangular change preserves the numerical determinant. Its sup norm is \(2(D/4)^i\) for \(i\ge1\), by rescaling \(T_i(\cos\theta)=\cos(i\theta)\). With \(H_0=\sqrt{D}/2=N^{1/3}/2^{4/3}\), each pole-weight \(w\) column is bounded by \(16H_0^w\). The weights sum to \(\binom n2+n-1\). Hadamard bounds the determinant by \((16\sqrt n)^nH_0^{\binom n2+n-1}\). The at most \(M-1\) edges incident to an omitted point cost at most \((M-1)\log N\) in the logarithm, and \(M\le H\). Comparing the two bounds proves (4). For the four Hollerbach pairs, the six gcds in (4) are \(73,1,1,1,7,1\) in the ordering of the [numerical table](https://oeis.org/A003825/a003825.html) after orienting each pair.

## Can two different pairs give the same matrix?

The integral tangent frame and its transition matrix are

$$
 G(P)=\begin{pmatrix}a&-b^2\\ b&a^2\end{pmatrix},\qquad
 U_{P,Q}=G(Q)G(P)^{-1}.
$$

The determinant of each frame is \(N\). After normalizing the coordinates by \(H\), the common right factor \(\operatorname{diag}(H,H^2)\) cancels. Thus all \(U_{P,Q}\) lie in a fixed compact subset of \(\mathrm{SL}_2(\mathbb R)\), with rational entries. Their least common entry denominator is \(N/\gcd(N,z_P-z_Q)\). Indeed, modulo \(N\) the two columns of \(G(P)\) are \(P,-z_P P\), and
\(G(Q)\operatorname{adj}(G(P))\equiv(z_P-z_Q)Q(-b,a)\bmod N\). The outer product has entries generating the unit ideal at each \(p\mid N\).

Every off-diagonal transition of oriented primitive pairs determines the ordered pair of endpoints, even across all positive integers \(N\). It maps the normalized point to the normalized point and its tangent vector \((-b^2,a^2)\) to the corresponding tangent vector after normalization. Consequently the nonzero binary cubic \(F(Uv)-F(v)\) has the direction of \(P\) as a double root, leaving at most one such direction. If the cubic were identically zero, \(U\) would permute the three geometric roots of \(F\). A rational transformation fixes the unique rational root and permutes its two conjugates. The two resulting rational projective maps are the identity and coordinate swap. Among transformations preserving \(F\) exactly, the swap has determinant \(-1\). The source direction determines \(P\) as a positive coprime vector, and then \(Q=UP\). In particular a set of \(M\) points has precisely \(M(M-1)+1\) different transitions, and exactly \(2M^2-M\) collisions of ordered transitions including the identity.

There is also an integral statement for arbitrary frame completions. Every nonidentity \(V\in\mathrm{SL}_2(\mathbb Z)\) takes at most one positive primitive vector \(P\) to a positive \(Q\) with \(F(P)=F(Q)\). Suppose there were two different source directions and scale both source and target to \(F=1\). A positive vector is therefore carried to a positive vector. The difference of the two scaled inputs, in increasing order of their coordinate ratios, lies in the open quadrant \((+,-)\). A positive determinant preserves the order of the two positive output rays, so the difference is carried to the same quadrant. Write \(V=\left(\begin{smallmatrix}A&B\\C&D\end{smallmatrix}\right)\). These two quadrant tests force \(A,D>0\): for \(A\) use the positive vector if \(B\le0\) and the difference otherwise, and for \(D\) use the positive vector if \(C\le0\) and the difference otherwise. Then \(BC=AD-1\ge0\). Either \(V\) or \(V^{-1}\) is entrywise nonnegative with both diagonal entries at least one. A nonidentity matrix of this kind increases \(F\) strictly at every positive vector, contradicting the existence of even the first match. In particular the same exact collision count holds for \(g_Qg_P^{-1}\) after any choice of \(g_P\in\mathrm{SL}_2(\mathbb Z)\) with first column \(P\).

## Which congruence conditions link different primes?

For a chosen set of \(M\ge2\) positive primitive pairs on one \(N\), let

$$
 T_P=I+P(-b,a),\qquad
 \mathcal H=\langle T_P:P\text{ chosen}\rangle,\qquad
 \Delta=\gcd_{P\ne Q}|\det(P,Q)|.
$$

**Theorem.** These \(M\) matrices freely generate an infinite-index subgroup of \(\mathrm{SL}_2(\mathbb Z)\). Its image modulo every integer \(m\) is the product of its images modulo \(p^{v_p(m)}\). It surjects onto \(\mathrm{SL}_2(\mathbb Z/m)\) for every \(m\) coprime to \(\Delta\). Its index in the full product of congruence groups, after taking the closure, lies between \(\Delta^3/\zeta(2)\) and \(\Delta^4\). The following calculation identifies that closure exactly.

On the real projective line, the source and target isometric intervals of the parabolic \(T_P\) are \((a/b,a/b+2/b^2)\) and \((a/b-2/b^2,a/b)\). The matrix sends the complement of the closed source interval inside the open target interval, and the inverse interchanges these roles. If \(a<c\) and \(P=(a,b),Q=(c,d)\), then \(b>d\) and \(|a/b-c/d|\ge1/d\). Both denominators are at least four whenever two distinct pairs exist, by checking the four possible primitive values with \(b\le3\). Thus \(2/b^2+2/d^2<4/d^2\le1/d\). Intervals belonging to different generators have disjoint closures. Starting a reduced word in an open interval outside all these closures proves by successive application that it cannot fix that interval. This proves freeness. Finite index would force a positive power of the parabolic at any chosen rational cusp inside that open interval to belong to the subgroup. Its iterates carry a different point of the same interval back into it for large powers, a contradiction.

At \(p\nmid\Delta\), two input vectors form a basis over \(\mathbb Z/p^k\) for each \(k\). In that basis, all powers of their transvections give both upper and lower elementary unipotent groups, since their determinant is a unit. These groups generate \(\mathrm{SL}_2(\mathbb Z/p^k)\) by elementary elimination. At any finite composite modulus, powers of each \(T_P\) can be chosen to equal the generator at one prime power and the identity at every other, since \((T_P-I)^2=0\). The Chinese remainder theorem therefore removes all cross-prime dependencies, including at primes dividing \(\Delta\).

For the other primes, fix \(R=\mathbb Z_p\) and \(e=v_p(\Delta)>0\). Use a determinant-one integral basis taking a selected \(P_0\) to \((1,0)\). The remaining primitive vectors have unit first coordinate, so write their projective coordinates as \((1,t_i)\) with \(t_i\in p^eR\). The least valuation of these \(t_i\) is \(e\), since determinants involving any other pair are differences of these slopes up to units. Choose a slope \(t\) attaining it and form the ideal

$$
                   J=(t^3,\ t_i(t_i-t)\text{ for all }i)\subset R .
$$

Writing \(f=v_p(J)\), one has \(2e\le f\le3e\). The closure at \(p\) consists precisely of the determinant-one matrices \(\left(\begin{smallmatrix}a&b\\c&d\end{smallmatrix}\right)\) satisfying \(a\in1+tR\) and \(c-t(a-1)\in J\).

For a proof, write \(U(x),L(x)\) for the elementary upper and lower unipotents. The first generator supplies every \(U(x)\) in the closure. The transvections at \((1,t_i)\) have the full parameter \(x\in R\), since rescaling a generator vector by a unit rescales this parameter by a unit square. Their entries are \(1-xt_i,x,-xt_i^2,1+xt_i\), in row order, and meet the displayed conditions. The conditions define a group. In a product the lower-entry error modulo \(J\) is a sum of the two previous errors times integral factors and a multiple of \(t(a'-1)(d-tb-1)\in t^3R\). Here \(d\equiv1\bmod t\) by the determinant. Inversion also preserves the conditions, since \(a+d-2=bc-(a-1)(d-1)\in t^2R\).

Conversely, removing the upper entry of a transvection at \((1,t)\) by right multiplication by \(U(-x/(1-xt))\) gives

$$
              H_t(a)=\begin{pmatrix}a&0\\t(a-1)&a^{-1}\end{pmatrix}
                 \quad\text{for all }a\in1+tR .
$$

The product \(H_t(a)H_t(b)H_t(ab)^{-1}\) is \(L(-t(a-1)(b-1)/(a^2b))\). Fix \(a=1+t\) and vary \(b\) to obtain every \(L(t^3x)\). Comparing \(H_{t_i}(a)\) with \(H_t(a)\) for \(a\in1+t_iR\) supplies every \(L(t_i(t_i-t)x)\). Hence all of \(L(J)\) belongs to the closure. A matrix satisfying the two conditions is \(L((c-t(a-1))/a)H_t(a)U(b/a)\), as needed. Counting modulo \(p^f\) gives local index \((1-p^{-2})p^{e+f}\). Multiplying proves the stated global index bounds.

For \(1729=1^3+12^3=9^3+10^3\), \(\Delta=98\), and there are just two slopes. The congruence index is \(67{,}765{,}824\). For the four Hollerbach pairs at \(2724248230569896697541\), orient each with the smaller coordinate first. Their six determinants have gcd one. They generate a free group of rank four mapping onto \(\mathrm{SL}_2(\mathbb Z/m)\) for **every** positive \(m\). [Source of the four numerical pairs](https://oeis.org/A003825/a003825.html)

Finite checks enumerated the complete images at seven prime-power examples, including \(p=2,3,5\) and cases \(2e\le f\le3e\). For normalized slopes \(0,3,6\) at \(p=3\) the predicted and enumerated orders modulo 27 were both 729, compared with 243 for slopes \(0,3\). The two actual generators at \(1729\) gave all 2,880 matrices modulo 15, and the four Hollerbach generators gave all 144 matrices modulo 6. The script also verifies that the pairwise gcd products 13, 511 and 7 divide nonzero elliptic interpolation determinants on three actual inputs. [Run the exact checks with Node.js](../code/check_829_tangent_frames.mjs)

The exact closure proof holds for every modulus. Its surjectivity and the point count (1) place complementary restrictions on one fiber. To apply (1) globally one still needs a bound on the number of occupied residue classes, or additional arithmetic information for the remaining points.
