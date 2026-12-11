# A class-group constraint on simultaneous two-cube representations

Let $d>1$ be cube-free, let $\theta=\sqrt[3]d$, and put $K=\mathbb Q(\theta)$. For each split prime $p\mid d$ (meaning $p\equiv1\bmod3$), choose a primitive cube root $\omega_p\bmod p$ and let $c_p(x)$ be the exponent determined by $x^{(p-1)/3}=\omega_p^{c_p(x)}\bmod p$ for rational $p$-units $x$. There are $h$ such primes. The independent cubic characters of their cyclotomic fields induce a surjective homomorphism from the ideal class group onto $\mathbb F_3^h$. Denote its restriction to $\mathrm{Cl}(K)[3]$ by $\Gamma$, and put

$$
 J=\operatorname{im}\Gamma,\qquad D=\operatorname{diag}_{p\mid d,\ p\equiv1(3)}((p-1)/3\bmod3).
$$

For a rational point $(U/W,V/W)$ on $F_d:x^3+y^3=d$, write $w_p$ for the discrete logarithm of $-U/V\bmod p$ with base $\omega_p$. The integer triples are in primitive projective coordinates; in particular $U,V$ are units at every $p\mid dW$. Up to at most three choices at the prime $3$, **differences of the vectors $Dw$ for actual rational points belong to $J$**. The condition uses one ideal of one number field simultaneously at every core prime.

Let $\rho=\dim_{\mathbb F_3}\mathrm{Cl}(K)[3]$, let $\rho_9$ count the cyclic factors of the $3$-primary class group divisible by $9$, and set $h_1=\#\{p\mid d:p\equiv1\bmod9\}$. Then

$$
 \operatorname{rank}F_d(\mathbb Q)
 \le 2+\rho-\max(0,h_1-\rho_9).                                      \tag{1}
$$

For every positive multiplier $m$, the ordered primitive count therefore satisfies

$$
 R_*(d m^3)\ll 2^{\,\rho-\max(0,h_1-\rho_9)}.                         \tag{1a}
$$

Indeed the positive primitive pairs inject up to reversal into the nonzero classes modulo two of the subgroup of rational points whose denominators are divisible by $m$. That subgroup has the same rank as $F_d(\mathbb Q)$. Its bound $2(2^{r_d}-1)$ in positive rank, together with (1), gives (1a). Rank zero gives an absolute torsion bound. This estimate includes all exponents of all multiplier primes. [Primitive secant injection for the full class of multipliers](secants.md)

The vector condition also gives a direct bound for primitive representations in any cube-multiple stratum. Write $n=dm^3$. Let $W_0$ be the homogeneous space of differences of core words allowed by the cubic residue equations with fixed Eisenstein unit exponent. One can use $\ker M(d)$ from the split-prime matrix, taking the additional compulsory inert-prime equations if desired. Set

$$
 s=\dim(W_0\cap D^{-1}J).
$$

List, in decreasing order, the prime powers $Q_i=p^{v_p(n)}$ at $p\mid m$ such that $p\nmid3d$, $p\equiv1\bmod3$ and $d$ is a cube modulo $p$. Write $t$ for their number, and let $k$ be the least number of leading entries that must be removed before the remaining product is at most $n^{1/3}$. With absolute constants, the number $R_*(n)$ of ordered positive primitive pairs satisfies

$$
 R_*(n)\ll \min\{2.756^{\,s+t},\,3^{s+k}\}.                         \tag{2}
$$

For cube-free $n=d$, this gives $R(d)\ll2.756^s$. For example, if every split core prime is $4$ or $7\bmod9$, then $D$ is invertible and $s\le\rho-\rho_9$. If $\mathrm{Cl}(K)[3]\subset 3\mathrm{Cl}(K)$, then $s=0$ in that case. For arbitrary split core primes the new condition can be intersected with every previous homogeneous core equation. The unrestricted problem allows a growing $J$, a growing kernel of $D$, and many unforced cube-part primes. [Cubic character matrix](cubic-residue-matrix.md) · [Compulsory inert rows](neutral-thue-mahler.md)

## Tangents at the axes give one cubic-field class

The ratio

$$
 b(P)=\frac{\theta W-U}{\theta W-V}\quad\bmod K^{\times3},\qquad
 \mathrm N_{K/\mathbb Q} b(P)=(V/U)^3,
 \tag{3}
$$

