# Positive multiples of two consecutive cubes

Put \(D_T=T^3+(T+1)^3\) and \(P_T=(T,T+1)\) on \(u^3+v^3=D_T\). For positive integers \(T,m\), let \(R_P(T,m)\) count the ordered positive integer pairs whose division by \(m\) is an elliptic multiple of \(P_T\). Write

\[
 M(T,X)=\max_{1\le m\le T^X} R_P(T,m).
\]

There is a function \(c:[0,\infty]\to\mathbb R_{\ge0}\) such that, for **every** joint limit \(T,X\to\infty\) with \(X^{1/3}/T\to\lambda\),

\[
                         M(T,X)/X^{1/3}\longrightarrow c(\lambda).
 \tag{1}
\]

Its two endpoint constants differ. At the lower endpoint,

\[
 c(0)=2(3L_o^2)^{1/3}=1.849535667\ldots,\qquad
 L_o=\frac12\prod_{p>2}
       \left(1+\frac{(1-p^{-2})^{-1/2}-1}{p}\right).
 \tag{2}
\]

At the upper endpoint \(c(\infty)=6(b/2)^{2/3}\in(1.41144,1.41225)\), where \(b\) is the universal constant for a fixed rank-one twist. The formula below also defines the values at every finite positive \(\lambda\). The normalization in (1) counts both orderings. If \(D_T\) has cube-free part at least \(T^\delta\) for a fixed \(\delta>3/4\), and the specialized rational rank is one, then \(R_P(T,m)\) counts every positive representation for all sufficiently large such \(T\). [Fixed rank-one constant and its optimization](rank-one-extremal-constant.md) · [Certified enclosure](rank-one-constant-certificate.md)

## Heights and the real angle

