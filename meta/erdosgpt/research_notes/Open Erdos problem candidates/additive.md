# Additive bases and admissible subsets

## Which questions remain open?

### Takeaway

Problem 124 with every exponent bounded below by a fixed positive integer is open. Problem 44 asks for finite Sidon extension at density constant one. Problem 789 asks for the square-root order of admissible subsets. Their status records distinguish partial results from these exact targets.

### Cited Findings

- For problem 124, the exponent-zero result and four exponent-one examples are recorded separately from the positive-exponent problem. [Status and scope](https://erdosproblems.ai/wiki/problems/diophantine_problems/E0124)
- Problem 44 permits the upper endpoint to depend on the prefix and the desired error. A perfect difference set cannot extend every finite Sidon prefix. [Problem 44](https://erdosproblems.ai/problems/44), [Alexeev and Mixon](https://arxiv.org/abs/2510.19804)
- Korsky obtained a bound of order $\sqrt{n\log\log n/\log n}$ for problem 789. The square-root lower bound remains open. [Current statement and references](https://raw.githubusercontent.com/google-deepmind/formal-conjectures/main/FormalConjectures/ErdosProblems/789.lean), [status and claim scope](https://erdosproblems.ai/wiki/problems/additive_combinatorics/E0789)

### Inferences

An elementary construction below gives an all-cutoff subclass of 124 with total reciprocal weight below 2. It uses balanced ternary to manufacture a translating interval independently of a bounded-gap subset sum sequence.

### Gaps

The construction needs a separate supply of powers to maintain bounded gaps. I did not find a uniform splitting for every tuple at weight one.

## Which positive-exponent tuples can be proved complete?

### Takeaway

Write $P_k(D)$ for sums of powers $d^j$ with $d\in D$, $j\ge k$, and each base and exponent pair usable once. If $D$ contains $3$ and an integer $q$ coprime to $3$, and $\sum_{d\in D\setminus\{3,q\}}(d-1)^{-1}\ge1$, then $P_k(D)$ contains all sufficiently large integers for every integer $k\ge1$.

### Cited Findings

- The target asks for this conclusion under the weaker conditions $\gcd(D)=1$ and $\sum_{d\in D}(d-1)^{-1}\ge1$. The multiset permits powers from different bases to take the same value. [Primary statement](https://raw.githubusercontent.com/google-deepmind/formal-conjectures/main/FormalConjectures/ErdosProblems/124.lean)

### Inferences

Let $E=D\setminus\{3,q\}$. Its subset sums have a bounded gap. In fact let $C=\lceil\sum_{d\in E}d^k/(d-1)\rceil+1$. At a coin of value $x$, the sum of the strictly smaller coins of base $d$ is at least $(x-d^k)/(d-1)$. For $x>d^k$, sum the geometric progression ending just before $x$ and use that the next power is at least $x$. For $x\le d^k$ the stated lower bound is nonpositive. Summing over $E$, the preceding total is at least $x-(C-1)$. If the subset sums of a prefix have all consecutive differences at most $C$, adjoining the next coin $x$ joins the old sums in $[0,S]$ and their translate in $[x,x+S]$. These two lists have gaps at most $C$ within each list, and have separation at most $C$ if their containing intervals are disjoint. The induction starts at the singleton zero. Passing to increasing prefixes shows $P_k(E)$ has gaps at most $C$.

Powers from the two remaining bases produce an interval of any prescribed finite length. To construct two subset sums differing by one without reusing any previously consumed terms, choose $K\ge k$ strictly exceeding all previously used ternary exponents. Since $(q,3)=1$, choose $t\ge k$ exceeding all previously used base-$q$ exponents with $q^t\equiv1\pmod{3^K}$. Express $(q^t-1)/3^K$ in balanced ternary with digits $-1,0,1$. Moving negative terms across the equality gives a pair of disjoint subset sums of allowed terms differing by one. Repeating with fresh powers yields $C$ independent pairs, hence $[U,U+C]\subset P_k(\{3,q\})$ for some finite $U$. Adding this to the bounded-gap set covers every integer at least $U$, since $0\in P_k(E)$ and consecutive sums differ by at most $C$. This proves the stated subclass theorem.

For instance $D=\{3,4,5,6,7,8,10\}$ has $E=\{4,5,6,7,8\}$ with weight $459/420>1$. Its full weight is less than $2$. The construction permits every cutoff $k$.

### Gaps

For $D=\{3,4,7\}$, removing the ternary and a second base leaves reciprocal weight below 1. This proof does not yield the general positive-exponent conclusion. Publication priority of the subclass theorem is undetermined.

## What does integer compression prove for problem 789?

### Takeaway

A direct compression and prime-residue argument recovers the weaker lower bound $h(n)\gg\sqrt{n/\log n}$ and identifies where its logarithmic loss enters. Korsky's variant of this method gives the stronger bound already cited.

### Cited Findings

- A largest admissible subset and bounded integer images followed by prime-valuation counting occur in Korsky's proof. [Author's submission description and formalization reference](https://erdosproblems.ai/wiki/problems/additive_combinatorics/E0789/claims/2026_09_12_korsky)

### Inferences

Discard zero and take a maximal dissociated subset $D$ of $A$, of size $d$. Each $a$ has a coordinate vector $v_a\in\{-1,0,1\}^d$ expressing it on $D$. In these coordinates all valid signed subset-sum relations on $A$ are rows of height at most $n$ annihilating the original basis vector. Choose a maximal independent family of these rows. Cramer's rule gives an integral basis over the rationals for its nullspace of height at most $(n\sqrt d)^d$. A linear combination with coefficients from $\{0,\dots,n\}$ can avoid the $n$ proper hyperplanes $v_a\cdot x=0$ by the union bound. The resulting nonzero images preserve all original subset-sum equalities and have logarithmic height $O(d\log n)$. For $d\ll\sqrt{n/\log n}$, a prime of size comparable to $\sqrt{n\log n}$ avoids at least half of the images by averaging their divisibility over primes. A nonzero residue class then has $\gg\sqrt{n/\log n}$ elements. A subset of that class of size less than the prime is admissible, because a signed relation forces the difference of cardinalities to be zero modulo that prime. The other case already has the requisite number of dissociated elements.

### Gaps

The determinant estimate does not bound the compressed logarithmic height by $O(d)$. The improvement from near-square-root growth to a uniform square-root lower bound remains unproved.

## Which polynomial families can give infinitely many ordered witnesses to problem 931?

### Takeaway

For fixed lengths $k\ge r\ge3$, every rational polynomial graph $n_2=H(n_1)$ has only finitely many disjoint positive solutions with equal prime supports. The same conclusion holds for every rational polynomial parametrization $(n_1,n_2)=(f(t),g(t))$ with $\deg f=2$. The finite arithmetic checks below are part of the argument. The unrestricted 1976 question has a separate elementary negative solution on the Pell hyperbola identified by the research team.

### Cited Findings

- I inspected the scanned typewriter text on printed page 29. Erdős assumes $\min(k_1,k_2)\ge3$ in display (10) and orders the positions by $n_2\ge n_1+k_1$. His second proposed bound is $n_2>2(n_1+k_1)$. [Erdős's paper, printed page 29](https://combinatorica.hu/~p_erdos/1976-39.pdf#page=5)
- The online problem additionally requires $k_1\ge k_2$ and is marked open. A separate formal statement includes finitely many exceptions to the proposed positional bound. [Erdős Problems AI](https://erdosproblems.ai/wiki/problems/diophantine_problems/E0931) · [Google DeepMind formulation](https://raw.githubusercontent.com/google-deepmind/formal-conjectures/main/FormalConjectures/ErdosProblems/931.lean)
- Siegel's theorem gives finiteness of $S$-integral points on a genus-zero curve with at least three geometric points removed. [Alvanos, Bilu and Poulakis](https://arxiv.org/abs/0907.2097)
- Write $Q(k)$ for the maximum number of squares in a nonconstant length-$k$ arithmetic progression of integers. González-Jiménez and Xarles prove $Q(5)=4$ and $Q(k)=\#\{0\le i<k:24i+1 \text{ is square}\}$ for $6\le k\le52$. The same upper bounds hold for rational squares in a rational progression after multiplication by the square of a common denominator. [Theorem 1 and Corollary 6](https://mat.uab.cat/~xarles/rudin.pdf)

### Inferences

**A necessary condition on roots.** For rational polynomials $U(t),V(t)$ arising as the two block products, let $Z_U,Z_V$ be their distinct geometric zero sets. If infinitely many rational parameters give integer block starts with identical prime supports, then
\[
 |Z_U\mathbin{\triangle}Z_V|\le1.
\]
Indeed a nonconstant rational polynomial $f(t)$ taking integral values forces the rational parameter denominator to divide a fixed integer, by the rational root theorem applied to $f(t)-n$. If an irreducible factor of either product is absent from the other product, their resultant confines all its prime factors at such parameters to a fixed finite set, after including coefficient denominators and parameter denominators. Each unmatched geometric root therefore gives another removed point of the affine parameter line relative to which these points are $S$-integral. Two unmatched geometric roots together with infinity yield finiteness by Siegel. Squarefree parts are important here. A common root with unequal positive multiplicities is matched.

**Polynomial graph.** Translate the variable and output so the first root set is $A=\{0,\dots,k-1\}$ and the second is $H^{-1}(B)$ for $B$ an interval of $r$ integers. Write $d=\deg H$ and $u=r-1$. Counting finite ramification gives $|H^{-1}(B)|\ge ud+1$, because the total multiplicity lost over all finite fibres is $d-1$. Hence $k\ge ud$. If some point of $A$ is unmatched, $k\ge ud+2$. In either case $H$ is integer-valued at $d+1$ consecutive integers, since removing one integer from $k\ge2d+2$ leaves a consecutive run of that length. Consequently $c=\Delta_1^dH$ is a nonzero integer.

For $u\ge3$, if every grid point is matched, take a mixed $d$-th finite difference with steps $u,\dots,u,u-1$. Its width $ud-1$ fits in $A$. Its absolute value is $u^{d-1}(u-1)|c|$, whereas any such difference of values in an interval of range $u$ is at most $u2^{d-1}$. This is impossible for $d\ge2$ except for $(u,d)=(3,2)$. If there is one unmatched grid point, take all steps equal to $u$, starting at 0 or 1. Both progressions fit and one avoids that point. This gives $u^d\le u2^{d-1}$, again impossible.

Suppose $u=2$ and $k\ge2d+1$. There is a matched $d+1$ point step-two progression. If there is one unmatched grid point then $k\ge2d+2$ and use whichever of the two parities avoids it. Center the target interval at zero. The difference has absolute value $2^d|c|\le2^d$, and equality forces the values to alternate $1,-1$. Up to a sign and a translation, this uniquely determines
\[
 H(x)=L_d(x/2),\qquad L_d(z)=\sum_{j=0}^{d}(-2)^j {z\choose j}.
\]
At $z=1/2$ the first four terms sum to $-1$ and all further terms are strictly negative. The interpolation symmetry is $L_d(d-z)=(-1)^dL_d(z)$. For $d\ge4$ the two distinct interior grid points one unit from either end are both unmatched, a contradiction.

The remaining general case is $u=2,\ k=2d$, where all grid points match. For $N=2d$ let $W(x)=(x)_{\underline d}(x-N)_{\underline d}$ and $R=d!\Delta^dW/(2d)!$. This is monic of degree $d$. The consecutive zeros of $W$ at $0,\dots,d-1$ and $N,\dots,N+d-1$ give discrete summation by parts on $0,\dots,N-1$. Thus $R$ is orthogonal there to the polynomials of degree below $d$. Applying summation by parts to $R$ itself and using Vandermonde's convolution gives
\[
 \sum_{x=0}^{N-1} R(x)^2=\frac{(d!)^4}{(2d)!}{N+d\choose 2d+1}.
\]
Since the leading coefficient of $H$ has magnitude at least $1/d!$, its mean square is at least
\[
 T_d=\frac{(3d)!\,d!}{2(2d+1)((2d)!)^2}.
\]
Here $T_7=323/286>1$ and $T_{d+1}/T_d=3(3d+1)(3d+2)/(4(2d+1)(2d+3))>1$ for $d>1$. This excludes $d\ge7$.

The finite graph cases are $r=3,d=2,3,\,2d\le k\le3d+1$; $r=3,d=4,5,6,\,k=2d$; and $r=4,d=2,\,6\le k\le9$. For each case I selected every possible single grid exception, interpolated on the first $d+1$ other grid points over every target-value assignment, and tested $k+\deg\operatorname{sqf}(\prod_{b\in B}(H-b))-2\#\{i\in A:H(i)\in B\}\le1$. There were zero qualifying polynomials. For $d=1$, positivity and the ordering at unbounded starts force the slope at least one. Equal root supports up to a single exception require $H^{-1}(B)\subseteq A$ since $k\ge r$. The grid spacing forces the slope at most one. The resulting translates differ by at most one, and the blocks overlap.

**Quadratic earlier coordinate.** The first coordinate has positive leading coefficient if it tends to positive infinity. Complete its square over $\mathbb Q$ and use $s=t-h$ as parameter. The first root fibres are $s=\pm\sqrt{q_i}$, where the $q_i$ form a rational increasing arithmetic progression. Write $g(h+s)=E(s^2)+sJ(s^2)$. If $J=0$ the later coordinate is a rational polynomial in the first. For $J\ne0$, rationality of both coordinates forces $s$ rational whenever $J(s^2)\ne0$. If $q_i$ is not a rational square, its two distinct conjugate parameter points must map to the same integral target level. Otherwise, by conjugacy, both would be unmatched. Thus $J(q_i)=0$ at every nonsquare. We obtain
\[
 k-Q(k)\le\lfloor(d-1)/2\rfloor,\qquad (r-1)d\le2k,\qquad d=\deg g.
\]
The second inequality counts the two root supports as in the graph case. In particular $d\le k$ and $Q(k)>\lfloor k/2\rfloor$ is necessary. For $10\le k\le52$ the cited theorem excludes this. For $k=12a+b>52$ take consecutive groups of 12 to obtain $Q(k)\le5a+\min(b,5)\le\lfloor k/2\rfloor$. Degrees below 2 cannot yield a later coordinate eventually larger than a positive quadratic. For $d=2$ both finite zero sets are centrally symmetric. If their centers coincide, $g$ is affine in $f$. If their centers differ and one set is the other plus one point, each is an arithmetic progression. Indeed composing the two reflections translates the smaller set onto itself with a single endpoint removed and another added. Decomposing it into runs along that translation gives just one run. For the quadratic coordinate the distinct squared radii of such a progression cannot form the required arithmetic progression of length at least three, since the gaps between consecutive squared radii strictly increase. Equal finite sets cannot have different centers.

For higher degrees the inequalities leave only the following cases:
\[
\begin{array}{c|l}
r&(k,d)\\ \hline
3&(3,3),(4,3),(5,3),(4,4),(5,4),(5,5),(6,5),(6,6),(7,7),(8,7),(8,8),(9,9)\\
4&(5,3).
\end{array}
\]
A fibre is called full if every one of its distinct first-coordinate roots lies in the second zero set. At most one fibre is not full.

**Cubic with only three full fibres.** This case can occur at $(r,k,d)=(3,3,3)$ or $(3,4,3)$. At $k=3$ the two support sizes must be 6 and 7. At $k=4$ with only three full fibres the larger quadratic support has size 8, and the cubic support has size 7. In both cases the cubic takes only its minimum seven distinct preimages over $\{-1,0,1\}$ and both finite critical points, counted with multiplicity, map into that set.

A cubic with a double critical point is an affine transform of $s^3$. The inverse images of the two levels besides its critical value each give a nonreal conjugate pair, and the pairs have different real parts. In a real quadratic all nonreal fibres have real part equal to its vertex. A single unmatched point cannot remove one member of a nonreal conjugate pair because both supports are closed under complex conjugation. This excludes the cube.

For a cubic with distinct critical values, both are real and the cubic is an affine normalization of $T_3(s)=4s^3-3s$, with real scale and shift of the variable. If the critical values are adjacent, normalize the three levels to $-1,1,3$ using a sign if necessary. The first two levels have four rational preimages $\pm1,\pm1/2$. The third has an irrational real root $c$ and a complex conjugate pair of real part $-c/2$. A compatible quadratic must be symmetric about $-c/2$, so at least three of the rational preimages must have distinct irrational real partners. Only $c$ and at most one extra point are available. If the two critical values are the endpoints, the seven points are $0,\pm1/2,\pm\sqrt3/2,\pm1$. Their set is symmetric and is not an arithmetic progression. By the reflection argument its center must agree with the quadratic center. The only point which may be deleted alone is 0, leaving squared radii $1/4,3/4,1$ outside arithmetic progression. A point cannot be added alone at the center since 0 is present.

**Exact small interpolation.** In every other case choose $n=\max(d,4)$ full indices $I$. When $k=d$ ramification gives $|Z_g|\ge2d+1>2k-1$, so every quadratic fibre must be full and there must be $2k$ distinct quadratic roots. Otherwise $k\ge n+1$, with the sole additional case $k=n=4,d=3$ already treated above if a fibre fails to be full. After a real affine change set the parameter to $t$, and let $z=t^2+p$; the earlier roots occur at $z=i$ for $0\le i<k$. If the two later-coordinate outputs at the two roots of a full fibre are $a_i,b_i\in B$, then their sum and squared difference have the forms
\[
 M(i)=a_i+b_i,\quad \deg M\le\lfloor d/2\rfloor,\qquad
 D(i)=(a_i-b_i)^2,\quad D(z)=w(z-p)J_0(z)^2,\quad w>0.
\]
Here $D$ and $M$ have rational coefficients, $J_0$ may be taken rational and monic, and $\deg D\le 2\lfloor(d-1)/2\rfloor+1$. Although normalizing the scale of $t$ can introduce a square root in the odd part, its square has rational coefficients. The original rational fibres used in the square-counting step preceded this normalization.

The following mathematical pseudocode specifies the complete finite test. Interpolation, squarefree decomposition and gcd use exact rational arithmetic or the real quadratic extension generated by $\sqrt w$. Distinct-root counts are degrees of squarefree parts. The sign of $\sqrt w$ can be chosen positive because changing $t$ to $-t$ simply reflects both supports.

~~~text
for every choice of n full indices I:
    V(z) = product(z-i for i in I)
    for every D_i independently in {(a-b)^2 for a,b in B}:
        D0 = degree < n interpolant of the D_i
        if 2*floor((d-1)/2)+1 < n:
            candidates = {D0}
        else:
            candidates = {D0 - D0'(i)/V'(i) * V for i in I with D_i = 0}
        for D in candidates:
            retain exactly positive-leading w(z-p) J0(z)^2 with the permitted degree
            for every M_i in {a+b for a,b in B with (a-b)^2 = D_i}:
                M = degree < n interpolant of the M_i
                discard if deg M > floor(d/2)
                G(t) = (M(t^2+p) + sqrt(w)*t*J0(t^2+p))/2
                discard if deg G is not d
                U(t) = product(t^2+p-i for 0 <= i < k)
                W(t) = product(G(t)-b for b in B)
                test deg(sqf(U)) + deg(sqf(W)) - 2*deg(gcd(sqf(U),sqf(W))) <= 1
~~~

When the upper degree bound equals $n$, the interpolation leaves one free coefficient. In every such case $Q(k)<n$, so at least one full fibre is a nonsquare in the original parameter, forcing $D(i)=D'(i)=0$. This proves the list of candidates for that coefficient is exhaustive. All tests gave zero matches. For degrees at least five the numbers surviving the squarefree-shape test (counted over choices of $I$ and sampled squared differences, with $B=\{-1,0,1\}$) were respectively $1,4,0,0,0,0,0$ at $(k,d)=(5,5),(6,5),(6,6),(7,7),(8,7),(8,8),(9,9)$. At $(6,5)$ the only compatible mean polynomial led to $G(t)=t(t^2-5)(t^2-2)/4$. The two residual supports have defining factors $t^2-3$ and $t^6-9t^4+20t^2-4$, with eight distinct roots in total. For $(r,k,d)=(3,5,3)$ the near miss $G(t)=t(t^2-3)/2$ leaves the two roots of $t^2-2$ unmatched.

### Gaps

The proof concerns fixed polynomial graphs and polynomial parametrizations with earlier coordinate of degree at most two. The online finiteness question also allows sequences without a common algebraic curve and higher-degree curves. Priority of the polynomial exclusions has not been established.

## What survives in higher-degree polynomial and Laurent parametrizations?

### Takeaway

For polynomial parametrizations, equal coordinate degrees and unequal block lengths are impossible. Equal block lengths and equal degrees require a restrictive divisibility condition on the ratio of leading coefficients. In particular every prime-power degree fails. For Laurent parametrizations with two real poles, all integral ratios of pole orders are impossible in the catalog's length order, including equal pole orders. Exact low-degree tests also exclude polynomial degree pairs $(3,4)$ and $(3,5)$.

### Cited Findings

- The arithmetic-progression pullback lemma and the classification of the diagonal conic are proved in the accompanying research. A polynomial pulling at least two complex values back to a single complete arithmetic progression has degree at most two. [Geometric results](../../reports/Erdos%20931%20-%20polynomial%20graphs%20and%20conics.md) · [Detailed pullback argument](sunflower_and_pell_review.md)
- Pakovich's common-composition theorem applies to two polynomials with exactly identical marked preimages when the common set has at least the least common multiple of the degrees. The arguments below also treat a possible unmatched point in the polynomial case. [Pakovich, Theorem 3.1](https://pakovich.github.io/sp.pdf)

### Inferences

**Equal coordinate degrees on the polynomial line.** Write $f,g\in\mathbb Q[t]$ with common degree $d$, and $a=\operatorname{lc}(g)/\operatorname{lc}(f)$. On an unbounded branch of ordered positive starts one has $a\ge1$. Newton's identities show that the mean value of $g(t)$ over the $d$ roots of $f(t)=i$, including multiplicities, is $ai+b$ with constant $b$: the polynomial $g-af$ has degree below $d$ and its root sum is independent of the constant coefficient of $f-i$. All but at most one first fibre are full. Its values there belong to the second grid. The span of the full first marks is at least $k-2$, so $a(k-2)\le r-1$. Equality forces $g=af+b$. Indeed the two extreme full fibres each have mean equal to an endpoint of the second grid, forcing every individual value in its fibre to equal that endpoint. The two fibres furnish at least $d+1$ distinct zeros of the degree-$<d$ polynomial $g-af-b$. Thus no ordered example with $k>r$ is possible.

Let $k=r$. If $a=1$, the same argument on the entirely full side gives an affine relation, since at most one side has an unmatched point. For $a>1$ the first-support exception must be a first-grid endpoint. The other $k-1$ first fibres are consecutive and full, and all reverse fibres are full. Write $a=u/v$ in lowest terms. For each $j\ge1$ the trace $\sum_{f(t)=i}\binom{g(t)}{j}$ is a polynomial in $i$ of degree $j$ with leading coefficient $d a^j/j!$. Polynomiality follows from symmetric polynomials, and the leading coefficient follows since $g(t)/f(t)\to a$ on every branch at infinity. Its $j$-th finite difference on $j+1$ consecutive full fibres is an integer, so $d a^j\in\mathbb Z$ for $j\le k-2$. The reverse argument gives $d/a^j\in\mathbb Z$ for $j\le k-1$. Consequently
\[
 1<\frac uv<\frac{k-1}{k-2},\qquad u^{k-1}v^{k-2}\mid d .
\]
In particular $u\ge k$, $v\ge k-1$, and $d\ge k^{k-1}(k-1)^{k-2}$. A prime-power $d$ cannot work since the coprime integers $u$ and $v$ would both exceed one. The smallest degree that survives these necessary conditions is $18$, at $k=3$.

**A uniform grid bound for birational polynomial parametrizations.** Write $m=\deg f\le n=\deg g$ and $g_0=\gcd(m,n)$. On a nonlinear image each of $f',g',(f-g)',(f+g)'$ is nonzero. Sort the shared real marked parameters. Except for at most one interval containing the single unmatched parameter, two adjacent parameters in this list have their $f$-values differing by $-1,0$ or $1$, and likewise for $g$. The intermediate value theorem gives this bound since all intermediate integers belong to the corresponding grid. Each good interval therefore contains a zero of one of the four derivatives by Rolle's theorem. Their degree sum is at most $m+3n-4$, giving at most $m+3n-2$ shared real parameters.

Every nonreal shared parameter $t$ yields a different ordered pair $(t,\overline t)$ at which the two divided differences $(f(t)-f(s))/(t-s)$ and $(g(t)-g(s))/(t-s)$ vanish. Birationality precludes a common curve component, as a generic point on the parametrized curve has only one parameter. Bézout gives at most $(m-1)(n-1)$ intersections counted in the projective plane. The $g_0-1$ distinct common nontrivial roots of unity give that many points $[\zeta:1:0]$ already at infinity. Counting finite common marked parameters from below by total finite ramification yields
\[
 \max\{(k-1)m,(r-1)n\}\ \le\ mn+2n-g_0.
\]
In particular the later block length is at most $m+2$ independent of $n$.

**A cubic first coordinate.** When $m=3$, the cases $n=4,5$ can be checked completely. The target bound leaves $r=3,4,5$ and
\[
 \left\lceil (r-1)n/3\right\rceil\le k\le 1+\left\lfloor rn/3\right\rfloor,\quad k\ge r .
\]
Coprimality of $3,n$ makes the parametrization birational. The monic-in-$x$ implicit polynomial has the form $F(x,y)=c y^3+a_2(x)y^2+a_1(x)y+a_0(x)$, with $\deg a_i\le\lfloor(3-i)n/3\rfloor$, $a_0$ monic of degree $n$, and $c<0$ on an ordered positive branch. These weighted bounds follow by taking the resultant under a single pole with orders $3,n$. Each column $Q_j(x)=F(x,j)$ is monic of degree $n$. Its root sum is independent of $j$. All columns except at most one split on $A=\{0,\ldots,k-1\}$. The one potentially exceptional column consists of roots from $A$ and one other root, whose value is fixed by the root sum and its assigned multiplicity.

Here is the finite procedure used. Enumerate the multisets of the $n$ column roots with their common sum. At three consecutive column marks interpolate the coefficients of $F$ as polynomials in $y$, leaving the single free summand $c(y-j_1)(y-j_2)(y-j_3)$. Enforce the displayed weighted degrees on their coefficients. The remaining columns must be among the already enumerated monic polynomials. At every full row $i$, the specialization $F(i,y)$ must be $c$ times a monic cubic with all roots in the $r$ later marks. Test its values at the known columns, treating every possible single exceptional row in turn if all columns were full. For each fixed surviving $c<0$ test the odd squarefree part of $\operatorname{disc}_y F(x,y)$. Its degree must be at most two since the cubic polynomial $x=f(t)$ defines the same degree-three function field and its finite discriminant is quadratic in $x$, up to a square factor.

At $n=4,\ r=3$ this left $32,29,5$ fixed-or-free candidates for $k=3,4,5$. No fixed negative $c$ passed the discriminant test. At $r=4$, only two candidates appeared at each of $k=4,5$ and none at $k=6$; all four discriminants were squarefree octics. At $r=5$ no candidate survived for $k=6,7$. At $n=5,\ r=3$, the corresponding counts were $40,23,6$ at $k=4,5,6$ and again no fixed negative $c$ passed. At $r=4$ no candidates survived for $k=5,6,7$ and at $r=5$ none survived for $k=7,8,9$.

All free coefficients occurred with three identical monic columns $Q$ and $r=3$. Thus $F=Q(x)+c(y^3-y)$ after centering the later grid. Its $y$-discriminant is proportional to $Q(x)^2-u^2$ for some $u>0$. For the odd squarefree part to have degree at most two, all $n-1$ criticals of $Q$ must be simple and lie over $\pm u$. This follows because a root of multiplicity $e$ decreases the odd-root count by $2\lfloor e/2\rfloor$, at most $2(e-1)$ with equality only for $e=1,2$. Hence $Q$ has $n$ distinct rational roots, since its complete zero set was on the grid. The two leftover simple roots $w_1,w_2$ of $Q^2-u^2$ give the polynomial identity $(x-w_1)(x-w_2)Q'(x)^2=n^2(Q(x)^2-u^2)$. Affinely scaling $w_1,w_2$ to $\pm1$ yields Chebyshev's differential equation after differentiation, so the normalized polynomial is $\pm T_n$. Ratios of three successive gaps of its roots give $(\delta_{j-1}+\delta_{j+1})/\delta_j=2\cos(\pi/n)$; this is an algebraic integer strictly between one and two for $n\ge4$, while rational roots would make the ratio rational. This eliminates the pencils.

**Arbitrary Laurent coefficients with integer-related pole orders.** On the rational parameter line, let $f$ have equal pole order $m$ at the real points $0,\infty$ and $g$ have equal pole order $n=bm$ there. Both are real Laurent polynomials. Infinitely many integer witnesses require exact equality $f^{-1}(A)=g^{-1}(B)$, since an unmatched point plus the two points at infinity would imply finiteness by Siegel. Put $c_S$ for the midpoint of an interval $S$ with outer radius $R_S$ and inner radius $\delta_S$. The positive-leading quadratic of maximum leading coefficient among polynomials bounded in absolute value by one on $S$ is
\[
 P_S(x)=\frac{2(x-c_S)^2-R_S^2-\delta_S^2}{R_S^2-\delta_S^2}.
\]
It takes $+1$ at the two endpoints and $-1$ at the one or two innermost nodes. Alternating signs at three ordered nodes prove optimality and uniqueness. More generally the extremal polynomial of degree $e$ is unique and alternates sign with magnitude one on at least $e+1$ nodes when the finite ordered real set has at least $e+1$ points. This follows from the ordinary real Chebyshev alternation theorem for monic minimization of the sup norm.

First suppose $k\ge2b+1$. Let $H$ be the extremal polynomial of degree $2b$ on $A$ and let $J=P_B$ on $B$. The average of $J(g(t))$ over a complete $f(t)=x$ fibre is a polynomial in $x$, of degree at most $2b$. Indeed the function field trace can have a pole only at infinity. Of the $2m$ branches above infinity, $m$ approach zero and $m$ approach infinity, yielding leading coefficient
\[
 \operatorname{lc}(J)(\lambda_0^2+\lambda_\infty^2)/2,\qquad
 \lambda_i=\lim_{t\to i}g(t)/f(t)^b\in\mathbb R^\times .
\]
The trace is bounded by one on $A$. The reverse trace of $H(f)$ over each $g$-fibre likewise has degree at most two, is bounded by one on $B$, and has leading coefficient $\operatorname{lc}(H)(\lambda_0^{-2}+\lambda_\infty^{-2})/2$. Multiplying the two extremal bounds and using the arithmetic-geometric mean inequality forces equality. Both traces are their extremal polynomials, and $\lambda_0^2=\lambda_\infty^2=\operatorname{lc}(H)/\operatorname{lc}(J)$.

At each of $2b+1$ alternating extremal nodes of $A$, every value of $J(g)$ in the fibre equals the mean $H(f)$, because all lie in $[-1,1]$. Riemann–Hurwitz leaves total ramification $2m$ away from the two poles of the degree-$2m$ map $f$. Those complete fibres therefore contain at least $(2b+1)2m-2m=4bm$ distinct zeros of $L=J(g)-H(f)$. Its leading terms cancel at both poles, giving total pole order at most $4bm-2$. Hence $L$ vanishes identically. For $b=1$ this is a conic relation between the two coordinates, already excluded. For $b>1$, set $T=J(B)$. Symmetry around $c_B$ gives $J^{-1}(T)=B$. Consequently $H^{-1}(T)=A$ by the identity, equality of marked supports and surjectivity of $f$. Since $|T|\ge2$, the arithmetic-progression pullback lemma gives $\deg H\le2$, contradicting $2b>2$.

It remains to handle $k<2b+1$. Counting distinct marked fibres gives $k\ge b(r-1)$, so $k=2b$ and $r=3$. Equality forces every first marked fibre to be simple and all finite critical points of $g$ to be marked. Write $P(x)=\prod_{i\in A}(x-i)$ and $Q(y)=\prod_{j\in B}(y-j)$. The Laurent function $Q(g)/(t g')$ has simple zeros at exactly the common marked supports and poles of order $2n$ at both ends. It thus equals a nonzero constant times $P(f)$, which has precisely the same divisor. This constant equals $+\lambda_\infty^2/n$ at infinity and $-\lambda_0^2/n$ at zero, since $tg'/g$ tends to $n$ and $-n$ respectively. This contradicts realness of the two nonzero ratios.

If the pole ratio is not integral, write $a=m/\gcd(m,n),\ b=n/\gcd(m,n)$. Under $r\ge2a+1,\ k\ge2b+1$, the same extremal trace proof gives a relation $H(f)=J(g)$ with degrees $\deg H=2b$, $\deg J=2a$. Its proof uses the two real limiting ratios $g^a/f^b$ and $2b+1$ alternating nodes for $H$. The special reduction $J^{-1}(J(B))=B$ used above was proved for quadratic $J$.

### Gaps

These degree and pole-order exclusions do not establish the catalog's finiteness assertion. Primitive polynomial parametrizations with mixed degrees and two-pole Laurent maps with nonintegral pole ratio remain possible outside the cases covered.

**An explicit degree bound for every cubic first coordinate.** Let $n>3$ and $r\in\{3,4,5\}$. For each later marked fibre, make a multiset of its $n$ first-coordinate values, counted with ramification multiplicities of the later coordinate. Its power sums through $L=\lceil n/3\rceil-1$ are independent of the later mark: the degree of $f^h$ is $3h<n$, and Newton's identities give a constant trace. All values lie in the first grid except at most one distinct exceptional value $c$ in one fibre. This exceptional value is rational because its parameter is fixed by every Galois automorphism. If $e$ is its multiplicity, the moment of order $L$ implies $ec^L\in\mathbb Z$ by comparison to a wholly integral fibre. Therefore its reduced denominator to the $L$-th power divides $e\le n$. It is an integer whenever $2^L>n$.

Put $h=2\lfloor L/2\rfloor$. The centered even moment gives $|c-(k-1)/2|\le n^{1/h}(k-1)/2$ for $h\ge2$. Translating the resulting integer support to start at zero, the difference of any two column histograms has generating polynomial $W(z)$ of degree at most
\[
 D=\frac{(k-1)(1+n^{1/h})}{2}\le
 \frac{\lfloor rn/3\rfloor(1+n^{1/h})}{2}.
\]
Its coefficient $\ell_1$ norm is at most $2n$ and $(z-1)^{L+1}$ divides it by the matching moments. At a primitive $p^e$-th root of unity $\zeta$, the absolute norm of $1-\zeta$ is $p$. Thus $\Phi_{p^e}$ also divides $W$ whenever $p^{L+1}>(2n)^{\varphi(p^e)}$. If $L+1$ plus the degrees of these distinct cyclotomics exceeds $D$, every such difference must vanish. All columns then coincide. For $r>3$ polynomial interpolation contradicts the cubic $y$ degree of the implicit equation. For $r=3$ the common columns give the separated equation $Q(x)+c'(y^3-y)=0$ eliminated by the discriminant argument above for every $n\ge4$. This also applies if $3\mid n$ for a primitive birational parametrization: the implicit polynomial still has $y$-degree three with constant cubic coefficient.

The criterion leaves $n\le114$ for $r=3$, $n\le192$ for $r=4$, and $n\le216$ for $r=5$. I checked $4\le n<600$ by exact integer powers and covered $600\le n<6000$ in consecutive ranges $[a,b]$ of length 100. In the range test, use $L=\lceil a/3\rceil-1$, $K=\lfloor rb/3\rfloor$ and base $2b$ in the norm comparisons. The exact final test, with $D_0$ the total degree of the guaranteed divisors, is $2D_0>K$ and $(2D_0-K)^h>bK^h$. All the length-100 ranges passed. For $n\ge6000$ take $x=n/6\ge1000$. The explicit inequalities $\pi(x)>x/\log x$ and $\pi(x/2)<1.25506(x/2)/\log(x/2)$ leave at least 40 primes in $(n/12,n/6]$. Each exceeds $\sqrt{2n}$ and satisfies the norm test. Their degrees already total more than $3n$, while $D\le(5n/3)(1+2)/2<3n$. [Rosser and Schoenfeld, Corollary 1](https://doi.org/10.1215/ijm/1255631807)

The remaining degrees below these bounds still require exclusion or an explicit family. The degree bound by itself is a necessary condition only.

**The first nonintegral Laurent pole ratio.** For $(m,n)=(2,3)$ the ordered question also has a negative answer to the existence of an infinite family on any such fixed curve. If the parametrization is not birational, its degree is two, dividing both projective map degrees $4,6$. If the two parameter poles have different images on the normalization, their ramification index would have to be two at each, inconsistent with the later pole order three. If the poles have the same image, that image is a polynomial curve of degrees $(2,3)$ as treated above.

In the primitive case let $E$ be the exact common marked set. On the two real components of the parameter torus, the adjacent-mark Rolle argument bounds its real points by $2m+6n+2=24$, counting finite criticals of the four Laurent functions $f,g,f-g,f+g$. A generic affine line meets the parametrized plane curve in six points, so its arithmetic genus is ten. Both poles map to $[0:1:0]$ in coordinates $[f:g:1]$. There each branch has local coordinates $(f/g,1/g)$ of orders $(1,3)$ and is smooth. Their contact has order at least three, leaving an affine genus budget of at most seven. Nonreal marked parameters occur in conjugate pairs on the distinct branches of real singularities and number at most $14$. Thus $|E|\le38$, and $2m(k-1),2n(r-1)\le38$. Also $2m(k-1)\le 2nr$ and $2n(r-1)\le 2mk$.

For $r\ge5$ and $k\ge7$ the extremal trace identity above has outer degrees six and four. Every possible pair of lengths appears in the following list:
\[
 (k,r)=(7,5),(8,5),(8,6),(9,6),(10,6),(9,7),(10,7).
\]
For each pair choose the extremal polynomials $H(x),J(y)$ by interpolating the values $\pm1$ on every alternating subset of seven, respectively five, grid nodes and retaining the positive-leading candidate bounded by one on the remaining nodes. In all seven cases $\operatorname{disc}_y(H(x)-J(y))$ has odd squarefree part of degree six. A quartic field extension from a Laurent map with two double poles has finite ramification exactly four and hence cannot have six odd discriminant roots. In fact the two grid image sets already differ for the last four pairs. At $(k,r)=(6,5)$ the cardinality identity $4k=6(r-1)$ forces unramified first fibres and complete finite ramification of $g$ above the second grid. The same signed divisor argument compares the two ends using $g^4/f^6$, which is positive at both.

For $r=3,4$, the monic-in-$x$ implicit polynomial $F$ has degrees six in $x$ and four in $y$, and its coefficient of $y^j$ has $x$ degree at most $\lfloor(12-3j)/2\rfloor$. This follows from either branch at infinity and the resultant. Every column $F(x,j)$ is a monic sextic with all six roots taken from the $k$ earlier integers, including multiplicity. The coefficient of $x^5$ is independent of $j$. Every row is a constant $C\ne0$ times a monic quartic split on the $r$ later integers. An infinite set of integer points forces its irreducible plane image to be defined over $\mathbb Q$, so the monic normalization gives $C\in\mathbb Q$.

For $r=4$, enumerate the four sextic columns, impose the weighted coefficient bounds by interpolation in $y$, and add the remaining free term $C\prod_{j=0}^3(y-j)$. At every earlier node $i$, the row evaluation vector $(F(i,0),\ldots,F(i,3))$ must equal the corresponding vector for $C$ times one of the monic split quartics. At $k=5,6,7$ respectively this leaves five, one, zero free pencils and no fixed $C$ with admissible real leading terms. In every pencil all columns are an identical $Q(x)$ with its full zero set equal to the earlier grid. Thus $F=Q(x)+C\prod_{j=0}^3(y-j)$ with $C<0$ necessary for unbounded real solutions. Let $o(P)$ count the distinct roots of odd multiplicity of $P$. A simple critical point above a target of the quartic contributes one branch index above each odd-multiplicity preimage of the corresponding $Q$ target. The two critical levels of the quartic are $9/16$ once and $-1$ twice. Consequently $o(Q-u_1)+2o(Q-u_2)\le4$ for $u_1>0,\ u_2<0$. If $o(Q-u_2)=2$, then $Q-u_1$ is a monic square and $Q$ has no real roots. If $o(Q-u_2)=0$, write $Q-u_2=S^2$ and observe that the cubic $S$ pulls $\{\pm\sqrt{-u_2}\}$ back exactly to the earlier grid. The pullback lemma excludes this.

For $r=3$ center the later grid as $-1,0,1$. The three columns determine $F$ up to $(y^3-y)(Cy+L(x))$ for a linear $L$. At every full row $L(i)/C$ is the negative sum of its four integral roots, so enumerate its integral affine possibilities in $[-4,4]$. Testing the three row values against all split quartics leaves $2,2,0$ fixed-coefficient candidates at $k=3,4,5$, respectively, that have compatible leading terms. Every irreducible fixed candidate has more than four odd discriminant roots. The $50,30,15$ free pencils all have identical columns $Q$ and take the form $F=Q+C(y^3-y)(y+e+s x)$. For every marked $i$ the fourth row root $-e-si$ must lie in $\{-1,0,1\}$. Hence $s=0$ except for $k=3$, where $s=\pm1$ is also possible after centering both grids.

For $s=0,\ e=\pm1$, the quartic $(y^3-y)(y+e)$ has three distinct simple finite critical values. The odd-root counts of the corresponding three shifted sextics total at least $18-2(6-1)=8$, exceeding the available finite ramification four. For $s=e=0$ the condition is $o(Q)+2o(Q-C/4)\le4$ with $C<0$. These counts are even. If $o(Q)=0$, then $Q$ is a square, and $Q-C/4$ has six simple roots: all critical points of the real-rooted $Q$ are real and its values are nonnegative there. If $o(Q)=2$, the inequality forces $o(Q-C/4)=0$, while the required total equals four and would instead be two. If $o(Q)=4$, then $Q-C/4$ is a square, giving the excluded cubic pullback of two targets to the grid. In the $o(Q)=2$ case the equality follows because these are all branch levels of the quartic; normalizing the fibre product contributes exactly the indicated ramifications.

For $k=3$ and $s=\pm1$, symmetries reduce to $F=(x+1)^\alpha x^\beta(x-1)^\gamma+C(y^3-y)(y+x)$, with $\alpha+\beta+\gamma=6$, all positive, and $\alpha\ge\gamma$. For each triple, take the odd squarefree part $D(x,C)$ of $\operatorname{disc}_y F$ over $\mathbb Q(C)$ and clear coefficient denominators. The generic degrees for $(\alpha,\beta,\gamma)=(1,4,1),(2,3,1),(2,2,2),(3,2,1),(3,1,2),(4,1,1)$ are $16,14,12,14,14,16$, respectively. Factor the leading coefficient times $\operatorname{disc}_x D$ as a polynomial in $C$ and inspect its negative rational roots, also checking the denominators used in taking the squarefree part. Only $(2,2,2), C=-4$ yields a negative rational specialization with a collision. Recomputing the original discriminant there still leaves more than four odd roots. This exhausts the free pencils.




