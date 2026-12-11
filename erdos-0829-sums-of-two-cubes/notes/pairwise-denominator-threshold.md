# How much pairwise denominator separation suffices?

Write \(n=dm^3\) with \(d>0\) cube-free. A positive unordered representation, after division by \(m\), gives a rational point on \(u^3+v^3=d\) up to interchange of its coordinates. Its reduced denominator \(q\) divides \(m\). This note gives a sharp counting theorem for divisors with limited pairwise gcd and transfers its upper bound to actual representation points. All logarithms are natural.

## The extremal exponent for divisors

For \(A>0\), set \(H=\log(2m)\). Let \(F_A(m)\) be the largest size of a set of distinct divisors of \(m\) such that \(\gcd(q,q')\le H^A\) for all distinct members. With \(k=\lfloor A\rfloor+1\),

\[
 \limsup_{m\to\infty}\frac{\log F_A(m)}{\log H}
   =\gamma(A)=\max\{k,A(1+1/k)\}.                                  \tag{1}
\]

**Upper bound.** Put \(G=H^A\). There are at most \(G\) members at most \(G\). For each larger member \(q\), choose a divisor \(s\mid q\) minimal for divisibility among its divisors exceeding \(G\). Two different members cannot use the same \(s\), since it would divide their gcd. If \(s\) has at most \(k\) prime factors counted with multiplicity, the number of choices is at most \((1+\omega(m))^k\), by listing its factors from the primes of \(m\) and padding with ones. Otherwise its smallest prime factor \(p\) obeys \(p^k\le s/p\le G\) by minimality. Thus \(s\le G^{1+1/k}\), giving at most that many choices. Since \(\omega(m)\ll H\), these bounds prove the upper exponent.

**Sharpness.** Take the primes in \([Y,2Y]\) congruent to \(1\bmod3\). Their number is \(\asymp Y/\log Y\). Take all products of \(k\) distinct primes from this pool. Include one further prime as a singleton member chosen with logarithm in \([3Y,4Y]\), and let \(m\) be the least common multiple of the resulting family. Then \(H\asymp Y\) and every pairwise gcd is at most \((2Y)^{k-1}\le H^A\). This gives exponent at least \(k\). For exponent \(A(1+1/k)\), take all products of \(k+1\) distinct pool primes and include a prime singleton with logarithm between \(2(2Y)^{k/A}\) and \(3(2Y)^{k/A}\). Now \(H\asymp Y^{k/A}\) and the gcds are at most \((2Y)^k\le H^A\). Both constructions can use only primes congruent to \(1\bmod3\), by the prime number theorem in this fixed progression. Every prime in \(m\) actually occurs in a member.

There is a stronger bound in the range giving linear growth. For arbitrary \(G\ge2\), a pairwise-gcd-\(\le G\) family of distinct divisors has size at most

\[
 \omega(m)+G+G\pi(\sqrt G)+\binom{\pi(G)+1}{2}.                    \tag{2}
\]

Here \(\pi\) counts primes. If a member contains a prime power \(p^e>G\), assign it the prime \(p\). The first power of \(p\) over \(G\) could not divide a second member, giving at most \(\omega(m)\) assignments. Among the remaining members, those above \(G\) have a minimal divisor \(s>G\) as before. Its least prime \(p\) is at most \(G\) and \(s/p\le G\). For \(p\le\sqrt G\) there are at most \(G\pi(\sqrt G)\) choices. For \(p>\sqrt G\), the integer \(s/p\) must be a prime at least \(p\), since it is at most \(G\) and \(s\) has at least two factors. This gives the final term of (2). Both displayed main terms can occur, through prime singletons and through products of pairs of primes up to \(G\).

In particular \(G\ll\sqrt{H\log H}\) gives \(O(H/\log H)\) members. Use \(\pi(x)\ll x/\log x\) and \(\omega(m)\ll H/\log H\), the latter following already from \(\omega(m)!\le m\). Prime singletons attain this order. For \(G=H^A\), every \(A>1/2\) allows examples with more than \(H^{1+c_A}\) members by (1).

## An unconditional bound for separated points on every cubic twist

Now let \(H=\log(2n)\). Consider a set \(T\) of distinct unordered positive representations for which every two different points satisfy

\[
                 d^{1/3}\gcd(q(P),q(Q))\le H^A .                    \tag{3}
\]

Then \(|T|\ll_A H^{\gamma(A)+o(1)}\), uniformly in the rational rank. For \(0<A\le1/2\), \(|T|\ll_A H/\log H\). In particular when off-diagonal common denominators are small in this precise sense, a linear power of the logarithm suffices.

Indeed the points with \(d^{1/3}q\le H^A\) account for at most \(H^{A+o(1)}\) points altogether. A fixed such \(q\) gives integer pairs of equal sum of cubes \(dq^3\le H^{3A}\), with at most \(2\tau(dq^3)=H^{o(1)}\) ordered possibilities. To see the divisor bound, \(a+b\mid a^3+b^3\) and the value of \(a+b\) fixes \(ab\), so it determines the unordered pair. The other points have distinct denominators by (3). Their gcds are at most \(H^A\) since \(d\ge1\), and the proofs of (1)–(2) apply verbatim with \(H=\log(2n)\ge\log(2m)\). The sharpness constructions for (1) concern divisors. Their simultaneous realization by pairs of cubes is unknown.

If one instead assumes a uniform polylogarithmic bound for primitive representations, the same reasoning bounds all rank-unrestricted fibers with \(\gcd(q(P),q(Q))\le H^A\) for distinct denominators. Each such denominator has only polynomially many points by that assumption. Ordinary Lang–Vojta already predicts an absolute bound for the primitive multiplicity. [Fourfold proof](high-rank.md)

## Reduction to primitivity at one specified prime

There is a separate reduction for an arbitrary fiber. Let \(U_d(m)\) count its unordered positive pairs. For each \(m>1\), choose the prime \(p=p(m)\) whose exact prime power \(p^e\parallel m\) is largest. Then

\[
 U_d(m)-U_d(m/p)
   =\#\{(a,b):a^3+b^3=dm^3,\ 0<a\le b,\ p\nmid\gcd(a,b)\}.
\]

Indeed simultaneous divisibility of \(a,b\) by \(p\) is equivalent to the reduced denominator dividing \(m/p\). Follow the chain \(m\mapsto m/p(m)\) to 1. Its length is \(\Omega(m)\le\log m/\log2\). Thus the full catalogue bound is equivalent, allowing a change of exponent, to polynomial-logarithmic bounds for \(U_d(1)\) and for just this one specified \(p\)-primitive count at each \(m>1\). Moreover \(p^e\gg\log(2m)\), since \(m\mid\operatorname{lcm}(1,\ldots,p^e)\).

Under the ordinary fourfold conjecture the points with \(q\le d\) on each cube-free twist are already bounded uniformly: their shared base term \(\tfrac13\log d\) is a fixed fraction of the individual heights. Stop the chain whenever \(m\le d\). On every earlier step \(p^e\gg\log(2dm^3)\), so only a single prime power at least a constant times the *full logarithmic height* needs control. The obstruction below involves a common divisor formed from many small prime powers and leaves open this one-prime-power estimate. [Common-height theorem](high-rank.md)

## A full-size arithmetic family with a common multiple of every small integer

The separation hypothesis can fail on a set as large as Stewart's classical construction, even if the allowed common gcd grows faster than every power of the logarithmic height. Fix any positive-rank cube-free twist \(F_d\) of rank \(r\). There are integers \(y\to\infty\), single multipliers \(m_y\), and sets \(T_y\) of unordered positive representations of the **same integer** \(n_y=dm_y^3\) for which, with \(H_y=\log(2n_y)\) and \(g_y=\operatorname{lcm}(1,\ldots,y)\),

\[
 g_y\mid q(P)\quad(P\in T_y),\qquad
 \frac{\log g_y}{\log H_y}\longrightarrow\infty,\qquad
 |T_y|\ge H_y^{\,r/(r+2)-o(1)}.                                     \tag{4}
\]

In particular the rank-eleven twist of Elkies and Rogers gives the exponent \(11/13\) under the additional simultaneous divisibility constraints. [Elkies and Rogers](https://arxiv.org/abs/math/0403116) · [Stewart's lower bound without the common-divisor condition](https://doi.org/10.1093/imrn/rnn040)

**A small common multiplication index.** Use \(E_d:Y^2-dY=X^3\) and \(\phi(u,v)=(-uv,u^3)\), so \(X(\phi(P))\) has reduced denominator \(q(P)^2\). Let \(a_p=\#E_d(\mathbb F_p)\) at good primes. Then

\[
                 \log\operatorname{lcm}_{p\le y,\ p\ \mathrm{good}}a_p=o_d(y).       \tag{5}
\]

For a proof, \(a_p\le 3y\) for large \(y\) by Hasse. The contribution to the logarithm from prime powers \(\ell^j\le3y\) with \(j\ge2\) is \(O(\sqrt y\log^2 y)\). Fix \(K>1\). The first powers \(\ell\le y/K\) contribute \(O(y/K)\) by Chebyshev's bound. If \(\ell>y/K\) divides some \(a_p\), then \(a_p=k\ell\) with \(k\le3K\). In particular \(a_p\) has a bounded number of distinct prime factors, depending only on \(K\). By Poonen and Shlapentokh, these \(p\) have natural density zero among primes, including for curves with complex multiplication. For sufficiently large \(y\), each \(a_p\le3y\) has at most one distinct factor \(\ell>y/K\). These large factors thus contribute \(o_{d,K}(y/\log y)\log(3y)=o_{d,K}(y)\). Let \(K\to\infty\) to get (5). [Poonen and Shlapentokh, Lemma 3.11](https://arxiv.org/pdf/math/0408271#page=12)

Let \(c_d\) be a common multiple of the orders of \(E_d(\mathbb Q_p)/E_{d,1}(\mathbb Q_p)\) at the finitely many bad primes, where \(E_{d,e}\) is the formal subgroup of parameter valuation at least \(e\). Put

\[
 L_y=c_d\,\operatorname{lcm}_{p\le y,\ p\ \mathrm{good}} a_p
          \prod_{p\le\sqrt y}p^{\lfloor\log_p y\rfloor-1}.
\]

The extra product has logarithm \(O(\sqrt y\log y)\), so \(\log L_y=o_d(y)\). These integers form a divisibility chain, tend to infinity and have step ratios \(L_{y+1}/L_y=O(y)\): when \(y+1\) is a prime the group order contributes at most \(O(y)\), and when it is a higher prime power only the extra product can change. Multiplication by \(c_d\,\operatorname{lcm}a_p\) sends every rational point into \(E_{d,1}\) at every \(p\le y\). Multiplication by \(p^{e-1}\) then sends it into \(E_{d,e}\), since each successive formal quotient has order \(p\). It follows that

\[
             g_y\mid q(P)\quad\text{for every }P\in [L_y]F_d(\mathbb Q)
                      \setminus\{O\}.
\]

Here \(p^e\mid q(P)\) is equivalent to \(\phi(P)\in E_{d,e}\). The model is minimal at all primes. [Formal groups and reduction, Silverman, Chapters IV and VII](https://www.math.ens.psl.eu/~obenoist/refs/Silverman.pdf)

**Positivity on the changing real lattice.** Choose a non-torsion \(P_1\) in a rational basis and let \(\alpha\in\mathbb R/\mathbb Z\) be its real angle. The positive arc is \((1/3,2/3)\). With \(\beta=20!\alpha\) and \(\|x\|\) the distance to the nearest integer, infinitely many \(y\) satisfy \(\|L_y\beta\|\ge1/(C(y+2))\), for a sufficiently large constant \(C\). Otherwise eventually \((L_{y+1}/L_y)\|L_y\beta\|<1/3\). The nearest integer to \(L_{y+1}\beta\) must then equal \(L_{y+1}/L_y\) times the nearest integer to \(L_y\beta\). Dividing by \(L_{y+1}\) produces one fixed rational number tending to \(\beta\), contradicting irrationality.

For each of these \(y\), Dirichlet's pigeonhole argument gives \(1\le j\le20\) with \(\Delta=\|jL_y\alpha\|\le1/20\). Also \(\|L_y\beta\|\le(20!/j)\Delta\), so \(\Delta\gg1/y\). With \(l\) the nearest integer to \(1/(2\Delta)\), the point \(P_0=[ljL_y]P_1\) has angle within \(1/40\) of \(1/2\), and \(lj=O(y)\). This supplies a positive anchor even though the step \(L_y\) varies with \(y\).

**Clearing one box.** Choose \(J=\lfloor\exp\sqrt{y\log(2yL_y)}\rfloor\). Then \(\log(yL_y)=o(\log J)\) and \(\log J=o(y)\). Form the \(J^r\) distinct points \([L_y]\sum_{i=1}^r t_iP_i\) with \(0\le t_i<J\) in a rational basis. Partition the real circle into a fixed number of arcs of length at most \(1/20\). In a most populous arc subtract one of its points from the others and add \(P_0\). All resulting points are on the positive arc, still in \([L_y]F_d(\mathbb Q)\), and have canonical height \(O_d(L_y^2(J+y)^2)=J^{2+o(1)}\) by quadraticity. Passing from ordered to unordered pairs costs a factor at most two. Their denominators have \(\log q(P)\ll_d 1+\widehat h(P)\), by the fixed-twist height comparison. Taking the least common multiple of these denominators gives a single \(m_y\) with \(H_y\le J^{r+2+o(1)}\). Since \(|T_y|\gg J^r\), \(\log g_y\sim y\), and \(\log J=o(y)\), this proves (4). [Height comparison and box construction](geometry.md)

**Consequence for moving exceptional sets.** Suppose a separately chosen proper algebraic locus for each integer \(n\), of degree \(O((\log(2n))^B)\) in a fixed product \(E^k\), contains all scaled tuples whose common reduced denominator divisor exceeds \((\log(2n))^A\), for a fixed \(A\). On the one integer \(n_y\), the locus contains the full Cartesian grid \(T_y^k\) with one ordering chosen at each point. A nonzero section containing the locus has degree \(O_k((\log(2n_y))^B)\) in each factor. Its restriction to the grid forces \(|T_y|\ll_k H_y^B\), by the tensor-product interpolation bound. Repetitions can also be omitted by adjoining the finitely many diagonals. Thus \(B\ge r/(r+2)\) on each twist. If \(B<1\) is to hold across all twists, it forces \(r\le2B/(1-B)\), independently of \(A\). This conclusion allows a different locus for **every integer**. [Degree and grid estimates for these loci](moving-exceptional-sets.md)

The square-free divisor \(\prod_{y/2<p\le y}p\) has logarithm asymptotic to \(y/2\) and divides every denominator in (4). Each of its primes is larger than any fixed multiple of \(\log H_y\) eventually, since \(\log H_y=o(y)\). Thus discarding primes at most \(C\log\log n_y\), for fixed \(C\), still leaves a common divisor larger than every power of \(\log n_y\). At the other end, \(y=H_y^{o(1)}\). Indeed a fixed rank-\(r\) lattice contains \(O_d((1+\sqrt h)^r)\) points of canonical height at most \(h\), so some of the \(\gg J^r\) positive points have height \(\gg_d J^2\). On the positive arc, \(\log q(P)=\widehat h(\phi(P))+O_d(1)\), whence \(H_y\gg_d J^2\) and \(\log y=o(\log H_y)\).

## Why fixed relative gcd estimates cannot give an explicit decay rate

Consider the existing consequence \(\log R(n)=o(\log n/\log\log n)\) of the fourfold Vojta argument. Even an arbitrarily slow specified improvement of that little-\(o\) cannot follow solely from small relative intersections of the denominators of every fixed number of distinct points. Here is a divisor construction at nearly the full exponential scale. [Conditional estimate and earlier polynomial-graph example](high-rank.md) · [Smaller clearing multipliers](adaptive-clearing.md)

Choose \(t\) distinct primes \(p_j\equiv1\bmod3\) in \([C t\log t,2C t\log t]\), with fixed sufficiently large \(C\). Let \(s=\lfloor\rho t\rfloor\), where \(\rho=\rho(t)\to0\) arbitrarily slowly and \(\rho^2t\to\infty\). Put \(L=\lceil 4s^2/t\rceil\). There exists a family of at least \((4/e)^L\) different \(s\)-element subsets of \(\{1,\ldots,t\}\) with every pair intersecting in fewer than \(L\) entries. For a fixed \(s\)-set \(S\) and a uniformly random \(s\)-set \(S'\), the probability of at least \(L\) common elements is at most

\[
 \binom{s}{L}\frac{(s)_L}{(t)_L}
      \le (e s^2/(Lt))^L\le(e/4)^L,
\]

by taking a union over \(L\)-subsets of \(S\). Here \((u)_L=u(u-1)\cdots(u-L+1)\). Greedily choose a set and discard its forbidden neighbors, including itself, to get the asserted size. Take \(q_S=\prod_{j\in S}p_j\), and let \(m\) be the least common multiple of all these divisors.

We have \(\log q_S\asymp s\log t\) and, for distinct members, \(\log\gcd(q_S,q_{S'})\ll\rho\log q_S\). More strongly, for **every** subfamily \(T\) of \(M\) members the ratio of its mean \(\log q\) to \(\log\operatorname{lcm}_{q\in T}q\) is \(O(M^{-1}+\rho)\). To see this, if \(n_j\) counts occurrences in \(T\), then \(\sum_j n_j=Ms\) and \(\sum_j n_j^2\le Ms+M(M-1)L\). Cauchy–Schwarz gives at least \(Ms^2/[s+(M-1)L]\) labels in the union. In particular the whole family uses \(\asymp t\) distinct labels, so \(K(m)=\log m/\log\log m\asymp t\), while

\[
                \log\#\{q_S\}\gg\rho^2 t.                            \tag{6}
\]

For any prescribed \(\Psi(x)\to\infty\), taking \(\rho\to0\) sufficiently slowly ensures \(\rho^2\Psi(K(m))\to\infty\). Thus the logarithmic size in (6) can exceed \(K(m)/\Psi(K(m))\) by arbitrarily large factors. For any fixed number \(\ell\) of distinct members, their total log denominator and the log of their union differ by at most \(\sum_{i<j}\log\gcd(q_i,q_j)=O_\ell(\rho\log q_1)\). Since the divisors are square-free, this also covers estimates comparing total weight with truncated prime support up to a fixed relative error. Coincident entries occur on the ordinary diagonals.

At the logarithmic, rather than relative, gcd scale there is a complementary sharp obstruction. Label \(t^2\) comparable split primes by \(\mathbb F_t^2\) for prime \(t\), and use the \(t\) labels on the graph of each polynomial of degree less than \(h=o(t)\). This gives \(t^h\) divisors of their common least multiple with \(\log\gcd(q,q')=O(h\log t)\) for different members, because two polynomials agree at fewer than \(h\) arguments. Here \(\log\log m\asymp\log t\). One can let \(h\) tend to infinity arbitrarily slowly, so any unbounded factor multiplying \(\log\log m\) in the permitted log-gcd can coexist with more than every fixed power of \(\log m\). This explains the fixed exponent in the sufficient condition (3). [Polynomial evaluation codes, Reed and Solomon](https://doi.org/10.1137/0108018)
