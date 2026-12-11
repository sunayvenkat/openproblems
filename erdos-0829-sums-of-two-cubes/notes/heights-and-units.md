# Local congruences, cubic determinants and Erdős problem 829

## What restrictions do the prime powers of the right-hand side impose?

### Takeaway

Write \(R(n)=\#\{(x,y)\in\mathbb Z_{\ge0}^2:x^3+y^3=n\}\) for \(n>0\). Local projective directions impose one congruence for each inert or ramified prime, and at most three for each split prime. These congruences also apply to solutions with a nontrivial common factor. [Formal problem](https://conjectures.io/problems/erdos829-erdos-829)

### Cited Findings

- Stewart’s Theorem 1 estimates the number of **primitive** integral solutions of a binary Thue equation of degree \(r\), with a bound exponential in the number of prime divisors of a selected divisor of the right-hand side. For a fixed form, coprimality of the selected divisor with the discriminant removes the local discriminant correction. The sufficient size there is on the scale \(n^{2/r+\epsilon}\). Stewart includes reducible forms of nonzero discriminant. [Stewart, pp. 795–796](https://uwaterloo.ca/pure-mathematics/sites/default/files/uploads/documents/s0894-0347-1991-1119199-x_0.pdf)

### Inferences

Let \(p^e\Vert n\), \(a=v_p(\gcd(x,y))\), \((u,v)=(x,y)/\gcd(x,y)\), and \(E=e-3a\). For \(p\ne3\), define \(m_p=p^{e-2\lfloor e/3\rfloor}\). Every solution admits a label \(\zeta\in\mathbb Z_p\), with \(\zeta^3=-1\), such that \(x\equiv\zeta y\pmod{m_p}\). Indeed, if \(E>0\), then \(v\) is a unit and \(u/v\) is a root of \(T^3+1\) modulo \(p^E\). All such roots are simple and lift to \(\mathbb Z_p\), so \(v_p(x-\zeta y)\ge a+E=e-2a\). If \(E=0\), both coordinates are divisible by \(m_p=p^{e/3}\) and any label works. There is one possible label when \(p\equiv2\pmod3\), and there are three when \(p\equiv1\pmod3\).

For inert \(p\), the primitive cofactor \(q=u^2-uv+v^2\) is a unit at \(p\). Thus the complete local description of the sum is \(v_p(x+y)=e-2a\). For \(p=3\), if \(3\mid u+v\), then \(uv\) is a unit and \(q=(u+v)^2-3uv\) has valuation exactly one. Otherwise both factors are units. Consequently \(E=1\) is impossible. If \(E=0\), then \(v_3(x+y)=a\). If \(E\ge2\), then \(v_3(x+y)=e-2a-1\). In particular \(v_3(n)=1\) precludes a representation. For all other \(e\), the exponent guaranteed in \(x+y\) is

\[
L(3j)=j,\qquad L(3j+2)=j+1,\qquad L(3j+1)=j+2\quad(j\ge1\text{ in the last case}).
\]

Write \(n=3^e n_+n_-\), with the subscripts denoting its split and inert parts. Let \(d_-\) be the cube-free kernel of \(n_-\), in which exponents are reduced modulo three. Every root sum is a multiple of \(A=3^{L(e)}n_-^{1/3}d_-^{2/3}\). Since \(n^{1/3}\le x+y\le(4n)^{1/3}\), with at most two representations of any given sum,

\[
R(n)\le 2+2(4^{1/3}-1)\left(\frac{n_+}{d_-^2 3^{3L(e)-e}}\right)^{1/3}.
\]

For any fixed \(M\ge1\), varying the part supported at inert primes and 3 through cube multiples admits a finite description. Let \(t\) have prime factors only in that set. The local formulas give \(t\mid x+y\) whenever \(x^3+y^3=Mt^3\). Dividing by \(t\) bijects the solutions with rational pairs \((U,V)\ge0\) satisfying \(U^3+V^3=M\), integral \(s=U+V\), and common denominator dividing \(t\). Enumerate the integers \(M^{1/3}\le s\le (4M)^{1/3}\), retain those for which \((4M/s-s^2)/3\) is a rational square, and recover \(U,V\) as half the sum and difference. The resulting finite list of denominators is valid for every such \(t\).

### Gaps

The number of distinct local labels grows with the number of selected split primes. The global compatibility imposed by the cubic is only partly accounted for below.

## How far do the archimedean and p-adic determinant arguments reach?

### Takeaway

Choose any set \(J\) of prime divisors of \(n\), omitting 3. Put \(D=\prod_{p\in J}m_p\), and let \(k\) be the number of split primes in \(J\). The following bound is unconditional, with an absolute implied constant:

\[
\boxed{R(n)\ll3^k\log(2n)\left[1+\left(\frac{\sqrt n}{D}\right)^{2/9}\right].}
\]

In particular, on a family where \(D\ge\sqrt n/(\log n)^A\) is achieved using \(k\le B\log\log n\), the required polylogarithmic bound holds with exponent \(1+2A/9+B\log 3\) for fixed nonnegative \(A,B\). This proof combines a local branch of the cubic with real interpolation. [Bombieri and Pila, determinant method](https://people.maths.ox.ac.uk/pila/Ovals.pdf) · [Stewart’s selected-divisor result for primitive solutions](https://uwaterloo.ca/pure-mathematics/sites/default/files/uploads/documents/s0894-0347-1991-1119199-x_0.pdf)

### Cited Findings

- Andrews’ two-dimensional convex lattice point bound gives order \(1+V^{1/3}\) for the number of vertices of a lattice polygon of area \(V\), in units of its fundamental parallelogram. [Andrews, 1963](https://doi.org/10.1090/S0002-9947-1963-0143105-7)
- Bombieri and Pila use vanishing interpolation determinants to place short pieces of a real algebraic arc on a second algebraic curve. [Original article](https://people.maths.ox.ac.uk/pila/Ovals.pdf)

### Inferences

#### Elementary lattice bound

There are at most \(3^k\) combined label choices. Fix one. The Chinese remainder theorem puts the solutions in a single lattice \(x\equiv b y\pmod D\) of covolume \(D\). Write \(H=n^{1/3}\). Split the real arc according to which coordinate is smaller. On either part it is parametrized, up to switching the coordinates, by \((Ht,H\phi(t))\), where \(0\le t\le2^{-1/3}\) and \(\phi(t)=(1-t^3)^{1/3}\). For three points with parameters in an interval of length \(\ell\), their affine determinant has magnitude \(O(H^2\ell^3)\) by the bounded second derivative of \(\phi\). Distinct triples have nonzero determinant by strict convexity, and the lattice forces the determinant to be divisible by \(D\). Taking \(\ell=c\min(1,(D/H^2)^{1/3})\) bounds each interval by two points. This gives \(R(n)\ll3^k[1+(n^{2/3}/D)^{1/3}]\), also an immediate application of Andrews’ theorem to the convex hull.

#### Cubic determinant at the selected primes

Fix \(d\ge2\) and \(r=3d\). Modulo \(F=x^3+y^3-n\), the polynomials of degree at most \(d\) have the integral basis \(x^iy^j\), \(0\le i\le2, i+j\le d\). Its size is \(r\) and the sum of its degrees is \(\frac32d(d+1)-1\). For any \(r\) points in the label class, let \(\Delta\in\mathbb Z\) be the determinant of this basis evaluated on the points.

At each \(p\in J\), let \(g=x-\zeta y\) for the assigned root. The translated equation is \(g^3+3\zeta g^2y+3\zeta^2gy^2-n=0\). The coefficient of \(gy^2\) is a unit in \(\mathbb Z_p\). Under lexicographic order with \(y\) preceding \(g\), the leading monomial is \(gy^2\). Reduction by this monic relation preserves the degree filtration. A second \(\mathbb Z_p\)-basis for the same filtered module is therefore

\[
\{y^j:0\le j\le d\}\ \cup\ \{g^a:1\le a\le d\}\ \cup\ \{yg^a:1\le a<d\}.
\]

Its change of basis has unit determinant. Each value of \(g\) is divisible by \(p^{v_p(D)}\). The sum of exponents across the last two blocks is \(d(d+1)/2+d(d-1)/2=d^2\). This proves \(D^{d^2}\mid\Delta\), including for imprimitive solutions. No assertion about the label being unique is required.

#### Real interpolation and Bézout

Set \(M=r(r-1)/2\). On either arc a standard basis monomial of degree \(j\) is \(H^j f(t)\), where \(f(t)\) is a product of powers of \(t\) and \(\phi(t)\) with total degree at most \(d\). There is a fixed complex neighborhood of the compact interval on which the real branch of \(\phi\) is holomorphic and bounded. Cauchy estimates give \(\sup|f^{(v)}|/v!\le C^d\rho^{-v}\) for some absolute \(C\) and \(\rho>0\). At real nodes the divided difference of order \(v\) satisfies the same bound. Taking divided differences successively in the rows leaves the Vandermonde product of all parameter differences as a factor. For all \(r\) nodes in an interval of length \(\ell\),

\[
|\Delta|\le r! C^{dr}(\ell/\rho)^M n^{d(d+1)/2-1/3}.
\]

Take \(d=\max(2,\lceil\log(2n)\rceil)\) and \(\ell=c\min(1,(D/\sqrt n)^{2/9})\), where \(c>0\) is an absolute constant. For \(D\le\sqrt n\), use \(2M/9=d^2-d/3\). After dividing by \(D^{d^2}\), the factors involving \(n,D\) are at most \(n^{d/2}(\sqrt n/D)^{d/3}\le n^{2d/3}\). For \(D\ge\sqrt n\), they are at most \(n^{d/2}\). In both cases \(r! C^{dr}\rho^{-M}n^{2d/3}\le \exp(C_1 d^2)\) with an absolute \(C_1\). Since \(M\ge 3d^2\) for \(d\ge2\), a sufficiently small absolute \(c\) gives \(|\Delta|<D^{d^2}\). The divisibility proves \(\Delta=0\) on every such interval.

If an interval contains at least \(r\) points, the vanishing of all maximal minors gives a nonzero polynomial of degree at most \(d\) in the standard basis that vanishes on every point in it. No nonzero element of this basis span is divisible by \(F\). The projective completion \(X^3+Y^3=n Z^3\) is smooth for \(n>0\), so it is geometrically irreducible. Bézout gives at most \(3d\) points in the interval. The same inequality is automatic if there are fewer than \(r\) points. Covering both arcs by \(O(1+\ell^{-1})\) intervals and summing over the \(3^k\) label choices proves the displayed theorem.

#### Why a single unlocalized branch stops near the square root

For a primitive point at a selected prime with \(p^e\Vert n\), the coordinate \(y\) is a unit and \(x/y=\zeta(1-n/y^3)^{1/3}\) in \(\mathbb Z_p\). After removing the guaranteed \(p^{ae}\) from \(g^a\) or \(yg^a\), the leading terms modulo \(p\) are nonzero constants times \(y^{-2a}\) and \(y^{1-2a}\). Together with the pure \(y^j\) these have distinct exponents. At a sufficiently large prime these Laurent polynomials are linearly independent as functions on \(\mathbb F_p^\times\), so local points with distinct residual unit coordinates can realize a nonzero leading determinant. The generic local divisibility \(p^{ed^2}\) and the leading real size \(n^{d^2/2}\) explain the square-root scale. This is a limitation of this calculation. It leaves open the possibility of using extra global restrictions or residue coincidences at small primes.

#### Exact computational checks

Run `node check_829_determinant.mjs` from this directory. The script evaluates integer determinants with fraction-free elimination in the standard basis. It constructs Hensel lifts of each local branch at \(p=2,5,7,13,17,31\), verifies the cubic congruence and the common-factor valuation of every row, and uses precision strictly above the observed determinant valuation. All 23 matrices passed. Seven primitive examples attained \(ed^2\) exactly. For \((p,e,d)=(13,6,3)\) all three branches attained 54, for \((17,5,3)\) the unique branch attained 45, and for \((31,3,4)\) all three branches attained 48. These examples establish sharpness for local points.

For a global check the code uses six ordered integer points on \(x^3+y^3=26{,}059{,}452{,}841{,}000\), including rows with common factors and rows primitive at both 2 and 5. Its degree-two determinant is \(241034011074637744296960000000\), with 2-adic valuation 16 and 5-adic valuation 7. The lemma predicts divisibility by \(10^4\) for the chosen combined modulus \(D=10\). [Silverman’s four unordered representations, p. 336](https://sites.math.rutgers.edu/~tunnell/courses/574/574-S19/taxi.pdf)

### Gaps

When the effective modulus for every selection of \(O(\log\log n)\) split primes is much smaller than \(\sqrt n\), the displayed bound can still exceed every fixed power of \(\log n\). For instance, take square-free products of the first \(h\) primes congruent to one modulo three and let \(h\) grow. This example shows the limitation of the estimate on its own and makes no assertion about the actual number of representations of those products. The priority search established precedents for its methods and left novelty of this specific bound unverified.

## Can the cubic condition be removed or replaced by a generic unit bound?

### Takeaway

Even a shared denominator and shared prime support permit more than any fixed power of its logarithm for the ordinary unit equation. The cubic constraint is essential. No rank-independent pointwise solution for all inputs follows from the published Thue or stable-integrality results examined here. [Evertse and coauthors on unit equations](https://uwaterloo.ca/pure-mathematics/sites/default/files/uploads/documents/new-adv-trans-th-1988-2.pdf) · [Abramovich on stable integrality](https://arxiv.org/abs/alg-geom/9505038)

### Cited Findings

- For each fixed \(u\ge1\), the integers with all prime factors at most \(y\) have positive asymptotic density \(\rho(u)\) in \([1,y^u]\). [Dickman estimate, as stated by Hildebrand and Tenenbaum](https://jtnb.centre-mersenne.org/item/10.5802/jtnb.101.pdf)
- Varnavides’ strengthening of Roth’s theorem gives \(\gg_\delta X^2\) nonconstant three-term arithmetic progressions in a subset of \([1,X]\) of fixed density at least \(\delta>0\). [Varnavides](https://doi.org/10.1112/jlms/s1-34.3.358)
- Abramovich’s conditional uniformity theorem concerns points which remain integral on a semistable model and fixes the allowed set of places. [Original theorem](https://arxiv.org/abs/alg-geom/9505038)

### Inferences

Fix any \(B>0\). Pick an integer \(u>B\), put \(X=y^u\), and set \(N=\prod_{p\le y}p^{\lfloor\log(2X)/\log p\rfloor}\). The elementary upper bound for \(\pi(y)\) gives \(\log N\ll_u y\). For large \(y\), there are \(\gg_u X^2\) triples \(a<b<c\le X\) of \(y\)-smooth integers with \(a+c=2b\). Each pair \((a/(2b),c/(2b))\) consists of positive rational \(S\)-units with sum one, where \(S=\{p:p\mid N\}\). Both reduced numerators and their common reduced denominator divide \(N\), since all initial integers \(a,c,2b\) are \(y\)-smooth and at most \(2X\). Each rational pair determines the ratio \((a:b:c)\) and can be so obtained from at most \(2X\) triples. Hence there are \(\gg_u X\gg_u(\log N)^u\) distinct pairs. They eventually exceed \((\log N)^B\).

For a primitive cube sum \(u^3+v^3=M\), ordinary \(abc\) gives the radical constraint \(M\ll_\epsilon\operatorname{rad}(uvM)^{1+\epsilon}\). On a square-free \(M\) this inequality already follows from \(\operatorname{rad}(uvM)\ge M\), so counting primitive pairs on the most basic smooth, square-free examples needs additional input. Likewise Stewart’s conjectured absolute bound for primitive solutions of a fixed binary form, if granted, gives the elementary upper bound \(O(\tau(m))\) after scaling \(n=d m^3\) with \(d\) cube-free. The factor comes from the possible divisors \(\gcd(x,y)\mid m\), and can exceed every fixed logarithmic power. [Stewart’s primitive conjecture, §7](https://uwaterloo.ca/pure-mathematics/sites/default/files/uploads/documents/s0894-0347-1991-1119199-x_0.pdf)

### Gaps

These examples do not rule out a more specialized application of \(abc\) or Vojta’s conjectures to the cubic. I found no published result making that implication for unrestricted \(n\).
