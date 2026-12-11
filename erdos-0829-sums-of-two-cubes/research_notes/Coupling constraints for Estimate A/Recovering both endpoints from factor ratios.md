# Recovering both endpoints from factor ratios

For a fixed \(N=dq^3\), let \(\mathcal W\) be the factorizations allowed by the global quadratic graph, the cubic and genuine ninth-division equations, and the positive sum window. Any rigorously necessary extra constraints may be imposed. There is a second-moment test on **differences** of these factorizations. The difference records changes in prime exponents, without recording the labels at unchanged primes. Its nonzero values have multiplicity at most one among actual ordered pairs in a fixed unit cell. This gives a square root in the count of exceptional differences.

## Uniqueness on the trace line

Write \(\omega^2+\omega+1=0\), and associate to a primitive positive ordered pair \(P=(a,b)\) the triple
\[
 (F_0,F_1,F_2)=(a+b,\ \omega(a+\omega b),\ \omega^2(a+\omega^2 b)).
\]
Its sum is zero and its product is \(N\). Fix one generator for every prime ideal above \(3N\) in \(\mathbb Z[\omega]\). Retain the full matrix of their exponents in the three factors, and partition by the three Eisenstein units in these factorizations (at most \(6^3\) cells). Fix an ordering of the two coordinates if counting unordered points.

For \(P,Q\) in one cell write \(z_{ik}=v_i(F_k(Q))-v_i(F_k(P))\) and \(R_k=\prod_i\pi_i^{z_{ik}}\). Thus \(R_k=F_k(Q)/F_k(P)\) exactly. The two trace equations imply
\[
  (F_0(P):F_1(P):F_2(P))=
  (R_1-R_2:R_2-R_0:R_0-R_1).                                      \tag{1}
\]
Indeed the vector on the right spans the simultaneous nullspace of \((1,1,1)\) and \((R_0,R_1,R_2)\) whenever the rows are independent. If all three ratios coincide, \(F_0\) makes their common value positive rational, and primitivity forces \(P=Q\). A projective triple gives \(a:b\) by inverting the first two linear forms, and the positive primitive representative is unique. Applying the ratios also recovers \(Q\). Thus each nonzero difference contributes **at most one ordered pair**. The same proof applies across different occupied divisors \(q\mid m\) by taking generators over \(3dm\). Neither a Mordell–Weil rank bound nor a choice of a division class enters (1).

## Rows at all three possible local letters

Choose a nonempty set of split primes \(r\mid N\), \(r\ne3\), and one ideal \(\mathfrak r\) above each. At \(\mathfrak r\) exactly one factor \(F_j\) vanishes by primitivity. Call \(j\in\{0,1,2\}\) the letter. Its valuation is \(e_r=v_r(N)\). The other two factors obey \(F_{j+1}/F_{j+2}=-1\bmod\mathfrak r^{e_r}\), with cyclic indices. Consequently, for points with the **same** letter \(j\),
\[
 z_{\mathfrak r,k}=0\quad(0\le k\le2),\qquad
 R_{j+1}/R_{j+2}=1\bmod\mathfrak r^{e_r}.                         \tag{2}
\]
The second test is a linear row in the exponents after taking a discrete logarithm in \((\mathbb Z/r^{e_r})^\times\). It can equally be checked by modular multiplication. Negative powers of generators in the two nonvanishing factors are units locally after cancellation. All three rows can be prepared before the common letter is known.

Give the selected primes nonnegative weights \(t_r\) of sum one. For a difference \(z\) define \(H(z)\) as the sum of the weights at primes with zero local difference for which **at least one** of the three congruences in (2) holds. Include only differences of two members of the same cell of \(\mathcal W\). Discard a nonzero difference if
\[
        \prod_{r:\ z_{\mathfrak r,*}=0} r^{e_r}\ \ge\ N^{2/3}.       \tag{3}
\]
For two distinct actual points with zero local difference the unique vanishing factor agrees. The functions \(F_j(a,b)\) are linear, with unit leading coefficient at \(\mathfrak r\), so \(r^{e_r}\mid ab'-a'b\). Distinct primitive positive points have \(0<|ab'-a'b|<N^{2/3}\), proving (3). One may use all the split primes in (3), independently of their weights.

Fix \(\beta<1/3\), \(0\le\beta\), and let \(K_\beta\) count the **distinct nonzero** remaining differences with \(H(z)>\beta\). If the cell contains \(L\) actual pairs, then
\[
       (1/3-\beta)L^2\ \le\ (1-\beta)(L+K_\beta).                   \tag{4}
\]
In fact \(1/3\) on the left can be replaced by \(1/3+(2/3)\|\overline v\|^2\), where \(v(P)=(\sqrt{t_r}\,\omega^{j_r(P)})_r\in S^{2h-1}\), \(h\) is the number of weighted primes, and the bar denotes the population mean. The left side before subtracting \(\beta\) counts weighted letter agreements over all ordered pairs. At prime \(r\) the agreement probability is the sum of squared letter frequencies, which gives the displayed spherical identity. Diagonal pairs contribute \(L\). All other pairs with \(H\le\beta\) contribute at most \(\beta\) apiece, while by (1) at most \(K_\beta\) ordered pairs exceed this threshold. This proves (4), including for a one-point cell.

