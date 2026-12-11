# Separation of the coordinate sums in one cube-sum equation

For a positive pair \(A^3+B^3=n\), write \(X=A+B\), \(g=\gcd(A,B)\), \(N=n/g^3\) and \(H_X=\log N\). Count unordered pairs once. Their sums \(X\) are distinct since \(3XAB=X^3-n\). Measure the distance between two such divisors by

\[
 D(X,Y)=\log\frac{XY}{\gcd(X,Y)^2}
       =\sum_p|v_p(X)-v_p(Y)|\log p .
\]

Thus if \(X/Y=u/v\) in lowest terms, \(D(X,Y)=\log(uv)\). All the full sums are between \(n^{1/3}\) and \((4n)^{1/3}\), but their reduced ratios can have quite different sizes.

**Theorem.** Write \(e_p=v_p(n)\). Let \(h\) count the distinct prime divisors of \(n\) congruent to \(1\bmod3\), and set \(k=\max(1,h+\mathbf1_{9\mid n})\). This dimension is independent of the exponents of the split primes.

For every represented sum \(X_0\) coming from unequal coordinates, at most \(2k\) unordered positive pairs have

\[
                  D(X,X_0)\ \le\ \frac{H_{X_0}}{20\sqrt k}.           \tag{1}
\]

Let \(L(n)\) be the largest number of represented sums from unequal pairs such that every two satisfy

\[
              D(X,Y)>\frac{\max(H_X,H_Y)}{20\sqrt k}.
                                                                         \tag{2}
\]

If \(U(n)\) is the full unordered positive count, then

\[
                  L(n)\ \le\ U(n)\ \le\ 1+2k L(n).                     \tag{3}
\]

In particular the original Erdős question, including all common factors, is equivalent to a fixed logarithmic-power bound on \(L(n)\). For \(n\ge2\) one has \(k\le\log_2 n\). A bound on \(L(n)\) with exponent \(C\) gives a bound on \(U(n)\) with exponent \(C+1\).

**Primitive version.** If all the pairs being compared are primitive at a fixed \(N>2\), use \(k_*=h+\mathbf1_{3\mid N}\), where \(h\) counts its distinct prime factors congruent to \(1\bmod3\). A represented \(N>2\) has \(k_*\ge1\). For any fixed \(A>0\), every ball \(D(X,X_0)\le A\log N/\sqrt{k_*}\) contains at most \(O_A((1+k_*)^{C_A})\) pairs. At radius \((2\log N-\log4)/(9\sqrt{2k_*})\), it contains at most \(2k_*\). On a square-free \(N\), the integer \(XY/\gcd(X,Y)^2\) is exactly the square-free representative of the quotient of the two associated quadratic characters. These conclusions are pointwise even when all prime factors are small. [Quadratic characters attached to individual sums](Occupied%20quadratic%20characters%20on%20square-free%20cube%20sums.md)

## Two determinants determine a signed Gram matrix

For pair \(i\), put \(u_i=A_i/g_i,\ v_i=B_i/g_i,\ s_i=u_i+v_i,\ Q_i=N_i/s_i\). Give each prime level \(p^j\mid n\) weight \(\log p\). Only the levels \(p^j\mid N_i\) are present for this pair. At a present level the units \(u_i,v_i\) give a cubic root \(r_i=-u_i/v_i\bmod p^j\). Label the level neutral if \(r_i=1\). This is precisely \(p^j\mid s_i\). Write \(Z_i\) for its neutral levels and \(T_i\) for all its other present levels. The respective weights are \(\log s_i\) and \(\log Q_i\).

At a split prime choose opposite signs on the two nontrivial roots, compatibly with lifting. At three, if \(e_i=v_3(N_i)>0\), primitivity gives \(v_3(s_i)=e_i-1\) and \(e_i\ge2\). The only active level there is \(3^{e_i}\), where the two roots \(1\pm3^{e_i-1}\) receive opposite signs. Inert primes have only neutral levels. Form the real vector \(w_i\) whose entry at each active level is its sign times \(\sqrt{\log p}\), and zero elsewhere. Then \(\|w_i\|^2=\log Q_i\). Swapping the coordinates negates this vector.

For primitive pairs at one \(N\), all active levels at each split prime have the same sign and length whenever present. They span just one coordinate per split prime, and three has at most one coordinate. For varying \(N_i\) the active length can change. Below we compress those vectors while controlling the change in all scalar products.

For distinct unordered pairs set

\[
 G_+=\gcd(N_i,N_j,\lvert u_i v_j-v_i u_j\rvert),\qquad
 G_-=\gcd(N_i,N_j,\lvert u_i u_j-v_i v_j\rvert).
\]

