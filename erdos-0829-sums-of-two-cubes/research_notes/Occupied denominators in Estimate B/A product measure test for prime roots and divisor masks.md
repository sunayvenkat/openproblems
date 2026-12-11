# A product measure test for prime roots and divisor masks

Write \(D_d(m)\) for the number of \(q\mid m\) for which \(a^3+b^3=dq^3\) has a positive primitive solution, and \(n=dm^3\), with \(d\) cube-free. Then
\[
 \limsup_{n\to\infty}\frac{\log\max(1,D_d(m))\,\log\log n}{\log n}
 \le 33/200=0.165 .
\]
The argument keeps the occupancy bit and its three possible cubic roots in one test. The rate is still on the divisor-function scale. The arithmetic input is the unequal-depth difference-height inequality (8), and the sphere and core tests are those used for (9). [Arithmetic input and product bound](Heights%20and%20denominator%20masks.md#the-cubic-root-at-a-shared-level-with-unequal-denominators)

## A kernel on words of constant weight

Let \(X\) consist of words of length \(k\) on \(0,1,2,3\) with exactly \(a=vk\) nonzero letters. Write \(C(x,z)=3k^{-1}\#\{i:x_i=z_i\ne0\}\). Fix \(0<\alpha<1\), \(1/3<t<1\), and set
\[
 p=\alpha+(1-\alpha)v,\quad p_0=(1-\alpha)v,\quad
 b=(\sqrt t+\sqrt{2(1-t)})/\sqrt3,\quad G=3vpt .
\]
For \(k\to\infty\) and \(v\) tending to an interior point of \((0,1)\), there is a nonzero positive semidefinite kernel \(F\) on \(X\), of constant diagonal, such that
\[
 C\circ F\succeq(G-o(1))F,\qquad \log\operatorname{rank} F\le k(J+o(1)).
\]
Here \(\circ\) is entrywise multiplication. To specify \(J\), put
\[
 \rho=vp(1-b^2),\qquad
 \delta=v(\sqrt{(1-v)p}\,b-\sqrt{v(1-p)})^2+
 (1-v)(\sqrt{(1-v)p_0}-\sqrt{v(1-p_0)})^2 .
\]
If \(\rho+\delta<1/2\) take \(J=H(\rho)+(1-\rho)H(\delta/(1-\rho))+\rho\log2\), where \(H\) is binary entropy with natural logs. In all cases \(J=\log4\) is also admissible.

Fix \(z\in X\). The baseline product law \(\mu\) gives each site activity probability \(v\) and uniform active color. Under a second product law \(\nu_z\), a reference-active site has activity probability \(p\) and conditional color probabilities \(t,(1-t)/2,(1-t)/2\), favoring the reference. A reference-inactive site has activity probability \(p_0\) and uniform color. The expected number of active sites is \(a\). The two binomials counting active sites in these two groups can simultaneously be within one of their means and sum to \(a\). Stirling's bounds give \(\nu_z(X)\gg k^{-1}\) along any of the interior sequences in the statement. Hoeffding's inequality therefore gives \(\mathbb E_{\nu_z}[C(\cdot,z)\mid X]=G+o(1)\).

Expand \(f_z=\sqrt{d\nu_z/d\mu}\) in the orthonormal product basis with local constant function, activity contrast \((\mathbf1_{\rm active}-v)/\sqrt{v(1-v)}\), and two orthonormal color contrasts supported on the active letters. The squared coefficients sum to one and factor across sites. At a reference-active site the total squared color coefficient is \(p(1-b^2)\), and the activity coefficient is \(\sqrt{(1-v)p}\,b-\sqrt{v(1-p)}\). At a reference-inactive site the corresponding quantities are zero and \(\sqrt{(1-v)p_0}-\sqrt{v(1-p_0)}\). Thus the two mean degrees per site are exactly \(\rho,\delta\). Truncate the two degrees at \(k(\rho+k^{-1/4})\), \(k(\delta+k^{-1/4})\). The lost squared norm is \(O(\exp(-c\sqrt k))\), by the two marginal Hoeffding inequalities. On \(X\) the loss relative to the squared norm of \(f_z\) is at most this quantity divided by \(\nu_z(X)\). Since \(0\le C\le3\) and \(\mu\) conditioned on \(X\) is uniform, the truncated column has Rayleigh quotient at least \(G-o(1)\) for multiplication by \(C(\cdot,z)\) on \(X\).

Let \(U\) be the span of the retained basis functions restricted to \(X\). For degrees \(i,j\) there are \(\binom{k}{i}\binom{k-i}{j}2^i\) features. On \(i+j<k/2\) the entropy exponent is increasing in both degrees. Summing gives the stated bound \(k(J+o(1))\) on log dimension, or use all \(4^k\) features. Coordinate permutations and independent permutations of the three colors preserve \(U\), and the truncated column is invariant under the stabilizer of \(z\).

For clarity, the step from one column to a semidefinite inequality uses the symmetries of the slice. Every orbit of ordered pairs is determined by their common active count and common active equal-color count. Since these data are symmetric, all invariant matrices are symmetric. Their algebra is closed under ordinary products, hence commutative, with a basis of orthogonal spectral projections. An invariant matrix is positive semidefinite exactly when its coefficients in these projections are nonnegative. The projection onto \(U\) is a sum of some of them. A stabilizer-invariant column at \(z\) extends by transport to an invariant matrix, whose columns are all in \(U\) when the original column is. The normalized Frobenius inner product of invariant matrices equals the inner product of their columns at \(z\) up to a common normalization. Thus compressed entrywise multiplication by \(C\), on the projections in \(U\), has largest eigenvalue at least the preceding Rayleigh quotient. Its matrix in the projection basis has nonnegative entries by the Schur product theorem, since \(C\) is a Gram matrix. A nonnegative top eigenvector gives \(F\succeq0\). The discarded projection coefficients of \(C\circ F\) are also nonnegative. This proves the kernel inequality. Transitivity gives a positive constant diagonal.

## Choosing the baseline activity on the slice

The baseline activity can be any \(0<w_0<1\). Its product law is still uniform after conditioning on \(X\). In the relative squared-norm estimate the denominator is \(\nu_z(X)\), which is independent of \(w_0\). Explicitly, \(\sum_X\mu f_z^2=\nu_z(X)\), and conditioning both squared norms divides both by \(\mu(X)\). Thus even an exponentially small \(\mu(X)\) costs nothing here. The same proof gives the same \(G,\rho\), replacing only the activity degree by
\[
 \delta(w_0)=v\big(b\sqrt{(1-w_0)p}-\sqrt{w_0(1-p)}\big)^2
 +(1-v)\big(\sqrt{(1-w_0)p_0}-\sqrt{w_0(1-p_0)}\big)^2.
\]
There is a closed form for the optimal baseline. Put
\[
 E=vp b^2+(1-v)p_0,\quad F=1-v,\quad
 U=vb\sqrt{p(1-p)}+(1-v)\sqrt{p_0(1-p_0)} .
\]
Then \(\delta(w_0)\) is the quadratic form with diagonal \(E,F\) and off-diagonal \(-U\) on the unit vector \((\sqrt{1-w_0},\sqrt{w_0})\). Its minimum is
\((E+F-\sqrt{(E-F)^2+4U^2})/2\), since a bottom eigenvector has two positive coordinates. On the low-degree range the rank cost is increasing in \(\delta\), so this minimizes the cost for the prescribed agreement without a search. For the rational certificate it suffices to use one fixed odds adjustment
\[
 w_0=\frac{h^2v}{1-v+h^2v},\qquad h=47/50 .
\]
For example at \(v=1/2,\alpha=0.218,t=0.78\), the change reduces \(\delta\) from approximately \(0.0072903\) to \(0.0062651\) at the same expected number of matching active roots.

## Returning to occupied divisors

Write \(L=\log n,\ \lambda=\log L,\ x=\log d/L,\ u=\omega(d)\lambda/L,\ w=\log m=(1-x)L/3\). As in the height argument, \(u\le x+o(1)\). Freeze small-prime exponents and labels through \(L/\lambda^2\) at total cost \(\exp(o(L/\lambda))\). Every remaining multiplier prime-power level has weight at least \(\lambda_0=\lambda-2\log\lambda\). Give each such level exactly \(\lambda_0\) weight in the slice above. If there are \(k\) levels, put \(\theta=k\lambda_0/w\). All remaining log weight, including the full weight of frozen levels, goes into a residual block of weight \((1-\theta)w\). Stratify by the exact number \(a\) of active retained levels and by the fraction \(e\) of residual weight active, in intervals of width \(1/\lceil\lambda\rceil\). Ignore an empty residual block. There are polynomially many strata in \(L\). On one stratum \(\log q/w=\theta v+(1-\theta)e+o(1)\). The active-level mask determines the denominator once the frozen exponents are given, so the shell size has logarithmic coefficient at most \(\theta(1-x)H(v)/3\). In particular the endpoints \(v=0,1\) and \(\theta=0\) in a limiting stratum have zero coefficient.

The residual score, three times the weighted fraction of active matches, dominates in semidefinite order the matrix with entries \(e_i e_j\), using the individual residual activities. Indeed use features \(\sqrt{3b_j}\) in the selected color at level \(j\) with normalized weight \(b_j\), and project onto the unit vector with entries \(\sqrt{b_j/3}\) in all three colors. Thus we can charge \(e^2+o(1)\) in the product bound: the remainder is positive semidefinite and \(e_i e_j=e^2+o(1)\) uniformly in the stratum.

At core Fourier degree \(c\,\omega(d)\), write \(g=1+c+2\sqrt{2c(1-c)}\). The effective squared distance, divided by the shell height radius squared, is
\[
 Z=\frac{xg+(1-x)[\theta G+(1-\theta)e^2]}
         {x+(1-x)[\theta v+(1-\theta)e]} .
\]
For any fixed height cosine \(0<s<1\), the logarithm of the shell size divided by \(L/\lambda\) is bounded in the limit by
\[
 u\{\log^+(2(1-s)/Z)+2K(s)+H(c)+c\log2\}
          +\theta(1-x)J/3.
\]
Here \(K(s)=(1+A)\log(1+A)-A\log A,\ A=((1-s^2)^{-1/2}-1)/2\). To see the coefficients, (8) counts each matching core level once, each matching multiplier level three times. The core constant is \((\log d)g/3\) and the multiplier constant is \(w(\theta G+(1-\theta)e^2)\). The height radius squared is \((\log d)/3+\log q+O(1)\). Take a height cap of squared sine \(\min(1,Z/(2(1-s)))\), translate and pad as in (9), and use the sphere polynomial at a slightly larger cosine for a strict margin. In the product proof the new factor is \(F\). Its Schur inequality survives restriction to the chosen words and multiplication by the other positive semidefinite factors. On the final sum over pairs the residual semidefinite remainder has nonnegative contribution after Schur multiplication by the squared test kernel. In the dimension bound any product test kernel \(B\) of constant diagonal satisfies \(\sum_{ij} B_{ij}^2\ge(\operatorname{tr}B)^2/\operatorname{rank}B\), and the entrywise product has rank at most the product of the factor ranks. This is the same diagonal-to-squared-norm bound as for the other factors of (9). Let the cosine margin tend to zero. [Core Fourier and height-sphere estimates](Heights%20and%20denominator%20masks.md#the-cubic-root-at-a-shared-level-with-unequal-denominators)

## Verifying the coefficient

Take \(\alpha=0.218,\ t=0.78,\ c=0.008,\ T=0.165\). For a stratum exceeding \(T\) the mask entropy requires \(\theta(1-x)\ge m_0=3T/H(v)\). To lower-bound \(Z\) by \(z\ge0\), complete the square \(e^2-ze\ge-z^2/4\). The resulting lower bound on numerator minus \(z\) times denominator increases with \(\theta(1-x)\), since \(G-zv+z^2/4\ge G-v^2\ge0\). Consequently, with \(A=xg+m_0G,\ B=x+m_0v,\ C=1-x-m_0\), we have \(Z\ge2A/(B+\sqrt{B^2+CA})\). This bound increases with \(A\) and decreases with \(B,C\).

For \(x\le0.11\) use the increasing small-core bound \(x\log(1+1/\sqrt x)\); for \(x\ge0.29\) use \((1-x)\log2/3\). On intermediate rectangles the verifier first tests the mask entropy. Otherwise it uses the box's entropy upper bound to lower-bound \(m_0\), the displayed root bound for \(Z\), \(u\le x+o(1)\), and \(\theta\le1\) in the rank cost. It chooses a rational cosine separately for each box. To enclose the activity degree it uses the identity
\[
 \delta(w_0)=\frac{v(1-v)}{1-v+h^2v}
 \left[(b\sqrt p-h\sqrt{(1-\alpha)v})^2+
 (\sqrt{(1-\alpha)(1-v)}-h\sqrt{1-(1-\alpha)v})^2\right].
\]
All square roots and logarithms are bounded outward. The certificate covers 7,880 rectangles and both endpoint ranges. [Executable certificate](../../code/check_829_colored_slice.py)

## Using the retained levels in the moment count

Work on the shorter multiplier of the [three counting estimates (5)](Heights%20and%20denominator%20masks.md#three-estimates-for-the-moment-of-the-shorter-multipliers). One can choose a largest stratum after the additional restrictions used here, since their logarithmic cost is \(o(L/\lambda)\). On that stratum the *same* parameters \(v,\theta\) give both the four-state spectral bound and
\[
                   \frac{\log q}{\log m}\ \ge\ \theta v+o(1).
\]
This bound applies to every witness chosen in the stratum. Consequently it enters the congruence count with modulus \(q^3j\). In particular its third exponent is bounded above by
\[
 \frac{1-x}{3}
 +\left(\frac{2x}{3}-\frac{(1-x)\theta v}{3}\right)_+(1-u/x)
 +(b-1.44)F ,
\]
where \(F\) bounds the log count divided by \(L/\lambda\). The first two exponents in (5) are unchanged.

Here are the interval enclosures for checking all three inequalities. On a box in \(x,v,\theta\) use \(m_+=(1-x_0)\theta_1\) as an upper bound for retained mass. Two upper bounds for \(F\) are
\[
 \min\{0.165,m_+\sup H(v)/3\},\qquad u\log(1+1/\sqrt{x_0}).
\]
For the constant multiplier kernel use \(G(v)=v^2,J_+=0\). Otherwise use \(G(v)=3tv(\alpha+(1-\alpha)v)\) and the adjusted baseline above for either \((\alpha,t)=(0.218,0.78)\) or \((0.1,0.62)\), bounding its rank cost by \(J_+\). The following gives a sharper box estimate for \(Z\). For a proposed lower bound \(z\), completion of the residual square reduces the test to the nonnegativity of
\[
 x(g-z)+(1-x)\{\theta(G(v)-zv+z^2/4)-z^2/4\}.
\]
Its coefficient of \(\theta\) is nonnegative because \(G(v)\ge v^2\). Set \(\theta=\theta_0\). The expression is affine in \(x\), so both endpoints suffice. At either endpoint use \(G(v_0)-zv_0\) as the lower bound on \(G(v)-zv\) whenever \(z\le G'(v_0)\), by convexity. Otherwise use \(G(v_0)-zv_1\). The verifier proposes \(z\) on a grid of step \(1/1000\), checks the quadratic inequality over the rationals and uses the smaller certified endpoint gap \(Z_-\) for the box. Reducing a certified gap preserves the inequality since the unsimplified residual lower bound decreases with \(z\).
Each such test supplies another upper bound for \(F\), affine in \(u\), with slope \(\log^+(2(1-s)/Z_-)+2K(s)+H(c)+c\log2\) and intercept \(m_+J_+/3\). The height cosine can be chosen independently for each test and box. To exceed a proposed exponent, every one of the three counting expressions must exceed it for the *same* \(u\), even on substituting each of these upper bounds for \(F\). Intersect the resulting strict affine inequalities with \(0\le u\le x_1\). An empty intersection certifies the box. For \(x\le 1/100\) the small-core bound and the first counting expression suffice.

The certificate covers 40,899 boxes and the small-core range. The raw exponent in (5) is at most \(2/3\) at \(b=4\). At \(b=31/5\) the exponent before applying the weight is at most \(2/3+4x/3-1/1000\). Passing from shortened multipliers to all \(n\), as in the [dyadic summation and interpolation proof](Heights%20and%20denominator%20masks.md#three-estimates-for-the-moment-of-the-shorter-multipliers), gives \(\sum_{n\le X}D(n)^{\lfloor4\log\log X\rfloor}\le X^{2/3+o(1)}\). For the weighted moment the saving before summing a dyadic range is bounded below by an absolute positive constant, since the exponent after lifting is at most \(-(1-\alpha)/3-\alpha/1000+o(1)\) for \(0\le\alpha\le1\) in the large-core range. The small-core estimate applies as in the same proof.

More explicitly, let \(0<b<4\) and \(\epsilon>0\). For all integers \(1\le k\le b\log\log X\),
\[
 \sum_{n\le X}D(n)^k
 =\frac{\Gamma(4/3)^2}{2\Gamma(5/3)}X^{2/3}
    +O_{b,\epsilon}\big(X^{4/9+b/18+\epsilon}\big).
\]
Indeed on the set of integers with more than one unordered positive representation, the second moment is \(X^{4/9+o(1)}\) by the cubic-surface bound. Each such representation scales from a primitive one with occupied denominator, so their ordinary count majorizes \(D(n)\). Interpolate the exceptional second moment with the raw endpoint just proved. The endpoint gets weight at most \(b/4+o(1)\), giving exponent \(4/9+b/18+o(1)\). For \(k=1\) the second moment suffices directly. Outside the exceptional set \(D(n)^k\) equals the ordinary count. Counting positive integer pairs in the dilated planar region gives the displayed main term with boundary error \(O(X^{1/3})\). [Heath-Brown's cubic-surface theorem](https://doi.org/10.4064/aa-79-1-17-30)

Finally, for the squared-lcm moments \(\mathcal M_k\) of occupied denominators, cutting at \(n=\exp(\exp(5k/31))\) and summing the dyadic weighted tail gives
\[
 \limsup_{k\to\infty}\frac{\log\log\max(e^e,\mathcal M_k^{1/k})}{k}
 \le \frac{5}{31}.
\]
On the part below the cutoff the pointwise divisor bound gives the same double-logarithmic coefficient. Estimate B would require \(\mathcal M_k^{1/k}\ll(1+k)^B\) uniformly in \(k\). [Moment equivalence and cutoff argument](Denominator%20moments.md#an-all-order-upper-bound-for-the-squared-lcm-moments)
