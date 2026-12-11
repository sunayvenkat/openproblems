# Farey fractions and denominator tests

Let \(d>0\) be cube-free and write \(\Lambda=F_d(\mathbb Q)\), where \(F_d:x^3+y^3=d\), with the rational infinity flex as origin. Write \(t=\log(2d)\), \(H=3\widehat h_{F_d}\), and \(q(W)\) for the reduced denominator of an affine point. Assume positive rank, so \(\Lambda\) is torsion-free. A test \(p^a\) asks whether \(p^a\mid q(W)\). Competitors may have either coordinate sign. Points \(P,-P\) give the two orders of a representation.

**Theorem.** There are absolute constants \(B,C\). Let \(P\) be positive with \(Y=H(P)>Bt\).

1. In any rank, choose any nonzero rational direction \(G\). At most two split prime-power tests from \(q(P)\) leave at most \(C\) points of height at most \(Y\) in **each** translate of \(\mathbb ZG\), simultaneously for all translates. Under ordinary Vojta, if \(G,P\) are independent, at most three tests leave at most one point per translate.
2. Let \(M\subset\Lambda\) have rank two and contain \(P\) as an indivisible element. At most two tests leave \(O(1+\log\log(10+Y/t))\) nonzero points of \(M\) through height \(Y\). At most three leave an **absolute constant**. Under ordinary Vojta, three suffice to leave precisely \(\{P,-P\}\) in \(M\). All assertions apply to the entire rational group when its rank is two and \(P\) is indivisible there.
3. Under ordinary Vojta, two tests already leave precisely \(\{P,-P\}\) in \(M\) if a fixed positive fraction of the test weight comes from local indices \(i\) with \(i/\varphi(i)\le K\), for any fixed \(K\). The height cutoff here can depend on the fraction and on \(K\). The local index is the index of the test kernel in \(M\).
4. Unconditionally, suppose a fixed positive fraction comes from local indices \(i\) for which adjoining the CM rotation of the rational image gives order at most \(i^{2-\delta}\), for fixed \(\delta>0\). Two tests leave precisely \(\{P,-P\}\) once \(Y/\operatorname{covol}(M)\) is sufficiently large. In particular, cyclic local images after adjoining the rotation give a pair with joint index at least \((Y/\operatorname{covol}(M))^{4/3-o(1)}\).

Every exponent can be a power of two. Assuming rational \(abc\), throughout the theorem the tests can be taken at good split primes of exact exponent one in \(q(P)\). The Vojta input is the ordinary empty-boundary conjecture over fixed number fields in the linked independent-pair estimate. It is used only in the assertions that explicitly assume Vojta.

## The weights and the direction in arbitrary rank

