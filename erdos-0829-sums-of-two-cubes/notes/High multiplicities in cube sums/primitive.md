# Global square conditions in families of divisors

## How many cube-free cores permit four representations with ratios from a fixed divisor set?

### Takeaway

For each \(G\) there is a set of at most \(G^{o(1)}\) exceptional cube-free integers, independent of the cofactor and of all cubic multipliers. If \(G\mid n\) and the cube-free part of \(n\) is outside this set, the full number of unordered positive representations is at most \(3\tau(n/G)\). The dependence on \(G\) is uniform.

### Cited Findings

- The four-ratio construction in the existing corpus associates genuine simultaneous square conditions to a genus-five curve. Rational points bound the number of resulting inputs after common primitive normalization of all eight coordinates, even if individual pairs are imprimitive. [Prescribed ratios, final section](../Prescribed%20ratios%20of%20primitive%20coordinate%20sums.md)
- A genus-\(g\) curve over \(\mathbb Q\) with a rational base point has at most \(C_g^{1+\operatorname{rank}J(\mathbb Q)}\) rational points. Diagonal genus-five curves have the five genus-one character quotients used here. [Dimitrov, Gao and Habegger, Theorem 1.1](https://annals.math.princeton.edu/2021/194-1/p04) and [Stoll, diagonal genus-five curves](https://mathe2.uni-bayreuth.de/stoll/papers/dioph5.pdf)

### Inferences

Let \(U(n)\) count distinct unordered positive pairs. There is an absolute \(C\) and, for each \(G\ge1\), a set \(\mathcal E(G)\) of cube-free cores of cardinality at most
\[
 B(G)=\exp\!\left(C\frac{\log(2G)}{\log\log(3G)}\right)
\]
such that
\[
 G\mid n,\quad \operatorname{core}(n)\notin\mathcal E(G)
       \quad\Longrightarrow\quad U(n)\le3\tau(n/G).                    \tag{1}
\]
Fix \(G\), and assign each represented sum \(s=A+B\mid n\) to \(v=s/\gcd(s,G)\). Prime by prime, \(v\mid n/G\), with no coprimality hypothesis. If four different sums have the same \(v\), they take the form \(m u_i\), where the distinct positive \(u_i\) have gcd one and are all divisors of \(G\). Take \(m\) to contain the common divisor removed from the initial four \(G\)-divisors.

Put \(T=4n/m^3,\ y_i=(A_i-B_i)/m\). Then \(y_i^2=(T-u_i^3)/(3u_i)\). The four distinct finite branch points and infinity give the degree-16 cover of the \(T\)-line with inertia two and genus five. Independence of the four generating squareclasses follows at the four distinct simple roots. The five products indexed by three or four of the \(y_i\)'s are genus-one quotient curves. Their differentials have different characters of the sign-change group, so the five elliptic Jacobians give an isogeny decomposition. Their rational 2-torsion is full because the branch points are rational. At each odd prime away from
\[
 \Delta_{\mathbf u}=6\prod_i u_i\prod_{i<j}|u_i^3-u_j^3|,
\]
the branch roots remain distinct and the leading coefficient a unit, giving good reduction. Full 2-descent then bounds the sum of the five ranks by \(O(1+\omega(\Delta_{\mathbf u}))\), through quadratic characters unramified outside the displayed set. The cited theorem bounds the number of common rational tuples by \(C_0^{1+\omega(\Delta_{\mathbf u})}\) with absolute \(C_0\). If there is no base point there is no occurrence to count.

Each rational tuple fixes \((A_i/m,B_i/m)=((u_i+y_i)/2,(u_i-y_i)/2)\), hence fixes the common primitive integer normalization and the cube-free core. Equivalently the core is determined by the rational cube class of \(T/4\). Bound \(\Delta_{\mathbf u}\le (2G)^{O(1)}\), so its number of distinct prime divisors is \(O(\log(2G)/\log\log(3G))\). Summing over at most \(\tau(G)^4\) possibilities and using the elementary maximal order bound for the divisor function proves \(|\mathcal E(G)|\le B(G)\). At most three sums can then occur in each \(v\)-class, proving (1).

There is also a weighted version. For every choice of at most one integer \(n_d\) per distinct cube-free core \(d\), with \(G\mid n_d\), put \(V_d=\tau(n_d/G)\). Then
\[
 \sum_d\frac{(U(n_d)-3V_d)_+^4}{24V_d^3}\le B(G).                  \tag{2}
\]
For a fixed input, a class containing \(a\) sums gives \(\binom a4\ge (a-3)_+^4/24\) different four-subsets. Order the four sums increasingly and orient each pair by its smaller coordinate. Each resulting rational tuple determines one four-subset at that input (as well as its core), so none is counted twice across the selected inputs. The convex mean inequality on the \(V_d\) classes proves (2).

### Gaps

The count of exceptional cores gives neither their heights nor a guarantee that one specified input avoids the set. Choosing \(G=n\) separately for each \(n\) does not remove this issue. This result gives no unrestricted logarithmic upper bound.

## Can the locally admissible divisors in a genuine squarefree construction all be proved false?

### Takeaway

Yes, on a set of parameters of relative density tending to one in the earlier long progression. A single global square forces a binary norm equation of fixed nonzero norm \(9UV\). The bound applies to all of the exponentially many prescribed ratios simultaneously.

### Cited Findings

- For \(n=a^3+(a+1)^3\), the prior construction fixes \(s_0=2a+1\), prescribes disjoint primes \(p_j\mid s_0,\ q_j\mid a^2+a+1\) exactly, and exchanges these factors to obtain candidate divisors \(s=s_0V/U\). Their discriminant is \((4n/s-s^2)/3\). [Earlier genuine-anchor construction](<../../reports/Divisor classes of elliptic differences.md>)
- The number of integral ideals of norm \(k\) in a quadratic field is at most \(\tau(k)\). Generators of the same ideal differ by a unit. [Milne, *Algebraic Number Theory*, ideal factorization and units](https://www.jmilne.org/math/CourseNotes/ANT.pdf)

### Inferences

Use \(h\) pairs of adjacent primes \(q_j<p_j\) in \([L,1.2L]\), \(D=\prod p_jq_j\). For any nonempty subset of pairs set \(U=\prod p_j,\ V=\prod q_j,\ r=V/U\), taking products only on that subset. Then \(V<U\), \((U,V)=1\), and the candidate \(s=(s_0/U)V\) is in the required real interval. Write \(g=s_0/U\). If the candidate is genuine, its coordinate difference \(d\) is an integer and
\[
 3Vd^2=(U^3-V^3)g^2+3U,\qquad
 (3Vd)^2-3V(U^3-V^3)g^2=9UV .                                       \tag{3}
\]
When \(3V(U^3-V^3)\) is a square the integral factorizations of \(9UV\) give \(O(\tau(9UV))\) possibilities. Otherwise factor in the full ring of integers of its real quadratic field. The positive algebraic integer \(3V|d|+g\sqrt{3V(U^3-V^3)}\) has norm \(9UV\). For \(a\le2X\), its absolute value lies between \(1\) and \(O(DX)\) when the candidate is represented. The positive unit ratios between possible generators are separated by at least the golden ratio: an algebraic unit \(u>1\) has integral norm \(\pm1\) and integral trace \(u\pm1/u\). Thus there are \(O(\tau(9UV)\log(2DX))\) possibilities, uniformly in \(U,V\). Each fixes \(g\) and hence \(a\).

Throughout let \(X=D^{20}\). Summing over all subsets costs at most \(O(4^h\log(2DX))=D^{o(1)}\) parameters, using \(\tau(9UV)\le 3\cdot2^h\) and \(\log D\gg h\log h\). Consequently, with at most \(D^{o(1)}\) exceptions in an interval of length \(X\), **none** of the nontrivial exchanged candidates is a global representation. One can also delete the at most \(B(D)=D^{o(1)}\) parameters with \(n\) squarefree and \(n\in\mathcal E(D)\), because the polynomial \(n(a)\) is strictly increasing. Equation (3) rules out those specific candidates; (1) applies to every pair, including those outside the exchange family.

There is a separate dyadic bound with no primitivity or squarefreeness assumptions. Fix positive \(e=|A-B|\) and a reduced nontrivial ratio \(V/U\). Across **all** inputs together, for \(X\le A+B\le2X\), at most \(O(\tau(9UV e^2))\) ordered choices of the two unordered marks can have second sum equal to \((V/U)(A+B)\). Indeed (3) now has norm \(9UV e^2\). For the real nonsquare case, \(g=(A+B)/U\) varies through at most a factor of two and \(x=3V|d|=\sqrt{9UV e^2+3V(U^3-V^3)g^2}\). The positive generator \(x+g\sqrt{3V(U^3-V^3)}\) varies through at most the same factor, whence there are \(O(1)\) choices per norm ideal. For \(V>U\) the quadratic field is imaginary, with at most six units, and the square case again uses integer factorization. Therefore the total dyadic count with \(e\le E\) and \(\max(U,V)\le Y\) is \(O(EY^2(\log(2EY))^4)\) independently of \(X\). Use \(\tau(9UV e^2)\le3\tau(U)\tau(V)\tau(e^2)\), \(\tau(e^2)\le\tau_3(e)\), and the elementary mean bounds for the two ordinary divisor functions. This controls collisions with both prescribed types of low complexity even on individual exceptional cores in aggregate.

In the original positive-density construction, \(\omega(n/D)\le(2+o(1))\log\log X\) holds with relative frequency \(1-o(1)\). Indeed for the linear and quadratic factors the small-prime root counts are respectively 1 and \(1+(-3/p)\) outside the finitely many exceptional primes and the designed primes. In a progression of sample length \(T\asymp X/D^2\), summing indicators through \(T^{1/4}\) gives mean at most \((1+o(1))\log\log X\) per factor by the PNT for fixed progressions, and variance \(O(\log\log X)\) by the CRT and the \(O(1/T)\) error in counting each residue. Larger primes contribute \(O(1)\). Hence the earlier positive-density squarefree examples with private prime witnesses can have their entire actual count bounded by \(3\tau(n/D)\le(\log(2n))^{2\log2+o(1)}\), with every proposed nontrivial exchange proved false.

### Gaps

The number of exceptional parameters in (3) is a bound across parameters for the specified ratios. A fixed ratio can really occur, as in \((9,10),(1,12)\) at \(1729\). Equation (3) does not control all possible ratios at a specified parameter outside the count coming from (1).

## Can the full count remain bounded in the same examples with many local square witnesses?

### Takeaway

There are arbitrarily large squarefree \(n\) with \(1\le U(n)\le C\), yet with \(\exp(c\sqrt{\log n})\) explicitly constructed, globally false divisors that pass the local square condition at every prime of \(6n\) and every prime up to \(c\sqrt{\log n}\). Almost all also have the private simple rotation-prime witnesses of the earlier construction, with total log weight \(\gg\log n\) at each divisor.

### Cited Findings

- The earlier construction supplies the congruence progression, the root-compatibility equations, the private-prime support bounds and the local lifting argument. The changes here are the rough-cofactor sieve, simultaneous removal of the global exceptions in (1) and (3), and a check of the valuation estimates on that sifted set. [Earlier proof and notation](<../Divisor classes of elliptic differences/primitive.md>)
- The fundamental lemma of the combinatorial sieve gives lower and upper bounds at fixed dimension when the ratio of log level to log sieving range is sufficiently large. The finite Euler product here has dimension two. [Combinatorial fundamental lemma](https://websites.umich.edu/~lagarias/675notes/Estimate5-2015.pdf) and [Booker and Browning, polynomial sieve and squarefree values](https://research-information.bris.ac.uk/ws/portalfiles/portal/77303651/1511.00601v2.pdf)

### Inferences

Take \(\log L=C_1h\) for a sufficiently large fixed \(C_1\). Among primes \(1\bmod72\) in \([L,1.2L]\) choose \(2h\) with a common residue mod all primes up to \(c\log L\) and a common pairwise quadratic residue symbol. Pigeonhole modulo a product \(\le L^{1/3}\), then use \(R(2h,2h)\le4^{2h}\) and quadratic reciprocity. Pair them in adjacent order. Choose one class mod \(D^2\) giving \(v_{p_j}(s_0)=v_{q_j}(a^2+a+1)=1\), and at each \(q_j\) arrange that \(3p_j(a^2+a+1)/q_j\) is a square unit using the simple root. Prescribe \(a=0\) mod every remaining prime through a large fixed \(Z\), including three. The sample \(X\le a\le2X\), \(X=D^{20}\), in this progression has size \(T\asymp_Z X/D^2\).

Sift the remaining prime divisors of \(n/D\) up to \(z=X^\delta\), for a sufficiently small fixed \(\delta>0\). At \(p>Z,\ p\nmid D\) the two factors of \(n\) have a total of \(\rho(p)=2+(-3/p)\) distinct roots, since the factors can meet only at three. For squarefree \(d\) in the sieve support, the sample count is \(T\rho(d)/d+O(\rho(d))\), with \(\rho(d)\le3^{\omega(d)}\). The Euler product \(\mathcal V(z)=\prod(1-\rho(p)/p)\asymp_Z(\log z)^{-2}\) is uniform: omission of the designed primes costs a bounded factor by \(\sum_{p\mid D}1/p\ll h/L\). Partial Euler products satisfy the fixed-dimension sieve hypotheses by the Mertens estimates for the two fixed progressions mod three. Take level \(X^{1/4}\); the remainder sum is \(O(X^{1/4}\log^{O(1)}X)\), negligible even on the shorter progressions used below. The lower sieve gives \(\gg T\mathcal V(z)\) survivors.

The nonsquarefree survivors are negligible. For \(z<p\le X^{2/3}\), at most three residue classes mod \(p^2\) yield a square divisor; the total loss is \(O(T/z+X^{2/3})\). For \(p>X^{2/3}\), only the quadratic factor can have such a square, yielding \((2a+1)^2-4kp^2=-3\) with \(k\ll X^{2/3}\). The same unit-and-ideal argument as in (3) gives \(O(X^{2/3}\log X)\) such \(a\). This is \(o(T\mathcal V(z))\), as are the exceptions in the preceding section. All selected squarefree \(n\) satisfy
\[
 \omega(n/D)\le \frac{\log n}{\delta\log X}\le4/\delta,\qquad
                    1\le U(n)\le3\cdot2^{4/\delta}.                   \tag{4}
\]
This step needs no estimates on the local candidate tests.

For completeness, the private-prime and local conclusions hold simultaneously with (4). Write \(F_r=((2r+1)^2s_0^2+3)/4\), the integer whose quotient by \(3V\) is the candidate's two-sign rotation modulus. Outside \(6D\) primes that could be shared with another candidate, divide \(n\), or give a repeated coordinate after rotation lie in a finite set \(S_r\) with \(|S_r|\ll2^h\log D\). This follows by eliminating \(s_0^2\) between \(F_r,F_{r'}\), between \(F_r,s_0(s_0^2+3)\), or between \(F_r,3s_0^2+1\), respectively. Each resulting nonzero rational numerator has height \(D^{O(1)}\). The small fixed primes may be handled separately. The expected log mass from \(S_r\), or from repeated prime powers, is still \(O(h+\log\log(3D))\) on the sifted sample, apart from \(2\log D+O_Z(1)\) allowed deterministically at \(6D\). Here are the details of conditioning.

- If \(p^k\le X^{1/6},\ p\nmid6D\) is outside the fixed progression modulus, \(p^k\mid F_r\) specifies at most two classes mod \(p^k\). On each resulting subprogression of length \(\gg T/X^{1/6}\) apply the upper sieve at the same level \(X^{1/4}\), dropping \(p\) itself. Its Euler product increases by at most a fixed factor. The same remainder bound is negligible uniformly. Relative to the sifted sample the upper probability is \(O(1/p^k)\). Thus \(\sum_{p\in S_r}\sum_k\log p/p^k=O(h+\log\log(3D))\), by the prime number bound for a set of \(|S_r|\) arbitrary primes.
- For \(p^k>X^{1/6}\), \(p\in S_r\), revert to the unsifted estimate \(2(T/p^k+1)\), dividing by \(T\mathcal V(z)\). The expected cost is \(O(|S_r|\log^3X(X^{-1/6}+T^{-1}))=o(1)\). At a designed prime subtract the first two valuation levels before applying these bounds: the integer \(2s+s_0=(2V+U)s_0/U\) has progression step of valuation at most two whenever it can be a unit mod \(p\). A root at any further depth accordingly specifies at most two classes of the residual depth. The primes of the fixed small modulus allow only a fixed analogous baseline.
- For valuations of order at least two from all remaining primes \(p\le X^{2/3}\), sum over \(k\ge2\), multiplying by at most two to cover the full valuation. The \(p^k\le X^{1/6}\) contribution is \(O(1)\). In the complement the sum of \(\log p/p^k\) is \(O(X^{-1/12}\log X)\): split at \(p=X^{1/12}\), using a geometric tail on the smaller primes and \(\sum_{p>X^{1/12}}\log p/p^2\) on the larger. The discrete errors after dividing by the sifted density are \(O(X^{2/3}\log^3X/T)\). Finally \(p>X^{2/3}\) with \(p^2\mid F_r\) implies \((2s+s_0)^2-4kp^2=-3\), where \(k\ll X^{2/3}\); the linear map from \(a\) to \(2s+s_0\) is injective. Its contribution for each \(r\) is \(O(X^{2/3}\log^4X/T)=o(1)\).

Average the error over all subsets and apply Markov on the positive lower-sieve sample. A fixed positive fraction has at most \(O((h+\log\log(3D))/\log D)=o(1)\) bad candidates, where good candidates have excluded weight at most \(3\log D+O_Z(1)\). As \(\log F_r=2\log X+O(1)\), the remaining private simple external primes carry log weight \(\gg\log n\). Selecting one yields an identity minor for all good candidate columns. They provide nonsingular square tests with the specified sum at the private primes by Hensel lifting.

For input primes of \(s_0/\prod p_j\) impose the homogeneous conditions \((r/p)=1\) on the subset indicators. This removes at most all but a \(2^{-4/\delta}\) proportion by the roughness bound. Since that fraction is fixed, an \(o(1)\) bad proportion before the kernel is still \(o(1)\) after. At every retained \(p_j\) and switched-in \(q_j\), the monochromaticity and the chosen lifts give a square discriminant. At the other primes of \(n/s\) it is \(-s^2/3\) mod \(p\), a square since those primes split. At all \(p\le c\log L\) the ratios \(r\) equal 1 mod \(p\), and \(r=1\bmod72\) deals also with 2 and 3. Explicitly
\[
 3\Delta(s)=s_0^2(r^{-1}-r^2)+3r^{-1},
\]
so the indicated nonzero square residues lift. Finally \(\log(2n)\asymp\log D\asymp h^2\). Formula (3) has already excluded **every** nonempty exchanged subset globally. Thus the stated family has both the global bound and the local behavior. Using only the private primes and the real window omits the Ramsey step and allows \(L\asymp h\log h\), with \(\exp(c\log n/\log\log n)\) globally false divisor candidates and the same bounded full actual count.

### Gaps

The input \(G\) in (1) is fixed while the large cofactor ranges, and the cofactor is sifted in (4). A general highly composite individual \(n\) can have many cofactor classes or a core in \(\mathcal E(G)\); neither is ruled out by the current argument. The unrestricted problem remains open.