Both determinants are nonzero. An equal slope would give identical reduced coordinates up to swapping, and then \(n\) determines their common scale. Both absolute values are strictly less than \((N_iN_j)^{1/3}\). A level contributes to \(\log G_+\) exactly when it is present for both pairs and the roots agree. For \(G_-\) compare one root with the inverse of the other. With \(|S|\) denoting total weight, this gives the exact identities

\[
 \log G_\pm=|Z_i\cap Z_j|+
            \tfrac12\bigl(|T_i\cap T_j|\ \pm\langle w_i,w_j\rangle\bigr).
                                                                         \tag{4}
\]

Let \(D_Z=|Z_i\triangle Z_j|\), \(D_T=|T_i\triangle T_j|\), and \(\beta_i=\log(s_i/N_i^{1/3})=\log(X_i/n^{1/3})>0\). Substituting \(|S\cap T|=(|S|+|T|-|S\triangle T|)/2\) into (4) gives

\[
 |\langle w_i,w_j\rangle|
 < D_Z+\tfrac12D_T-\tfrac12(\beta_i+\beta_j).                          \tag{5}
\]

The common-divisor version of the underlying product identity at one primitive input was proved earlier. Using both orientations retains their ratio as a scalar product and allows different primitive inputs on the same \(n\). [Product of the two determinant divisors](Eisenstein%20product%20ideals%20and%20common%20determinant%20factors.md)

## Full sums recover the distance across different common factors

The exact expression in (5) simplifies to

\[
 D_Z+\tfrac12D_T=\tfrac32D(X_i,X_j)+
             \mathbf1_{\{v_3(X_i)\ne v_3(X_j)\}}\log3.                 \tag{6}
\]

For \(p\ne3\), write \(e=v_p(n),\,x=v_p(X_i),\,b=v_p(g_i)\). At a positive neutral branch \(x=e-2b\ge e/3\), and the neutral length is \((3x-e)/2\). At a positive active branch \(x=b\le e/3\), and the active length is \(e-3x\). When \(e=3b\) both lengths vanish and \(x=e/3\). These are initial segments of prime levels. Their two absolute length differences, the second taken with weight \(1/2\), therefore sum to \(3|x_i-x_j|/2\).

At three put \(a=e-3b\). When \(a=0\) the lengths vanish and \(x=e/3\). When \(a>0\), the neutral segment has length \(a-1\), the one active level is \(a\), and \(x=(e+2a)/3-1\). If two positive \(a\)'s differ, the active singletons are disjoint, contributing the extra one in (6). If just one \(a\) is positive, then \(3\mid a\) and \(a\ge3\). The left side at three in units of \(\log3\) is \(a-1/2=(3/2)(2a/3-1)+1\). Equal \(a\)'s give zero. This proves (6).

The same formulas show \(|v_p(g_i)-v_p(g_j)|\le|v_p(X_i)-v_p(X_j)|\) at every prime. Away from three the map from \(x\) to \(b\) is \(\min(x,(e-x)/2)\), which is 1-Lipschitz. At three its slope for positive \(a\) has absolute value \(1/2\), and the endpoint comparison is \(a/3\le 2a/3-1\) for \(3\mid a,\ a\ge3\). Hence

\[
 |H_{X_i}-H_{X_j}|\le 3D(X_i,X_j).
                                                                         \tag{7}
\]

## Counting close ratios and extracting a separated set

