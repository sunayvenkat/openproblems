# How many cube-free parts occur in the four-pair family?

Fix either of the two explicit families below. Let \(\mathcal D_C(X)\) be the positive cube-free parts of its integers \(N\le X\) with four distinct unordered representations by coprime positive cubes. The four pairs can be oriented as an elliptic parallelogram. For every sufficiently large \(X\), both families satisfy
\[
 |\mathcal D_C(X)|\gg_C\frac{\sqrt{\log X}}{(\log\log X)^{5/6}}.       \tag{W}
\]
The proof of (W) uses the [weighted count of square-free indices](#a-weighted-count-of-square-free-indices). The prime and semiprime arguments underlying it already give

$$
 \lim_{X\to\infty}
 \frac{|\mathcal D_C(X)|\,\log\log X}{\sqrt{\log X}}=+\infty.          \tag{A}
$$

Every selected member of the original family also admits a fifth primitive representation of mixed sign. A second argument applies to families with twelve simple zeros and $r$ independent rational parameter directions, without the special Galois property used in (A). For all sufficiently large $X$ it gives

$$
 |\mathcal D_C(X)|\ \gg_C\big(\log\log X\,\log\log\log X\big)^{r/2}.     \tag{1}
$$

The original directions $756/1303,228/367$ have three certified independent directions on their parameter curve and give exponent $3/2$. The alternative chord directions labeled $(1153,2617),(313,769)$ have six and give exponent **three**. Their member is $N=(A^3+B^3)/1608^3$ in normalized coordinates, so its cube class is again that of $(A/B)^3+1$. The theorem counts different cube-free parts of the members. Individual members can have cube factors. [Parameter ranks and normalized families](counting%20the%20four-pair%20parameters.md) · [Exact finite-group and seed certificates](../code/check_829.mjs)

## The parameter and its twelve zeros

In either family $C$ is the smooth genus-one fiber product of two double covers of the direction line, with a rational seed chosen as origin. The direction of the common point defines a degree-four morphism $\pi:C\to\mathbb P^1$, written $[A:B]$. Set $f=(A/B)^3+1$. Its zero divisor consists of twelve distinct geometric points $\mathcal Z$. Each of the three roots of $x^3+1$ avoids both quadratic branch loci of the direction map and has four distinct inverse images. In fact at $(x,1)=(-\zeta,1)$, with $\zeta^3=1$, the normalized discriminant quadratic with direction ratio $\ell$ takes the value $-\zeta^2(1-\ell\zeta)^4\ne0$. Every pole of $f$ has order divisible by three. In the positive primitive parameter neighborhood, normalize $A,B$ to coprime integers with $B\ne0$. Then $N=(A^3+B^3)/h_0^3$ for a fixed scale $h_0$ (respectively $1$ or $1608$). Thus $N$ has the class of $f$ in $\mathbb Q^\times/\mathbb Q^{\times3}$. Each positive class has a unique positive cube-free integer representative. [Positive and primitive parameter neighborhood](secants.md#infinitely-many-genuine-parallelograms-with-four-positive-coprime-pairs) · [Independent directions and the second normalization](counting%20the%20four-pair%20parameters.md)

## A simple zero and its prime-index multiples

Write $k=\mathbb Q(\sqrt{-3})$ and choose one of the four zeros $B_*$ over the direction $[-1:1]$. At that direction the two unnormalized quadratic discriminants are $-3(s_i-t_i)^4$. Both square roots lie in $k$ and are negated by complex conjugation. The involution changing both signs has no fixed point on $C$, since the two branch loci are disjoint. An elliptic involution of the form $P\mapsto\alpha(P)+T$ has a fixed point over an algebraic closure whenever $\alpha\ne1$, by surjectivity of the nonzero endomorphism $1-\alpha$. Thus the simultaneous change of signs is translation by a rational nonzero two-torsion point $\tau$. In particular $\overline{B_*}=B_*+\tau$ and $D_*=2B_*$ is rational.

In both examples $B_*$ has infinite order. Here are counts at split good rational primes of $k$, with each entry written as $(p,\#C(\mathbb F_p))$.

| Family | Counts |
|---|---|
| $756/1303,228/367$ | $(31,32),(61,70)$ |
| $(1153,2617),(313,769)$ | $(31,36),(37,42),(43,52)$ |

These counts follow by summing $(1+\chi(Q_1(x,1)))(1+\chi(Q_2(x,1)))$ over $x\bmod p$ and adding the analogous term at $(1,0)$, with $\chi(0)=0$. Here $Q_{s,t}=9(Xs^2+Yt^2)^2-12(s^3-t^3)(X^2s-Y^2t)$. For each displayed prime the two binary quadratics have nonzero discriminants and nonzero resultant modulo $p$. The gcd of the counts in each row is two, and every residue characteristic is excluded from the torsion order by a different prime in its row. By injectivity of prime-to-$p$ torsion under good reduction, $C(k)_{\rm tors}=\{O,\tau\}$. Both of these points are rational over $\mathbb Q$, whereas $\overline{B_*}\ne B_*$. [Silverman, *The Arithmetic of Elliptic Curves*, Chapter VII, Proposition 3.1](https://www.math.ens.psl.eu/~obenoist/refs/Silverman.pdf)

**Prime-index divisibility.** Fix a finite set of places to exclude. For every sufficiently large rational prime $\ell$, there is a good place $\mathfrak p$ outside the set such that the reduction of $B_*$ has order exactly $\ell$ and the intersection multiplicity of $[\ell]B_*$ with the origin is nonzero modulo three. Intersection multiplicity at a good place means the normalized valuation of a formal parameter at $O$ when the point reduces to $O$, and zero otherwise.

For a proof, separate the two possible residues $a=\ell\bmod3$ and write $[\ell]B_*=aB_*+[3]Q$ with $Q=[(\ell-a)/3]B_*$. Over a fixed finite extension $L/k$, the map $\psi_a(W)=aB_*+[3]W$ has nine distinct points $T_0,\ldots,T_8$ above the origin, all defined over $L$. They form $T_0+C[3]$. Their sum is $9T_0$, so $\sum_{i=0}^8(T_i)-9(T_0)$ is a principal divisor, with a function $g_a\in L(C)^\times$. Fix a finite set $S$ of places of $L$ containing the originally excluded places, those over three, those ramified over $\mathbb Q$, all bad model or vertical-function places, collisions among any of the fixed sections under discussion, and the places where $B_*$ reduces to $O$.

Off $S$, $\psi_a$ is étale. If $Q$ reduces to $T_i$, the valuation of $g_a(Q)$ is the intersection multiplicity of $\psi_a(Q)$ with $O$, multiplied by $1$ for $i\ne0$ and by $-8$ for $i=0$. It vanishes if $Q$ reduces to none of the nine sections. Thus both valuations agree modulo three. The values $g_a(Q)$ are finite and nonzero since $[\ell]B_*\ne O$. If all multiplicities off $S$ were divisible by three, the class of $g_a(Q)$ would lie in a fixed finite subset of $L^\times/L^{\times3}$, by the $S$-unit theorem and finiteness of the ideal class group. For each representative $u$, the cover $z^3=g_a(W)/u$ is geometrically connected and has precisely nine totally ramified points (all nine orders are $1\bmod3$). Its smooth projective genus is ten by Riemann–Hurwitz. Faltings gives finitely many $L$-points on these finitely many curves. Since different $\ell$ give different $Q$, some good place has nonzero multiplicity modulo three for every sufficiently large $\ell$. There $[\ell]B_*$ reduces to $O$ while $B_*$ does not, so the reduction order is $\ell$. This argument with a fixed excluded set is related to the finiteness of fixed powers among elliptic denominators. [Faltings, *Endlichkeitssätze für abelsche Varietäten über Zahlkörpern*](https://doi.org/10.1007/BF01388432) · [Everest, Reynolds and Stevens, *On the denominators of rational points on elliptic curves*](https://doi.org/10.1112/blms/bdm061)

For every odd $\ell$ the parameter $U_\ell=[\ell+1]B_*=[(\ell+1)/2]D_*$ is rational. At the place just produced it reduces to $B_*$. Translation identifies its depth at that simple zero with the depth of $[\ell]B_*$ at $O$. Consequently the valuation of $f(U_\ell)$ is nonzero modulo three, and the underlying rational prime $p$ occurs in its cube-free part. The fixed set $S$ includes ramification of $L/\mathbb Q$ and bad reduction of the complete divisor of $f$. For any other admissible index $\ell'$ with the same cube-free part, $f(U_{\ell'})$ must also have valuation nonzero modulo three at this place. Reduction at an order-divisible-by-three pole, or outside the zero and pole sections, would give a multiple of three. Hence $U_{\ell'}$ reduces to one of the twelve zeros. Since $B_*$ has exact order $\ell$ there, this leaves at most twelve residue classes for $\ell'\bmod\ell$. Within $[Y,2Y]$, with $\ell$ also in this interval, at most 24 indices can give the same cube-free part.

Lastly choose a fixed multiple $M$ such that $MD_*$ lies in the seed’s required finite local subgroups and the real identity component. Taking primes $\ell\equiv-1\bmod 2M$ ensures these finite local conditions. The seed is the origin, and the real coordinate of $MD_*$ on its circle is an irrational $\alpha$. Along those primes the real parameter coordinate is $\alpha(\ell+1)/(2M)$ modulo one. Vinogradov equidistribution on primes, applied to each additive Fourier term detecting this fixed progression, and the prime number theorem in progressions show that $\gg Y/\log Y$ such primes in $[Y,2Y]$ land on the required real interval. For these parameters $\log N\ll\widehat h(U_\ell)+1\ll \ell^2$, by the height of the degree-four map. Taking $Y=c\sqrt{\log X}$ with $c>0$ sufficiently small and using the bound of 24 gives the lower bound of order $\sqrt{\log X}/\log\log X$. The threshold in the argument using Faltings is ineffective. [Bhakta, Loughran, Rydin Myerson and Nakahara, *The elliptic sieve and Brauer groups*, §3 on primes in progressions and real elliptic parameters](https://doi.org/10.1112/plms.12520)

To prove the limit in (A), take an arbitrary finite set $\mathcal P$ of sufficiently large odd primes $s\nmid 2M$. For each $s$, use indices $j=s\ell\in[Y,2Y]$ with $\ell$ prime and $s\ell\equiv-1\bmod 2M$. The same prime equidistribution argument gives

$$
 \big(c_I+o_s(1)\big)\frac{Y}{s\log Y}
$$

indices on the admissible real arc, with $c_I>0$ its normalized length divided by $\varphi(2M)$. Its value is independent of $s$, since multiplication of the nonconstant Fourier frequencies by $s$ preserves irrationality. For large $Y$ these representations $j=s\ell$ are unique across the finite set.

Choose the place furnished above for each prime index $t$, and write $p_t$ for its residue characteristic. For fixed $s$ and sufficiently large $\ell$, one has $\ell\ne p_s$ and $s\ne p_\ell$. Indeed only finitely many places have bounded residue characteristic, and the reduction order $t$ tends to infinity. Multiplication by a local unit preserves the depth in a good formal group. Thus $[j]B_*$ has depth nonzero modulo three at both chosen places for $s$ and $\ell$. The corresponding $U_j=[j+1]B_*$ has both underlying primes in its cube-free part. For any other admissible index $j'$ with that part, the same reduction argument restricts $j'$ to twelve residues modulo $s$ and twelve modulo $\ell$. The Chinese remainder theorem leaves at most $12^2$ classes modulo $j=s\ell$. At most 288 indices in $[Y,2Y]$ have that part. Therefore the lower limit of the number of distinct parts divided by $Y/\log Y$ is at least $c_I\sum_{s\in\mathcal P}1/(288s)$. Finite sets $\mathcal P$ make this sum arbitrarily large. The height bound is uniform in $j\in[Y,2Y]$, so this proves (A).

## A weighted count of square-free indices

We prove (W). Keep the fixed \(M\), \(B_*\), \(D_*\) and the real arc from the prime-index argument. Write \(m=2M\) and \(\alpha\in\mathbb R/\mathbb Z\) for the real group coordinate of \(MD_*\). For every sufficiently large prime \(s\), fix a good place from prime-index divisibility, and write \(p_s\) for its rational residue characteristic. There \(B_*\) has order \(s\), and the formal depth of \([s]B_*\) is nonzero modulo three. Omit the finitely many bad primes throughout. Since \(B_*\) is defined over \(\mathbb Q(\sqrt{-3})\), its reduction is defined over a field of at most \(p_s^2\) elements. Hasse's bound gives \(s\le(p_s+1)^2\).

Take square-free integers \(Y\le j\le2Y\), \(j\equiv-1\bmod m\), with every prime factor \(s\) sufficiently large and \(p_s\nmid j/s\) for every such \(s\). If \(U_j=[j+1]B_*\) hits the admissible real arc, it gives a positive member of the family. At the chosen place for \(s\), the depth of \([j]B_*=[j/s]\big([s]B_*\big)\) equals that of \([s]B_*\), since multiplication by a local unit preserves the valuation of the formal parameter. Thus \(p_s\) divides the cube-free part of \(N(U_j)\). Any other admissible index \(j'\) with that same part has \([j'+1]B_*\) reducing to a member of \(\mathcal Z\). The twelve zeros occur in six pairs differing by the nonzero two-torsion point \(\tau\). The cyclic group generated by the reduction of \(B_*\) has odd order \(s\), so it meets at most one member of each pair. Hence \(j'\) lies in at most six residue classes modulo \(s\). By the Chinese remainder theorem, it lies in at most \(6^{\omega(j)}\) classes modulo \(j\). The size \(m_d\) of the group of selected indices with cube-free part \(d\) satisfies \(m_d\le2\cdot6^{\omega(j)}\) for every index in that group. Consequently
\[
 \#\{d\}\ \ge\ \tfrac12\sum_{\text{selected }j}6^{-\omega(j)}.        \tag{6}
\]

Set \(u=1/6\), \(w(j)=\mu^2(j)u^{\omega(j)}\). For a fixed large \(S\) let \(w_S(j)=w(j)\) if \(j\) has no prime factor at most \(S\), and zero otherwise. In the fixed progression \(-1\bmod m\), the total \(w_S\)-weight on \([Y,2Y]\) is asymptotic to \(c_{S,m}Y(\log Y)^{u-1}\), with \(c_{S,m}\asymp_m(\log S)^{-u}\) for large \(S\). Indeed the Dirichlet series twisted by a character \(\chi\bmod m\) factors as \(L(s,\chi)^u\) times an Euler product absolutely convergent for \(\Re s>1/2\), after the finitely many omitted prime factors. Selberg–Delange and character orthogonality give the leading term from the principal character. Each removed prime \(p\nmid m\) multiplies its leading coefficient by \((1+u/p)^{-1}\). Mertens's theorem gives the stated dependence on \(S\). The same estimate without prime or progression restrictions gives \(\sum_{j\le x}w(j)\ll x(\log(2x))^{u-1}\). [De la Bretèche and Tenenbaum, *Remarks on the Selberg–Delange method*](https://tenenb.perso.math.cnrs.fr/PPP/On-SD.pdf)

A fixed positive fraction of the weight in the progression visits the prescribed real arc. For a fixed nonzero Fourier index \(h\), detecting the progression by additive characters leads to phases \(\beta=(h\alpha+b)/m\) with \(b\in\mathbb Z\). A fixed-point consequence of David's lower bound for a nonzero linear form in elliptic logarithms is \(\|q\beta\|\ge\exp(-C_h(\log(2q))^{C_h})\) for \(q\ge1\). Indeed \(q h\alpha\) minus an integer is a linear form in the elliptic logarithm of the fixed nontorsion point \(MD_*\) and a real period, and clearing \(m\) gives the indicated bound. Choose \(R=(\log Y)^4\). A reduced Dirichlet approximation to \(\beta\) with denominator \(q\le Y/R\) and \(\|q\beta\|\le2R/Y\) must have \(q\ge R\) once \(Y\) is large. The Montgomery–Vaughan exponential-sum bound for a multiplicative function of modulus at most one now gives
\[
 \left|\sum_{Y\le j\le2Y} w_S(j)e^{2\pi i j\beta}\right|
 \ll Y/\log Y+Y(\log R)^{3/2}/\sqrt R
 =o\big(Y(\log Y)^{u-1}\big).
\]
Apply the bound to the two partial sums, using \(|\beta-a/q|\le1/q^2\) from Dirichlet approximation. Additive characters of the fixed progression and a trigonometric approximation to its real-arc indicator prove the asserted positive fraction, with the limiting real proportion independent of \(S\). [David, *Minorations de formes linéaires de logarithmes elliptiques*](https://www.numdam.org/item/MSMF_1995_2_62__1_0/) · [Montgomery and Vaughan, *Exponential sums with multiplicative coefficients*, Corollary 1](https://doi.org/10.1007/BF01390204)

It remains to discard indices with a forbidden prime pair \(s,p_s\). If \(p_s=s\), square-freeness already ensures \(p_s\nmid j/s\). Otherwise put \(t=s p_s\). The weight of multiples of \(t\) up to \(2Y\) is at most \(\sum_{k\le2Y/t}w(k)\) because \(w(tk)\le w(k)\). For \(t\le\sqrt Y\), the total loss is at most
\[
 C Y(\log Y)^{u-1}\sum_{s>S}(sp_s)^{-1}
 \ll Y(\log Y)^{u-1}S^{-1/2}.
\]
Here \(p_s\gg\sqrt{s}\). For \(t>\sqrt Y\) use \(2Y/t\). The primes \(s\le Y^{1/4}\) cost \(O(Y^{3/4})\), and the sum at \(s>Y^{1/4}\) is \(O(Y^{7/8})\). Choose \(S\) fixed and large enough that the first error is less than half the real-arc main term, using \(c_{S,m}\asymp_m(\log S)^{-u}\). This leaves \(\gg Y/(\log Y)^{5/6}\) weight in (6). Finally \(\log N(U_j)\ll j^2\); taking \(Y=c\sqrt{\log X}\) proves (W). The initial excluded set obtained from Faltings makes the size threshold ineffective.

## Rational points on the translated cover

Choose $r$ independent rational points $G_1,\ldots,G_r$ on $C$. Write $V_{\boldsymbol v}=\sum_i v_iG_i$, with $\|\boldsymbol v\|=\max_i|v_i|$. With $T$ the finite geometric support of the zeros and poles of $f$, replace the generators by one fixed multiple so that $V_{\boldsymbol v}\in3C(\mathbb Q)$ and no nonzero $V_{\boldsymbol v}$ belongs to $T-T$. Indeed the chosen subgroup is free, so each of its members in $T-T$ has a single integral coordinate vector. A multiple divisible by three and larger than all their coordinate magnitudes suffices.

For a nonzero shift $V=V_{\boldsymbol v}$, compare the two parameters $U$ and $U+V$ on the smooth projective cover

$$
 \pi_V:D_V\longrightarrow C,\qquad z^3=f(U+V)/f(U).                  \tag{2}
$$

Its 24 branch points are the disjoint sets $\mathcal Z$ and $\mathcal Z-V$, with valuations $-1$ and $1$ respectively. The simple valuations give geometric connectedness and total ramification of degree three at each of these points. All remaining valuations are multiples of three. Riemann–Hurwitz gives $2g(D_V)-2=24(3-1)$, hence $g(D_V)=25$. Equality of the two positive cube-free parts implies that the ratio in (2) is a nonzero rational cube and therefore yields a point of $D_V(\mathbb Q)$ above $U$. This applies simultaneously to every possible cube-free part.

## Bad primes and the conductor of the moving Jacobian

Choose one finite extension $K/\mathbb Q$ containing $\zeta_3$, all points of $T$, all of $C[3]$, and one third-division point of every difference between two points of $\mathcal Z$. Fix a finite set $S_0$ of primes of $K$ that includes the places above three, the rational primes ramified in $K$, the primes of bad reduction for $C$, the primes where distinct points of $T$ meet, and the vertical divisors of the rational function $f$ on its smooth integral elliptic model. Enlarge $S_0$ once so that a chosen fixed Weierstrass model of $C$ is smooth away from $S_0$. At the other places every horizontal component of $\operatorname{div}(f)$ is a section. Translation by $V$ extends to an automorphism of the smooth proper group model and introduces no vertical divisor.

Let $S_V$ consist of $S_0$ and all finite places $\mathfrak p$ where $V$ reduces to an element of $T-T$. Away from $S_V$ the translated and original support sections are pairwise disjoint. The normalization in (2) has smooth reduction there. Locally in the strict henselization, at any one support section the equation is $z^3=u t^e$, with $u$ a unit and $t$ a parameter transverse to the section. The unit has a cube root because the residue characteristic differs from three. After removing a power of $t^3$, the unbranched case is étale. The two ramified residues give the regular parameter $w$ with $t=w^3$ on the normalization. Away from these sections the cover is étale. This constructs a smooth proper model, and consequently its Jacobian $J_V$ has good reduction there. [Milne, *Jacobian Varieties*, relative Jacobians](https://www.jmilne.org/math/articles/1986c.pdf)

For $D\in T-T$, the point $V-D$ is nonzero. If its reduction is the origin then its fixed Weierstrass $x$-coordinate has negative valuation. Thus the log norm of the product of the corresponding primes is at most $[K:\mathbb Q]h(x(V-D))$. The difference between this height and $2\widehat h(V-D)$ is bounded on the fixed elliptic curve, and the canonical height is a quadratic form. Summing over finitely many $D$ gives

$$
 \sum_{\mathfrak p\in S_V}\log\mathrm N\mathfrak p
 \ll 1+\|\boldsymbol v\|^2,\qquad
 |S_V|\ll 1+\frac{\|\boldsymbol v\|^2}{\log(2+\|\boldsymbol v\|)}.       \tag{3}
$$

To see the second inequality, at most $[K:\mathbb Q]$ primes of $K$ lie above one rational prime. The product of $j$ different rational primes is at least $j!$. This bounds the cardinality of a set of primes in terms of its log norm.

In particular the absolute conductor $N(J_V)$ over $\mathbb Q$ satisfies $\log N(J_V)\ll1+\|\boldsymbol v\|^2$. Away from the rational primes below $S_V$, good reduction descends through the unramified extension by the Néron–Ogg–Shafarevich criterion. More explicitly, with $t=\lfloor50/(p-1)\rfloor=\sum_i a_i p^i$ in base $p$, Brumer and Kramer give $v_p(N(J_V))\le50+pt+(p-1)\sum_i i a_i p^i$. This is at most $376$ at every prime and at most $50$ for $p>51$. The rank proof below uses only (3). [Brumer and Kramer, *The conductor of an abelian variety*, Theorem 6.2](https://www.numdam.org/item/CM_1994__92_2_227_0.pdf) · [Serre and Tate, *Good reduction of abelian varieties*, Theorem 1](https://annals.math.princeton.edu/1968/88-3/p05)

## One field for descent on all translated covers

Write $P_V=(\ker(\pi_V)_*)^0$ for the connected kernel of the map $J_V\to C$ induced by pushing forward degree-zero divisor classes. It has dimension $24$. The pullback and the connected kernel give an isogeny $C\times P_V\to J_V$, since $(\pi_V)_*\pi_V^*=[3]$. Over $K$ the deck transformation $\sigma:z\mapsto\zeta_3z$ gives an action of $\mathbb Z[\zeta_3]$ on $P_V$. Indeed $1+\sigma+\sigma^2=\pi_V^*(\pi_V)_*$ vanishes on that subvariety.

Put $\lambda=1-\sigma$. Then $(1-\sigma)(1-\sigma^2)=[3]$, and $1-\sigma^2=-\sigma^2(1-\sigma)$ on $P_V$. Hence $\lambda$ is an isogeny of degree $3^{24}$ with kernel killed by three. **Every point of this kernel is $K$-rational for every shift in the chosen lattice.**

To prove this last assertion, an invariant divisor class $L$ on $D_{V,\overline K}$ has an invariant divisor representative. If $\sigma A-A=\operatorname{div}g$, the product $g\,\sigma g\,\sigma^2g$ is a nonzero constant. Rescale $g$ by a constant to make this product one. Cyclic Hilbert 90 writes $g=\sigma k/k$, so $A-\operatorname{div}k$ is invariant. This is a calculation over the algebraic closure, where the group of the function-field cover is still cyclic of order three.

Let $R_i$ be its 24 ramification points and let $B_i=\pi_V(R_i)$. Each $B_i$ and the unique $R_i$ above it are $K$-rational. An invariant divisor is a pullback away from the ramification points, because every other orbit is a full fiber. Fix one $R_0$. Since $\pi_V^*(B_0)=3R_0$, every invariant degree-zero class has the form

$$
 L=\pi_V^*A+\sum_i n_i[R_i-R_0],\qquad A\in C(\overline K).
$$

If $L\in P_V[\lambda]$, pushforward gives

$$
 3A=-\sum_i n_i[B_i-B_0].
$$

The differences on the right are differences of fixed points of $\mathcal Z$, possibly translated by $V$ or $-V$. Each has a third-division point defined over the fixed field $K$, since $V\in3C(\mathbb Q)$. All alternative divisions differ by an element of $C[3]$, also $K$-rational. Thus $A$ and the displayed class $L$ are $K$-rational. This accounts for the entire kernel, including classes from the elliptic base.

Away from $S_V$, $P_V$ has good reduction as an isogeny factor of the good Jacobian, and $\lambda$ has degree prime to the residue characteristic. Its Kummer classes are therefore unramified there. The division fiber of a $K$-point extends to a finite étale torsor over the local valuation ring. Identifying the 24-dimensional constant kernel with $\mu_3^{24}$, Kummer cohomology bounds $\dim_{\mathbb F_3}P_V(K)/\lambda P_V(K)$ by 24 times the dimension of the rational cube classes in $K^\times/K^{\times3}$ with valuations divisible by three off $S_V$. The latter is at most

$$
 r_1(K)+r_2(K)+|S_V|+\dim_{\mathbb F_3}\mathrm{Cl}(K)[3].
$$

Indeed the $S_V$-unit quotient has the first three terms by the unit theorem, since $K$ contains $\mu_3$. The fractional-ideal obstruction is the three-torsion of the localized class group, whose dimension is at most that of $\mathrm{Cl}(K)[3]$. The free part of $P_V(K)$ is a free module over the Eisenstein integers, so its integral rank is at most twice the dimension modulo $\lambda$. We obtain the explicit uniform inequality

$$
 \operatorname{rank}J_V(\mathbb Q)
 \le \operatorname{rank} C(K)
 +48\big(r_1(K)+r_2(K)+\dim_{\mathbb F_3}\mathrm{Cl}(K)[3]+|S_V|\big).
                                                                            \tag{4}
$$

Here $K$, its class group and its units are fixed throughout. [Milne, Kummer theory and cyclic Hilbert 90](https://www.jmilne.org/math/CourseNotes/CFT.pdf) · [Milne, *Abelian Varieties*, isogenies and reduction](https://www.jmilne.org/math/articles/1986b.pdf)

Theorem 1.1 of Dimitrov, Gao and Habegger bounds the number of rational points of a smooth projective geometrically irreducible curve of genus $g\ge2$ over a field of degree $e$ by $c(g,e)^{1+\operatorname{rank}J}$. Apply it over $\mathbb Q$ with $g=25$, $e=1$, using (3) and (4). The total number of ordered parameter pairs at displacement $V_{\boldsymbol v}$ with the same cube class is then at most

$$
 \# D_{V_{\boldsymbol v}}(\mathbb Q)
 \le \exp\!\left(C\left(1+
              \frac{\|\boldsymbol v\|^2}{\log(2+\|\boldsymbol v\|)}\right)\right).
                                                                            \tag{5}
$$

[Dimitrov, Gao and Habegger, Theorem 1.1, pp. 1–2](https://arxiv.org/pdf/2001.10276#page=2) · [Published paper](https://annals.math.princeton.edu/2021/194-1/p04)

## Counting distinct positive cube-free parts

Fix a coset $U_0+\langle G_1,\ldots,G_r\rangle$ in the allowed finite-prime neighborhoods of the seed. These neighborhoods preserve the four primitive positive representations once the real open condition also holds. They contain a translate of a fixed finite-index subgroup. Replacing the generators by one further multiple preserves the preceding conclusions. Take an open real subarc in the allowed component with compact closure and multiply the generators by two to keep translations in the identity component. A positive proportion of the $\boldsymbol j\in[1,R]^r$ give an admissible parameter $U_{\boldsymbol j}=U_0+\sum j_iG_i$. In fact $G_1$ has infinite order in the real circle. Its translates visit the chosen interval with positive limiting frequency, uniformly in the starting translate by equidistribution of an irrational rotation. For each such point, $\log N\ll1+R^2$. This follows from $N\le2\max(|A|,|B|)^3$, the projective height of $\pi$ on $C$, and the positive quadratic height on this fixed lattice. Thus $R=c_0\sqrt{\log X}$ suffices.

Let $S=\lfloor c_1\sqrt{\log R\,\log\log R}\rfloor$, with $c_1>0$ a sufficiently small fixed constant. Split the coefficient box into $O_r((R/S)^r)$ cubes of side $S$. Every pair in the same cube with equal cube-free parts gives a nonzero displacement $\|\boldsymbol v\|\le S$. There are $O_r(S^r)$ displacements. Their bounds (5) count all equal-core pairs in all the cubes together, since a coefficient vector determines its parameter injectively. Choosing $c_1$ small in terms of the fixed lattice bounds the total by $O_r(S^rR^{r/2})=o(R^r)$. Remove both endpoints of every such pair. At least a constant times $R^r$ admissible parameters remain, and each small cube now has pairwise distinct cube-free parts. Some cube contains $\gg S^r$ of them. Substituting $R=c_0\sqrt{\log X}$ proves (1). Any independent parameter directions suffice.

## The same estimate from twists of a single curve

For a second proof of (5), let $d$ be a positive cube-free part common to $U$ and $U+V$. Consider a prime $p\mid d$ outside the rational primes under $S_0$. At any place over $p$, the valuation of $f(U)$ is nonzero modulo three, since the extension is unramified and $f(U)/d$ is a rational cube. Near an order-$3e$ pole this valuation would be a multiple of three. Away from all zeros and poles it would vanish. Thus both parameters reduce to simple zeros, so $V$ reduces to a difference of two zeros. Every such $p$ lies below $S_V$. At most $3^{|S_V|}$ positive cube-free integers have that prime support, counting the choice of exponent $0,1,2$ at each possible rational prime.

For each candidate use the fixed cubic twist $X_d:z^3=f(U)/d$, which has twelve ramification points and genus thirteen. These twists all become the same curve after scaling $z$ over an algebraic closure. The descent above applies with the same field $K$, with a Prym of dimension twelve and set of bad places contained in $S_0\cup\{\mathfrak p:\mathfrak p\mid d\}$. Every ramification point and third-division point of its difference on the base is already defined over $K$. Formula (4) holds with $48$ replaced by $24$ and with this new set of places. Each $X_d$ therefore has at most $\exp(O(1+\omega(d)))$ rational points by the fixed-twist theorem of Silverman or by the genus-thirteen case of Dimitrov–Gao–Habegger. Multiplication by the number of candidate cores recovers (5) with the same order of magnitude. [Silverman, *A Uniform Bound for Rational Points on Twists of a Given Curve*](https://academic.oup.com/jlms/article-abstract/s2-47/3/385/858075) · [Dimitrov–Gao–Habegger, Theorem 1.1 and discussion of Silverman’s result](https://arxiv.org/pdf/2001.10276#page=2)

## A finite-field comparison

If $r>2$, a residue sieve gives an independent lower bound

$$
 |\mathcal D_C(X)|\gg_{C,\epsilon}
 (\log\log X)^{\,\log(3)/\log(1+4/(r-2))-\epsilon}.
$$

The exponent is arbitrarily close to $\log(3)/\log(5)$ for the original family and to $\log(3)/\log(2)$ for the six independent directions. The arithmetic input is the Hasse–Weil bound over finite fields. Outside finitely many primes, take $p\equiv1\bmod3$, a subgroup $H\subset C(\mathbb F_p)$ of index $I$, and any translate $A+H$. The fraction on which $f$ belongs to any prescribed nonzero cubic residue class, even allowing reductions at its zeros and poles, is at most

$$
 \tfrac13+O(\sqrt p/|H|).
$$

Indeed the separable endomorphism $F-1$, with $F$ Frobenius, factors through the quotient $q:C\to C/H$ by an étale isogeny $\phi:C/H\to C$ of degree $I$. Its rational image is $H$. To lift $h\in H$, take $W$ with $(F-1)W=h$, so $q(W)$ is rational and maps to $h$. The rational points $q(C(\mathbb F_p))$ exhaust the degree-$I$ kernel of $\phi$. For $u\in\mathbb F_p^\times$, the smooth cubic cover $z^3=f(A+\phi(W))/u$ has $12I$ simple branch points and genus $1+12I$. Every nonspecial parameter in the prescribed residue class gives $3I$ rational points on it. Hasse–Weil gives the displayed fraction, using $\#C(\mathbb F_p)=p+1+O(\sqrt p)$ and adding back the bounded number of special parameters. [Stöhr and Voloch, *Weierstrass Points and Curves Over Finite Fields*](https://doi.org/10.1112/plms/s3-52.1.1)

For the iteration let $\Lambda\subset\mathbb Z^r$ be a joint reduction kernel of index $D$, intersected with a fixed initial sublattice if necessary to start at large $D$. For $T\ge2$, the first dyadic radius $B$ for which the centered coefficient cube contains more than $T$ elements of $\Lambda$ satisfies $B\ll_r(DT)^{1/r}$. Indeed some translate of a cube of volume $2DT$ contains at least $2T$ lattice points by averaging over a fundamental domain. Subtracting one of these points gives the centered-cube claim. The cube of radius $2B$ contains $O_r(T)$ lattice points: partition it into $O_r(1)$ boxes of side $B/2$ and subtract one lattice point in each nonempty box. Each resulting set lies in the centered cube of radius $B/2$, which contains at most $T$ points. At any good prime $p\in[Y,2Y]$ with reduction image of $\Lambda$ of order at most $T$, two elements in the radius-$B$ cube have the same reduction. Their nonzero difference has norm at most $2B$, so $p$ divides its elliptic $x$-coordinate denominator. Each possible difference has log denominator $O(B^2)$. Consequently the number of these primes is

$$
 \ll \frac{T B^2}{\log Y}
 \ll_r \frac{D^{2/r}T^{1+2/r}}{\log Y}.
$$

The fixed-lattice version is the denominator argument of Akbary and Murty. [*Reduction mod $p$ of Subgroups of the Mordell–Weil Group of an Elliptic Curve*, Proposition 1.2 and §8](https://www.cs.uleth.ca/~akbary/npr.pdf#page=24)

Fix $K_0>4/(r-2)$, set $Y=D^{K_0}$, and choose $1/2<\alpha<(r-2/K_0)/(r+2)$. With $T=Y^\alpha$, the exceptional prime count is $o(Y/\log Y)$. By the prime number theorem in the progression $1\bmod3$ there is a prime with $|H|>Y^\alpha$, where $H$ is the image of $\Lambda$. At this prime a fixed rational cube class permits at most a fraction $1/3+o(1)$ of the lifts of every old coset. A prime dividing the cube-free representative permits only special reductions, covered by the same estimate. After imposing the prime the index is $D'=D|H|\le 3D^{K_0+1}$. The successive prime intervals are disjoint once $D$ is large, since also $D'>DY^\alpha$.

When the parameter box has side $R$, at least $\log\log R/\log(K_0+1)-O(1)$ stages fit with final index at most $R$. Every surviving coset of that final kernel contributes $O_r(R^r/D)$ coefficient vectors by tiling with a Hermite-normal-form domain of volume $D$ and diameter $O_r(D)$. Starting at large fixed index, the number of allowed cosets for one cube class is at most $D(1/3+\eta)^k$ after $k$ stages, for any prescribed $\eta>0$. A positive proportion of the original vectors are admissible. Dividing their number by the largest allowed class, taking $K_0$ close to $4/(r-2)$ and $\eta$ small, and using $R\asymp\sqrt{\log X}$ gives the claimed sieve bound.