For each split prime \(p^e\parallel q(P)\) take \(a=2^{\lfloor\log_2 e\rfloor}\), and assign \(p^a\) weight \(w=a\log p\). Write \(S\) for their total weight. The split part of the denominator and positivity give \(cY\le S\le CY\). Under \(abc\), the indicated exact-exponent-one primes also have total weight \(\gg Y\). Each level, with the origin adjoined, defines a finite-index subgroup \(K\) of \(\Lambda\). For any \(W\ne O\), the total weight of levels whose kernels contain \(W\) is at most \(\log q(W)\ll H(W)\). The constants are absolute, including for signed \(W\). [Split weight and the exponent-one version](Which%20shorter%20points%20can%20cover%20a%20denominator.md#how-much-of-a-denominator-is-new-on-its-own-line) · [Denominator subgroups and height estimates](Occupied%20denominators%20in%20growing%20rank.md#the-facts-used)

Write \(K\cap\mathbb ZG=i\mathbb ZG\), and combine the weights with the same \(i\) into \(w_i\). All those levels occur at \(iG\), giving \(w_i\ll i^2H(G)\). Put \(D=\max_{w_iw_j>0}\operatorname{lcm}(i,j)\), allowing \(i=j\). In the two-dimensional torus \((\mathbb R/\mathbb Z)^2\), take all points of exact order \(i\) for all these indices. Different points have circular supremum distance at least \(1/D\), since their difference has order at most \(D\). Partition the unit square into \(D^2\) half-open squares of side \(1/D\). At order \(i\) there are \(J_2(i)=i^2\prod_{\ell\mid i}(1-\ell^{-2})\ge i^2/\zeta(2)\) points, by counting primitive pairs of residues. Consequently
\[
          cY\le\sum_i w_i\ll H(G)\sum_i i^2\ll H(G)D^2.                 \tag{1}
\]
Take levels at two indices realizing \(D\). Their intersection meets \(\mathbb ZG\) in \(D\mathbb ZG\). The height ball has diameter \(2\sqrt Y\) in the norm \(\sqrt H\), while successive surviving points on any such translate are \(D\sqrt{H(G)}\) apart. This proves assertion 1 without any restriction on the other rational directions.

If \(G,P\) are independent, the differences on these translates of squared length at most \(4Y\) are among the \(\pm kDG\) with \(1\le k\le 2\sqrt{Y/H(G)}/D\). There are only absolutely many choices by (1). At each such point, the total weight shared with \(P\) is at most \(\epsilon(5Y)+C_\epsilon t\) by the independent-pair gcd bound. Take \(\epsilon\) small, then \(B\) large, so these finitely many weights sum to less than \(S\). One further test misses every such difference, for every translate at once. [Independent-pair gcd bound from ordinary Vojta](Which%20shorter%20points%20can%20cover%20a%20denominator.md#obtaining-the-same-estimate-from-ordinary-vojta)

## Two tests in a plane

Use the norm \(\sqrt H\) on \(M\), let \(A\) be its covolume, and put \(h=Y/A\). The nonzero height minimum is \(\gg t\), so \(A\gg t\) by planar Minkowski. Complete \(P\) to an integral basis \(P,Q\) of \(M\). Since every test kernel contains \(P\), its restriction to \(M\) has exactly the form
\[
                  M_i=\mathbb ZP+i\mathbb ZQ,\qquad i=[M:K\cap M].
\]
In this section \(w_i\) combines levels with that index in the plane. For every integer \(b\ge1\) there is a divisor-sum bound
\[
                   \sum_{i\mid b}w_i\ll Ab.                            \tag{2}
\]
Indeed every nonzero point of \(M_b\) contains all the indicated levels in its denominator. By planar Minkowski the shortest such point has squared length \(O(Ab)\).

For \(W=xP+kQ\) of height at most \(Y\), the area of \(P,W\) gives \(|k|A\le Y\). At fixed \(k\) the step is \(P\), so at most three points in the closed ball have this coordinate. The intersection of any chosen tests is \(M_D\), with \(D\) the lcm of their indices. Thus their list through \(Y\) has size \(O(1+h/D)\). In particular \(D>h\) leaves just \(\pm P\) among nonzero points.

Now maximize \(D\) over pairs as in (1), using the planar indices. The reduced fractions in \(\mathbb R/\mathbb Z\) of exact orders \(i\) are \(1/D\)-separated. Thus \(\sum_{w_i>0}\varphi(i)\le D\), including \(\varphi(1)=1\). If \(D<h\), then (2) and the classical bound \(i/\varphi(i)\ll1+\log\log(10+i)\) give
\[
                 cY\le\sum_i w_i\ll A D(1+\log\log(10+h)).             \tag{3}
\]
For \(D\ge h\) the list already has absolute size. This proves the two-test list throughout assertion 2. [Rosser and Schoenfeld, Theorem 15](https://doi.org/10.1215/ijm/1255631807)

## Three tests and the critical GCD sum

Choose an index \(i\) by sampling one level proportionally to weight, and let \(f(k)=\Pr(i\mid k)\). If \(T\) is any set of distinct positive integers \(k\le h\) with \(f(k)\ge u>0\), write \(Z\) for the number of members of \(T\) divisible by the sampled index. With \(b=|T|>0\), the second moment and (2) give
\[
 (bu)^2\le\mathbb EZ^2
 \ll \sum_{k,l\in T}\frac{\gcd(k,l)}h
 \ll \sum_{k,l\in T}\frac{\gcd(k,l)}{\sqrt{kl}}
 \ll b^{6/5}.                                                         \tag{4}
\]
The last step uses Bondarenko and Seip's \(b^{1+o(1)}\) estimate for arbitrary distinct positive integers. In particular its constant at exponent \(6/5\) is absolute. The estimate depends on the number of integers, even if the integers themselves are extremely large. [Bondarenko and Seip, Theorem 1](https://arxiv.org/abs/1402.0249)

Thus \(\#\{1\le k\le h:f(k)\ge u\}\ll u^{-5/2}\). Integration against \(3u^2\,du\) gives
\[
        \sum_{\substack{1\le k\le h\\ f(k)\le\eta}} f(k)^3
                      \ll\sqrt\eta\qquad(0<\eta\le1).                 \tag{5}
\]
For three independent sampled indices with lcm \(D\), the expected number of positive multiples of \(D\) up to \(h\) is exactly \(\sum_{k\le h} f(k)^3\). Equation (5) at \(\eta=1\) bounds this by an absolute constant. With probability at least one half, \(\lfloor h/D\rfloor\) is bounded by twice that constant. The planar determinant count proves the unconditional three-test assertion.

For each positive \(k\le h\), some \(W=kQ+xP\) has squared length at most \(5Y/4\). Choose \(x\) to make the component parallel to \(P\) at most \(\sqrt Y/2\) in absolute value. The perpendicular component has length \(kA/\sqrt Y\le\sqrt Y\). This \(W\) is independent of \(P\), and the weight it shares with \(P\) is exactly \(S f(k)\). Ordinary Vojta consequently gives \(f(k)\le\eta\) for *every* \(k\le h\), once \(Y>B_\eta t\). Fix an absolute \(\eta\) so that (5) is below \(1/2\). With probability at least one half there is no positive multiple of \(D\) up to \(h\), which is precisely \(D>h\). This proves exact distinction in assertion 2.

## Two tests when the totient ratios are bounded

Under ordinary Vojta, for every \(\delta>0\) the total weight at a single planar index satisfies
\[
                         w_i\le\delta Ai+C_\delta t.                    \tag{6}
\]
Let \(\lambda\) be the shortest length in \(M_i\). If \(\lambda^2\le c\delta Ai\), the height upper bound at a shortest vector gives the result for a suitable absolute \(c\). Otherwise a Gauss-reduced basis of \(M_i\) has both squared lengths \(O(Ai/\delta)\), because the product of its lengths is comparable to its covolume \(Ai\). Every selected level at index \(i\) occurs at both of these independent vectors. Applying the gcd estimate to their denominators with coefficient a sufficiently small multiple of \(\delta^2\) proves (6), for \(0<\delta\le1\).

For \(Ai\ge C_\delta t/\delta\), (6) is at most \(2\delta Ai\). The remaining indices together contribute \(O_\delta(t)\), since \(A\gg t\), there are \(O_\delta(1)\) of them, and (2) applies. Suppose indices with \(i/\varphi(i)\le K\) carry weight at least \(\rho S\). Take \(D\) maximal among lcms of pairs from just these indices. The circle spacing yields
\[
                     c\rho Y\le O_\delta(t)+2\delta A K D .
\]
Choosing \(\delta\) sufficiently small in terms of \(\rho,K\), then taking \(Y/t\) sufficiently large, gives \(D>Y/A\). This proves assertion 3. It includes indices with a bounded number of distinct prime factors, with no bound on their exponents.

## Two tests from the CM order of the complementary point

There is an unconditional criterion giving exact distinction with two tests, with a power saving in the number of possible surviving transverse coordinates. Keep the plane, basis and unnormalized covolume above. At a split test choose a place of \(K=\mathbb Q(\omega)\) over its prime, write \(\mathcal O=\mathbb Z[\omega]\), and let \(i\) be the order of \(\phi Q\) modulo the formal level. Let \(I\) be the order of the subgroup generated there by \(\phi Q\) and \([\omega]\phi Q\). Both orders are independent of replacing \(Q\) by \(\pm Q+jP\). Suppose tests with
\[
                        I\le i^{2-\delta},\qquad 0<\delta\le1,
\]
carry weight at least \(\rho Y\), for some fixed \(\rho>0\). Let \(D\) be the largest lcm of two of their rational indices, allowing repetition. For every \(\eta>0\),
\[
                  D\gg_{\delta,\rho,\eta}
                            h^{4/(4-\delta)-\eta},\qquad h=Y/A\ge1.    \tag{7}
\]
In particular two of these very tests leave precisely \(\pm P\) among nonzero points of the plane through height \(Y\) when \(h\) is sufficiently large in terms of \(\delta,\rho\). When the local groups are cyclic one can take \(\delta=1\), giving exponent \(4/3-\eta\). Cyclicity of just the subgroup generated by the two displayed points also suffices, since both have order \(i\). For bounded \(h\), the area argument already bounds the list by \(O(1+h)\). The exact conclusion for large \(h\) uses neither Vojta nor \(abc\).

To prove (7), write \(\mathfrak a=\operatorname{Ann}_{\mathcal O}(\phi Q\bmod E_e)\) at the chosen place of a level \(p^e\). Then \(\mathfrak a\cap\mathbb Z=(i)\), \(I=N\mathfrak a\), and \((i)\subseteq\mathfrak a\). All tests with this same ideal contain the entire lattice
\[
                    \mathcal O\phi P+\mathfrak a\phi Q.
\]
The uncut lattice \(\mathcal O\phi P+\mathcal O\phi Q\) has real rank four and covolume \(3A^2/4\) in the canonical-height norm. Indeed rational vectors \(x,y\) satisfy \(\widehat h(x+\omega y)=\widehat h(x)+\widehat h(y)-\langle x,y\rangle\): conjugation gives equal pairings against \(\omega y\) and \(\omega^2y\), whose sum is \(-y\). The stated covolume follows from its block Gram matrix. The index of the cut lattice is \(N\mathfrak a\). Four-dimensional Minkowski gives a nonzero vector of squared length \(O(A\sqrt{N\mathfrak a})\). Its global abscissa height bounds the entire weight of these tests by \(O(t+A\sqrt{N\mathfrak a})=O(A\sqrt{N\mathfrak a})\). This remains valid for different chosen places at different primes. [Height and formal subgroups over the CM field](cm-denominator-nets.md#counting-local-subgroups-by-their-index)

For fixed \(i\), the number of possible ideals is at most \(\tau(i)^2\), by factoring \((i)\) in \(\mathcal O\). In particular for each fixed \(u>0\) the retained weight at index \(i\) is \(O_u(Ai^{1-\delta/2+u})\). Reduced fractions at the retained indices still give \(\sum_i\varphi(i)\le D\). Since \(i/\varphi(i)\ll_u i^u\), splitting the weight at an arbitrary \(U\ge1\) gives
\[
        \rho h\ll_u U^{2-\delta/2+u}+D\,U^{-\delta/2+2u}
                 \qquad (0<2u<\delta/2).
\]
Taking \(U=\sqrt D\) bounds the retained weight by \(O_u(A D^{1-\delta/4+u})\), proving (7). Any surviving \(xP+kQ\) has \(D\mid k\) and \(|k|\le h\), which gives exact distinction.

There are also criteria depending only on the **sizes** of the test primes. For each fixed \(0<\gamma<1\), two tests distinguish \(P\) for sufficiently large \(h\) if a fixed fraction of \(Y\) comes from either of the following sets.

* Split tests of any depth with \(p\le h^{1-\gamma}\).
* First-level split tests with \(p\le h^{3/2-\gamma}\). This applies directly to square-free multipliers and, under rational \(abc\), to the ordinary exponent-one tests in the theorem whenever their primes satisfy this size restriction.

Indeed let \(b_p\) be the smaller invariant factor of \(E'_d(\mathbb F_p)\) at a good split prime, and put \(b_p=1\) at a bad split prime. The full local group modulo the requested formal depth has the same smaller invariant factor, because its formal factor at a good split prime is cyclic of order coprime to the reduction order; the bad split quotients are cyclic. The group generated by \(\phi Q,\omega\phi Q\) has exponent \(i\), hence order \(I\le i b_p\). Repeating the ideal count with \(b_p\le T\) gives \(w_i\ll_u A\sqrt T\,i^{1/2+u}\). The same Farey split at \(\sqrt D\) shows that, if the largest pair lcm in the selected set is \(D\), its weight from \(b_p\le T\) is at most
\[
                          O_u(A\sqrt T\,D^{3/4+u}).                     \tag{8}
\]
For the first criterion, suppose \(D\le h\). Hasse gives \(b_p\le1+\sqrt p\). Taking \(T=1+h^{(1-\gamma)/2}\) and \(u<\gamma/4\) makes (8) \(o(Y)\), a contradiction. For the second criterion take \(T=h^{1/2-\gamma/4}\), \(u<\gamma/8\). The same estimate handles \(b_p\le T\). For the other primes, write \(\pi_p\in\mathcal O\) for Frobenius. Full rational \(b_p\)-torsion gives \(\pi_p\equiv1\bmod b_p\mathcal O\), with \(|\pi_p|=\sqrt p\). The number of such primes \(p\le X\) with \(b_p>T\ge1\) is \(O(X/T)\) for \(T\le1+\sqrt X\). To see this sum \(O(X/j^2+1)\) lattice points in the disk for \(\pi_p\equiv1\bmod j\) over \(T<j\le1+\sqrt X\); each element has just one norm. Taking \(X=h^{3/2-\gamma}\), the remaining first-level weight is \(O(X\log(2X)/T)=o(h)=o(Y)\) since \(A\gg1\). This also contradicts the fixed weight fraction. [Local group structure and the Frobenius count](cm-denominator-nets.md#bounding-the-exceptional-primes-of-one-multiplier)

## What transfers to a single integer

All the tests for a positive representation at \(n=dm^3\) belong to the same list of split levels \(p^{2^e}\mid m\). If a fixed preliminary tuple reduces the span of the surviving points through \(Y\) to a plane in which the target is indivisible, the planar results apply inside that plane, regardless of the original rank. Precisely, intersect the preliminary kernels with the rational span of the surviving points and with \(\Lambda\) to form \(M\). Every original survivor through \(Y\) belongs to \(M\). Rank one costs at most two nonzero points if \(P\) is primitive there. For a divisible \(P=[j]G\), one preliminary level first occurring at \(j\) on its saturated line makes \(P\) indivisible in its kernel. Such split levels carry weight \(\gg Y\) above the cutoff. [Levels new on the target line](Which%20shorter%20points%20can%20cover%20a%20denominator.md#how-much-of-a-denominator-is-new-on-its-own-line)

For example let \(s\) count the available split dyadic levels of \(m\) and fix \(b\ge0\). Uniformly in ambient rank, high positive points for which some tuple of at most \(b\) levels leaves short span of rank at most two and makes the target indivisible there contribute
\[
        O_b\big((1+s)^{b+2}(1+\log\log(10+\log(2n)/t))\big)
\]
representations at \(n\). Three final tests give \(O_b((1+s)^{b+3})\) with an absolute list size. To count the owners of a fixed complete tuple, take one having greatest height. Every other owner passes the same tests below that height. Exact height ties are included. The number of distinct heights obeys the same bounds. Assertion 1 applies to arbitrary ranks without a preliminary tuple, but its list bound holds separately on each parallel translate. A uniform bound on the number of translates, or on the number of preliminary tests needed to reach a plane at every target, is still missing.

## An exact calculation at 37

Take the full rational basis \(A_0,B_0\) for \(d=37\) in Figure 2 of Everest, Ingram and Stevens, with Weierstrass coordinates \((84,36),(148,1628)\) on \(y^2=x^3-432d^2\). Put \(P=7A_0-3B_0\) and \(Q=-2A_0+B_0\). Their coefficient determinant is one. The Fermat coordinates of \(P\) are positive and its reduced denominator is \(2057130584719359424070231482015177917439\). Both 241 and 313 divide it. [Published full basis](https://arxiv.org/pdf/math/0703553#page=32)

| Test | Order \(i\) of the isogeny image of \(Q\) | Order \(I\) after adjoining its CM rotation | Strictly shorter point passing the test |
|---|---:|---:|---|
| \(241\) | \(38\) | \(76\) | \(6A_0-8B_0\) |
| \(313\) | \(28\) | \(112\) | \(4B_0\) |

Write \(A\) for the planar covolume. Exact duplication intervals give \(H(P)/A<52\). The lcm of the two orders is \(532\). Thus any point passing both tests through \(H(P)\) has determinant zero with \(P\), and is \(\pm P\) up to exclusion of the origin. Each specified test separately has the shorter competitor in the table. This calculation makes no claim about the other prime divisors of this denominator. The verifier uses integer height endpoints and adds the reduced isogeny image until its first return to the origin. [Reproducible integer certificate](../code/check_829_cm_annihilator.py)
