# Heights and denominator masks

For \(n=dm^3\), \(d\) cube-free, let \(D(n)\) count the divisors \(q\mid m\) for which \(a^3+b^3=dq^3\) has a primitive positive solution. The following bounds hold uniformly in the rank:

\[
\begin{aligned}
\limsup_{n\to\infty}\frac{\log\max(1,D(n))\,\log\log n}{\log n}
  &\le 0.165,\\
\sum_{n\le X} D(n)^k
  &=\frac{\Gamma(4/3)^2}{2\Gamma(5/3)}X^{2/3}
    +O_b(X^{2/3-\delta_b})
    &&(1\le k\le b\log\log X,\ 0<b<4),\\
\limsup_{k\to\infty}
 \frac{\log\log\max(e^e,\mathcal M_k^{1/k})}{k}
  &\le 5/31 .
\end{aligned}
\]

The three displayed bounds use the [product measure on prime roots and divisor masks](A%20product%20measure%20test%20for%20prime%20roots%20and%20divisor%20masks.md). The argument below derives the shell and moment estimates used there and verifies the earlier constants. Here \(\delta_b>0\) and \(\mathcal M_k\) is the sum of reciprocal squared least common multiples of ordered \(k\)-tuples of occupied denominators, weighted by \(d^{-2}\). Estimate B is equivalent to \(\mathcal M_k^{1/k}\ll(1+k)^B\) for some absolute \(B\). [Moment definition and equivalence](Denominator%20moments.md#an-exact-moment-test-for-estimate-b)

## The common-divisor term cancels in a sum of squared distances

Select one positive rational point \(P_i\) per distinct occupied \(q_i\mid m\). In the Mordell–Weil height space use the normalization \(\|P_i\|^2=3\widehat h(P_i)\). Put \(a=\log d/3,\ w=\log m\). Then \(\|P_i\|^2=a+\log q_i+O(1)\), and for distinct points \(\|P_i-P_j\|^2\ge a+\log\gcd(q_i,q_j)-O(1)\). The latter uses the subgroup of points with denominator divisible by each common prime power. The constants are absolute. Rank-zero twists have boundedly many points. [Height and subgroup facts](Denominator%20moments.md#a-cap-bound-using-occupied-prime-power-levels)

Index coordinates by the prime powers \(p^j\mid m,\ j\ge1\), and put \(E_{p,j}=\sqrt{\log p}\), \(B_{i,p,j}=E_{p,j}\mathbf1_{p^j\mid q_i}\). Then
\[
\|B_i-B_j\|^2=\log q_i+\log q_j-2\log\gcd(q_i,q_j).
\]
Adding half this distance to the height distance gives
\[
\|P_i-P_j\|^2+\tfrac12\|B_i-B_j\|^2
   \ge a+\tfrac12(\log q_i+\log q_j)-O(1).                 \tag{1}
\]
The gain comes from first choosing a cap using only the height coordinates. The denominator coordinates then control how many points fit in a wider cap.

Write \(L=\log n,\ \lambda=\log L,\ x=3a/L,\ u=\omega(d)\lambda/L\). Thus \(3w=(1-x)L,\ u\le x+o(1)\). Partition \(0\le\log q_i/w\le1\) into intervals of width \(1/\lceil\lambda\rceil\) if \(w>0\); for \(w=0\) the count is at most one. The number of shells costs \(o(L/\lambda)\) in the logarithm. Work along a sequence with limiting \(x,u\) and shell parameter \(y\). For \(0<x<1\) choose a common squared radius \(R^2=a+yw+o(L)\) above all height norms in the shell, using the upper shell endpoint and the absolute height error. Equations (1) and \(\langle B_i,E\rangle=\|B_i\|^2=\log q_i\) give a minimum squared distance \(R^2-o(L)\) for the combined vectors and
\[
  \|B_i-yE\|^2=w y(1-y)+o(L).
\]

Fix the exponent of \(q_i\) at every prime \(p\le L/\lambda^2\). There are \(O(L/\lambda^3)\) such primes by Chebyshev's estimate, and \(O(L)\) possibilities per prime, so all profiles together cost \(\exp(o(L/\lambda))\). Within one profile discard the constant coordinates of \(B_i-yE\). This preserves distances and can only decrease norms. The number of remaining prime-power coordinates is at most \(w/(\lambda-2\log\lambda)\), even with repeated powers. In particular this dimension cost depends on \(\log m\), with no loss from large exponents of small primes.

Lift the height vectors to radius \(R\) in dimension \(r+1\), \(r=\operatorname{rank}F_d(\mathbb Q)\), by padding with one coordinate. A cap of squared angular sine \(t\in(0,1]\) has mass at least \(t^{r/2}/(\pi r)\) for \(r\ge1\), and is contained in a Euclidean ball of squared radius \(tR^2\). Project its center back to the original height space and translate by that center. Append the surviving coordinates of \((B_i-yE)/\sqrt2\), then pad to a common sphere with squared radius
\[
   U^2=tR^2+\tfrac12w y(1-y)+o(L).
\]
The padding error can be chosen nonnegative wherever needed for the radius bound. Pairwise squared distances are at least \(R^2-o(L)\). With \(r\le2\omega(d)+2\), the final dimension is at most \((2u+(1-x)/3+o(1))L/\lambda\). [Cap mass and rank bound](Denominator%20moments.md#a-cap-bound-using-occupied-prime-power-levels)

Put
\[
 z=\frac{x+(1-x)y^2}{x+(1-x)y},\qquad
 t=\min\{1,(z+s/(1-s))/2\},\qquad 0<s<1 .
\]
Since \(w y(1-y)/R^2=1-z+o(1)\), the pairwise cosine is at most \(s+o(1)\). In dimension \(j\) the Kabatiansky–Levenshtein bound at cosine \(s\) is \(\log A(j,\arccos s)\le j(K(s)+o(1))\), where
\[
 A_s=\frac{1-\sqrt{1-s^2}}{2\sqrt{1-s^2}},\qquad
 K(s)=(1+A_s)\log(1+A_s)-A_s\log A_s .
\]
Apply it at any fixed cosine slightly above \(s\) and then use continuity. Bounded dimensions have a bounded cap count, or one can embed in a larger sphere. Cap averaging thus bounds the shell's logarithmic coefficient by \(u\log(1/t)+(2u+(1-x)/3)K(s)\). Letting \(s\downarrow0\) recovers \(u\log(2/z)\). [Cohn and Zhao, equation (2.6)](https://arxiv.org/pdf/1212.5966#page=5)

## An envelope for each twist and denominator shell

Let \(H(y)=-y\log y-(1-y)\log(1-y)\), with \(0\log0=0\), and write \(\log^+ v=\max(0,\log v)\). Taking \(s=1/5\) and using the entropy bound for divisors in the same shell gives the upper coefficient
\[
 F(x,y,u)=\min\left\{\frac{1-x}{3}H(y),\
    u\log(2/z),\
    u\log^+\frac{2}{z+1/4}+
         (2u+(1-x)/3)\,0.05754\right\}.                    \tag{2}
\]
Here \(0.05754>K(1/5)\). The divisor bound follows by counting large-prime levels up to the shell size for \(q\) or \(m/q\), after fixing small-prime exponents as above. For \(y\ge1/2\), \(z(x,y)\ge z(x,1-y)\) because \(y(1-y)\) is symmetric and \(x+(1-x)y\) increases. The upper bound can thus be evaluated at \(\min(y,1-y)\). At \(x\to0\) the previous small-core packing bound gives coefficient zero, and at \(x\to1\) the divisor bound does the same. For every \(n\) one may use its largest shell, since the shell factor has negligible logarithm. [Entropy and endpoint bounds](Denominator%20moments.md#a-cap-bound-using-occupied-prime-power-levels)

## The cubic root at a shared level with unequal denominators

There is extra local information at every common level. Write the chosen primitive pair as \((A_i,B_i)\) at \(dq_i^3\). For \(p\mid dq_i\) let \(\ell_{ip}=A_i/B_i\bmod p\). This is one of at most three cube roots of \(-1\). At each prime label these roots consistently by elements of \(\mathbb F_3\). Put \(e_{ip}=v_p(d)+3v_p(q_i)\). For distinct occupied denominators,
\[
 \|P_i-P_j\|^2 \ \ge\
    \sum_{\substack{p:\,\min(e_{ip},e_{jp})>0\\\ell_{ip}=\ell_{jp}}}
                \min(e_{ip},e_{jp})\log p -O(1).                    \tag{8}
\]
The error is absolute even when \(d,m\) vary. In particular the multiplier contribution counts the shallower of two possibly unequal depths at a matching root.

To prove (8), work on the fixed Fermat cubic with coordinates \([A_i:B_i:q_i\sqrt[3]d]\) and fixed Mordell model \(Y^2=X^3-432\). With \(s_i=A_i+B_i\), its affine coordinates are \(X_i=12q_i\sqrt[3]d/s_i,\ Y_i=36(A_i-B_i)/s_i\). Two distinct denominators cannot have equal \(X\): the normalized sum determines the unordered rational pair. Normalize a valuation above \(p\) by \(v(p)=1\). At the root \(-1\) one has \(v_p(s_i)=e_{ip}-\mathbf1_{p=3}\) by factorization and primitivity. If both depths \(-v(X_i)/2,-v(X_j)/2\) are positive then the formal subgroup puts the difference in the shallower level. This gives \(-3v(X(P_i-P_j))/2\ge\min(e_{ip},e_{jp})-\frac32(v_p(12)+\mathbf1_{p=3})\). If a depth is nonpositive the corresponding bound on \(\frac32\max(0,-v(X(P_i-P_j)))\) is automatic. At a common root different from \(-1\) one has \(p\ge7\), \(v(X_i)=e_{ip}/3\), and \(Y_i,Y_j\) have the same nonzero residue. The slope of the chord for \(P_i-P_j\) has valuation at most \(-\min(e_{ip},e_{jp})/3\), so its square dominates \(X_i+X_j\). This gives the full contribution in (8). Sum only the matched places in the nonnegative projective \(X\)-height and use \(3\widehat h=\frac32 h(X)+O(1)\) on the fixed curve. [Fixed-curve calculation for equal denominators](../../notes/height-root-spherical-code.md#local-roots-give-a-lower-bound-on-the-height-of-a-difference)

**Encoding the four correlations.** Use three unit vectors at angles \(120^\circ\) to encode the three roots, writing \(z_{ip}\) for the vector at a defined label. Thus \(3\mathbf1_{\ell_{ip}=\ell_{jp}}=1+2z_{ip}\cdot z_{jp}\). At primes of \(d\), define \(V_3(i,j)\) to be the mean of these dot products with weights \(v_p(d)\log p/\log d\). In the multiplier form the real vector \(T_i\) with entries \(\sqrt{\log p}\,z_{ip}\) at levels \(p^a\mid q_i\) and a zero two-vector at all other levels of \(m\). Its squared norm is exactly \(\log q_i\). Also let \(V_2(i,j)\) be the weighted mean of products of binary signs recording whether each multiplier level is present, with weights \(\log p/w\). On a shell of relative log weight \(y\), the right side of (8), up to \(o(L)\), is
\[
 R^2-\tfrac14 w +2a V_3(i,j)+\tfrac14 w V_2(i,j)+2T_i\cdot T_j.
\]
Here \(\log\gcd(q_i,q_j)=\tfrac12(\log q_i+\log q_j)-w(1-V_2(i,j))/4\). At a prime dividing both \(d\) and \(m\), its core exponent and its three times common multiplier exponent add exactly as in (8). After fixing small-prime valuations as before, also fix their root labels whenever defined. This costs at most three choices per small prime. The fixed entries of \(T_i\) can be represented by one common coordinate preserving all scalar products, and the fixed signs by one constant weighted bit. Thus for \(v=(1-x)/3\), the multiplier sphere has dimension at most \((2v+o(1))L/\lambda\), the binary word length at most \((v+o(1))L/\lambda\), and the core ternary word length at most \((u+o(1))L/\lambda\). For fixed \(y>0\), normalize \(T_i\) to a unit vector, incurring \(o(L)\) in the displayed inner product after replacing its length by \(\sqrt{yw}\). At \(y=0\) the divisor entropy already gives zero coefficient.

**Product bound.** Set \(b_2=0.002,\ b_3=0.018,\ s_2=0.20\), and use \(s=0.40\) or \(0.45\). Put
\[
 \lambda_2=0.08935<2\sqrt{b_2(1-b_2)},\qquad
 \lambda_3=0.19702<b_3/2+\sqrt{2b_3(1-b_3)},
\]
\[
 Z=1+\frac{2x\lambda_3+(1-x)(2ys_2-(1-\lambda_2)/4)}
                 {x+(1-x)y},\qquad t=\min(1,Z/[2(1-s)]).
\]
When \(Z>0\), intersect the previous height cap of squared sine \(t\) with the shell. Translate and pad its height coordinates to a sphere of squared radius \(tR^2\). Writing \(U\) for the scalar product on that sphere and \(U_2\) for the scalar product on the multiplier-root sphere, (8) gives off the diagonal
\[
 U+\frac{a}{tR^2}V_3+\frac{w}{8tR^2}V_2+\frac{yw}{tR^2}U_2
      \le 1-\frac{1-w/(4R^2)}{2t}+o(1).
\]
Apply a positive-definite polynomial test on these four factors. On a sphere the normalized Gegenbauer recurrence truncated at degree \(\eta l\) in dimension \(l\) has top eigenvalue at least \(2\sqrt{\eta(1+\eta)}/(1+2\eta)-o(1)\), with logarithmic cost \(lK(s)\) for a target eigenvalue \(s\). On the two word spaces truncate the Fourier basis at Hamming weight \(b_j k\) for length \(k\). Multiplication by the weighted binary correlation shifts one bit. On vectors constant on weight shells, the Rayleigh quotient is unchanged by averaging coordinate weights. Its uniform off-diagonal at level \(i\) is \(\sqrt{(i+1)(k-i)}/k\); a trial vector on the last \(\lfloor\sqrt{k}\rfloor\) shells gives the stated binary eigenvalue. The ternary recurrence gives the displayed ternary eigenvalue in the same way. The respective logarithmic costs per coordinate are \(H(b_2)\) and \(H(b_3)+b_3\log2\), by the sizes of the Fourier supports. Bounded dimensions can be padded, with zero added coordinate weights in the word factors. [Weighted Fourier and sphere proof](../../notes/height-root-spherical-code.md#a-linear-programming-bound-on-the-product) · [Cohn and Zhao on spherical linear programming](https://arxiv.org/abs/1212.5966)

Explicitly take a nonnegative top coefficient eigenvector in each truncated multiplication matrix, and let \(g\) be the product of their four zonal functions or real Fourier sums. Multiplication by the left side of the inequality gives at least the weighted sum of the four eigenvalues times the coefficients of \(g\), with nonnegative remaining coefficients. Subtract the right side and multiply by \(g\) again. For a positive eigenvalue margin the result is positive definite, has positive constant coefficient, and is nonpositive off the diagonal on the code. Summing over all pairs bounds the code size by its diagonal value divided by the constant coefficient. Cauchy–Schwarz gives the product of the four stated dimension or support costs, times a constant for the margin. No independence of the four labels is required. The definition of \(t\) makes the eigenvalue sum at least the required threshold. Take the height-sphere target slightly larger than \(s\), then pass to the limit to cover equality and the shell error.

Including the height cap mass gives two further upper bounds for the shell coefficient:
\[
 u\{\log(1/t)+2K(s)+H(b_3)+b_3\log2\}
                +v\{H(b_2)+2K(s_2)\}.                            \tag{9}
\]
Henceforth \(F\) is the minimum of (2) and the applicable bounds (9). For the verified parameters \(0\le s_2-\lambda_3<(1-\lambda_2)/8\); direct differentiation shows \(Z\) is increasing in both \(x\) and \(y\) over the unit square away from its zero denominator. Thus reflecting a shell to \(y\le1/2\) again gives an upper bound.

**Local arithmetic check.** On \(d=65\) use multiples \(-22\) through \(22\) of \((1,4)\); on \(d=1729\) use coefficients \([-6,6]^2\) on \((1,12),(9,10)\). Keeping the first positive point per denominator gave 8 and 26 witnesses. For each pair and each matching prime through 2000 with positive common depth, direct rational group addition verified \(\max(0,-v_p(X(P_i-P_j)^3))\ge2\min(e_{ip},e_{jp})-3(v_p(12)+\mathbf1_{p=3})\). There were 71 checks at 2 or 3, 232 at other neutral roots and 185 at nonneutral roots. The asymptotic bound uses the proof of (8) for all primes.

### A logarithmic-power criterion from the mean weight of disagreeing roots

For any chosen \(M\) distinct occupied denominators, draw two witnesses independently with replacement. Let \(\overline\Delta\) be the expected sum of \(\min(e_{ip},e_{jp})\log p\) at shared primes whose roots disagree. Write \(f_{p,j}\) for the fraction passing level \(p^j\mid m\), and define
\[
       B_0=\frac{\log(d/m)}3+
                    3\sum_{p^j\mid m,\,j\ge1}(f_{p,j}-1/3)^2\log p .
\]
For any fixed \(C\ge0\), if \(\overline\Delta\le B_0+C\log\log(3n)\) then \(M\ll_C(\log(3n))^{C+1}\). For example a choice of roots common to all witnesses at each prime where they have positive depth gives \(M\ll\log(3n)\) whenever \(d\ge m\). The exponents of the denominators may vary throughout the set.

Indeed the expected weight \(I\) of shared, agreeing levels is \(3a+3\sum f_{p,j}^2\log p-\overline\Delta\). The mean of \(\log(dq_i^3)\) is \(\overline H=3a+3\sum f_{p,j}\log p\). Completing the square gives the exact difference \(I-2\overline H/3=B_0-\overline\Delta\). Apply the determinant inequality for mixed gcd strata to the integer points scaled by \(m/q_i\). Its good-prime term is at least \(\log M-\log\log(3n)-O(1)\). Moving the diagonal term to the other side gives \(\log M\le(C+1)\log\log(3n)+O(1)+O(\log(3n)/(M-1))\) for \(M\ge2\), since \(I,\overline H\le\log n\). If \(M>\log(3n)+1\) the last term is bounded; smaller sets satisfy the assertion directly. [Mixed-gcd determinant inequality (4) and good-prime estimate](../../notes/aggregate-secants.md#critical-branch-concentration-with-unrestricted-rank)

### A larger tolerance for pairwise disagreement

Let \(L=\log(2dm^3)\), let \(N_0=\max(3,r_d+\sum_{p\mid m}v_p(m))\), and denote the disagreement weight for a particular pair by \(\Delta_{ij}\). For every fixed \(C\ge0\), a family in which all pairs satisfy
\[
                \Delta_{ij}\le\frac{\log(d/m)}3+
                                    C\,L/\sqrt{N_0}                 \tag{13}
\]
has at most \(L^{O_C(1)}\) witnesses. When \(m\) is square-free the allowable additive error is at least a constant times \(C\sqrt{L\log L}\) for large \(L\), since \(r_d+\omega(m)\ll L/\log L\). This criterion needs control on individual pairs; the preceding mean criterion has a smaller error allowance and permits larger outliers.

Indeed (8) gives squared height distance at least \(3a+3\log\gcd(q_i,q_j)-\Delta_{ij}-O(1)\). In the notation of (1) take \(Z_i=(P_i,\sqrt{3/2}(B_i-E/3))\). Its squared norm is \(a+\tfrac32\log q_i+w/6+O(1)\), bounded above and below by positive absolute multiples of \(L\) for large \(L\). The mask distances cancel the gcd term exactly and give \(2\langle Z_i,Z_j\rangle\le w/3-a+\Delta_{ij}+O(1)\). Condition (13) thus bounds the *one-sided* scalar products after normalization by \(C'/\sqrt{N_0}\). Here \(N_0=O(L)\).

For completeness, in dimension \(N_0\) use the truncated Gegenbauer multiplication matrix from the sphere proof. Its entry between fixed degrees \(J-1,J\) is asymptotic to \(\sqrt{J/N_0}\) as \(N_0\to\infty\). The trial vector supported equally on those degrees lower bounds its top eigenvalue by that entry. Take \(J>(C'+2)^2\). The margin above the allowed scalar product is then at least \(1/\sqrt{N_0}\) for sufficiently large dimension, and the sphere polynomial bound gives \(O_J(\sqrt{N_0}(N_0+J)^J)\) points. For bounded \(N_0\) use height-lattice packing in a ball of squared radius \(O(L)\) with absolute minimum spacing on positive-rank cube-free twists; rank zero is bounded as well. This avoids any spherical assertion at a cosine exceeding one.

Consequently a sequence violating every logarithmic power must, for each fixed \(C\) and \(k\), eventually contain \(k\) rationally independent witnesses **all** of whose pairs violate (13), along a subsequence with \(\log D(n)/\log L\to\infty\). Choose any one orientation per witness. On any remaining subset the graph of violating pairs has independence number at most \(L^{O_C(1)}\). It has a vertex of degree at least the subset size divided by this bound minus one, by the greedy independent-set bound using maximum degree. Retain its neighbors, discarding vectors in the rational span of all vertices already chosen, including this one. A span of dimension at most \(k\) contains \(O_k((1+\sqrt L)^k)\) points in the height ball by the same spacing bound. A fixed number of these steps preserves a superpolynomial remainder. The assertion concerns witnesses at one multiplier; a uniform exclusion of these configurations is unknown.

### Mean agreement with a square-root error and arbitrary prime powers

Let \(n=dm^3\), \(L=\log(3n)\), and choose one oriented primitive pair for each of \(M\) different occupied denominators. Write \(H_i=\log(dq_i^3)/3\), \(H_*=\frac1M\sum_i H_i\), and \(\bar P=\frac1M\sum_i P_i\) in the real canonical height space normalized above. At a level \(j\le v_p(n)\) let \(f_{p,j,t}\) be the fraction of witnesses with \(v_p(dq_i^3)\ge j\) and root \(t\) modulo \(p\). Put
\[
                         I=\sum_{p,j,t} f_{p,j,t}^2\log p .
\]
This is the mean shared weight with the same root, using independent draws with replacement. For each fixed \(C\ge0\), the following is a sufficient condition for \(M\ll_C L^{O_C(1)}\):
\[
              2H_* - I
                 \le C\left(\log(2L)+H_*\sqrt{\frac{\log(2L)}{L}}\right).
                                                                    \tag{14}
\]
It applies to arbitrary prime powers in \(m\), without a hypothesis on each pair. For \(H_*\asymp L\) it tolerates a mean deficit of order \(\sqrt{L\log L}\). In the notation of the earlier mean test the left side is precisely \(\overline\Delta-B_0\). It can also be decreased by \(2\|\bar P\|^2\) in (14), for any one simultaneous choice of orientations of the points. This term equals \(6\widehat h(\sum_iP_i)/M^2\) in the normalization used here.

More precisely set \(h=\omega(n)\), \(e_p=v_p(n)\), \(\Omega(n)=\sum_p e_p\), and let \(\tau(n)\) be the divisor count. For \(\theta=0\) or \(2\) take
\[
 D=3+\mathbf1_{\theta=2}r_d+
       \min\!\left(\Omega(n),\,h^{4/3}+\log\tau(n),\,
                            L/\log(2L)\right).
\]
The conclusion holds if \(2H_*-I-\theta\|\bar P\|^2\le C(\log(2L)+H_*/\sqrt D)\). This implies (14) and its height version since \(r_d\ll1+\omega(d)\ll L/\log(2L)\) by the twist descent bound used above. The \(\theta=0\) proof uses only integer determinants.

**Keeping the average in few coordinates.** Initially give word \(i\) features \(\sqrt{\log p}\,\mathbf1_{i\text{ passes }(p,j,t)}\), forming a vector \(F_i\) with squared norm \(3H_i\). Its mean has square \(I\). We construct projected features \(G_i\) in \(O(D)\) coordinates for which
\[
 \langle G_i,G_l\rangle\le\langle F_i,F_l\rangle,\qquad
 \tfrac94H_i\le\|G_i\|^2\le3H_i,\qquad
             0\le I-\|\bar G\|^2\ll H_*/\sqrt D .                 \tag{15}
\]
For fixed \(p,t\) each word has an initial segment of ones in depth, possibly empty. Project orthogonally onto the constant vector in each chosen interval of depths. Within an interval the two initial segments of lengths \(a,b\) have exact dot product \(\min(a,b)\), whereas their projected product is \(ab/s\) for an interval of length \(s\), before the weight \(\log p\). Include boundaries at \(1,2,4,8,\ldots\), starting an interval at each power of two. Only one interval per active prime can contribute to a row's lost squared norm. Its loss \(a(1-a/s)\le s/4\) is at most one quarter of the final active depth, since the interval length is at most its starting depth. Refining the intervals preserves this bound.

Also cut whenever the bin of \(\sqrt{f_{p,j,t}}\) changes, using \(K=\lceil D^{1/4}\rceil\) equal intervals in \([0,1]\). The frequencies decrease with depth, so the two partitions together use \(O(K+\log(1+e_p))\) intervals per root. If the lower bin endpoint is \(u\), then \((f-u^2)^2\le4f/K^2\). The squared projection loss of the mean is at most the sum of these errors times \(\log p\), since the interval mean minimizes squared error. Summing gives at most \(12H_*/K^2\). For the first branch of the minimum defining \(D\) simply keep the original features. For the second, \(hK+\log\tau(n)=O(D)\). For the third, keep exact levels at primes \(p>\sqrt L\), at most \(2\log(n)/\log L\) levels for large \(L\), and use the two partitions at smaller primes. These cost \(O(\sqrt L(K+\log(2L)))=O(D)\) since \(D=O(L)\) and \(D\ge L/\log(2L)\) on that branch. This proves (15).

**Turning a mean bound into a pairwise bound.** Set \(X_i=(\sqrt\theta\,P_i,G_i)\), omitting the height coordinates when \(\theta=0\), and \(\mu=\mathbb E X_i\). The uncentered pair bound is \(\langle X_i,X_l\rangle\le H_i+H_l+O(1)\) for distinct denominators. At \(\theta=0\) the agreeing prime powers divide three times the nonzero determinant \(A_iB_l-A_lB_i\), whose magnitude is at most \(\exp(H_i+H_l)\). At \(\theta=2\) use (8), polarization and (15). In particular, in either case
\[
      \|X_i-X_l\|^2\ge (H_i+H_l)/4-O(1),\qquad
      \|X_i\|^2\le5H_i+O(1).
\]
There is an extra saving of at least \(\log p\) in the pair bound if \(p\nmid 6n\) and the two rational points on \(F_d\) have the same reduction there. For determinants this supplies a new divisor \(p\). For height distance the difference reduces to the origin on the good fixed cubic at every place above \(p\) in \(\mathbb Q(\sqrt[3]d)\). This field is unramified there, so the nonzero formal parameter has valuation at least one and its \(X\)-coordinate has valuation at most \(-2\). This contributes \(3\log p\) in the proof of (8), separate from every recorded prime. [Formal parameter and kernel of reduction, Silverman, Chapters IV and VII](https://www.math.ens.psl.eu/~obenoist/refs/Silverman.pdf#page=133)

The score \(b_i=H_i-\langle X_i,\mu\rangle\) has mean \(H_*-\|\mu\|^2\) and \(|b_i|\ll L\). A fraction \(\gg1/L\) has \(b_i\le\mathbb E b_i+1\): otherwise the negative deviations could not balance the positive ones. Among those words retain the largest reduction class at one \(p\nmid6n\) between \(L^A\) and \(2L^A\), where \(A\ge2\) is a sufficiently large constant depending on \(C\). Such a prime exists for large \(L\) by the prime number theorem, since \(\log n\le L\). There are \(O(p^2)\) possible reductions even by counting the whole projective plane. The remaining fraction is at least \(L^{-O_C(1)}\). In this subset the centered pair products satisfy
\[
     \langle X_i-\mu,X_l-\mu\rangle
       \le 2H_*-\|\mu\|^2+O(1)-\log p
       \ll_C H_*/\sqrt D.
\]
Here the mean and the center still refer to the original set. This order of selection retains the original mean hypothesis.

If \(H_*\ll_C\log(2L)\), at least half the distinct \(q_i\) are at most \(\exp(2H_*)\), giving the result directly. Bounded \(D\) also suffices, since \(h\ll D\) and \(\tau(m)\le(1+O(L))^h\). Otherwise take both lower thresholds sufficiently large in terms of \(C\). Then (15) and the hypothesis give \(\|\mu\|^2\ge H_*\). At most one row can have \(\|X_i-\mu\|\le\sqrt{H_*}/20\). Any two such rows have \(H_i,H_l\ge (19/20)^2H_*/5-O(1)\), contradicting their displayed separation and the triangle inequality. After discarding one row, normalize the centered vectors. Their one-sided pairwise scalar products are \(O_C(1/\sqrt D)\) in dimension \(O(D)\). Padding if necessary, the fixed-degree Gegenbauer argument following (13) gives \(D^{O_C(1)}\) points. Restoring the polynomially small fraction proves the assertion.

Consequently on any sequence with \(\log M/\log L\to\infty\), the ratio of \(2H_*-I-\theta\|\bar P\|^2\) to \(\log(2L)+H_*/\sqrt D\) must tend to \(+\infty\), even when the orientations are optimized separately in each fiber. It remains open whether genuine sets with such dispersed roots and heights can have superpolynomial size.

**A bound from the core word before the denominators are known.** Fix the root at every prime of \(d\), and let \(c\) be the total core log weight \(v_p(d)\log p\) assigned the neutral root \(-1\). Put \(a=\log d/3\), \(w=\log m\), and \(\xi=c/\log d\) for \(d>1\). Uniformly in this word, the number of distinct occupied denominators admitting it is \(L^{O_C(1)}\) whenever
\[
    m\ \le\ d^{(1+\sqrt{1+2(1-3\xi)^2})/6}
           \exp\!\big(C\sqrt{\log(3d)\log\log(9d)}\big).             \tag{16}
\]
Thus all words have the base exponent \(1/3\) or better; for a word with no neutral core weight the exponent is \((1+\sqrt3)/6\). If the permitted oriented core words number at most \(L^b\) and (16) holds on each word, summing proves Estimate B on the entire family with exponent depending only on \(C,b\).

Here is a version allowing local restrictions on multiplier roots. For each \(p\mid m\), let \(\mathcal A_p\) be any nonempty list containing the roots possible at active multiplier levels for this core word. The list can consist of just the fixed label at \(p\mid d\), and just the neutral root at a nonsplit prime. Give the neutral label coefficient \(\beta_t=2\) and the two other labels coefficient \(-1\). With \(w_p=v_p(m)\log p\), set
\[
 W=\sum_p w_p|\mathcal A_p|,\quad B=\sum_p w_p\sum_{t\in\mathcal A_p}\beta_t,
 \quad V=\sum_p w_p\sum_{t\in\mathcal A_p}\beta_t^2.
\]
For \(m>1\) the deficit satisfies the uniform estimate
\[
               2H_*-I\le -a+W/3-3(a-c-B/3)^2/V+O(1).               \tag{17}
\]
To prove it, let \(u_{p,j,t}\) be the frequency of label \(t\) with \(p^j\mid q_i\), for \(1\le j\le v_p(m)\). The neutral weight of the full word of a pair \((A_i,B_i)\) is \(\log(A_i+B_i)+\mathbf1_{3\mid dq_i^3}\log3=H_i+O(1)\), by the factorization of a sum of cubes. Consequently \(\sum_{p,j,t}\beta_t u_{p,j,t}\log p=a-c+O(1)\): subtract the mean of \(\log q_i\) from three times its mean neutral multiplier weight. The core contributes exactly \(3a\) to \(I\), and each multiplier level contributes \(3\sum_t u_{p,j,t}^2\log p\). Complete the squares about \(u=1/3\) to obtain \(2H_*-I=-a+W/3-3\sum_{p,j,t}(u_{p,j,t}-1/3)^2\log p\). Weighted Cauchy–Schwarz with coefficients \(\beta_t\) proves (17). The bounded error inside the squared numerator costs \(O(1)\) after division, since \(|a-c-B/3|\ll V+1\) by the neutral identity and \(V\ge\log 2\).

Allowing all three formal labels everywhere gives \(W=3w,B=0,V=6w\), hence \(2H_*-I\le w-a-(a-c)^2/(2w)+O(1)\). The positive zero of the right side without the constant is \(w_0=(a+\sqrt{a^2+2(a-c)^2})/2\). For \(w\le w_0\) the bound is \(O(1)\); above \(w_0\) its derivative is at most two because \((a-c)^2/(2w_0^2)=1-a/w_0\le1\). Under (16), \(L\asymp\log(3d)\) and \(H_*\ge a\). Apply (14), treating bounded \(d\) and \(m=1\) directly. This also explains why the multiplier restriction depends on the actual neutral weight of the core.

**An input-only range.** Take a unitary divisor \(b\mid d\), so \(\gcd(b,d/b)=1\). Let \(m_1\) contain the full factors of \(m\) at primes dividing \(b\) or not congruent to \(1\bmod3\). If \(b\) contains at most \(K\log(2L)\) distinct primes congruent to \(1\bmod3\), then the following implication has constants depending only on \(C,K\):
\[
   \log\frac{d\,m^3}{b^2m_1^2}
     \le C\!\left(\log(2L)+\log(2d)\sqrt{\log(2L)/L}\right)
         \quad\Longrightarrow\quad D_d(m)\ll_{C,K} L^{O_{C,K}(1)}.       \tag{18}
\]
This can be checked from the two input factorizations. Partition by the core letters on \(b\), at polynomial cost. In each cell the core contributes at least \(\log b+\log(d/b)/3\) to \(I\), since the squared frequencies of at most three letters sum to at least \(1/3\) at every remaining prime. A multiplier level with \(k\) allowed active roots and frequencies \(u_t\) contributes
\(2\sum_t u_t-3\sum_tu_t^2\le k/3\) times its log weight to the deficit. There is just one allowed active root on \(m_1\), and at most three elsewhere. Thus \(2H_*-I\le\frac13\log(dm^3/(b^2m_1^2))\) in each cell, and \(H_*\ge\log d/3\). Apply (14) and sum. For example a single full prime-power factor \(b\ge d^{3/4}\) gives the uniform bound for all \(m\le d^{1/6}\exp(C\sqrt{\log(3d)\log\log(9d)})\), regardless of overlap or of how many primes divide the rest of \(d\). The condition puts no rank bound on these twists beyond the general descent bound.

**A dominant prime in an occupied denominator.** Put \(\rho=2/(3+\sqrt3)=1-1/\sqrt3\). At every \(n=dm^3\), for each fixed \(C\ge0\), at most \(L^{O_C(1)}\) occupied \(q\mid m\) have a prime power \(b=p^{v_p(dq^3)}\) with
\[
                     \log b\ge \rho\log n-C\sqrt{L\log(2L)}.        \tag{19}
\]
In particular, if a full prime-power factor of \(d\) is at least \(d^{3/4}\), the bound for the **whole** fiber holds throughout the larger range
\[
         m\le d^{(1+3\sqrt3)/24}
                   \exp\!\big(C\sqrt{\log(3d)\log\log(9d)}\big).
\]
The exponent is \(0.25817\ldots\). The first assertion treats a large prime carried entirely by a divisor of the multiplier as well.

For the proof, partition the selected witnesses by \(p,v_p(dq^3)\) and their root there, choosing one qualifying prime per witness. This costs \(O(1+\Omega(n))\) classes. On one class the common levels of \(b\) all contribute to \(I\), with neutral weight \(c_b=0\) or \(\log b\). Put \(a'=\log b/3\), \(w'=\log(n/b)/3\). On the remaining prime-power levels give each original level weight \(\log p'/3\) at its prime \(p'\), using \(u_t\) for the root frequencies at that level. Their total available weight is \(w'\); this even allows unused levels. The mean total occupied weight is \(H_*-a'\), and the same neutral-sum identity gives \(\sum \beta_t u_t\,\log p'/3=a'-c_b+O(1)\). Completing squares over the three labels and applying Cauchy–Schwarz gives
\[
                2H_*-I\le w'-a'-(a'-c_b)^2/(2w')+O(1).
\]
This is the calculation of (17) with fixed common levels instead of a complete core word. For \(n/b=1\) all prime levels are fixed and there is at most one denominator. Otherwise \(w'\ge\log(2)/3\), and the neutral identity bounds \(|a'-c_b|\le2w'+O(1)\), making the error absolute. Now \(|a'-c_b|\ge a'\). The increasing function \(w'-a'-(a')^2/(2w')\) vanishes at \(w'=(1+\sqrt3)a'/2\) and has derivative at most two above that point. The excess over that threshold is \(\log n/3-(3+\sqrt3)\log b/6=O_C(\sqrt{L\log(2L)})\) from above by (19). As \(H_*\ge a'\gg L\) for large \(L\), (14) supplies the bound on each class. In the displayed whole-fiber range every \(q\) has a \(b\) at least as large as the specified factor of \(d\), and the exponent is the solution of \(\rho(1+3\gamma)=3/4\).

**Large denominators on a prescribed set of primes.** For any set \(S\) of \(t\ge1\) multiplier primes write \(q_S=\prod_{p\in S}p^{v_p(q)}\). Uniformly in \(d,m,S\), for each fixed \(\epsilon>0\) the number of occupied \(q\mid m\) satisfying
\[
       3\log q_S\ \ge\ a+2\log q+\epsilon(a+\log q)                 \tag{20}
\]
is \(O_\epsilon(C_\epsilon^t L\log(2L))\). In particular, when \(\omega(m)\le K\log(2L)\), the portion \(q\ge d^{1/3+\eta}\) satisfies Estimate B for every fixed \(\eta>0\), with constants depending only on \(K,\eta\). The rank and the number of prime divisors of \(d\) can grow independently of \(t\).

Discard the bounded number of denominators with \(H_i=a+\log q_i<1\). Partition the remaining heights into dyadic shells \(H\le H_i<2H\). For \(p\in S\) record \(\lfloor t v_p(q_i)\log p/(\delta H)\rfloor\), where \(0<\delta<\min(1,\epsilon/6)\) is fixed. The sum of the recorded integers is at most \(2t/\delta\). Stars and bars therefore gives at most \(\binom{t+\lfloor2t/\delta\rfloor}{t}\le C_\delta^t\) records, regardless of the prime exponents. Also record the root or absence at each such prime, costing at most \(4^t\) choices (one can use the absence symbol whenever the multiplier level is inactive). In a cell set \(g_p\) to the minimum \(p\)-adic denominator depth among the witnesses there. For each member, \(\sum_{p\in S}g_p\log p\ge\log q_S-\delta H\). All these minimum levels have a common root. The unconditional core contribution to \(I\) is at least \(a\), so (20) gives \(I\ge a+3\sum g_p\log p\ge 2H_i\) for each member. The exact critical mean estimate preceding (13) gives \(O(L)\) witnesses per cell. There are \(O(\log(2L))\) shells. For \(S\) the full multiplier support, (20) becomes \(\log q-a\ge\epsilon(a+\log q)\), which follows for \(q\ge d^{1/3+\eta}\) with a fixed positive \(\epsilon=\epsilon(\eta)\). The proof also works for a prescribed subset on which most of a denominator's log weight occurs.

## Counting agreements on the four-state alphabet

Every multiplier level has four states, absence or one of three active roots. Directly testing these states improves the pointwise coefficient to \(0.169\). The diagonal level and the transition down one degree in the following recurrence both use the fact that a tested phase vanishes at an absent prime. Constant-weight words with several nonzero letters are the nonbinary Johnson space. Here only a restricted family of kernels is needed. [Nonbinary Johnson schemes](https://arxiv.org/abs/2403.05169)

First take a block of \(k\) equally weighted levels, with exactly \(a\) active in each word. Put \(v=a/k\), write \(b_h(i)\) for the activity indicator of word \(i\) at position \(h\), and let \(\ell_h(i)\) be its ternary label when active. The entry \(C(i,i')\) is three times the number of active agreements divided by \(k\). It is a positive semidefinite Gram matrix. For \(\nu\in\mathbb F_3^k\) put
\[
 g_\nu(i)=\prod_{h\in\operatorname{supp}\nu}
       b_h(i)\exp(2\pi\mathrm i\,\nu_h\ell_h(i)/3),\qquad
 Q_j=\sum_{|\operatorname{supp}\nu|=j} g_\nu g_\nu^* .
\]
Assign any placeholder label at an absent site. The \(Q_j\) are real positive semidefinite, with constant diagonal \(2^j\binom aj\). Write \(\circ\) for entrywise multiplication and \(\succeq\) for positive semidefinite order. For \(0\le j<\min(a,k)\),
\[
 C\circ Q_j\succeq
 \frac{j+1}{k}Q_{j+1}
 +\frac{2j+(a-j)^2/(k-j)}{k}Q_j
 +\frac{2(a-j+1)^2}{k(k-j+1)}Q_{j-1},                         \tag{10}
\]
where \(Q_{-1}=0\). Indeed let \(l\) and \(m_0\) denote the number of common active positions and of matching active labels for an entry. Its \(Q_j\) is the coefficient of \(z^j\) in \((1+2z)^{m_0}(1-z)^{l-m_0}\). Logarithmically differentiating this polynomial gives
\[
 3m_0 Q_j=(j+1)Q_{j+1}+(l+j)Q_j+2(l-j+1)Q_{j-1}.
\]
For a fixed support \(J\) of size \(j\), both words are active on \(J\) whenever their feature entry is nonzero. On words active there, the indicator vectors outside \(J\) have coordinate sum \(a-j\). Subtract their common projection onto the all-ones vector. Their remaining Gram matrix is positive semidefinite, so the matrix with entries \((l-j)Q_j\) dominates \((a-j)^2Q_j/(k-j)\), by applying this projection to each \(g_\nu g_\nu^*\) and summing. The same argument at \(j-1\) proves (10). The integer coefficient identity was checked at all feasible \(l,m_0\) and \(0\le j\le a\), \(1\le a\le k\), \(2\le k\le12\), totaling 7,235 cases.

Truncate (10) at \(J=\lfloor\beta k\rfloor\), \(0<\beta<v\). The coefficient matrix is tridiagonal with positive off-diagonals and is diagonally similar to a symmetric matrix. A unit trial vector constant on its last \(\lfloor\sqrt{k}\rfloor\) indices in the symmetric basis gives a lower bound for its largest eigenvalue of
\[
       \Lambda(\beta,v)-o(1),\qquad
       \Lambda(\beta,v)=
         \left((v-\beta)/\sqrt{1-\beta}+\sqrt{2\beta}\right)^2 .    \tag{11}
\]
The diagonal tends to \(2\beta+(v-\beta)^2/(1-\beta)\) and the upper off-diagonal tends to \((v-\beta)\sqrt{2\beta/(1-\beta)}\). A nonnegative Perron eigenvector gives a matrix \(F=\sum_{j\le J}c_jQ_j\) with \(C\circ F\succeq(\Lambda-o(1))F\), since the omitted boundary term in (10) is positive semidefinite. The rank of \(F\) is at most \(\sum_{j\le J}2^j\binom kj\); its diagonal is constant and positive. For \(\beta=0\) one can use \(F=1\) (the all-ones matrix) with \(C\succeq v^2 F\). To see this last inequality, project each active three-dimensional coordinate vector \(\sqrt3\,b_h e_{\ell_h}\) onto \((1,1,1)/\sqrt3\), then project the resulting \(k\) activity indicators onto their constant direction.

**Unequal prime weights.** Use \(\beta=0.045\). For \(v\ge\beta\), tangency to the square in (11) at \(0.70\) gives
\[
              \Lambda(\beta,v)\ge A v-D,\qquad
              A=1.4322,\quad D=0.134449 .
\]
Here \(1/\sqrt{1-\beta}>1.023\) and \(\sqrt{2\beta}=0.30\). When \(Av-D\le0\) the all-ones test suffices, and whenever \(Av-D>0\) the active fraction exceeds \(\beta\) by a fixed margin. Thus (11) is uniform on the blocks where it is used. The per-coordinate log rank cost is at most \(H(\beta)+\beta\log2\).

Freeze the small primes as before. Group the remaining levels by \(\log p\) in multiplicative intervals of ratio \(1+\eta\), for fixed \(\eta>0\). There are \(O_\eta(\log L)\) intervals. Stratify by the number of active positions in each interval at cost \(\exp(O_\eta((\log L)^2))\). Freeze all words in blocks of fewer than \(\sqrt{\log L}\) positions, also at cost \(\exp(o(L/\lambda))\). In the other blocks use (10) with the smallest level weight in the bin. Actual agreement weights are at least these rounded weights, and the error in summing the affine lower estimates is \(O(\eta w)\) because the total weight discrepancy is at most \(\eta w\). Frozen positions give the exact constant \(3b_h\ge A b_h-D\). Multiplying the block kernels entrywise preserves all positive semidefinite comparisons, with the eigenvalue contributions added after weighting by the block totals. Send \(\eta\) to zero after the limsup. This yields the effective multiplier contribution \(w(Ay-D)\) in the squared-distance inequality. Alternatively the degree-zero test in all blocks gives \(wy^2\) by Jensen with the true weights (also obtained directly by weighted projection).

For clarity, arbitrary positive semidefinite remainders in (10) suffice in the product calculation. Let \(F_*\) be the entrywise product of all test matrices including the sphere and the core. Its rank is at most the product of their ranks. If the weighted sum of target eigenvalues exceeds the off-diagonal threshold by \(\epsilon>0\), Schur multiplication by \(F_*\) gives a matrix with nonpositive off-diagonal entries which dominates \(\epsilon F_*\circ F_*\). Summing entries and applying \(\sum_{i,j}(F_*)_{ij}^2\ge(\operatorname{tr} F_*)^2/\operatorname{rank}F_*\) bounds the number of words by \(O_\epsilon(\operatorname{rank}F_*)\), because \(F_*\) has constant diagonal and the normalized diagonal correlations are bounded on each interior shell. Take a slightly larger sphere eigenvalue before passing to the limit as in (9).

Take the core ternary radius \(c=0.012\), giving eigenvalue at least \(\lambda_c=0.15998\) asymptotically, and take \(s\in\{0.35,0.40,0.45\}\) for the height sphere. For each pair \((G(v),J_0)\) equal to \((Av-D,H(\beta)+\beta\log 2)\) or \((v^2,0)\), set
\[
 Z_G=\frac{x(1+2\lambda_c)+(1-x)G(y)}{x+(1-x)y},\qquad
 t_G=\min(1,Z_G/[2(1-s)]).
\]
For \(Z_G>0\) we may take the minimum defining \(F\) also over
\[
       u\{\log(1/t_G)+2K(s)+H(c)+c\log2\}+\frac{1-x}{3}J_0.       \tag{12}
\]
Indeed (8) gives the effective distance \(a(1+2\lambda_c)+wG(y)\) after the comparisons. The cap and height-sphere contributions are exactly those in (9). For affine \(G\), the inequalities \(0\le A-(1+2\lambda_c)\le D\) make \(Z_G\) increasing in \(x,y\). For \(G(y)=y^2\) the interval verifier uses a lower bound valid for both \(y\) and \(1-y\).

## Most of a large family can use a multiplier determined by few points

For any nonempty finite set \(\mathcal D\) of divisors of \(m\), and integer \(t\ge1\), some \(t\) members, with repetitions allowed, have lcm \(l\) satisfying
\[
 \frac{1}{|\mathcal D|}\sum_{q\in\mathcal D}\log\frac{q}{(q,l)}
       \le\frac{\log m}{t+1}.                                  \tag{3}
\]
Indeed sample the \(t\) members independently and uniformly. A level with occurrence probability \(f\) contributes \(f(1-f)^t\log p\) to the expected average. The maximum of \(f(1-f)^t\) is at most \(1/(t+1)\). Thus at least half the family has \(q/(q,l)\le\exp(2\log m/(t+1))\) for a suitable tuple.

Take \(X\le dm^3<2X,\ L=\log(2X),\ \lambda=\log L,\ t=\lceil\sqrt{\lambda}\rceil\), and apply (3) to all occupied divisors. The number of divisors of \(m\) of logarithm at most \(2\log m/(t+1)\) is \(\exp(o(L/\lambda))\), uniformly in \(m\): freeze the small-prime exponents as above and choose at most \(O(L/(t\lambda))\) out of \(O(L/\lambda)\) remaining levels. Hence one residual quotient \(a'=q/(q,l)\mid m/l\) accounts for at least \(D(n)\exp(-o(L/\lambda))\) denominators. With \(m'=la'\mid m\) we have
\[
   D_d(m)\le e^{o(L/\lambda)}D_d(m'),\qquad \log a'=o(L).     \tag{4}
\]
In fact \(m'\) is exactly the lcm of at most \(t+1\) occupied denominators: choose one more \(q\) in the common residual class, so \([l,q]=la'\). For each fixed \(d\ge X^\epsilon\), the number of possible \(m'\) of this form is \(X^{o_\epsilon(1)}\). Indeed the height ball containing all positive points with \(q\le (2X)^{1/3}\) has squared radius \(O(L)\), whereas the squared distance between any two is at least \(\log d/3-O(1)\). Euclidean volume comparison and the rank bound give \(\exp(O_\epsilon(L/\lambda))\) points for this \(d\). The \(t+1\) occupied denominators consequently have only \(\exp(O_\epsilon((t+1)L/\lambda))=X^{o_\epsilon(1)}\) possible tuples. This is the use of actual rational points in shortening the multiplier. For an arbitrary set of divisors (3) alone gives no comparable bound on the number of possible tuples as \(m\) varies.

**A version at the logarithmic-power scale.** Put \(s=\omega(m)\), \(V=\sum_{p\mid m}v_p(m)\) and \(H=\log(2dm^3)\). For every \(t\ge1\) and nonempty occupied fiber, there is an lcm \(m'\mid m\) of at most \(t+1\) occupied denominators with
\[
  D_d(m')\ \ge\ \frac{D_d(m)}{2(1+V)^{\lfloor 2s/(t+1)\rfloor}} .       \tag{7}
\]
In \(t+1\) independent samples, at any given prime the last sample has probability at most \(1/(t+1)\) of strictly exceeding all the earlier exponents, since a unique maximum has only one owner. The expected number of primes in its residual quotient is at most \(s/(t+1)\). Fix the first \(t\) samples so that at least half the family has residual quotients supported on at most \(\lfloor2s/(t+1)\rfloor\) primes, by averaging and Markov's inequality. Each such quotient is specified by an ordered list of this length, padded with blanks, using the \(V\) available prime powers. Choose the largest class and adjoin one representative to the lcm. This proves (7), including \(s=0\).

Consequently, for any fixed \(0<\eta<1\), it suffices for Estimate B to bound the counts at lcms of at most \(1+\lceil\eta\omega(m)\rceil\) occupied divisors of each ambient \(m\) by a fixed power of its \(2+H\). The transfer to \(m\) loses at most \(2/\eta\) in the exponent, since \(1+V\le2+H\). More quantitatively, if \(D_d(m)=(2+H)^B\) along a sequence with \(B\to\infty\), one can take \(t=\lceil4s/B\rceil\) and retain at least \((2+H)^{B/2}/2\) occupied denominators. Indeed \(B\le s\) since \(D\le\tau(m)\le(1+V)^s\); in particular \(s\to\infty\) and only \(o(s)\) generators are needed. Here \(s\) counts the primes of the original multiplier. This gives a restriction on hypothetical failures at the scale of Estimate B itself, without a bound for the remaining lcms.

## Three estimates for the moment of the shorter multipliers

Consider \(n'=d(m')^3\) from (4) in a dyadic interval \([Y,2Y)\) with \(d\ge X^\epsilon\), so that \(X^\epsilon\le2Y\le4X\). In this paragraph normalize \(x,y,u,F,L,\lambda\) at \(Y\), taking \(L=\log(2Y)\) and taking the largest occupied shell of \(m'\). In these variables \(x=\log d/L,\ u=\omega(d)\lambda/L\), and put \(v=(1-x)/3,\ w_q=vy\) using the actual, unreflected \(y\). For \(h=1.44,\ c=2.88,\ \sigma=0.665,\ b>c\) the exponent in \(Y\) of the sum of \(D(n')^{b\lambda}\) on the slice is at most
\[
 \min\left\{
 x-u+bF,\quad 2/3-\sigma u+(b-c)F,\quad
 v+(2x/3-w_q)_+(1-u/x)+(b-h)F
 \right\}.                                                  \tag{5}
\]
Here \(z_+=\max(z,0)\). To prove the first branch, sum \(L^{\omega(d)}\) over \(d\le Y^{x+o(1)}\) at cost \(Y^{x+o(1)}\), divide by the weight on the slice, and use the \(Y^{o_\epsilon(1)}\) choices per twist from (4). For the second branch use the primitive-pair sieve with weight \(D^{1+c\lambda}L^{\sigma\omega(d)}\), permitted because \(c<2/\log2,\ \sigma<2/3\). [Weighted divisor estimates and primitive-pair sieve](Denominator%20moments.md#a-primitive-pair-sieve-with-two-weights)

For the third branch choose an occupied \(q\) in the largest shell and put \(g=m'/q\). A positive primitive representation of \(dq^3\) lies in the box of side \(K=Y^{x/3+w_q+o(1)}\). For fixed \(q,g\), the number of possible \(d\) in the slice is at most
\[
            Y^{(2x/3-w_q)_+(1-u/x)+o(1)}.                     \tag{6}
\]
Here and below upper exponents allow an arbitrarily small fixed error. Set \(V=2x/3-w_q\). The congruence \(a^3+b^3\equiv0\bmod q^3 j\) gives at most \(3^{\omega(q^3j)}=Y^{o(1)}\) invertible slopes, and each slope admits \(O(1+K^2/(q^3j))\) primitive positive pairs by the determinant spacing bound. For \(V\le0\) use \(j=1\). For \(V>0\) choose a fixed \(0<\eta<V\). Take the product of the smallest \(\lfloor (V-\eta)\omega(d)/x\rfloor\) primes dividing \(d\). This \(j\mid d\) satisfies \(j\le Y^{V-\eta+o(1)}\) by averaging their logarithms, and \(q^3j\mid dq^3\) even if \((q,j)>1\). Multiply the count by the lower bound for \(L^{(1-\eta')\omega(j)}\) from this choice, with \(0<\eta'<1\), then majorize by the sum over all such square-free \(j\). The \(1\) in the slope bound is absorbed since \(K^2/(q^3j)\gg1\) using an enclosing box of the stated side. The weighted harmonic sum costs at most
\[
 \prod_{p\le 2Y}(1+L^{1-\eta'}/p)=Y^{o_{\eta'}(1)}.
\]
Dividing by the extracted weight and sending \(\eta,\eta'\) to zero proves (6).

Finally retain \(D^{h\lambda}\le\tau(q)^{h\lambda}\tau(g)^{h\lambda}\). The sums of these weights over \(q\le Y^{w_q+o(1)}\) and \(g\le Y^{v-w_q+o(1)}\) cost \(Y^{v+o(1)}\) in total since \(h<1/\log2\). This gives the last branch of (5). Reflection to \(y\le1/2\) increases its upper bound when the actual \(y\) is larger. Partition \(x,y,u\) into intervals of width \(1/\lceil\lambda\rceil\) and pass to a convergent subsequence of the largest contributing slices. The number of slices has negligible logarithm, giving (5) with the limiting parameters. The boundary \(x=1\) uses \(F=0\) and the second branch; \(x\) is bounded below in this shortened range.

The certificate proves, over \(0\le u\le x\le1,\ 0\le y\le1/2\), that \(F\le0.169\), that (5) is at most \(2/3\) for \(b=3.90\), and that (5) is at most \(2/3+4x/3-0.001\) for \(b=5.70\).

To return to \([X,2X)\), a shortened multiplier in \([Y,2Y)\) for \(n'\) has \(O((2X/Y)^{1/3})\) possible lifts \(m\), since \(m'\mid m\). Write \(\alpha=\log Y/\log X\). The raw exponent is thus at most \((1-\alpha)/3+2\alpha/3\le2/3+o(1)\). For the weighted moment multiply by \(d^{-2}m^{-2}=n^{-2/3}d^{-4/3}\); the resulting exponent is at most \(-(1-\alpha)/3-0.001\alpha\le-0.001+o(1)\). Formula (4) and the change of \(\log\log Y\) to \(\log\log X\) cost \(X^{o_\epsilon(1)}\) at either moment order. Where the original \(d<X^\epsilon\), the old small-core cap bound gives \(\log D(n)\le o_{\epsilon\to0}(1)\log X/\log\log X\) in the limsup, and there are at most \(O(X^{1/3+\epsilon})\) pairs. One sufficiently small fixed \(\epsilon\) handles this range in both estimates.

For the raw moment over all \(n\le X\), sum dyadic intervals with \(b=3.90\). On \(X^\epsilon\le n\le X\) changing the dyadic logarithmic order costs \(D^{O_\epsilon(1)}=X^{o(1)}\). On \(n<X^\epsilon\) the uniform divisor bound gives \(\max\log\max(1,D(n))\ll\epsilon\log X/\log\log X\) for fixed \(\epsilon>0\) and sufficiently large \(X\), with an absolute implied constant. Choose \(\epsilon\) small enough that this contributes less than \(X^{2/3}\). Interpolate with Heath-Brown's \(X^{4/9+o(1)}\) second-moment bound on the exceptional integers having multiple positive representations. Outside that set \(D\) equals the ordinary unordered representation count, which is zero or one. This yields the asymptotic at every fixed \(b<3.90\). For the squared-lcm sum cut at \(n=\exp(\exp(k/5.70))\) and sum the weighted dyadic tail as in the earlier proof. This gives \(1/5.70=10/57\). [Interpolation and lcm tail](Denominator%20moments.md#from-the-two-weights-to-growing-moments) · [Heath-Brown, Theorem 1](https://doi.org/10.4064/aa-79-1-17-30)

## Checking the constants

For \(x\le1/100\) the previous cap estimate gives \(F\le x\log(1+1/\sqrt{x})\le\log(11)/100\), which suffices by the first branch of (5). For \(x\ge1/100\) the verifier recursively bisects the \((x,y)\) rectangle. On each box it bounds \(F\) by the minimum of at most eleven affine functions of \(u\). It uses monotonicity of \(z\) in \(x\) and bounds its numerator below and denominator above in \(y\). The effective gap in (9) is increasing in both variables. In (12) the verifier also bounds the numerator below and the denominator above for both reflected shell parameters. Entropy is increasing on the chosen half interval. A failure of (5) requires all resulting strict affine inequalities at the same \(u\); intersecting their intervals checks the entire \(u\)-range. Rational arithmetic is exact, and every logarithm is rounded outward before reuse. The run terminates after certifying 459 boxes and the small-core range. The proof still permits exponential growth on the scale \(\log n/\log\log n\) when both denominator support and rank grow. [Executable certificate](../../code/check_829_joint_cap.py)
