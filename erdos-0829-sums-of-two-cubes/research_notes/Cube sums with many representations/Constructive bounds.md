# Primitive cube pairs on a line of fixed slope

## Which slopes occur?

### Takeaway

Fix coprime integers $s>t>0$ and put $F=s^3-t^3$. Count distinct positive $N\le X$ for which a line $t x+s y=k$ meets $x^3+y^3=N$ in three distinct integer points, each with coprime coordinates, two with positive coordinates. Write this count as $C_{s,t}(X)$. It vanishes identically unless $F$ is odd and every prime $p\equiv2\pmod3$ occurs in $st$ with even exponent. For every direction satisfying those two conditions,

$$ C_{s,t}(X)\asymp_{s,t}X^{1/3}. $$

The lower bound already holds with $N=Fd$, where $d$ is square-free, coprime to $6F$, and all its prime divisors are $1\bmod3$. In particular, when $F$ is square-free, so are these $N$. For $s=4,t=3$ the line $3x+4y=259$ gives

$$195841=37\cdot67\cdot79=57^3+22^3=9^3+58^3=(-255)^3+256^3.$$

### Cited findings

- The four-pair project proved that $F$ must be a unitary divisor of $N$ and that every prime of $N/F$ must be $1\bmod3$ for such a chord. It also produced four primitive positive pairs by intersecting two such pencils in a genus-one parameter curve. [Four primitive representations, final section](../../reports/Four%20primitive%20sums%20of%20two%20positive%20cubes.md)
- The Euclidean ring of Eisenstein integers has norm $a^2+ab+b^2$ in the basis $1,-\omega$. Its norm criterion says a positive integer is a norm precisely when every prime $2\bmod3$ has even valuation. This follows by factoring the split primes, the ramified prime $3$, and the inert primes. [Factorization over the Eisenstein integers](https://www.m-hikari.com/imf/imf-2014/29-32-2014/bucajIMF29-32-2014.pdf)

### Inferences

Put $B_i=s^2x_i+t^2y_i$. Vieta applied to $(k-sy)^3+t^3y^3=t^3N$, or translation of $Fy-s^2k=-tB_i$ to remove the quadratic term, gives

$$B_1+B_2+B_3=0,\qquad B_1^2+B_1B_2+B_2^2=3st k^2.\tag{1}$$

Conversely use homogeneous coordinates $[B_1:B_2:H]$ on the conic (1), put $B_3=-B_1-B_2$, and set

$$x_i=sB_i-t^2H,\qquad y_i=s^2H-tB_i,\qquad L_i=B_i+(s+t)H.\tag{2}$$

Then $t x_i+s y_i=FH$ for all $i$, and direct expansion gives

$$x_i^3+y_i^3=F L_1L_2L_3.\tag{3}$$

For verification, with $u=B_1B_2B_3$ the three $B_i$ have cubic $B^3-3stH^2B-u$. Thus $L_1L_2L_3=(s^3+t^3)H^3+u$, also the result of cubing (2) and dividing by $F$. Every original integral triple is obtained from (2) by a common rational scaling. In fact its $B_i$ and $k$ give its coordinates multiplied by $F$.

A rational conic point has $H\ne0$ and gives $3st$ as a rational Eisenstein norm. Since $3$ is itself a norm, the criterion above applies to $st$. For the other necessary condition, suppose $s,t$ are odd. Write the conic point in primitive integer coordinates. Modulo two, $B_1^2+B_1B_2+B_2^2\equiv H^2$ forces $H$ odd and two of the three $B_i$ odd. In (2), two of the coordinate pairs are both even and the remaining pair is odd in both coordinates. A common rational rescaling cannot make all three pairs primitive at two.

Now assume both conditions hold. Equation (1) is a smooth rational conic. On its real chart $H=1$ take a small open arc near the point $B_1=B_2=\sqrt{st}$. Choose an arc avoiding equality of the first two coordinates $B_1,B_2$. As $t^2/s<\sqrt{st}<s^2/t$, the first two pairs are strictly positive. The third has opposite signs. Two different endpoints on this line with $s\ne t$ cannot be interchanges of one another.

The following local choices prove the finite-place part of sufficiency. Take primitive projective coordinates over $\mathbb Z_p$ and write $D=L_1L_2L_3$. At $p\nmid F$ the matrices in (2) have unit determinant up to sign. If both coordinates in a pair vanish modulo $p$, then $B_i=H=0$ there, and (1) forces all coordinates zero. At each $p$ one can arrange that all pairs are primitive and $D$ is a unit.

* For $p\equiv1\pmod3$, choose $H=0$ and $(B_1,B_2,B_3)=(1,\omega,\omega^2)$ over $\mathbb Q_p$. Equation (1) is satisfied and $D$ is a unit. Also, $s,t$ cannot both vanish modulo $p$, so every pair in (2) is primitive.
* For odd $p\equiv2\pmod3$, $p\nmid F$, an equality $L_i=0\bmod p$ would give $H\ne0\bmod p$ by primitivity. The other two ratios $B_j/H,B_k/H$ would be roots of $T^2-(s+t)T+(s^2-st+t^2)$, of discriminant $-3(s-t)^2$. This is a nonsquare modulo $p$ since $p\nmid F$.
* If an odd inert $p$ divides $F$, then $s=t\ne0\bmod p$. The conic has good reduction and $p+1$ residue points. All of them have $H\ne0$. If $B_i/H=s$ or $-2s$ for some $i$, the three normalized entries permute $(s,s,-2s)$. Avoid these three residue points. This ensures that no pair in (2) vanishes and $D$ is a unit. Smoothness gives lifts over $\mathbb Q_p$.
* At two, $s,t$ have opposite parity. Primitivity and (1) force $B_1,B_2$ even and $H$ odd, so $D$ is odd.
* At three all $B_i$ have a common residue $c$. If $3\mid st$ and $c\ne0$, the norm on the left of (1) has valuation exactly one, against the right side having valuation at least two. Thus $c=0$, $H$ is a unit, $3\nmid F$ and $D$ is a unit. If $3\nmid st$, both $c$ and $H$ are units. Indeed $c\ne0$ makes the norm's valuation one and $c=0$ would force $3\mid H$, against primitivity. When $s+t=0\bmod3$, $D$ is already a unit. Otherwise $s=t\bmod3$. Negate all $B_i$ if necessary to ensure $c\ne sH\bmod3$. This makes every pair primitive at three and all $L_i$ units.

Only finitely many of these neighborhoods enter the sieve below. The argument at odd inert primes also shows directly why $D$ has only split prime divisors for the selected global points.

### Gaps

The count specifies the three intersections with the given line. Other positive representations of the same integer may occur on other lines. The constants in the sharp count may depend on the direction.

## How many distinct values survive the square-free sieve?

### Takeaway

A quadratic parametrization turns the product $D$ in (3) into a binary sextic with six simple nonreal roots, up to a fixed normalization on a residue class. A square-free value theorem counts distinct integers at the full exponent permitted by the height of the conic.

### Cited findings

- Stewart and Top, Theorem 1, give $\gg X^{2/r}$ distinct square-free values of a degree-$r$ binary form divided by its fixed square divisor in a prescribed residue class, for nonzero discriminant, nonzero end coefficients and all irreducible factors of degree at most six. Their proof counts positive arguments. [Theorem 1, §§4–6, and remark in §12](https://uwaterloo.ca/pure-mathematics/sites/default/files/uploads/documents/s0894-0347-1995-1290234-5_0.pdf)
- Salberger's determinant method gives $O_d(B^{3/\sqrt d}(\log(2B))^4+B)$ projective rational points of height at most $B$ away from all geometric lines on a smooth degree-$d$ surface in $\mathbb P^3$. The constant is uniform in the coefficients. [Salberger, Theorem 0.5](https://londmathsoc.onlinelibrary.wiley.com/doi/full/10.1112/plms.12508)

### Inferences

Parametrize the smooth conic with three integral binary quadratics $Q_1,Q_2,Q_0$, having no common geometric zero, for $B_1,B_2,H$. Put $Q_3=-Q_1-Q_2$. The gcd $g$ of the three values at coprime $(a,b)$ divides some fixed integer $R$ by the homogeneous Bézout identities for these forms. Equivalently, suitable multiples of powers of $a,b$ lie in the ideal generated by the three forms. Enlarge $R$ to include all primes of bad reduction of the parametrization. The integer sextic

$$G=\prod_{i=1}^3 [Q_i+(s+t)Q_0]$$

has six distinct nonreal geometric roots. On the locus $L_i=0$ the other two $B_j/H$ have the quadratic of discriminant $-3(s-t)^2$ displayed above. Each choice gives one point of the conic, with $H\ne0$. No two of the three loci $L_i=0$ meet, since two entries equal to $-(s+t)H$ would require $(s+t)^2=st$. Thus each factor is a separable quadratic and the three have no common roots. The real conic arcs chosen above give $N>0$ when the sign of the primitive projective lift is chosen appropriately.

Choose a unimodular change of binary variables so the positive quadrant maps into a small admissible real arc of the parameter. For example, take adjacent Farey rays in that arc as columns. Choose the common sign of the $Q_i,Q_0$ so that $H>0$ there. For the fixed finite set $S$ comprising the primes of $6stFR\operatorname{disc}(G)$ and all primes at most seven, pull back each chosen local neighborhood in the preceding section to a primitive residue class of binary parameters. At sufficiently high precision this fixes $v_p(g)=e_p$ and ensures $v_p(G)=3e_p$, because $G/g^3=D$ is a unit there. It also ensures primitive endpoint pairs at $p\mid F$. The Chinese remainder theorem combines these conditions into one congruence class with modulus supported on $S$. Put $g_0=\prod_{p\in S}p^{e_p}$.

In the chosen class the largest fixed square dividing $G$ is $w^2=\prod_{p\in S}p^{2\lfloor3e_p/2\rfloor}$. For $p\notin S$ some projective parameter avoids the six roots in $\mathbb P^1(\mathbb F_p)$, and the Chinese remainder theorem allows this additional residue condition. By Stewart–Top, $\gg_{s,t}X^{1/3}$ distinct values of $G/w^2$ of size $O_{s,t}(X)$ are square-free and come from that positive quadrant. The binary arguments for these values are coprime. The chosen residue class forces local primitivity at every $p\in S$, and a common prime outside $S$ would contribute its sixth power to $G$. Hence $g=g_0$. Dividing $G/w^2$ by $g_0^3/w^2$ yields a square-free $d=G/g_0^3$ coprime to every $p\in S$. Equation (3) gives $N=Fd$. Fixed rescaling of the height cutoff ensures $N\le X$. These $N$ are distinct, and the local analysis proves the required primitivity everywhere.

For the upper bound, the two positive endpoints of any qualifying triple have size at most $X^{1/3}$. Their common intercept and their two $B_i$ in (1) are $O_{s,t}(X^{1/3})$. In primitive projective coordinates this gives the same upper bound on the height in multiplicative units. For primitive binary coordinates the largest $|Q_i|$ is comparable to $\max(|a|,|b|)^2$, by compactness of the real unit square boundary and the absence of any common zero. Dividing by $g\mid R$ does not change this order. Thus $\max(|a|,|b|)\ll_{s,t}X^{1/6}$. A fixed conic parameter determines all three endpoints up to common scaling, and primitivity of one endpoint fixes the scale up to sign. Counting the binary parameters proves the $O_{s,t}(X^{1/3})$ upper bound.

#### Two qualifying lines at one integer

Call $t x+s y=k$ qualifying at $N$ when all three intersections described in the first section exist. Orient its direction by $s>t>0$, allowing simultaneous exchange of the two coordinates. This identifies the automatic reflected copy of a line. Two genuinely different qualifying lines are allowed to be parallel. For a fixed admissible $(s,t)$ and $T\ge\max(2,s)$, the number of $N\le X$ qualifying in that direction and also on a second qualifying line of direction height $s'\le T$ is

$$\ll_{s,t,\epsilon} X^{1/(2\sqrt6)} T^{2+9/(2\sqrt6)+\epsilon}(\log(2XT))^4.\tag{4}$$

In particular it is $o(X^{1/3})$ at $T=X^{1/32}$. With no fixed first direction and both direction heights at most $T$, the upper bound is the right side of (4) times $T^2$, with the implicit constant depending only on $\epsilon$. Taking $T=X^{1/50}$ still gives $o(X^{1/3})$. Thus among $\gg X^{1/3}$ square-free inputs on the single slope $(4,3)$, all except $o(X^{1/3})$ have only one qualifying line up to the growing direction height $X^{1/32}$.

For uniform height control take $\alpha\in\mathbb Z[\omega]$ of norm $3st$, possible by the norm criterion. For primitive integers $a,b$, set $\xi=a-\omega b$ and choose the specific parametrization

$$Q_0=\mathrm N\xi=a^2+ab+b^2,\qquad Q_1-\omega Q_2=\alpha\xi^2,\qquad Q_3=-Q_1-Q_2.$$

It is an isomorphism from the parameter line to the conic. On the affine norm circle it sends $[a:b]$ to $\alpha\xi/\bar\xi$. Surjectivity on rational points also follows directly by writing any $z$ of norm one as $\xi/\bar\xi$, using $\xi=1+z$ or $\xi=\sqrt{-3}$ when $z=-1$. A primitive pair has $g=\gcd(Q_1,Q_2,Q_0)\mid 3st$. Indeed an inert prime cannot divide $Q_0$, and $v_3(Q_0)\le1$ for primitive $(a,b)$. At a split prime the two local components of $\xi$ cannot both be nonunits. In the component where $\xi$ is a unit, $p^e\mid g$ forces $v_p(\alpha)\ge e$ there, hence $p^e\mid3st$. For a qualifying triple with original intercept $k$, put $g'=\gcd(B_1,B_2,k)$ using the original $B_i=s^2x_i+t^2y_i$. By (2), $g'$ divides every $Fx_i,Fy_i$, so $g'\mid F$. In (3) the actual scale of the integer endpoints is $1/(F/g')$ relative to the primitive conic coordinates. Consequently, up to common sign, the actual $N$ is $F G(a,b)/(g\ell)^3$ with $g\mid3st$ and $\ell=F/g'\mid F$. There are only $O_\epsilon(T^\epsilon)$ distinct rational normalization constants when $s,t\le T$. The normalized intercept satisfies $Q_0/g\le k\le 2TX^{1/3}$ (up to common sign), giving $\max(|a|,|b|)\ll T^{3/2}X^{1/6}$.

Two qualifying lines at the same $N$ thus give a rational point of height at most $B\ll T^{3/2}X^{1/6}$ on one of the surfaces

$$G(a,b)=cG'(a',b'),\qquad c\in\mathbb Q^\times.$$

Each surface is smooth since both binary sextics have nonzero discriminant. A real projective line on the surface gives an invertible linear map of the two binary coordinate pairs and therefore a real projective equivalence of their zero divisors. Indeed, if the projection of the line to one pair has rank one and the other has rank two, a separable sextic would become a pure sixth power. If both have rank one, the two pure powers must be proportional because neither sextic has real zeros. The resulting line parametrization then has rank one overall, also impossible. A projection of rank zero is likewise impossible on a real line.

The real projective stabilizer of either set of six geometric zeros is exactly the $S_3$ permuting the $B_i$. It is finite because it acts faithfully on the zeros. Its orientation-preserving subgroup is cyclic: lift it to real matrices of determinant one, take both lifts of each element, and average the Euclidean inner product over this finite group. After conjugation the lifts are rotations. This cyclic subgroup permutes the three zeros of the upper half-plane faithfully and therefore has order at most three. Including orientation reversals gives order at most six, attained by the parameter permutations. To distinguish the slopes, use the following complex coordinate on the conic:

$$\frac{B_i}{H}=\sqrt{st}\left(\omega^i v+\omega^{-i}v^{-1}\right)\quad(i=0,1,2).$$

Here the indices relabel the three coordinates. Recovering $v$ by Fourier inversion shows that this is a projective parameter, and the real circle is $|v|=1$. The zero set consists of $v=-\omega^i q$ and $v=-\omega^i/q$ for $q=\sqrt{s/t}>1$. A real equivalence between two such sets conjugates the unique subgroup of order three to its counterpart. Its fixed points $0,\infty$ must map to $0,\infty$ as an unordered pair. Thus it acts in the two displayed coordinates as $v\mapsto\lambda v$ or $v\mapsto\lambda/v$, with $|\lambda|=1$ by the real circle. Equality of the outer radii forces $s/t=s'/t'$. For the same slope every equivalence just permutes the conic entries. Integral primitivity and positive $N$ fix the common scaling, so projectively equivalent parameters give the same unordered three endpoints and the same line.

Consequently no genuine coincidence lies on a real line on the surface. Each nonreal geometric line contains at most one rational projective point. Their total number is uniformly bounded: a line for which both binary projections have rank two induces a permutation of the six roots, determining the projective map, and there are at most six scalar lifts per permutation. A line with a deficient projection can only join one root of each sextic, giving at most 36 more. Salberger's bound now gives $O(B^{3/\sqrt6}(\log(2B))^4+B)$ per comparison surface. A primitive projective tuple determines the two projective parameters, and hence at most one $N$ for the fixed slopes. There are $O(T^2)$ choices of each varying direction and $O_\epsilon(T^\epsilon)$ normalizations per pair. Substitution proves (4) and its two-variable version. The exponent inequalities follow from $1/(2\sqrt6)+(2+9/(2\sqrt6))/32<1/3$ and $1/(2\sqrt6)+(4+9/(2\sqrt6))/50<1/3$.

### Gaps

The two-direction four-positive-pair pencil instead has a genus-one parameter curve. The binary-form sieve above establishes a power law on one direction. Extending this count to the four-positive-pair pencil would require a different argument.

## What is the full rational function-field rank of this pencil?

### Takeaway

For every admissible direction the rank over the rational function field of the parametrizing conic is exactly two. The third endpoint is the negative of the sum of the other two in the group law of the cubic. A second pair of elliptic factors in the genus-four cover cannot contribute sections, as both have nonintegral $j$-invariant at two.

### Cited findings

- An elliptic curve with complex multiplication has algebraic-integral $j$-invariant. The Fermat elliptic curve has $j=0$ and its rational endomorphisms are the integer multiplications. The latter follows by complex conjugation on the endomorphism order in $\mathbb Q(\sqrt{-3})$. [Sutherland, The Hilbert class polynomial](https://math.mit.edu/classes/18.783/2013/LectureNotes20.pdf)

### Inferences

In the affine normalization $H=1$ put $b_i=B_i$, $T=b_1b_2b_3$, $G_0=s^3+t^3$ and $f=F(G_0+T)$. Let $D_0$ be the smooth projective curve $z^3=f$ over the parameter conic $C$. Its six zeros are simple by the preceding argument. Its poles occur at $H=0$ with orders divisible by three. The cover is geometrically connected and Riemann–Hurwitz gives $g(D_0)=4$. On this cover dividing the Fermat coordinates by $z$ gives the fixed elliptic curve $E_1:U^3+V^3=1$.

The symmetric group $S_3$ permutes the $b_i$, all roots of $b^3-3stb-T$. It fixes $z$. The quotient of $D_0$ by $S_3$ is the $z$-line, since $T=z^3/F-G_0$ and a general fiber consists of the six orderings. The quotient by the transposition fixing $i$ is $E_1$ via $(U,V)=((sb_i-t^2)/z,(s^2-tb_i)/z)$. Indeed this pair recovers $z=F/(tU+sV)$ and $b_i$ by (2), and leaves just the other two roots unordered. The alternating quotient $C_2=D_0/A_3$ is the discriminant cover

$$Y^2=27\big[4(st)^3-(z^3/F-G_0)^2\big].$$

It has six simple branch points, since $G_0^2-4(st)^3=F^2\ne0$, and hence genus two. The three quotient maps, using transpositions fixing $1,2$ and $A_3$, yield a $\mathbb Q$-isogeny

$$\operatorname{Jac}(D_0)\ \sim\ E_1^2\times\operatorname{Jac}(C_2).$$

To check this, consider pullbacks of holomorphic one-forms. The two-dimensional $A_3$-invariant subspace transforms by the sign character, since the full $S_3$ quotient has genus zero. Each chosen transposition fixes a one-dimensional line coming from its elliptic quotient. These lines are distinct, as a shared differential would be invariant under the two transpositions and hence under $S_3$. They lie in the kernel of the averaging projector over $A_3$, because that projector commutes with each transposition and the sign space has no invariant vector for it. Thus their direct sum and the sign subspace exhaust the four-dimensional space. This gives the isogeny in characteristic zero.

Over $\overline{\mathbb Q}$, set $z=F^{2/3}x$ and scale $Y$ by a nonzero constant to put $C_2$ in the form $y^2=x^6-2\kappa x^3+1$, $\kappa=G_0/F$. Quotient by $(x,y)\mapsto(1/x,\pm y/x^3)$. The coordinates $u=x+1/x$ and $v=y(x\pm1)/x^2$ give elliptic quartics $v^2=(u\pm2)(u^3-3u-2\kappa)$. Their two differential lines span those of $C_2$ because the involutions differ by the hyperelliptic involution, which acts by $-1$. Thus their product is isogenous to $\operatorname{Jac}(C_2)$. For $r=(s/t)^3$ their $j$-invariants are

$$j_+=-27\frac{(r-9)^3(r-1)}{r^3},\qquad j_-=-27\frac{(9r-1)^3(r-1)}{r}.$$

For the plus quartic, $I=12ae-3bd+c^2=9(5-4\kappa)$ for coefficients $(a,b,c,d,e)$, and $\mathrm{disc}=432(1-\kappa)(1+\kappa)^3$. Substitution in $j=256I^3/\mathrm{disc}$ gives the first formula. For the minus case replace $\kappa$ by $-\kappa$. Since $F$ is odd, $v_2(r)\ne0$. Both displayed $j$-invariants have negative valuation at two, whether $v_2(r)>0$ or $v_2(r)<0$. Neither elliptic quotient has complex multiplication, so neither is isogenous over $\overline{\mathbb Q}$ to $E_1$.

It follows that $\operatorname{Hom}_{\mathbb Q}(\operatorname{Jac}(D_0),E_1)$ has rank two. Each rational section of $x^3+y^3=f$ induces a $\mathbb Q$-map $D_0\to E_1$ by dividing by $z$, and hence a homomorphism on Jacobians. The resulting map on sections is an injective group homomorphism. Indeed, a constant image on $E_1$ must be fixed by the cubic deck action $[U:V:W]\mapsto[\omega U:\omega V:W]$ and be defined over $\mathbb Q$. The fixed points have $W=0$, among which only the identity $[1:-1:0]$ is rational. The first two endpoints induce independent homomorphisms by the differential computation. This proves exact rank two and excludes torsion.

In fact the first two endpoints $P,Q$ are an integral basis. For a section $S$ write $e(S)$ for the degree of its morphism $D_0\to E_1$, with $e(O)=0$. On sections this is a quadratic form. For example, divide the height associated to the origin on $E_1$ by taking the degree on the source curve. The theorem of the square gives the parallelogram identity, and translation constants do not change degrees. The transposition quotient maps have degree two. Their three endpoints sum to the identity by collinearity. Therefore $e(P)=e(Q)=e(P+Q)=2$ and $e(mP+nQ)=2(m^2-mn+n^2)$. Every nonzero section has $e(S)\ge2$, since a degree-one map from the smooth genus-four source to an elliptic curve is impossible. Write $S$ with rational coefficients in the basis $P,Q$ of the rational span and round both coefficients to the nearest integers. The residual section has degree at most $2(1/4+1/4+1/4)=3/2$ by the quadratic formula. It is consequently zero, which proves the integral-basis assertion. In particular the only nonzero sections of degree two are $\pm P,\pm Q,\pm(P+Q)$.

### Gaps

Individual rational specializations can acquire more independent points. The function-field rank computation concerns sections on the entire pencil. The original logarithmic upper bound in Erdős #829 remains open. [Problem statement](https://www.erdosproblems.com/829)