is defined at every affine rational point. Its value at the rational origin $O=(-1:1:0)$ is $-1$, trivial modulo cubes. With $A=(\theta,0)$ and $B=(0,\theta)=-A$, its divisor as a function on the projective cubic is $3(A)-3(B)$. This follows from the vertical and horizontal flex tangents at those points. Thus its value on the difference of two points is the quotient of their values modulo cubes, by the divisor-evaluation formula for Kummer descent. [Schaefer, *Computing a Selmer group of a Jacobian using functions on the curve*, Theorem 2.3](https://arxiv.org/pdf/1507.08325)

In fact $b$ induces an injection $F_d(\mathbb Q)/3F_d(\mathbb Q)\hookrightarrow K^\times/K^{\times3}$. Here are the descent details. In $L=K(\omega)$ all nine flexes, hence all the $3$-torsion, are rational. The divisor class of $(A)-(B)$ is $2A=B$. Its conjugate under $\sigma:\theta\mapsto\omega\theta$ is $(0,\omega\theta)$, different from both $\pm B$. These two classes form a basis of $F_d[3]$. For a difference of rational points with cube ratio (3), that ratio and its conjugate are cubes in $L$. Their divisor evaluations give the two coordinates of the $3$-Kummer class over $L$ through the Weil pairing. The Kummer class vanishes there. This use of a difference divisor avoids an evaluation at a zero or pole. [Cremona, Fisher, O’Neil, Simon and Stoll, §2 on the Kummer and Weil-pairing maps](https://arxiv.org/pdf/math/0606580)

To descend to $\mathbb Q$, write $G=\operatorname{Gal}(L/\mathbb Q)=S_3$ and $M=F_d[3]$. The fixed line of $\sigma$ consists of the three infinity flexes. Indeed $\sigma$ fixes these and cycles the six axial points in two triples. Thus $\sigma$ is a single unipotent Jordan block, $M/(\sigma-1)M$ is generated by the image of the real axial point $A$, and $1+\sigma+\sigma^2=0$ on $M$. It follows that $H^1(\langle\sigma\rangle,M)=M/(\sigma-1)M$. Complex conjugation fixes the image of $A$ but sends $\sigma$ to $\sigma^{-1}$. On a cocycle modulo $(\sigma-1)M$ this changes its value at $\sigma$ by a minus sign. There are no invariants. Inflation–restriction through the quotient of order two gives $H^1(G,M)=0$, and inflation–restriction to $L$ now proves injectivity. The rational group has no nonzero $3$-torsion, as is also clear from the flexes, so the image has cardinality $3^{\operatorname{rank}F_d(\mathbb Q)}$.

## Unramified ideals, genus characters and the rank bound

At every prime of $K$ away from three, the valuation of each of $\theta W-U,\theta W-V$ is a multiple of three. If a rational prime divides $dW$, both elements are units there. Otherwise the order generated by $\theta$ has discriminant $-27d^2$ prime to $p$. A prime dividing $\theta W-U$ is the unique degree-one prime specified by the simple root $\theta\equiv U/W\bmod p$. Its valuation equals the valuation of the norm $V^3$. The same argument applies with $U,V$ exchanged. At three there are at most two primes of $K$, since a completely split $X^3-d$ over $\mathbb Q_3$ would give primitive cube roots of unity there. In the two-prime case one place has residue degree one. The cube norm in (3) imposes a nontrivial linear relation on the two valuations modulo three. Thus at most three valuation patterns occur, also when there is only one prime.

Fix such a pattern and an initial point $P_0$. For every other $P$ in the part there is a unique fractional ideal $\mathfrak a$ such that

$$
 \mathfrak a^3=(b(P)/b(P_0)),\qquad
 \mathrm N\mathfrak a=\frac{V/U}{V_0/U_0}
 \quad\text{in absolute value}.                                      \tag{4}
$$

Its class is $3$-torsion. Each class accounts for at most $3$ distinct $b(P)$ in $K^\times/K^{\times3}$, since $\mathcal O_K^\times/\mathcal O_K^{\times3}$ has order $3$ by the signature $(1,1)$. Signs in the norm have no effect on cubic characters.

For every split $p\mid d$, let $L_p$ be the degree-three subfield of $\mathbb Q(\zeta_p)$. Then $K L_p/K$ is everywhere unramified. At $p$ the field $K$ has one prime of tame ramification index three since $v_p(d)$ is one or two. The same index occurs in $L_p$ and the compositum is unramified over $K$ by tame base change. Equivalently, its ramification index in the maximal tame extension divides the least common multiple of the two indices. At every other finite prime $L_p/\mathbb Q$ is unramified, and $L_p$ is totally real. The $L_p$ are independent by the Chinese remainder theorem, and their abelian compositum intersects the non-Galois cubic $K$ trivially. Artin reciprocity therefore gives the asserted surjection $\mathrm{Cl}(K)\twoheadrightarrow\mathbb F_3^h$. On an ideal prime to $p$, its $p$-component is $c_p(\mathrm N\mathfrak a)$ after a choice of generator. This follows on prime ideals from Frobenius acting on $\zeta_p$ by the norm power. [Artin reciprocity and functoriality, Kedlaya, Chapter 7](https://kskedlaya.org/cft/sec_connection.html)

The ideal in (4) is prime to the core primes. At any split $p\mid d$ the number $-U/V$ reduces to $\omega_p^{w_p}$. It follows that $c_p(V/U)=-D_{pp}w_p$. Applying this to (4) proves

$$
 \Gamma([\mathfrak a])=-D(w(P)-w(P_0)).
 \tag{5}
$$

In particular all $h_1$ components for primes $1\bmod9$ vanish. On $\mathrm{Cl}(K)/3\mathrm{Cl}(K)$ these $h_1$ characters are independent. The image of $\mathrm{Cl}(K)[3]$ in that quotient has codimension $\rho_9$, as seen on each cyclic primary factor. The common kernel of these $h_1$ characters on $\mathrm{Cl}(K)[3]$ consequently has dimension at most $\rho-\max(0,h_1-\rho_9)$. The at most three valuation patterns, three unit classes, and injection (3) prove (1). More generally, independent differences in (5) force that many direct cyclic factors of **exact order three** in $\mathrm{Cl}(K)$.

## Reconstructing the primitive pairs

Fix one of the three valuation patterns at three, the Eisenstein unit exponent $k_0\in\mathbb F_3$, and the full root $-U/V$ modulo the $3$-part of $n$ (at most three choices). Here $U,V$ are the primitive integral pair for $n$ and $W=m$. By the split matrix and (5), the core words lie in a single affine space with direction $W_0\cap D^{-1}J$. At every new split prime $p\mid m$ outside $d$, its letter satisfies
$c_p(d)w_p=L_p(w,k_0)$. A nonzero $c_p(d)$ determines that letter linearly on the core class. Only the $t$ primes listed before (2) allow a new independent letter. Inert primes have only one root, and simple roots have a unique lift modulo the full prime power. Thus the roots of the ordered primitive pairs in this part lie in an affine ternary space of dimension at most $s+t$.

These words form a cap. Indeed a zero sum of three full words gives $n\mid U_1U_2U_3+V_1V_2V_3$. Positivity and Hölder bound this integer by $n$ with equality exactly when all three pairs coincide. A translation preserves this ternary cap property. The cap-set bound gives the first quantity in (2). For the second, fix the core word and the $k$ leading free letters. The product of prime powers where the other letters can differ is at most $n^{1/3}$. The cross determinant of two candidates is therefore a multiple of an integer at least $n^{2/3}$, while its absolute value is strictly less than $n^{2/3}$. It vanishes, and the positive primitive pairs coincide. Summing over the boundedly many original parts gives (2). [Hölder and the exact root parametrization](crt-lifts.md) · [Ellenberg and Gijswijt, cap-set bound](https://annals.math.princeton.edu/2017/185-1/p08)

## Equality in the rank bound

For $d=19$ the class group of $\mathbb Q(\sqrt[3]{19})$ is cyclic of order three. Thus $\rho=h_1=1$ and $\rho_9=0$, giving $r_d\le2$. The two positive points $P=(1/3,8/3)$ and $Q=(3/2,5/2)$ give the opposite inequality. Use the short model $y^2=x^3-432\cdot19^2$ via $(x,y)=(12d/(u+v),36d(u-v)/(u+v))$. At $p=5$ the reductions of $(P,Q)$ are $(1,3),(2,4)$ and their triples are $(3,0),O$. At $p=17$ the reductions are $(8,12),(6,16)$ and their ninefold multiples are $O,(12,0)$. Thus every rational integral relation has both coefficients even. There is no rational two-torsion because the $19$-adic valuation of $432\cdot19^2$ is two. Halving the relation and repeating proves independence. Consequently $r_d=2$ and the additive constant in (1) is attained. [LMFDB, exact class group of $\mathbb Q(\sqrt[3]{19})$](https://www.lmfdb.org/NumberField/3.1.1083.1)

## Two actual square roots force a class of exact order three

Take $d=1729=7\cdot13\cdot19$, $P=(1,12)$ and $P_0=(10,9)$. Both have the same valuation pattern in (3). To check it directly, $1729\equiv1\bmod9$ has a unit cube root $z$ in $\mathbb Q_3$ with $z\equiv1\bmod3$. In the $\mathbb Q_3(\omega)$ component, each of $\omega z-U$ at $U=1,10$ has valuation one in the uniformizer $1-\omega$, and $\omega z-V$ is a unit. The rational-place valuations of $z-U$ are therefore $3v_3(V)-1$, which are $2,5$ respectively and equal modulo three. The denominators $z-V$ are units.

The norm in (4) is $40/3$. Its powers $(40/3)^{(p-1)/3}$ modulo $7,13,19$ are $2,9,1$, respectively. With $\omega_p=2,3,7$ they give the character vector $(1,-1,0)$. Hence $[\mathfrak a]$ has order three and does not belong to $3\mathrm{Cl}(K)$. This certifies a direct $\mathbb Z/3$ summand in $\mathrm{Cl}(\mathbb Q(\sqrt[3]{1729}))$ using the two integral representations. The argument uses the global cube relation on ideals as well as the local roots. Related comparisons between isogeny Selmer groups and class groups of other fields occur in the literature. [Jha, Majumdar and Shingavekar](https://arxiv.org/abs/2207.12487) · [Das and Jha on the cube sum problem](https://arxiv.org/abs/2508.05361)

The finite check uses $2440^3\equiv1729\pmod{3^9}$. Every $3$-adic root congruent to $1\pmod3$ agrees with $2440$ modulo $3^8$, by the lifting-the-exponent formula for the difference of two unit cubes. The verifier checks both rational-place valuations and all three characters directly. [Exact modular check](../code/check_829_cubic_residues.mjs)
