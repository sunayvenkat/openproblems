# Prime divisors of elliptic chords

For any two distinct representations of one integer as a sum of two positive cubes, the product of the denominators of their elliptic sum and difference is an explicit integer determinant, divided by either \(1\) or \(3\). The identity holds at every prime, including primes dividing both starting denominators. Given any \(0<\delta<1\), if the number \(M\) of unordered positive representations exceeds \(C_\delta\log(2n)\), then from at least \((1-\delta)M\) representations the elliptic differences to the others involve \(\gg_\delta M/\log(2M)\) distinct split primes outside \(6n\). A polynomial upper bound in \(\log(2n)\) for the median multiplicative rank of these denominators would settle the problem. A second estimate gives an unconditional count when one numerator has restricted prime factors. The general rank bound remains open. ([Erdős problem 829](https://www.erdosproblems.com/829))

## Two chord denominators give one determinant

Write \(n=dm^3\) with \(d>0\) cube-free. An integer pair \(A^3+B^3=n\), \(A,B>0\), gives a point \(P=(a/W,b/W)\) on the Fermat cubic \(F_d\) defined by \(x^3+y^3=d\). Here \(g=\gcd(A,B)\), \(a=A/g,\ b=B/g,\ W=m/g\). The integers \(a,b,W\) are pairwise coprime. Conversely every such point with \(W\mid m\) gives an integer pair. Write \(W(R)\) for the reduced positive denominator of any affine rational \(R\), allowing signed coordinates. Swapping coordinates gives the group inverse for the origin \(O=[1:-1:0]\). For the full list of \(M\) unordered positive representations, the original ordered nonnegative count \(R(n)\) differs from \(2M\) by at most two, accounting for a diagonal or a zero coordinate.

Choose either orientation for each of two distinct unordered pairs. Set
\[
 D_{ij}=\left|a_i b_i W_j^2-a_j b_j W_i^2\right|,
 \qquad
 \epsilon_{ij}=
 \begin{cases}
 3 & d\equiv 2,7\pmod9\text{ and }3\nmid W_iW_j,\\
 1 & \text{otherwise}.
 \end{cases}
\]
**The exact identity is**
\[
             W(P_i-P_j)\,W(P_i+P_j)=D_{ij}/\epsilon_{ij}.                 \tag{1}
\]
It also holds for any two distinct unordered positive rational points on one \(F_d\), since their denominators can be cleared together.

To prove (1), use the degree-three isogeny \(\phi(x,y)=(-xy,x^3)\) to \(E'_d\) defined by \(Y^2-dY=X^3\). The equation follows from \(x^3+y^3=d\). The abscissa has a double pole at each of the three points at infinity, so the map has degree three and these points form its kernel. Only \(O\) is rational. Hence \(\phi(P_i)\ne\pm\phi(P_j)\) and \(D_{ij}>0\). At each prime dividing \(W(R)\), both reduced numerators of \(R\) are units. Thus the reduced abscissa denominator of \(\phi(R)\) is exactly \(W(R)^2\).

Put \(\ell=\operatorname{lcm}(W_i,W_j)\), \(N=d\ell^3\). Multiplying the coordinates by \(\ell\) maps the two points to integral pairs \((A_t,B_t)\) on \(F_N\) for \(t=i,j\). Their two coordinate gcds \(\ell/W_i,\ell/W_j\) are coprime. Write \(X_t=-A_tB_t,\ Y_t=A_t^3\). For each prime \(q\), put \(h=v_q(X_i-X_j)\), \(r=v_q(Y_i-Y_j)\), \(s=v_q(Y_i+Y_j-N)\). In the group law on \(E'_N\) the abscissa of the sum is the square of the secant slope minus \(X_i+X_j\). The negative of \((X_j,Y_j)\) is \((X_j,N-Y_j)\). The sum of the two denominator valuations on \(F_N\) is therefore
\[
             (h-r)_+ +(h-s)_+,\qquad u_+=\max(u,0).
\]
For \(h=0\) it vanishes. For \(h>0\), use
\[
 (Y_i-Y_j)(Y_i+Y_j-N)=(X_i-X_j)(X_i^2+X_iX_j+X_j^2).                  \tag{2}
\]

If \(q\mid X_i\), then \(q\mid X_j\) and \(q\nmid N\). Otherwise \(q\) would divide both coordinates of both pairs. Each ordinate is \(0\) or \(N\) modulo \(q\), so one of \(r,s\) is zero. Since \(r+s\ge h\), the denominator valuation is \(h\). If \(q\nmid X_i\) and \(q\ne3\), the last factor in (2) is a unit and \(r+s=h\). The result is again \(h\).

If \(q=3\) and \(X_i\) is a unit, the last factor in (2) has valuation one, giving \(r+s=h+1\). When \(3\mid N\), one of \(r,s\) is zero, so the result is \(h\). When \(3\nmid N\), the two coordinates in each pair have cubes of the same sign modulo nine. That sign is fixed by \(N\), hence \(r,s\ge2\), \(h\ge3\), and the result is \(h-1\). Conversely \(N\equiv2,7\pmod9\) forces both pairs to have unit coordinates with that common sign and \(X_i\equiv X_j\bmod3\). This accounts for precisely one factor of three.

To undo the scaling, fix \(q\) and write \(w_t=v_qW_t,\ L=\max(w_i,w_j)\). A chord of original depth \(e=v_qW(P_i\pm P_j)\) has depth \((e-L)_+\) on \(F_N\). If \(w_i\ne w_j\), both original chord depths equal \(\min(w_i,w_j)\). For positive unequal depths this follows from the leading term of the elliptic formal group law. If the smaller depth is zero, adding a point of the formal subgroup leaves the other point outside that subgroup. For equal positive depths both chords have at least that depth. Thus precisely \(2\min(w_i,w_j)\) must be restored at \(q\). Since
\[
       |X_i-X_j|=D_{ij}/\gcd(W_i,W_j)^2
\]
and \(N\equiv2,7\bmod9\) is equivalent to the stated condition on \(d,W_i,W_j\), this proves (1). ([Silverman, Chapters III, IV and VII](https://doi.org/10.1007/978-0-387-09494-6))

**Example.** At \(n=1\,092\,728=136591\cdot2^3\), the representations \((64,94)\) and \((1,103)\) give \(P=(32,47)\) and \(Q=(1/2,103/2)\). Their determinant is \(4\cdot32\cdot47-103=5913\), and \(W(P+Q)=3,\ W(P-Q)=657\). Thus \(5913=3\cdot3\cdot657\). In particular the split prime \(73\) divides a difference denominator although \(73\nmid6n\). An independent calculation using secants on the original plane cubic checked (1) for 157 pairs in both orientations, including 125 with unequal denominators and 11 requiring the correction at three. ([Exact arithmetic verifier](../code/verify-elliptic-chords.mjs))

For four points indexed by increasing \(a_i b_i/W_i^2\), the same integers satisfy \(D_{13}D_{24}=D_{12}D_{34}+D_{14}D_{23}\). This follows by expanding the two-by-two determinants of the four vectors \((a_i b_i,W_i^2)\). Equation (1) thus gives an additive relation in which each term contains four elliptic chord denominators and their local corrections.

## Large fibers force split primes in many differences

Let \(H=\log(2n)\). Take any \(M\ge1\) distinct unordered positive representations and choose their orientations arbitrarily. Call a prime split when it is \(1\bmod3\). At a good split prime \(p\nmid3d\), all three points of \(\ker\phi\) are rational over \(\mathbb F_p\). Hence the image \(\mathcal H_p=\phi(F_d(\mathbb F_p))\) has order at most \((\sqrt p+1)^2/3\) by Hasse's theorem. Negation partitions it into at most
\[
 b_p=\tfrac12\bigl(|\mathcal H_p|+|\mathcal H_p[2]|\bigr)
       \le \tfrac12\bigl((\sqrt p+1)^2/3+4\bigr)
\]
abscissa classes, including infinity. The homogeneous pairs \([a_i b_i:W_i^2]\) are primitive and represent the negative of the abscissa in the affine chart. Two coincide modulo \(p\) precisely when \(p\mid D_{ij}\). This includes the case \(p\mid W_iW_j\). ([Hasse's theorem](https://math.mit.edu/classes/18.783/2019/LectureNotes8.pdf#page=1))

In particular, a split good prime distinguishing all abscissas gives \(M\le b_p\). For \(p\nmid6n\) the test asks whether the original integer products \(A_iB_i\bmod p\) are distinct. Indeed their reductions differ from the isogenous abscissas only by the common nonzero factor \(-m^2\). Conversely, each determinant is at most \((d/2)^{2/3}W_i^2W_j^2\le n^{4/3}\), by \(xy\le(d/2)^{2/3}\) on the positive arc. The integer \(6n\prod_{i<j}D_{ij}\) has logarithm \(O(HM^2+1)\). Since the sum of \(\log p\) over split \(p\le x\) is asymptotic to \(x/2\), a prime \(p\ll HM^2+1\) avoids this integer and distinguishes all the products. **The existence on every nonempty fiber of such a split prime of polynomial size in \(H\) is equivalent to Erdős 829.** ([Selberg, prime number theorem for arithmetic progressions](https://doi.org/10.4153/CJM-1950-007-5))

One can also demand collisions for a single sign. Fix \(0<\delta<1\). If \(M\ge C_\delta H\), at least \((1-\delta)M\) indices \(i\) satisfy
\[
 \#\{p\nmid6n:\ p\equiv1\pmod3,\ c_\delta M\le p\le2c_\delta M,\
                  p\mid W(P_i-P_j)\ \text{for some }j\ne i\}
                 \gg_\delta M/\log(2M).                                  \tag{3}
\]
Indeed choose \(c_\delta>0\) small enough that \(|\mathcal H_p|\le\delta M/2\) in this interval for large \(M\). The split-prime log weight in the interval is \(\gg_\delta M\), and removing the primes of \(6n\) costs \(O(H)\). Thus \(\gg_\delta M/\log(2M)\) primes remain. At each prime at most \(|\mathcal H_p|\) indices have a reduction \(\phi(P_i)\) attained exactly once. Double counting shows that all but \(\delta M\) indices share their reduction with another point at least half the time. Equality of the reductions gives \(p\mid W(P_i-P_j)\) by the abscissa denominator formula. Increasing \(C_\delta\) covers the finitely many small values.

For each \(i\), let \(r_i\) be the dimension over \(\mathbb Q\) spanned by the prime-valuation vectors of the actual integers \(W(P_i-P_j)\), \(j\ne i\). A basis chosen from these integers contains in its collective support every prime seen from \(i\). Each basis integer has logarithm \(O(H)\) by (1). The primes in (3) have total logarithm \(\gg_\delta M\), so \(r_i\gg_\delta M/H\) for those indices. If \(r_{(\beta)}\) is the \(\lceil\beta M\rceil\)-th smallest rank, \(0<\beta\le1\), then
\[
                  M\ll_\beta H(1+r_{(\beta)}),\qquad r_{(\beta)}\le M-1.   \tag{4}
\]
Take \(\delta<\beta\) in (3). Equation (4) also holds when \(M<C_\delta H\). It applies to every orientation, so a uniform polynomial upper bound even for the median under one choice of orientations per input suffices.

The prime interval can also be prescribed using only \(n\). Fix \(k>1\), put \(Y=H^k\), and restrict the valuation vectors defining \(r_i\) to split \(p\in[Y,2Y]\) with \(p\nmid6n\). If \(M\ge C_\delta Y\), the same singleton count and basis argument give restricted rank \(\gg_\delta Y/H\) at \((1-\delta)M\) indices for all sufficiently large \(n\). Indeed this interval has split-prime log weight \(\gg Y\) after removing \(O(H)\), and each image group has \(O(Y)\) elements. Thus it would suffice to prove a uniform \(o(H^{k-1})\) upper bound on these restricted ranks at a fixed positive fraction of indices for some fixed \(k>1\). Conversely \(M=O(H^C)\) implies this rank estimate for every \(k>C+1\), since any restricted rank is at most \(M-1\).

**An unbounded family distinguishes the two ranks.** Take a cube-free rank-one twist \(F_d\), for example \(d=9\), and a generator \(G\) of its torsion-free rational group. Set \(W_k=W(kG)\), \(m_J=\operatorname{lcm}_{1\le k\le J}W_k\), and \(n_J=dm_J^3\). For every \(k>1\), Everest, Ingram and Stevens prove that \(W_k\) has a prime divisor absent from every earlier term. Hence no \(|k|>J\) can represent \(n_J\). The full unordered positive fiber can be oriented by \(kG\) with \(1\le k\le J\). It has \(M\asymp_d J\) points by equidistribution of the irrational rotation on the connected real elliptic circle and the positive length of the positive arc. The canonical height gives \(\log W_k\ll_d k^2\), so \(\log(2n_J)\ll_d J^3\) and \(M\gg_d(\log(2n_J))^{1/3}\). ([Everest–Ingram–Stevens, Theorem 1.1 and the rank-one case](https://arxiv.org/pdf/math/0703553#page=1), [an explicit rank-one twist](https://www.lmfdb.org/EllipticCurve/Q/243/a/1))

At the point indexed by \(i\), every difference denominator is now \(W_{|i-j|}\mid m_J\). Its valuation vector on the primes outside \(6n_J\) is zero in every window. Across all primes the \(W_k>1\) are multiplicatively independent, since the largest index of a relation has a prime absent from all earlier entries. Each distance \(|i-j|\) occurs at most twice, and only \(W_1\) can equal one. The full multiplicative rank at every point is therefore at least \((M-1)/2-1\) on this rank-one elliptic curve. Taking \(G=(1,2)\) and \(J=36\) on \(F_9\) gives 13 unordered positive representations of a 13,207-digit integer. The verifier computes every difference denominator for these 13 points and checks that it divides \(m_{36}\). ([Exact arithmetic verifier](../code/verify-elliptic-chords.mjs))

## A restricted numerator bounds points on an entire twist

There is a separate unconditional count with absolute constants. Fix \(d\), a set \(S\) of \(s\) rational primes and \(X\ge1\). Across **all** positive rational points of \(F_d\), the number of unordered pairs for which one reduced numerator \(a\) has \(S\)-free part at most \(X\) satisfies
\[
                           \ll 2^{16s}X\log(2X).                           \tag{5}
\]
When \(a\) is supported entirely on \(S\), the explicit bound \(2^{16(1+s)}\) holds. These estimates are uniform in \(d\) and in all denominators. Consequently the desired pointwise logarithmic order holds on the part of any integer fiber with \(s=O(\log\log(3n))\) and \(X\le H^C\) for fixed \(C\).

To prove it, orient each pair so that \(a\) qualifies. The case \(d=1\) has no positive point by Fermat's theorem for cubes. Otherwise take \(\theta=\sqrt[3]d,\ \omega=\zeta_3,\ K_0=\mathbb Q(\theta)\), and let \(\sigma\) fix \(\omega\) and send \(\theta\) to \(\omega\theta\) in the splitting field. The conjugates \(\Delta_j=\sigma^j(b-\theta W)\) have product \(-a^3\). The relation \(\Delta_0+\omega\Delta_1+\omega^2\Delta_2=0\) gives
\[
                 -\omega\Delta_0/\Delta_2-\omega^2\Delta_1/\Delta_2=1.
\]
The first quotient determines \(b/W\) by a fractional linear transformation, and hence determines the positive point. When \(a\) is supported on \(S\), \(\Delta_0\) is an \(S\)-unit in \(K_0\). The unit rank is \(1+\sum_{p\in S}g_p\), where \(g_p\le3\) counts primes above \(p\). The homomorphism \(z\mapsto(z/\sigma^2z,\sigma z/\sigma^2z)\) kills the rational \(S\)-units of rank \(s\). Its image has rank at most \(1+2s\). The fixed roots of unity add no rank. Beukers and Schlickewei bound the number of solutions of \(U+V=1\) in a group of rank \(r\) by \(2^{8r+8}\), yielding the explicit bound. ([Beukers and Schlickewei, Theorem 1.1](https://webspace.science.uu.nl/~beuke106/s-units.pdf#page=1))

For (5) include \(3\) in \(S\), increasing \(s\) by at most one, and fix the \(S\)-free part \(u\) of \(a\). At \(p^e\parallel u\), primitivity gives \(p\nmid3dWb\). The simple root \(b/W\bmod p\) of \(T^3-d\) selects one degree-one prime in \(K_0\), where \(\Delta_0\) has valuation \(3e\). There is one root for \(p\equiv2\bmod3\) and at most three for \(p\equiv1\bmod3\). Thus there are at most \(3^{\omega_1(u)}\) possible valuations outside \(S\), where \(\omega_1\) counts distinct split primes. Fixing them puts every \(\Delta_0\) in a single coset of the \(S\)-units. One coset representative adds at most one generator to the preceding group.

Finally, \(3^{\omega_1(u)}=\sum_{v\mid u}2^{\omega(v)}\), summing over squarefree \(v\) supported on split primes. Each such \(v\) is the norm of exactly \(2^{\omega(v)}\) integral ideals of \(\mathbb Z[\omega]\). This Euclidean ring has \(O(T)\) ideals of norm at most \(T\), by counting lattice points in a disk. Summing first over \(v\) and then by partial summation gives \(\sum_{u\le X}3^{\omega_1(u)}\ll X\log(2X)\). This proves (5).

## What remains for all integers

Put \(s_m=\omega_1(m)\). Whenever \(F_d(\mathbb Q)\) has rank at most two, the previous split-denominator bound gives \(R(dm^3)\ll(1+s_m)^2\) with an absolute constant. Koymans and Smith's Theorem 1.5, applied to \(y^2=x^3-432n^2\), places a proportion \(\delta=(49/32)\prod_{k\ge0}(1-3^{-2k-1})\approx97.8476\%\) of all positive integers in the modified Selmer-rank range \(0,1,2\), an upper bound for the rational rank. The same proportion holds among cube-free \(d\), so **for at least this proportion of cube-free cores the quadratic bound holds for every multiplier simultaneously**. To see the density transfer, let \(A(T)\) count all parameters in that Selmer range. The statistic is invariant under multiplication by cubes, since this gives isomorphic cubic twists. Möbius inversion gives the cube-free count \(\sum_{j\le T^{1/3}}\mu(j)A(T/j^3)\). Divide by \(T\) and use \(A(t)\le t\) and \(\sum j^{-3}<\infty\) to obtain \(\delta/\zeta(3)\). The denominator for the relative density is \(1/\zeta(3)\). ([Koymans and Smith, Theorem 1.5 and equation (1.1)](https://arxiv.org/pdf/2405.09311#page=3), [uniform split-prime estimate](<Cube sums with restricted split primes.md>))

For an all-input conditional answer, assume Pasten's logarithmic-error Conjecture 2.3 for the fixed Fermat cubic \(F_1\), the divisor \(O\), and degree bound three. His Theorem 3.3 supplies an absolute rank bound \(B_3\) over all fields of degree at most three. Since \(F_d\) becomes \(F_1\) over \(\mathbb Q(\sqrt[3]d)\), the split-denominator theorem gives \(R(dm^3)\ll_{B_3}(1+s_m)^{B_3+2}\). Unconditionally, the outstanding step in (4) is to control the multiplicative rank of the difference denominators from a positive fraction of the points uniformly in the curve and the multiplier. The squarefree case \(m=1\) is already included in this gap. ([Pasten, Conjecture 2.3 and Theorem 3.3](https://arxiv.org/html/1805.11205v2#S3), [proof of the support-sensitive implication](<Cube sums with restricted split primes.md>), [earlier rational descent criterion](<Shared primes in cube sums.md>))
