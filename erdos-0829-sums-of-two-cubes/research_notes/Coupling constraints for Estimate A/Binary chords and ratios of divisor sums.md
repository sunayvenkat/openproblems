# Binary chords and ratios of divisor sums

Fix \(N=dq^3>2\) and any nonempty set of \(M\) unordered positive primitive representations \(P=(a,b)\), oriented by \(a<b\). Write \(s_P=a+b\), and let \(\theta_P\in(0,\pi/3)\) be the argument of \(-\omega(a+\omega b)\). Use the class \(c_P\) of the point on \(F_d\) modulo \(2G_q\), where \(G_q\) is the subgroup of points whose reduced denominator is divisible by \(q\), together with the origin. This choice matters at a general denominator. At \(q=1\) the quotient is the rational binary Kummer quotient.

Count distinct values of three quantities over **ordered** pairs of the chosen points, including the diagonal:
\[
 H=|\{c_P+c_Q\}|,\qquad R=|\{s_P/s_Q\}|,\qquad
 T=|\{\theta_P-\theta_Q\}|.
\]
With an absolute implied constant, at every such \(N\),
\[
                M^{5/2}\ll \min(HR,HT,RT).                         \tag{1}
\]
In particular at least two of the three quantities are \(\gg M^{5/4}\). The bound also applies inside any one cell of the simultaneous arithmetic constraints.

## Turning binary differences into real chords

Scale to \(x^3+y^3=1\), \(0<x<y\), and use the elliptic integral \(du=-dx/y^2\) measured from the diagonal toward the axis. Its range on this half-arc is \(0<u<L/6\), where \(L\) is the real period. The two possible unsigned elliptic chords between different points have real distances \(|u-v|\) and \(u+v\). The latter formula uses the fact that the diagonal is the point of order two.

For each nonzero **realized** binary difference choose one realizing pair as an anchor. Any other pair with that difference is either the anchor or disjoint from it, since distinct represented points have distinct binary classes. Four-point saturation gives a signed elliptic relation among the four points. Consequently at least one of the two chord distances of the new pair is one of the two distances of its anchor. This argument only needs one anchor at a time. Form a real set \(X\) from zero and both signs of both distances of every anchor. Then \(|X|\le4H\) and for every \(u,v\) at least one of \(u+v,u-v\) belongs to \(X\). For \(u=v\) use zero. [Four-point saturation and the real arc](../../notes/Four%20primitive%20points%20and%20their%20signed%20halves.md)

## Three strictly curved graphs

Put \(S=x+y\) and \(f=\log S\). Since \(dx/du=-y^2\), \(dy/du=x^2\),
\[
 f'=x-y,\qquad f''=-(x^2+y^2)<0,\qquad
 \theta'=\frac{\sqrt3}{2}S,\qquad \theta''=\frac{\sqrt3}{2}(x^2-y^2)<0 .
\]
The angle derivative follows by differentiating \(\tan\theta=\sqrt3(y-x)/S\). As a function of the *angle*, \(f=(\log 4+2\log\cos\theta)/3\) also has strictly negative second derivative, because \(S^3=4\cos^2\theta\). Thus all three coordinate comparisons below use genuine curvature. [Eisenstein angle on the positive arc](Binary%20differences%20and%20Eisenstein%20rotations.md)

Here is the incidence estimate that allows the sign of a chord to vary from pair to pair. Let \(U\) be a set of \(M\) different positive reals, let \(g\) be strictly monotone with strictly decreasing derivative on their interval, and suppose for each \(u,v\in U\) at least one of \(u\pm v\) lies in a fixed set \(X\). Put \(Y=g(U)-g(U)\). Consider at most \(2M^2\) translates of the graph of \(g\),
\[
                 y=g(x-\epsilon v)-g(w),
             \qquad \epsilon\in\{-1,1\},\quad v,w\in U .
\]
For each triple \(u,v,w\), choose one admissible sign. The point \((u+\epsilon v,g(u)-g(w))\) lies in \(X\times Y\) on the corresponding translate. These \(M^3\) incidences are distinct. The curve fixes its two translations, hence \(\epsilon,v,w\), and the abscissa then recovers \(u\). Distinct horizontal translates intersect at most once after arbitrary vertical shifts, since the difference of the two functions is strictly monotone on the overlap. At a fixed horizontal shift different vertical translates are disjoint. In particular two points lie on at most one curve.

