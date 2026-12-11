# Additive and multiplicative expansion of divisor sums in two cubes

Let $n\ge1$, $H=\log(3n)$, and $\mathcal D_n=\{a+b:a,b\in\mathbb Z_{\ge0},\ a^3+b^3=n\}$. Each $s\in\mathcal D_n$ divides $n$, determines the unordered pair, and satisfies

$$
n^{1/3}\le s\le(4n)^{1/3},\qquad F(s)=3s(4n-s^3)=9s^2(a-b)^2 .
$$

**Theorem.** For every nonempty $A\subseteq\mathcal D_n$, write $M=|A|$. Its ordinary additive and multiplicative energies, the respective numbers of ordered quadruples with $a+b=c+d$ and $ab=cd$, satisfy

$$
E_+(A),\ E_\times(A)\ll H M^{5/2}.
\tag{1}
$$

Consequently each of $|A+A|$, $|A-A|$, $|AA|$ and $|A/A|$ is $\gg M^{3/2}/H$. If one of them is at most $KM$, then $M\ll K^2(\log(3n))^2$ with an absolute constant. If $\mathcal P$ is any nonconstant arithmetic progression of $L$ integers, then

$$
|\mathcal P\cap\mathcal D_n|\ll \log(3n)+\sqrt{L\log(2L)} .
\tag{2}
$$

In particular any progression with a fixed positive proportion $\delta$ of actual divisor sums has length $O_\delta(\log(3n))$. The bounds apply simultaneously to every common divisor of the cube bases and in every elliptic rank.

### Two-prime incidence estimate

We use two settings. In the additive setting, $U,V$ are finite sets of integers of absolute value at most $(3n)^2$ and $u\ominus v=u-v$. In the multiplicative setting, $U,V$ are sets of positive divisors of $n^2$ and $u\ominus v=u/v$. In either setting put $\ell=\max(|U|,|V|)$, $b=\min(|U|,|V|)$. For nonempty sets we claim

$$
I(U,V)=\#\{(u,v)\in U\times V:u\ominus v\in\mathcal D_n\}
\ll H\ell\sqrt b .
\tag{3}
$$

Fix $P=C H\sqrt\ell$ with $C$ sufficiently large and let $\mathcal S$ be the primes in $[P,2P]$ not dividing $6n$. Since $\log(6n)\ll H$, the prime number theorem gives $J=|\mathcal S|\asymp P/\log P$. Write $T_p(z)=\chi_p(F(z))$, with $\chi_p$ the quadratic character extended by zero. At every genuine $s$ with $F(s)\ne0$ we have $\sum_{p\in\mathcal S}T_p(s)\ge J/2$. Indeed the omitted zero terms correspond to divisors of the positive square $F(s)\ll n^{4/3}$ and number $O(H/\log P)$. The one possible genuine zero, $s^3=4n$, accounts for at most $b$ pairs. Squaring the character sum therefore bounds $I(U,V)$ by $b$ plus an absolute constant times

$$
\frac{\ell b}{J}
+\frac1{J^2}\sum_{\substack{p,q\in\mathcal S\\p\ne q}}
\left|\sum_{u\in U,v\in V}T_p(u\ominus v)T_q(u\ominus v)\right| .
\tag{4}
$$