Replace all active levels at one split prime by their common sign times \(\sqrt{v_p(Q_i)\log p}\). At three retain one coordinate of magnitude \(\sqrt{\log3}\) when active and zero otherwise, using the sign of the terminal root. Call the resulting vector \(v_i'\in\mathbb R^k\). Its squared norm is still \(\log Q_i\), and

\[
                  |\langle v_i',v_j'\rangle|<3D(X_i,X_j).              \tag{8}
\]

In fact, if a split prime is active on both points with lengths \(a,b\), the change in its scalar-product contribution has magnitude \((\sqrt{ab}-\min(a,b))\log p\le|a-b|\log p/2\). Here \(|a-b|=3|v_p(X_i)-v_p(X_j)|\). In every other split case the change is zero. At three only two different positive terminal levels can change the scalar product, by at most \(\log3\). In that case \(|v_3(X_i)-v_3(X_j)|\ge2\), which covers both this cost and the extra term in (6). If just one terminal level is present, the extra term from (6) alone is at most \(|v_3(X_i)-v_3(X_j)|\log3\). Equations (5)–(6) now give (8).

For unequal reduced positive coordinates, \(Q_i\ge s_i\). Indeed \(Q_i-s_i=(u_i-v_i)^2+(u_i-1)(v_i-1)-1\ge0\). Thus \(\|v_i'\|^2\ge H_{X_i}/2\).

In a ball (1) centered at \(X_0\), (7) gives \(H_X\ge17H_{X_0}/20\). A center with unequal coordinates has \(N_0\ge9\), so the primitive diagonal \(N=2\) cannot enter this ball. Every two members have \(D(X,Y)\le H_{X_0}/(10\sqrt k)\) by the triangle inequality. By (8) the normalized off-diagonal scalar products have absolute value less than \(12/(17\sqrt k)<1/\sqrt{2k}\), since \(288<289\).

For \(m\) unit vectors in dimension \(k\), the Gram matrix \(G\) satisfies \(\sum_{i,j}G_{ij}^2\ge m^2/k\) by Cauchy–Schwarz on its eigenvalues. If all off-diagonal entries have absolute value at most \(1/\sqrt{2k}\), the same sum is at most \(m+m(m-1)/(2k)\), whence \(m\le2k\). This proves (1). Select a remaining unequal pair with largest \(H_X\), remove its ball, and repeat. Every two selected centers satisfy (2), and each selection removes at most \(2k\) pairs. There is at most one diagonal pair at \(n\). This proves (3). [Welch’s correlation bound](https://doi.org/10.1109/TIT.1974.1055219)

For primitive pairs at a fixed \(N\) the extra term at three in (6) vanishes, and \(\|w_i\|^2\ge(2\log N-\log4)/3\) follows from \(s_i^3\le4N\). In a ball of radius \(R\), the normalized absolute scalar products are at most \(9R/(2\log N-\log4)\). This gives the explicit radius in the primitive version. For \(R=A\log N/\sqrt{k_*}\) and \(N\ge9\), this bound is at most \(9A/\sqrt{k_*}\). Take the \(j\)-th symmetric tensor powers, of dimension at most \(b=\binom{k_*+j-1}{j}\). For a fixed sufficiently large \(j=j(A)\), \(b(9A/\sqrt{k_*})^{2j}<1/2\) for large \(k_*\), since its limit is \((9A)^{2j}/j!\). The same Gram inequality gives at most \(2b\) vectors. For bounded \(k_*\) the neutral choices at the split primes give at most \(2^h\) sums. This proves the asserted polynomial bound.

One consequence needs only the *average* distance at a primitive input. If \(\mathbb E_{i,j}D(X_i,X_j)\le A\log N/\sqrt{k_*}\) for uniform independent pairs, some center has at least half of all pairs in the ball of twice this radius, by averaging and Markov's inequality. The whole count is then polynomial in \(1+k_*\), for fixed \(A\). Equivalently, if \(f_p\) is the fraction of pairs with \(p\mid X\), the mean distance is exactly \(2\sum_{p\equiv1\ (3)} e_p\log p\,f_p(1-f_p)\).

## Two actual sums in the same small ball

Put \(t=10^{200}+8\). The pairs

\[
\begin{split}
 (A,B)&=(19t^2+19t-156,\ 228t^2-19t-13),\\
 (C,D)&=(190t^2-143t-117,\ 171t^2+143t-130)
\end{split}
\]

give the same 1,208-digit \(n\). Their gcds are \(1\) and \(19\), respectively. Their sums are \(13(19t^2-13)\) and \(19(19t^2-13)\), giving distance \(\log247\). The cube-sum equality is a polynomial identity from the conic \(13x^2-19y^2=1554\) through \((11,1)\), the differences of the two pairs at \(1729\). In (1) both centers have radius greater than \(\log247\). Indeed \(600!>n\) implies \(k\le600\), and \(247^{490}<n/19^3\) with \(490^2>20^2\cdot600\). The same formulas at \(t=10^{200}+2\) give a second 1,208-digit input with both pairs primitive and in the same ball. All these comparisons use integers and require no factorization of either large input. The verifier also checks (4) and (6) on all 487 comparisons of distinct unordered positive pairs through \(10^8\). [Reproducible arithmetic](../code/check_829_divisor_distances.gp)

## Why local square tests still leave the packing estimate open

In the known square-free construction with \(h\) mutually compatible primes from \([Y/2,Y]\), \(\log n\asymp h\log Y\) and \(h\asymp\log Y\). At least \(\binom{h}{h/3}/3\) distinct candidate sums in the real window pass the specified local square and character tests, on inputs with no actual positive representation. Any ball of radius \(C\log n/\sqrt h\) contains at most \(\sum_{j\le C'\sqrt h}\binom hj=\exp(O_C(\sqrt h\log h))\) of these divisors, since every changed prime costs at least \(\log(Y/2)\). Greedy selection therefore gives \(\exp(\Omega(h))\) pairwise separated candidates even after the local tests. The unchecked estimate in (2) concerns divisors at which the discriminant is an actual integer square. [Construction and its local conditions](joint%20quadratic%20and%20cubic%20filters.md)