Writing \(J=|X|\,|Y|\), the plane incidence bound gives
\[
                 M^3\ll (JM^2)^{2/3}+J+M^2 .
\]
This implies \(J\gg M^{5/2}\), with small \(M\) absorbed in the constant. One can restrict every arc to the compact interval containing the data. [Székely, crossing-number incidence bound, Theorem 7 and its consequence](https://www.cs.tau.ac.il/~michas/szekely.pdf#page=4)

With \(U\) the elliptic parameters and \(X\) the binary anchor set, take \(g=f\) and \(g=\theta\) in turn. Differences of \(f\) count the ratios of the unscaled integer sums, so this proves the \(HR\) and \(HT\) bounds. For \(RT\) take \(U\) to be the angles, \(X=U-U\), use the minus sign throughout, and use \(g(\theta)=(\log4+2\log\cos\theta)/3\). This proves (1).

There is a restriction on **how often selected values can occur at the same endpoint**. Choose a set of \(h_0\) binary differences and a set of \(t_0\) directed rotations. For each represented \(P\), let \(b(P)\) count the \(Q\) whose binary difference from \(P\) is selected and let \(t(P)\) count the \(W\) whose rotation \(\theta_P-\theta_W\) is selected. The same proof counts only the triples meeting these two conditions. It gives
\[
    \sum_P b(P)t(P)
        \ll (h_0t_0 M^2)^{2/3}+h_0t_0+M^2.                       \tag{2}
\]
The anchors are required only for the selected binary differences. The grid has at most \(4h_0t_0\) points, using zero only when the binary difference zero is selected. The translate still determines the two other endpoints. Selected sum ratios can replace the rotations. In particular lists of \(O(M)\) values of each kind allow only \(O(M^{8/3})\) triples. For any fixed \(\delta>0\), at most \(O_\delta(M^{2/3})\) points can each have at least \(\delta M\) neighbors of both kinds. This estimate involves joint frequencies that the three total cardinalities do not record.

The binary–rotation bound has a different role from the ratio bounds. In fact the sum \(s\) is a fixed factor times a product of whole split prime powers, with binary exponents recording their presence. Two distinct represented pairs have different sums. The valuation vectors of their ratios thus give the difference set of an \(M\)-element subset of a Boolean cube in the **integer** lattice. Applying the Boolean-cube sumset bound to that subset and its reflected translate gives \(R\ge M^{\log_2 3}\) already. In particular the global \(HR\) and \(RT\) bounds in (1) follow with a stronger exponent \(1+\log_2 3\) just by fixing an endpoint in the other coordinate. This argument about total counts does not bound the restricted incidences (2). [Prime allocations on primitive fibers](Binary%20differences%20and%20Eisenstein%20rotations.md) · [Hajela and Seymour, Boolean-cube sumset theorem](https://collaborate.princeton.edu/en/publications/counting-points-in-hypercubes-and-convolution-measure-algebras/)

## Applying the graph and descent rows at the same input

Intersect the global Eisenstein graph with the cubic and available genuine ninth-order rows on the same oriented words. For two different candidate sums retain only pairings passing both signed spherical determinant inequalities. From these pairs take upper counts for the divisor ratios and formal rotations, including their inverses and identities. The neutral digits specify the first quantity, and the signed factorization with its unit specifies the second. A certified list of possible binary classes in \(G_q/2G_q\) also bounds \(H\) on these pairs. Every represented pair survives, so any two upper counts \(B_1,B_2\) give
\[
                    P_d(q)\ll (B_1B_2)^{2/5}.
\]
The ratio and rotation version requires no binary-class computation. One may also use relative counts on actual points. For example, if \(H\le K_1 M\) and \(R\le K_2 M\), then \(M\ll(K_1K_2)^2\). Both hypotheses can be replaced by the single bound \(HR/M^2\le K\), giving \(M\ll K^2\). The same conclusions hold for either other pair of quantities.

There is a limitation even for the ratio and rotation test on real-window candidates. On the project's growing-rank examples one can select exponentially many candidate sums with no ternary relation on up to four distinct words. Their directed formal rotations are distinct away from the diagonal. Fixing one sum already supplies \(M\) different divisor ratios. Thus the product of the two candidate counts is at least \(M(1+M(M-1))\) on these lists. Inequality (1) alone allows them. A uniform upper bound for a relative product on **represented** sums, or another arithmetic restriction that forces one, is open. [Construction and proof of distinct formal rotations](Binary%20differences%20and%20Eisenstein%20rotations.md)

For the four positive pairs at \(N=2724248230569896697541\), exact reduction of the rational sum ratios gives \(R=13\). Taking the tangent difference using \(\tan\theta_P/\sqrt3=(b-a)/(a+b)\) gives \(T=13\) in exact rational arithmetic. The four classes have a signed relation, every triple is independent, and the six unordered pairs yield three different nonzero binary differences. Hence \(H=4\) including zero. [Coordinates](../../notes/Frey%20curves%20on%20one%20cubic%20twist.md#a-five-curve-example-and-a-finite-audit) · [Verified signed relation](../../notes/parity%20cubes%20and%20primitive%20sums.md)