This is the square sieve. [Heath-Brown, *The square sieve and consecutive square-free numbers*](https://ora.ox.ac.uk/objects/uuid%3A4d2b6b75-64f4-4c6a-ad4d-b931628aa2d7)

Let $G_p$ be the additive group $\mathbb F_p$ or the multiplicative group $\mathbb F_p^\times$ as appropriate. Every Fourier coefficient of $T_p$ on $G_p$, in the unnormalized convention, is $O(\sqrt p)$ with an absolute constant. In the additive group this is the classical mixed Weil bound for $\sum_x\chi_p(F(x))e_p(hx)$. The four roots of $F$ are simple, and for $h\ne0$ the linear additive phase has a simple pole at infinity. For $h=0$ the ordinary multiplicative-character bound applies. In the multiplicative group write a character as $\eta^j$ with $\eta$ primitive. The twist is, up to a constant, the $\eta$-character of

$$
x^{j+(p-1)/2}(4n-x^3)^{(p-1)/2}.
$$

This polynomial has at most four distinct geometric roots and each nonzero root has multiplicity $(p-1)/2$, so it is not a $(p-1)$st power times a scalar. The multiplicative Weil bound in terms of the number of distinct roots gives the required absolute estimate for all $j$. [Weil, *On some exponential sums*](https://pmc.ncbi.nlm.nih.gov/articles/PMC1079093/) [Mérai, Shparlinski and Winterhof, Lemma 3.1](https://arxiv.org/pdf/2211.08452#page=8) [Bourgain, Konyagin and Shparlinski, Lemma 4](https://arxiv.org/pdf/1308.4803#page=5)

For $Q=pq$, the complete transform on $G_p\times G_q$ factors, giving a uniform bound $O(P)$. For a set $W$ write $c_W(Q)=\#\{w,w'\in W:w\equiv w'\bmod Q\}$. Fourier inversion and Cauchy–Schwarz bound the inner absolute value in (4) by

$$
O(P)\sqrt{c_U(Q)c_V(Q)} .
$$

Indeed the transforms of the residue multiplicity functions have mean squared absolute values $c_U(Q)$ and $c_V(Q)$ by Plancherel. For any two distinct elements of either set, their nonzero integer difference has logarithmic absolute value $O(H)$. The fraction of ordered distinct prime pairs from $\mathcal S$ both dividing this difference is $O((H/P)^2)$. Therefore, averaged over $p\ne q$,

$$
\mathbb E c_W(pq)\le |W|+O(|W|^2 H^2/P^2)\ll |W|,\qquad W=U,V.
$$

A second Cauchy–Schwarz applied to this average bounds (4) by $O(\ell b\log P/P+P\sqrt{\ell b})$. Since $\log P\ll H$ and $P=C H\sqrt\ell$, this proves (3).

### Sumsets, products and energies

For any $A,B\subseteq\mathcal D_n$, take $(U,V)=(A+B,B)$ or $(AB,B)$. There are at least $|A||B|$ incidences and $|U|\ge|V|$. Thus (3) gives $|A+B|,|AB|\gg |A|\sqrt{|B|}/H$. The same argument applies to arbitrary $B$ consisting of positive divisors of $n$.

To obtain (1), write $r(u)$ for the number of ways to write $u=a+a'$ or $u=aa'$ with $a,a'\in A$, and put $U_j=\{u:r(u)\ge j\}$. We have $j|U_j|\le I(U_j,A)$. If $j>C_1 H\sqrt M$ with a sufficiently large absolute $C_1$, (3) first forces $|U_j|<M$ and then gives $|U_j|\ll H^2M^2/j^2$. Put $j_0=C_1 H\sqrt M$. If $j_0\ge M$ use $E(A)\le M^3\le C_1H M^{5/2}$. Otherwise the terms with $r(u)\le j_0$ contribute at most $j_0 M^2$. Each remaining dyadic range $j<r(u)\le 2j$ contributes $O(H^2M^2)$, and there are $O(1+\log(M/j_0))$ of them. Since $1+\log x\le x$ for $x\ge1$, their total is $O(HM^{5/2})$. This proves (1). The energy equals the second moment of the difference or quotient counts as well, so Cauchy–Schwarz gives all four expansion bounds.

### Arithmetic progressions

For (2), discard the empty or single-hit case, reverse if necessary, and trim the progression to its first and last hits. Its length $L_0\le L$, start $a$ and positive step $d$ satisfy $a\ll n^{1/3}$ and $d(L_0-1)<n^{1/3}$. Use the same prime set, now excluding primes dividing $6nd$, and $T_p(x)=\chi_p(F(a+dx))$. Its additive Fourier coefficients again are $O(\sqrt p)$ by the invertible affine substitution. Take $P=C\max(H,\sqrt{L_0\log(2L_0)})$. Majorize $1_{[0,L_0)}$ by the nonnegative weight

$$
w(x)=L_0^{-1}\#\{0\le i,j<2L_0:i-j=x\}.
$$

Its total mass is $4L_0$. Its Fourier transform after reduction modulo $Q=pq$ is nonnegative at every frequency, being $L_0^{-1}|\sum_{i<2L_0}e_Q(hi)|^2$. The complete coefficients of $T_pT_q$ are $O(P)$. Fourier inversion consequently gives

$$
\left|\sum_x w(x)T_p(x)T_q(x)\right|
\ll P\sum_{m\in\mathbb Z}w(mQ)\ll P+L_0/P.
$$

Applying (4) with this weight bounds the number of hits by $O(1+L_0\log P/P+P)$. If $L_0\le H$ the trivial bound suffices, and otherwise $\log P\ll\log(2L_0)$, yielding (2).

For Erdős #829, a sequence with superpolylogarithmically many representations would have superpolylogarithmic expansion ratios for all four operations on its full divisor sums, and on every superpolylogarithmically large subset. The unresolved case allows such sparse sets.

### Exact products and the limits of local tests

For square-free $n$ supported on primes $1\bmod3$, there is an additional linear test for a prescribed product $ss'=w$. Discard $w\nmid n^2$. Write $C=\prod_{v_p(w)=2}p$, $L=\prod_{v_p(w)=1}p$, $R=n/(CL)$, and $I=\{p:p\mid L\}$. Then $s=Ca$, $s'=Cb$, $ab=L$. Encode $p\mid a$ by $x_p=1$ and $p\mid b$ by $x_p=0$. Let $[z/p]\in\mathbb F_2$ denote the bit of the Legendre symbol, with $0$ for a square. At $p\in I$ the factor $s$ or $s'$ divisible by $p$ requires $3n/s$ or $3n/s'$ to be a square unit modulo $p$, by $(a_1-b_1)^2=(4n/s-s^2)/3$ for its original cube bases. This gives the necessary affine equations

$$
\sum_{q\in I,\ q\ne p}[q/p](x_q+x_p)=[3R/p]\qquad(p\in I).
$$

Each solution determines the two ordered divisor sums. Thus their multiplicity is at most $2^{|I|-\operatorname{rank}L_I}$, where $L_I$ is the coefficient matrix. On the subset $I_7=\{p\in I:p\equiv7\bmod12\}$, quadratic reciprocity makes $L_I+L_I^\mathsf T$ the all-ones matrix off the diagonal and zero on the diagonal. Its principal submatrix has rank at least $|I_7|-1$, and rank subadditivity gives $\operatorname{rank}L_I\ge\lfloor|I_7|/2\rfloor$. Further equations at $p\mid C$ can only reduce the count.

In the opposite direction, there are square-free integers $n_j$ with $\mathcal D_{n_j}$ empty for which the following holds **at every order $k=k(j)\to\infty$**. Among $w\mid n_j^k$, let $\mathcal T_{n_j,k}$ comprise targets for which the equations

$$
a_i^3+b_i^3=n_j,\qquad \prod_{i=1}^k(a_i+b_i)=w
$$

have a positive real solution and primitive integral solutions over $\mathbb Z_p$ for every prime $p$. Then

$$
\frac{\log|\mathcal T_{n_j,k}|}{\log\tau(n_j^k)}\longrightarrow1,\qquad
\omega(n_j)\sim\frac{\log n_j}{\log\log n_j}.
$$

To see the local mechanism, let $p$ be a sufficiently large prime not dividing $6n$. For every $w\in\mathbb F_p^\times$, the number of nonzero $x$ for which $F(x)$ and $F(w/x)$ are both nonzero squares is $(p-1)/4+O(\sqrt p)$, uniformly. Expand the two square indicators. The functions $F(x)$ and $F(w/x)$ have simple roots at zero and infinity respectively. Their product has order $-3$ at zero, including when their nonzero root sets coincide. Thus all three nonconstant quadratic characters satisfy the Weil bound with boundedly many roots and poles. For any $k\ge2$ one can choose $k-2$ admissible units, solve for the last two, and lift to $\mathbb Z_p$ by choosing units with the exact product and lifting the nonzero square roots.

Choose all prime factors of $n$ to be $1$ modulo $72$ and all primes up to this fixed cutoff. At these small primes, take $k-1$ sums equal to $1$ and the last equal to $w$ for any $w\mid n^{k-1}$. The discriminant $(4n/s-s^2)/3$ is a square unit, by reduction at odd primes, by its residue $1\bmod3$ at three and by $1\bmod8$ at two. At two its square root is odd, so $(s\pm\sqrt{(4n/s-s^2)/3})/2$ are integral. At $p\mid n$ assign valuation one to $v_p(w)<k$ slots. In each such slot $s=pu$ choose $u\equiv4(n/p)/3\bmod p$ so its discriminant is $1\bmod p$. Every unit slot works because $-1/3$ is a square modulo $p$. The last unit enforces the exact product. All pairs are primitive. If $n^{k/3}<w<(4n)^{k/3}$, choosing all real sums $w^{1/k}$ gives positive coordinates.

Here is the count. Fix $b$ a multiple of three and choose $\epsilon>0$ with $b\log(1+\epsilon)<(\log4)/3$. There are $m\asymp_b Y/\log Y$ permitted primes in $[Y,(1+\epsilon)Y]$. Select $h$ of them where $h\sim Y/(\log Y)^2$ is a multiple of $b$. Almost every resulting $n$ is unrepresented. Choose $j=(2/3+o(1))h$ so $Y^j>((1+\epsilon)Y)^{2h/3}$. For any $j$ selected factors their product exceeds the maximum cross determinant of two candidate cube pairs. Each of the $3^j$ slope classes permits at most one primitive positive pair, since zero cross determinant forces equality. Thus at most $\binom mj3^j=o(\binom mh)$ of the integers are represented. Each such unrepresented $n$ is square-free and $h\sim\log n/\log\log n$.

Order its primes and divide them into consecutive blocks of $b$. In each block, prescribe integer exponents in $[0,2u+\mathbf1_{3\nmid k}]$ summing to $bk/3$, with $u=\lfloor k/3\rfloor$ and $k\ge3$. The largest allowed exponent is at most $k-1$. There are at least $(2u+1)^b/(2bu+1)$ choices. Indeed the central coefficient of $(1+T+\cdots+T^{2u})^b$ is its largest by symmetry and unimodality under convolution. Add one to a fixed $b(k-3u)/3$ of the resulting coordinates. In the full rotation-invariant set of block choices at least a $1/b$ fraction have nonnegative logarithmic deviation from the block's contribution to $(k/3)\log n$, since the cyclic rotations have mean deviation zero. Across blocks the prime spans are disjoint, so the total deviation is at most $kb\log(1+\epsilon)<(k/3)\log4$. At most one target equals the lower endpoint. Therefore at least

$$
\left(\frac{(2u+1)^b}{b(2bu+1)}\right)^{h/b}-1
$$

distinct targets pass the real window and every local test above. Take $b\to\infty$ along a sequence, choosing $Y$ sufficiently large at each stage. The construction of $n$ is independent of $k$. The logarithmic lower bound divided by $h\log(k+1)$ tends to one for every $k\to\infty$. This proves the claim. In particular, an estimate for the number of actual product targets must distinguish global factorizations from these compatible local data. The argument gives no upper bound on the number of global decompositions of a target known to occur.
