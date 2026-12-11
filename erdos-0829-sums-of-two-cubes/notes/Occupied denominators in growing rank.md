# Occupied denominators in growing rank

**December 2, 2026.** This note attacks the open form of estimate B in the [proof checklist](../reports/Erd%C5%91s%20829%20proof%20checklist.md#progress-on-the-second-open-estimate). Fix a cube-free \(d\), and let \(q_1,\ldots,q_k\) be distinct denominators with \(P_d(q_i)>0\). Write \(l=\operatorname{lcm}(q_i)\), \(\ell=\log l\), \(t=\log(2d)\), and \(H=\log(2d)+3\ell\). The target is \(H\gg k^\eta\) for an absolute \(\eta>0\).

**Status.** The target is **not** proved here. The note proves it in a region that allows the rank to grow (Corollary 1). It also proves a rank-uniform bound for families whose pairwise gcds are a fixed fraction of the denominators (Theorem 2). This bound has no dependence on \(l\) beyond a logarithmic number of shells. The last section states exactly what remains, and why the known integral-point methods cannot reach it.

## The facts used

Put \(\Lambda=\phi F_d(\mathbb Q)\) on \(E'_d:Y^2-dY=X^3\), with \(\phi(x,y)=(-xy,x^3)\), and let \(\widehat h\) be its canonical height. For an affine point \(P\) of \(F_d\), \(q(P)\) is its reduced common denominator. All constants \(c_0,c_1,C\) below are absolute.

- **(F1)** Every affine rational point satisfies \(\log q(P)\le\widehat h(\phi P)-\tfrac13\log d+c_0\).
- **(F2)** Every positive point satisfies \(\widehat h(\phi P)\le\log q(P)+\tfrac13\log d+c_0\).
- **(F3)** Every non-torsion point satisfies \(\widehat h(\phi P)\ge c_1t\). Twists of positive rank have trivial rational torsion.
- **(F4)** For each prime power \(p^e\), \(e\ge1\), the points with \(p^e\mid q(P)\), together with \(O\), form a subgroup. This holds at every prime, including \(3\) and the primes dividing \(d\): these points are the pullback under \(\phi\) of the formal-group level \(e\) on the integral model, whose origin is smooth.
- **(F5)** The rank satisfies \(r\le2\omega(d)+2\).

(F1)–(F4) are proved in the [uniform height and subgroup section](geometry.md). (F5) is the [Eisenstein three-descent](height-root-spherical-code.md). (F4) gives the ultrametric consequence used below. If \(g=\gcd(q(P),q(Q))\), then \(g\mid q(P\pm Q)\) whenever \(P\pm Q\ne O\).

If the rank is zero, then \(F_d(\mathbb Q)\) is finite of absolutely bounded order, so \(k=O(1)\). Assume \(r\ge1\) from now on. For each \(i\) choose one positive point \(P_i\) with denominator \(q_i\). These points are distinct, and their pairwise differences are nonzero, hence non-torsion.

## Theorem 1: packing with the descent rank

\[
 k\le\bigl(C(1+\ell/t)\bigr)^{\omega(d)+1}.                       \tag{1}
\]

**Proof.** The function \(\|v\|=\widehat h(v)^{1/2}\) is a Euclidean norm on \(\Lambda\otimes\mathbb R\cong\mathbb R^r\). By (F2) and \(q_i\le l\), every \(\phi P_i\) has \(\|\phi P_i\|^2\le R^2:=\ell+t/3+c_0\). By (F3), distinct points are at distance at least \(\rho=\sqrt{c_1t}\). The open balls of radius \(\rho/2\) about them are therefore disjoint and lie in the ball of radius \(R+\rho/2\). Comparing volumes gives \(k\le(1+2R/\rho)^r\). Since \(t\ge\log2\), we have \(R^2/\rho^2\le C'(1+\ell/t)\). Then (F5) gives (1). \(\square\)

**Corollary 1.** Let \(A\ge1\). If
\[
 (\omega(d)+1)\log(2+\ell/t)\le A\log H,                             \tag{2}
\]
then \(k\le H^{C A}\), so \(H\ge k^{1/(CA)}\).

**Proof.** From (1), \(\log k\le(\omega(d)+1)(\log C+\log(2+\ell/t))\). Moreover \(\log(2+\ell/t)\ge\log2\), so the first term is at most \((\log C/\log2)\) times the second. \(\square\)

Condition (2) holds in two cases:

- \(\omega(d)\) is bounded, for every \(l\). This is the known bounded-rank case.
- \(\omega(d)\le A'\log\log H\) and \(\ell\le Kt\). Here the rank may grow like \(\log\log H\), and the exponent depends only on \(A'\) and \(K\).

The earlier bound \(O_r(L^{r/4})\) has an \(L\)-exponent that grows with \(r\). It gives a power of \(H\) only for bounded rank. [Earlier rank bounds](geometry.md)

## Theorem 2: proportional common factors give an \(l\)-free count

Let \(0<\theta\le1\). Suppose that for all \(i\ne j\),
\[
 \log\gcd(q_i,q_j)\ge\theta\max(\log q_i,\log q_j).                  \tag{3}
\]
Then
\[
 k\le\bigl(3+\log_2(1+\ell/t)\bigr)\,(C/\theta)^{\omega(d)+1}.            \tag{4}
\]

**Proof.** Write \(h_i=\widehat h(\phi P_i)\). Put \(\tau_0=Mt/\theta\), with \(M\) an absolute constant large enough that \(Mt\ge8(t/3+c_0)\) for all \(t\ge\log2\).

*Inner ball.* The points with \(h_i\le\tau_0\) number at most \((1+2\sqrt{\tau_0/(c_1t)})^r\), by the packing argument of Theorem 1. This is \((C/\theta)^{r/2}\).

*Shell \(j\ge0\).* Consider the points with \(2^j\tau_0<h_i\le2^{j+1}\tau_0\). By (F2) and the choice of \(M\),
\[
 \log q_i\ge h_i-t/3-c_0\ge2^{j-1}\tau_0 .
\]
For two such points, (3) gives \(\log g\ge\theta2^{j-1}\tau_0\), where \(g=\gcd(q_i,q_j)\). By (F4), \(g\mid q(P_i-P_j)\). Then (F1), applied to the affine point \(P_i-P_j\), gives
\[
 \widehat h(\phi P_i-\phi P_j)\ge\log g+\tfrac13\log d-c_0\ge\theta2^{j-1}\tau_0-c_0\ge\theta2^{j-2}\tau_0 .
\]
The last step uses \(\theta\tau_0=Mt\ge4c_0\). The shell has radius \((2^{j+1}\tau_0)^{1/2}\) and separation \((\theta2^{j-2}\tau_0)^{1/2}\). Packing therefore gives at most \((1+2\sqrt{8/\theta})^r\) points.

*Number of shells.* A nonempty shell needs \(2^j\tau_0<\ell+t/3+c_0\). Since \(\tau_0\ge Mt\), this gives \(j<1+\log_2(1+\ell/t)\).

Summing over the inner ball and the shells, and using (F5), proves (4). \(\square\)

**Corollary 2.** Under (3), suppose \(\omega(d)\le A\log\log H\). Then \(k\le H^{C(1+A\log(C/\theta))}\), **for every multiplier**. Within these notes, this is the first count of occupied denominators by a fixed power of \(H\) that allows both the rank and \(\ell/t\) to be unbounded. The large common factors are what make it work: the repulsion grows in proportion to the shell.

The rank-one construction with a common divisor \(\operatorname{lcm}(1,\ldots,y)\) shows that (3) does not hold automatically. There the shared factor has \(\log g\sim y\), but the heights are of order \(J^2L_y^2\gg y\). So the relative gcd tends to zero, and Theorem 2 does not apply. [Common-multiple construction](pairwise-denominator-threshold.md#a-full-size-arithmetic-family-with-a-common-multiple-of-every-small-integer)

## What remains, stated exactly

Three gcd scales arise:

- **Small.** Pairwise gcds at most \(H^A\). This case is covered by [the divisor theorem](pairwise-denominator-threshold.md#the-extremal-exponent-for-divisors), uniformly in rank.
- **Proportional.** Gcds at least \(q^\theta\). This case is covered by Theorem 2 when \(\omega(d)=O(\log\log H)\).
- **Intermediate.** Gcds in between. Here the repulsion \(\log g\) is \(o\) of the shell height, and the divisor theorem loses a factor exponential in \(\log g\).

A general family mixes all three scales. Separating them by a Ramsey argument costs an exponential factor, so the three bounds do not combine directly.

**The intermediate scale reduces to short differences, and divisors alone do not bound it.** Fix a shell \(T\le\widehat h<2T\) with \(T\ge Mt\), and a small absolute \(\epsilon>0\). Cover the shell by \(O(1/\epsilon)\) radial sub-shells and \((C/\epsilon)^r\) angular caps. Within one piece \(K\), every difference has \(\widehat h(P-Q)\le\epsilon T\). By (F1) and (F4), every pairwise gcd is then at most \(e^{\epsilon T+c_0}\), while each \(\log q\ge T/2\). The Bonferroni bound \(\log\operatorname{lcm}\ge\sum\log q-\sum_{i<j}\log\gcd\) bounds \(|K|\) only when \(T\gg\epsilon\ell\). When \(T\) is small compared with \(\ell\), divisor combinatorics alone allows very large pieces. Take \(l\) to be the product of the \(N\) primes below \(2^w\). Constant-weight families of products of \(T/w\) of these primes, any two sharing at most \(\epsilon T/w\) primes, have about \((Nw/T)^{\epsilon T/w}\) members, which is exponential in \(T\). Any further progress therefore needs elliptic input about families \(P_0+W\) in which every \(w\in W\) has \(\widehat h(w)\le\epsilon T\) and every \(P_0+w\) has denominator dividing \(l\). The packing count for such \(W\) is \((C\sqrt{\epsilon T/t})^r\). This is the \(L^{r/2}\) loss again.

**The rank barrier is genuine.** Take \(\ell\asymp t\) and \(\omega(d)\asymp t/\log t\), the largest value \(\omega(d)\) can take. Then both (1) and the divisor bound \(k\le\tau(l)\) give only
\[
 \log k\ll H/\log H .
\]
This is the order of the trivial divisor-function bound. The target requires \(\log k\ll\log H\). In this zone the points are near-minimal vectors of a lattice of rank up to \(2\omega(d)+2\). Bounding them needs control that is polynomial, rather than exponential, in the rank.

**Why the integral-point literature does not reach B.** The \(k\) points give \(k\) integral representations of \(dl^3\) with distinct coordinate gcds. Helfgott and Venkatesh bound integral points by
\[
 O(1)^{\omega(\Delta)}(\log|\Delta|)^2\,1.34^{r}.
\]
The factor \(O(1)^{\omega(\Delta)}\) pays separately for each profile of local heights. On the non-minimal model at the primes of \(l\), these profiles are exactly the exact valuations of \(q\) at the primes dividing \(l\). Estimate B counts precisely these profiles, so that factor is the whole difficulty. Alpoge restates the same bound with this explicit dependence. [Helfgott–Venkatesh](https://arxiv.org/abs/math/0405180) · [Alpoge, statement of the bound](https://arxiv.org/pdf/1412.1047)

## Exact checks

`check_829_denominator_subgroups.py` adds and subtracts random pairs of points in the box \(|c_i|\le4\) of the rank-two lattice on \(x^3+y^3=1729\), generated by \((1,12)\) and \((9,10)\). It confirms \(\gcd(q(P),q(Q))\mid q(P\pm Q)\) in all 7,945 sums and differences, 2,205 of them with a nontrivial gcd. Run as `python check_829_denominator_subgroups.py 9 "[(1,2)]"`, the same check passes on the rank-one twist \(d=9\). The script first checks that each generator lies on the curve.