In particular \(K_\beta\le(\log(2N))^{2C}\) at fixed \(\beta<1/3\) gives \(P_d(q)\ll_\beta 1+(\log(2N))^C\) if this holds in each unit cell. The differences here use simultaneous solutions of the graph and higher linear rows. Computing the inventory requires no list of rational points. The unresolved estimate is a uniform bound for the exceptional inventory, or for the part of it realized by positive points. Applying (1) to test positivity difference by difference is exact but supplies no such bound.

For variable \(q\mid m\), choose split \(r\mid d\), use \(e_r=v_r(d)\), and in (2) require only \(z_{\mathfrak r,k}=0\) for \(k\ne j\). A change in the occupied exponent of the vanishing factor is now allowed. The zero-local-difference cutoff (3) becomes \(d^{2/3}m^2\), by the coordinate heights. The same proof gives (4) for all the actual pairs in a unit cell across these denominators.

## One reduced quotient recovers even the common value

At fixed \(N\) it suffices to keep \(F_1(Q)/F_1(P)=\xi/\eta\) in lowest Eisenstein terms, **without specifying \(N\)**. More generally let \(q_Q/q_P=j/k\) in lowest positive terms on the same cube-free twist. Write \(F_1(Q)=\xi U,\ F_1(P)=\eta U\) and \(n_\xi=\mathrm{Nm}(\xi),\ n_\eta=\mathrm{Nm}(\eta)\). Put
\[
 D=k^3n_\xi\xi-j^3n_\eta\eta=A+B\omega,\qquad
 g=\gcd(A+B,2A-B),\qquad
 \delta=\eta_0\xi_1-\eta_1\xi_0,
\]
where the subscripts denote the coefficients of \(1,\omega\). Distinct primitive positive pairs have \(\delta\ne0\): a real factor ratio is rational and would make the original pairs proportional. In particular \(D\ne0\). Since \(N_P=-\mathrm{Tr}(\eta U)n_\eta\mathrm{Nm}(U)\), equality \(k^3N_Q=j^3N_P\) gives \(\mathrm{Tr}(DU)=0\). The two coordinates of \(U\) are coprime as rational integers, for a common rational divisor would divide both coordinates of \(F_1(P)\). The primitive integer solutions of the trace equation give
\[
 U=\pm\frac{(A+B)+(2A-B)\omega}{g},\qquad
 N_P=\frac{9k^3 n_\xi n_\eta |\delta|\,\mathrm{Nm}(D)}{g^3}.         \tag{5}
\]
The sign is determined by \(F_0(P)>0\). For the last identity, \(\mathrm{Nm}(U)=3\mathrm{Nm}(D)/g^2\) and \(|\mathrm{Tr}(\eta U)|=3k^3 n_\xi|\delta|/g\). In particular at \(j=k=1\) the reduced quotient reconstructs the unchanged prime factors and the integer \(N\) they complete. Quotients computed just from joint candidate words can be rejected by comparing (5) to the prescribed input.

For \(1729=1^3+12^3=9^3+10^3\) the quotient from the first pair to the second has \(\xi=3-\omega,\ \eta=5+3\omega\). Formula (5) gives \(D=-56-70\omega,\ g=42,\ U=-3-\omega\), of norm \(7\). The prime \(7\) had canceled from the quotient. Exhaustive grouping of coprime \(1\le a<b\le350\) by \(a^3+b^3\) gave 51 integers with multiple pairs and 102 ordered off-diagonal collisions. All 102 reduced quotients were distinct, and the formula for \(U\) recovered the common factor up to sign for every collision.

For Estimate B, eliminating \(g\) and \(q_P\) gives a necessary equation for \(t=j/k\) on a fixed twist \(d\):
\[
 y^3=\frac{9n_\xi n_\eta|\delta|}{d}\,
              \mathrm{Nm}(n_\xi\xi-t^3 n_\eta\eta),\qquad y\in\mathbb Q .
                                                                    \tag{6}
\]
Indeed (5) gives \(y=q_Pg/k^3\). The sextic has six simple roots: the two roots in \(t^3\) are nonzero conjugates and are distinct by \(\delta\ne0\). The smooth projective curve has genus four by Riemann–Hurwitz, since the degree-three cover branches at exactly six finite points. This yields a concrete Diophantine condition on a proposed change in denominator after the common factor has canceled. Neither (5) nor (6) bounds how many reduced quotients can contribute as the prime support grows.

For instance \(3^3+5^3=19\cdot2^3\) and \(1^3+8^3=19\cdot3^3\) give \(\xi=2+\omega,\ \eta=1,\ j/k=3/2\). Now \(D=21+24\omega,\ g=9\). Equation (5) returns \(U=-5-2\omega\) and \(N_P=152\). In (6) the norm is \(513/64\), so \(y=9/4\) gives the required rational point.