Use the isogeny \(\phi(u,v)=(-uv,u^3)\) to \(E'_D:y^2-Dy=x^3\), and the canonical height normalized by \(2\widehat h=h(x)+O(1)\) on the fixed curve \(E'_1\). Put \(H_T=\widehat h(\phi(P_T))\). For the function field family the map \(z^3=t^3+(t+1)^3\) to \(F_1\) is \((t,z)\mapsto(t/z,(t+1)/z)\), with inverse \(t=x/(y-x),\ z=1/(y-x)\). It has degree one. Equivalently \(-[t(t+1)]^3/D_t^2\) has degree six as a rational function, since the numerator and denominator have no common root. The height comparison on \(E'_1\) gives \(H_T=\log T+O(1)\). In particular \(P_T\) has infinite order for all large \(T\). [Height normalization and specialization calculation](ramified-first-positive-multiplier.md#normalizing-the-generic-and-specialized-heights)

On \(F_1(\mathbb R)\) use the normalized circle coordinate with the infinity flex at zero and differential \(dx/(B y^2)\), where \(B=\mathrm B(1/3,1/3)\). Positivity corresponds to \(I=(1/3,2/3)\). The point with equal coordinates is its midpoint \(1/2\). The first coordinate of the scaled \(P_T\) is \(2^{-1/3}(1-1/(2T)+O(T^{-2}))\). Evaluating the differential at the midpoint gives its angle

\[
                \alpha_T=\tfrac12-\frac{h}{T}+O(T^{-2}),
                \qquad h=2^{-2/3}/B>0 .
 \tag{3}
\]

For \(j\ge1\) let \(v_j=\mathbf1_I(j\alpha_T\bmod1)\) and let \(W_j\) be the reduced denominator of \(jP_T\). Inversion interchanges the two summands. No multiple is a nonidentity torsion point, so \(R_P(T,m)=2\sum_{W_j\mid m}v_j\). [Real period and positive arc](ramified-first-positive-multiplier.md#the-positive-real-arc-and-the-lattice-minimum)

For any \(j\), write \(jP_T=(U/W,V/W)\) in primitive projective coordinates and \(\theta=j\alpha_T\). At a prime dividing \(W\), both numerators are units. The scaled isogeny coordinate cubed is \(-(UV)^3/(D_T^2 W^6)\). Thus its logarithmic height is

\[
 \log\max\bigl(|UV|^3,D_T^2W^6\bigr)-\log\gcd\bigl((UV)^3,D_T^2\bigr).
\]

On the real Fermat curve the product of the two affine coordinates has its only real pole at the origin of the circle, of order two. Applying the fixed-curve height comparison to the last display gives an absolute \(C\) such that

\[
 -C\ \le\ j^2H_T-\log W_j\
 \le C+\tfrac13\log D_T+C\log^+(1/\|\theta\|).
 \tag{4}
\]

Here \(\|\theta\|\) is distance to the nearest integer. For positive points the last term is bounded.

## How much the denominators cost

For each prime-power level \(p^e\) that occurs in some \(W_j\), the indices where it occurs are the multiples of its first index. This follows from the formal subgroup filtration on the integral Weierstrass model. Alternatively write \(D_T=c k^3\) with \(c\) cube-free, use the minimal model on \(c\), and scale the two Fermat coordinates by \(k\). If \(q_j\) is the denominator on \(c\), then \(W_j=q_j/\gcd(q_j,k)\), so \(p^e\mid W_j\) amounts to \(p^{e+v_p(k)}\mid q_j\). Give a level of prime \(p\) the weight \(\log p\), and let \(w_j\) be the sum of the weights first occurring at \(j\). Then \(\log W_j=\sum_{i\mid j}w_i\). For a finite set \(S\) of indices the log of their least common denominator is the sum of \(w_j\) over the divisors of members of \(S\). [Formal subgroup argument](rank-one-extremal-constant.md#denominators-and-the-positive-real-arc)

For a positive index in the sense \(v_j=1\), (4) and nonnegativity of the \(w_i\) give

\[
 w_j\ \ge\ \log W_j-\sum_{p\mid j}\log W_{j/p}
 \ \ge\ H_T j^2\left(1-\sum_{p\mid j}p^{-2}\right)
             -O(\log T+1+\omega(j)).
\]

Since \(\sum_{n\ge2}n^{-2}<1\), there is an absolute \(j_0\) such that \(w_j\gg H_Tj^2\) for all rewarding \(j\ge j_0\) and large \(T\). Set \(Y=(X\log T/H_T)^{1/3}\sim X^{1/3}\). An admissible multiplier has budget \(H_TY^3\). The rewarding indices \(j>CY\), with a fixed \(C\ge1\), consequently contribute at most \(O(Y/C^2)\) unordered pairs.

On the remaining indices the actual costs can be replaced in total by \(H_TJ_2(j)\), where \(J_2(j)=j^2\prod_{p\mid j}(1-p^{-2})\). More precisely, along each limit in (1) and at fixed \(C\),

\[
       \sum_{j\le CY}\left|w_j/H_T-J_2(j)\right|=o_C(Y^3).
 \tag{5}
\]

Put \(e_i=(\log W_i)/H_T-i^2\). Möbius inversion bounds the left side by \(\sum_{i\le CY}\lfloor CY/i\rfloor |e_i|\). If \(Y/T\to0\), every odd \(i\le CY\) stays close to angle \(1/2\). For even \(i\le CY\), the distance to zero is comparable to \(i/T\) by (3). Hence (4) gives \(e_i=O(1)\) for every such \(i\). For \(0<Y/T\to\lambda<\infty\), split the indices by parity. Their angles, as functions of \(i/Y\), approach the affine maps \(i/2-h\lambda(i/Y)\) modulo one, uniformly on the bounded interval. The number within \(\eta\) of zero is \(O_{C,\lambda}(\eta Y)+o(Y)\). If \(Y/T\to\infty\), the angles are equidistributed on each fixed residue class and each fixed interval in \(i/Y\). On even-step progressions this follows by bounding each nonconstant character sum by \(O(T)\) via (3). Every fixed progression can be split into progressions of even step. The same bound on the exceptional count holds. Away from these exceptional indices (4) gives \(e_i=O_\eta(1)\). On them \(|e_i|\ll1+i^2\), since \(W_i\ge1\). Their weighted error is \(O_{C,\lambda}(\eta Y^3)+o(Y^3)\). Sending \(\eta\) to zero proves (5).

## The maximum at the two endpoints

When \(Y/T\to0\), the rewarding indices in \([1,CY]\) are exactly the odd ones, for every fixed \(C\) and large \(T\). The least Jordan cost of \(k\) odd indices is the sum of the \(k\) lowest odd costs. These indices already contain their positive divisors, because \(J_2\) strictly increases on proper multiples. Counting odd \(j\) with \(J_2(j)\le u\) gives \((L_o+o(1))\sqrt u\). Indeed the restriction modulo two has density \(1/2\), and for every odd prime \(p\), divisibility by \(p\) increases the permitted length by the factor \((1-p^{-2})^{-1/2}\). First average finitely many independent residue conditions, then use uniform convergence of the remaining product. The first \(k\) costs therefore sum to \((1+o(1))k^3/(3L_o^2)\). The largest index among them is \(O(k)\) because \(J_2(j)\ge j^2/\zeta(2)\). Using (5) with a fixed margin in the budget, and then the tail \(O(Y/C^2)\), proves (2). For the decimal in (2), after \(p=100000\) the omitted log product is at most \(\sum_{n>100000}n^{-3}<1/(2\cdot100000^2)\).

Integer interval arithmetic gives \(1.8495356672<c(0)<1.8495356675\). The verifier also checks the first 32 multiples at \(T=4\), where \(D_T=189=7\cdot3^3\). On passing to the cube-free model it verifies the exact denominator scaling and every pairwise denominator gcd among these indices. [Arithmetic verifier](../code/check_829.mjs)

When \(Y/T\to\infty\), the joint distribution of \(i/Y\) and \(i\alpha_T\bmod1\) on any fixed progression equals that for any fixed irrational angle, as just proved. Below we show that this distribution suffices to transfer the fixed rank-one maximum. In particular the coefficient here is the same fixed-angle \(6(b/2)^{2/3}\). The strict difference between the endpoints follows already from \(L_o\ge1/2\) and the certified upper bound \(1.41225\). [Fixed-angle optimization and constant](rank-one-extremal-constant.md#optimization-over-divisor-closed-sets)

## A formula at the transition

Fix \(C\ge1\) and an integer \(K\ge2\). Let \(\mathcal S_K\) be the integers supported on primes at most \(K\), including one. Write \(\varrho_K=\prod_{p\le K}(1-1/p)\), and let \(\eta_K=\prod_{p>K}(1-p^{-2})^{\xi_p}\), where the \(\xi_p\) are independent with \(\Pr(\xi_p=1)=1/p\). This product converges uniformly in all choices of the indicators.

For \(x>0\), \(\mu\ge0\), and finite \(\lambda\), set

\[
 G_{\lambda,K,C}(\mu)=\varrho_K\,\mathbb E
 \int_0^C
  \max_D\sum_{s\in D}
   \left[\mathbf1_I\big(s(1/2+h\lambda x)\bmod1\big)
             -\mu x^2\eta_K J_2(s)\right]\,dx .
 \tag{6}
\]

The maximum includes the empty set and runs over divisor-closed subsets of \(\{s\in\mathcal S_K:sx\le C\}\). The integration variable is \(x\). The plus sign in (6) is allowed because \(I=-I\) modulo one and \(s/2=-s/2\) modulo one. For \(\lambda=\infty\), replace the expression \(1/2+h\lambda x\) by a uniform circle variable, averaging the **maximum** over this variable. Then at every \(\lambda\) the coefficient in (1) is

\[
       c(\lambda)=2\lim_{C\to\infty}\lim_{K\to\infty}
          \min_{\mu\ge0}\{\mu+G_{\lambda,K,C}(\mu)\}.
 \tag{7}
\]

To verify this, truncate at \(j\le CY\), use the costs \(J_2(j)\), and first require closure only under division by primes \(p\le K\). The relaxed sets split into independent blocks \(j=a s\) with \(\gcd(a,\prod_{p\le K}p)=1\), \(s\in\mathcal S_K\). Writing \(x=a/Y\), the normalized cost in the linear objective is \(\mu x^2\prod_{p\mid a}(1-p^{-2})J_2(s)\) because \(a,s\) are coprime. All \(a\) are odd. At finite \(\lambda\), (3) gives \(s a\alpha_T=s/2-h\lambda sx+o(1)\) modulo one, uniformly for \(as\le CY\) since \(Y=O(T)\). For \(\lambda>0\) the boundary equalities in \(x\) for each fixed \(s\) have measure zero. For \(\lambda=0\) neither \(0\) nor \(1/2\) is an endpoint of \(I\). At \(\lambda=\infty\), use the equidistribution on fixed progressions instead. For \(x\) bounded away from zero only finitely many \(s\) are possible. Truncating the product over primes at any fixed bound, counting the corresponding residue classes, and then removing the truncation gives (6) as the limit of the total relaxed profit divided by \(Y\). The contribution from small \(x\) is uniformly negligible as the cutoff tends to zero, by the integrable bound \(O_{C,K}((1+\log^+(C/x))^{\pi(K)})\) on the number of smooth \(s\). The corresponding discrete sums obey the same integral bound by monotonicity.

For normalized budget \(b_0Y^3\), \(b_0>0\), allow randomization between the finitely many possible sets in each block. The resulting finite linear program has optimum per \(Y\) equal to the minimum of \(b_0\mu\) plus the normalized total profit. This is ordinary linear-programming duality with one budget constraint. At a vertex at most one block mixes choices, since the other constraints are one simplex per block. Emptying that block loses \(O_{C,K}((1+\log Y)^{\pi(K)})=o(Y)\) rewards and respects the budget. The normalized profit curves are uniformly Lipschitz in \(\mu\) since the sum of all costs below \(CY\) is \(O(C^3Y^3)\). A minimizing \(\mu\) is bounded by \((C+1)/b_0\), by testing \(\mu=0\). Pointwise convergence therefore also gives convergence of the minimum.

Restoring all divisors in the relaxed set adds only indices \(\le CY/K\). Their total Jordan cost is \(O((CY/K)^3)\). Formula (5) bounds the error when any fully closed set is switched back to the actual denominator cost. Thus the restricted actual maximum lies between the relaxed maxima for budgets \(1-O((C/K)^3)-o(1)\) and \(1+o(1)\), in units of \(Y^3\). At fixed \(C\), the limiting relaxed value changes by \(O_C(|\Delta b_0|)\) for \(b_0\) near one, by the bound on the minimizing price. It decreases as \(K\) increases because the closure constraints increase. The inner limit in (7) follows. The tail bound \(O(Y/C^2)\) proves the outer limit. For \(\lambda=\infty\), precisely the same relaxed integrals and tail bound apply with any fixed irrational angle and the costs \(J_2(j)\). Hence its value is the fixed-angle coefficient used above.

Finally, at a specialization with cube-free part \(c\), every nonidentity rational point on \(F_c\) has isogeny-image height at least \((\log c)/3-O(1)\). In the primitive-coordinate height formula, a prime dividing \(c\) cannot divide either numerator since \(c\) is cube-free. Thus there is no cancellation with \(c^2\) in the height denominator. Scaling from \(D_T\) to \(c\) preserves this height. If \(P_T=kQ\) with \(|k|\ge2\), it would follow that \(\log T+O(1)\ge(4/3)\log c-O(1)\). For \(c\ge T^\delta,\ \delta>3/4\), this fails for large \(T\). The same lower height bound excludes nonidentity torsion. At rational rank one the generator then gives all rational points. The frequency of these rank-one specializations is undetermined here.

The cube-free-part condition alone holds with density one for every \(\delta<3\). Indeed \(D_T=(2T+1)(T^2+T+1)\), and the factors share no prime \(p>3\). For such a prime, \(p^3\mid D_T\) occurs in at most three classes modulo \(p^3\), by simple-root lifting. For \(T\le R\) all these primes are \(O(R^{2/3})\) because \(p^3\) divides one factor. The number of \(T\le R\) excluded by some \(p>y\) is \(O(R/y^2+R^{2/3})\). At the finitely many \(p\le y\), the density of parameters with valuation exceeding \(k\) tends to zero as \(k\to\infty\). The factor at two is always a unit. At three, \(3\mid D_T\) requires \(T\equiv1\bmod3\), and then \(v_3(T^2+T+1)=1\). Thus \(D_T/c\) is bounded outside a set of arbitrarily small upper density. Since \(D_T\sim2T^3\), the asserted density follows.
