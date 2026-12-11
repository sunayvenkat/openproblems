# Both rotation moduli and squarefree divisor candidates

## Do the two possible orientations give an exact arithmetic invariant?

### Takeaway

They give one explicit integer whose prime factors are all \(1\bmod3\). After a common scaling, its magnitude is comparable to the input divided by the lcm of the two represented coordinate sums. In particular every pair on a squarefree input has a rotation modulus \(\gg n^{1/6}\) in at least one orientation, even with only two representations.

### Cited Findings

- For any two positive unordered representations, the earlier report defines the oriented integer \(\kappa_{ij}\) by the gcd of \(A_i^2+A_iA_j+A_j^2,\ B_i^2+B_iB_j+B_j^2,\ |A_iB_i-A_jB_j|\), divided by the square of the four-coordinate gcd and with its possible factor 3 removed. At a split \(p\), its valuation is the greatest depth of a nonidentity rotation \((A_j,B_j)\equiv(\omega A_i,\omega^2B_i)\) or the conjugate rotation after the common scaling. [Earlier exact rotation criterion](<../../reports/Prime collisions across cube representations.md>)
- Each positive integral pair has coordinate sum \(s\mid n\), and \(s\) determines the unordered pair through \(3sAB=s^3-n\). The previous two-sign formula for the rational function \(f\) contains \(n+s_i s_j(s_i+s_j)\). The identity below resolves every local normalization for the integers \(\kappa\). [Silverman, *Taxicabs and Sums of Two Cubes*](https://sites.math.rutgers.edu/~tunnell/courses/574/574-S19/taxi.pdf) and [previous two-sign identity](<../Prime collisions across cube representations/primitive.md>)

### Inferences

**Theorem.** Put \(s_i=A_i+B_i,\ s_j=A_j+B_j,\ g=\gcd(A_i,B_i,A_j,B_j),\ N=n/g^3\). Let \(\kappa^-_{ij},\kappa^+_{ij}\) be the two \(\kappa\)'s, keeping or swapping the second ordered pair, and let \(\alpha(N)=2\) for \(N\equiv\pm2\bmod9\), and \(1\) otherwise. For every \(n\) and every pair of distinct positive unordered representations,
\[
 C_{ij}:=\kappa^-_{ij}\kappa^+_{ij}
   =\frac{n+s_i s_j(s_i+s_j)}{3^{\alpha(N)}g^2\operatorname{lcm}(s_i,s_j)}.       \tag{1}
\]

Divide all coordinates by \(g\), use \(N\) as input and temporarily write \(s_i,s_j\) for the normalized sums. At any prime at least one of the two normalized coordinate pairs has a unit coordinate. For either primitive cubic root \(\omega\) put
\[
   X=\omega A_i,\quad Y=\omega^2 B_i,\quad t=X+Y,\quad s=s_j.
\]
The two \(t\)'s are the roots of \(T^2+s_iT+N/s_i\). Their product is \(N/s_i\) and
\[
 (s-t)(s-\bar t)=F_i(s):=s^2+s_i s+N/s_i .
\]
For \(p\ge5\) work in the unramified field \(\mathbb Q_p(\omega)\), with \(v(p)=1\). Write \(d=A_j-B_j,\ e=X-Y,\ b=v(s-t)\). The sum of the congruence depths between \((X,Y)\) and the two orientations of the second point equals
\[
 \min(b,v(d-e))+\min(b,v(d+e))
                      =b-\min(v(s),v(t)).                               \tag{2}
\]
If \(b=0\) or if \(v(s)\ne v(t)\), the right side is zero in the unequal-valuation case. For a unit coordinate pair, either its sum is a unit or its sum has valuation \(v(N)>0\), since the complementary quadratic factor is then a unit. A pair with both coordinates divisible by \(p\) has every cyclic sum of strictly positive valuation less than \(v(N)\). Thus in this last situation there is no congruence, and (2) holds. Otherwise, when \(s,t\) are units with \(b>0\), subtract \(4N=s^3+3sd^2=t^3+3te^2\) to get
\[
 3s(d-e)(d+e)=-(s-t)(s^2+st+t^2+3e^2).
\]
If one of \(d-e,d+e\) is a unit, the other has valuation at least \(b\). If both vanish mod \(p\), the last bracket is a unit and their valuations sum to \(b\). When \(s,t\) both have valuation \(v(N)>0\), \(d,e\) are units, the bracket is a unit and one of \(d-e,d+e\) is a unit if \(s,t\) agree beyond \(v(N)\). For clarity, if \(b=v(N)\), the displayed identity gives both differences units; if \(b>v(N)\), it gives total difference valuation \(b-v(N)\) and at most one difference is a nonunit. These cases prove (2).

Summing the correction \(\min(v(s_j),v(t))\) over \(t,\bar t\) gives \(\max(0,v(s_j)-v(s_i))\). To see this when the first pair is a unit, the two cyclic sums have valuations \(0,0\) if \(v(s_i)=v(N)\), and \(0,v(N)\) if \(v(s_i)=0<v(N)\). The three linear factors are pairwise coprime at a unit pair away from three. If only the second pair is a unit, its sum has valuation zero or \(v(N)\), and \(v(t)+v(\bar t)=v(N)-v(s_i)\) gives the same result. For a split \(p\) each fixed orientation can match at most one of the two rotations to positive depth, as some coordinate is a unit. For inert \(p\ge5\), matching to positive depth is impossible because \(\omega\notin\mathbb F_p\) and one of the coordinates is a unit. Thus at every \(p\ge5\) the sum of the two \(\kappa\) valuations equals the valuation of
\[
  F_i(s_j)\gcd(s_i,s_j)/s_j
  =N/\operatorname{lcm}(s_i,s_j)+\gcd(s_i,s_j)(s_i+s_j).             \tag{3}
\]
At 2, if \(N\) is odd, the first summand is odd and the second even. If \(N\) is even, the unit pair has two odd coordinates and sum of valuation \(v_2N\), and both sums are even. Expression (3) is again odd. At three, if \(3\mid N\), a unit pair has sum of valuation \(v_3(N)-1\). This is the maximum, since a pair divisible by \(3^b\) for \(b\ge1\) has sum of valuation at most \(v_3N-2b\). Both sums are divisible by three. Expression (3) then has valuation exactly one.

If \(3\nmid N\), both sums are units in the same class mod 3. One has \(4F_i(s_j)=(2s_j+s_i)^2+3(A_i-B_i)^2\). When \(N\equiv\pm1\bmod9\), exactly one summand in each pair is a multiple of three and this expression has valuation one. When \(N\equiv\pm2\bmod9\), both differences are multiples of three and \(s_i^3\equiv4N\equiv s_j^3\bmod27\). The units with equal cubes mod 27 are equal mod 9, so \(v_3(2s_j+s_i)=1\) and \(v_3(F_i(s_j))=2\). Restoring the common scaling gives (1).

Since each \(s\) lies in \((n^{1/3},(4n)^{1/3}]\), when \(g=1\) one has \(C_{ij}\asymp n/\operatorname{lcm}(s_i,s_j)\asymp n^{1/3}\gcd(s_i,s_j)\), with absolute constants. At \(n=1729\), sums \(13,19\) give the two factors \(13,1\). At \(n=1\,092\,728\), the sums \(158,104\) give \(73,1\). At \(n=87\,539\,319\), the pairs \((228,423),(255,414)\) give \(g=3\) and the two factors \(13,13\).

### Gaps

Equation (1) uses two genuine represented sums. The condition that the right side is a positive integer supported on split primes is strictly weaker than the original global square condition. The third section quantifies this on squarefree inputs.

## How much rank is forced by the primes of a squarefree input?

### Takeaway

On every squarefree input the orientation-independent row \(C_{ij}\) has almost linear rank in the representation count when one input prime, or the total inert part, contributes a fixed fraction of \(\log n\). A discrepancy in the frequencies of the three local labels gives an explicit additional term even when all input primes are smaller.

### Cited Findings

- For \(f(P)=(x+y)^3/n\) on \(F_n\), a positive-real-arc difference has \(0<f\le1\). The inert-prime contribution to \(\prod_{i<j}f(P_i-P_j)\) is at least \((3/2-o(1))M^2\log M\). On split primes the exact local score at a three-branch orbit with occupancy \(b_0,b_1,b_2\) is \(\frac12\sum_{a<b}(b_a-b_b)^2-\sum b_a\). The valuation coefficient is three divided by the ramification index on passing to \(F_1\). [Earlier depth and score formulas](<../../reports/Prime collisions across cube representations.md>)
- For primitive pairs on a fixed input, the labels at \(p\mid n\) are the cubic roots \(-A_i/B_i\bmod p\). Coordinate reversal fixes the neutral root and interchanges the two nonneutral roots. Earlier determinant estimates use the same three labels to bound separation of represented sums. [Earlier ternary-label estimates](../Eisenstein%20product%20ideals%20and%20common%20determinant%20factors.md)

### Inferences

Let \(H=\log(2n)\), \(n_-\) be the product of the inert prime factors and \(P^+(n)\) its largest prime factor. For the \(M\) distinct positive unordered representations under consideration, let \(\rho_{(\beta)}\) be the \(\lceil\beta M\rceil\)-th smallest multiplicative rank of the rows of (1). Then for fixed \(0<\beta\le1\),
\[
 1+\rho_{(\beta)}
   \gg_\beta M\,\frac{\log(2M)+\log P^+(n)+\log n_-}{H}.             \tag{4}
\]
For any split \(p\mid n\), the transfer \([A:B:1]\mapsto[A:B:\sqrt[3]n]\) to \(F_1\) has ramification index three. All representations have unit coordinates, hence all reduce at depth one to the three infinite flexes in a single orbit. Its score is exactly \((3/2)\sum_a(b_a-M/3)^2-M\). At deeper levels any further negative term charges to some \(\kappa_{ij}\) incident to the pinned vertex, with total charge at most \(3\max_j v_p\kappa_{ij}\) per pin. In detail, two different depth-one flexes are related by one rotation. In the chart \(Z/Y\), transporting back by that rotation gives two parameters \(\sqrt[3]n/B\) whose difference has valuation \(1+3v_p(B_j-\omega^{\pm1}B_i)\). The analogous chart \(Z/X\) gives the same depth. Their minimum is \(1+3v_p\kappa_{ij}\); the depth beyond the first level is \(3v_p\kappa_{ij}\). Coincident depth-one flexes cannot yield a negative term at greater depth.

Retaining this first score, summing over split \(p\mid n\), and using \(\kappa_{ij}\mid C_{ij}\), improves the left-side lower bound for the total pinned log lcm by a constant multiple of \(\sum_{p\mid n,\,p\equiv1(3)}\sum_a(b_a-M/3)^2\log p\), at an additive cost \(O(MH)\). This includes the orientation-independent contribution from the neutral branch. For a single chosen split \(p\mid n\), orient every nonneutral point onto one branch. With two colors occupied the inner sum is at least \(M^2/6\). The matrix \(C\) permits a separate such choice on any subset without changing its entries. Also every \(p\mid n_-\) contributes \(M(M-1)\) to the inert valuation, because each pair contributes at least two. Half the usual inert lower bound plus half this input-prime estimate gives \(\gg M^2(\log(2M)+\log n_-)\) for large \(M\). Combining with the first-level estimate at the largest split input prime gives the numerator of (4), times \(M^2\), less \(O(MH)\). Finally apply this to the lowest \(\lceil\beta M\rceil\) rows. In a row of rank \(\rho\), Cramer's rule with a maximum-absolute-determinant column basis gives \(\log\operatorname{lcm}_j C_{ij}\le\rho\max_j\log C_{ij}\ll\rho H\). This proves (4), including the case that the largest input prime is inert.

### Gaps

The lower bound concerns the rank that would be necessary in a large fiber. A large prime or a large inert part does not alone bound that rank from above. The class-number and height estimates in the earlier work also leave this case open when the elliptic rank grows.

## Can a single genuine anchor, local squares and private external primes distinguish the occupied divisors?

### Takeaway

There are genuinely represented squarefree inputs with one primitive anchor and exponentially many other divisor candidates passing stringent tests at that anchor. Almost all the retained candidates have enough private simple external primes to give an identity minor in their valuation matrix. In the stronger local version every retained candidate is locally realizable at each prime of \(6n\) and each prime up to a prescribed power of \(\log n\).

### Cited Findings

- The primary previous obstruction to estimates based on the frequency of a single prime among actual triples uses the rank-one twist \(F_9\) and a multiplier built as an lcm of denominators. The original corpus also has separated local divisor candidates on inputs with no representation. Here the input itself is squarefree and has a fixed-form genuine primitive representation. [Earlier actual-triple construction](<../../reports/Prime collisions across cube representations.md>) and [earlier local candidate sets](../Separation%20of%20the%20coordinate%20sums.md)
- The proof uses the prime number theorem in the fixed progression \(1\bmod72\), the elementary two-color Ramsey bound \(R(k,k)\le {2k-2\choose k-1}\), quadratic reciprocity, and ideal factorization and the unit theorem in real quadratic fields. [Selberg, PNT for arithmetic progressions](https://doi.org/10.4153/CJM-1950-007-5), [Erdős and Szekeres, Theorem II](https://www.numdam.org/item/CM_1935__2__463_0/) and [Milne, *Algebraic Number Theory*](https://www.jmilne.org/math/CourseNotes/ANT.pdf)

### Inferences

**Two versions.** Write \(H=\log(2n)\). There are arbitrarily large squarefree
\[
 n=a^3+(a+1)^3=s_0(a^2+a+1),\qquad s_0=2a+1,
\]
with at least \(\exp(cH/\log H)\) distinct divisors \(s\) in the correct positive real window. The predicted integer
\[
 B(s)=\frac{n+s_0s(s_0+s)}{3\operatorname{lcm}(s_0,s)}
\]
is positive and split-prime-supported for each. For \(1-o(1)\) of these candidates there is a set of split primes outside \(6n\), each occurring to exponent **one** in \(B(s)\) and absent from every other listed \(B(s')\), whose logarithms sum to \(\gg H\). At every such prime the cubic has a point in \(\mathbb Z_p^2\) with coordinate sum exactly \(s\), congruent to a nonidentity rotation of the true anchor modulo that prime. The corresponding valuation columns are independent modulo every integer \(k\ge2\) simultaneously, and their lcm has logarithm \(\gg H\) times the size of the list.

Alternatively, fix \(0<\gamma<1-\log2\), for example \(\gamma=1/4\). One can require \(\exp(c_\gamma H^\gamma)\) distinct divisors and the same private-prime properties while demanding, for **every** candidate, an integral \(p\)-adic solution with sum exactly \(s\) at every \(p\mid6n\) and every \(p\le c_\gamma H^{1-\gamma}\). Further private primes depend on \(s\). Only the anchor is asserted to be a global integral representation.

**Parameters and the progression.** In the first version take \(h\to\infty\) and \(2h\) split primes in \([L,1.2L]\), \(L=C h\log h\), all \(1\bmod72\); the fixed-progression PNT supplies them. Sort and pair adjacent terms as \(q_j<p_j\), and set \(D=\prod p_jq_j\). In the second version use \(\log L=h^{1/\gamma-1}\). First group the primes by their residue modulo \(\prod_{p\le c\log L}p\), of size at most \(L^{1/3}\) for small enough \(c\) by Chebyshev's estimate. One class contains \(\gg L^{2/3}/\log L\) primes. Color pairs by their symmetric Legendre symbol. Since \(\log L\gg h\), the Ramsey bound leaves a monochromatic \(2h\)-clique. Use adjacent pairs from that clique.

Prescribe \(v_{p_j}(s_0)=1,\ v_{q_j}(a^2+a+1)=1\) by CRT, using one allowed class modulo each prime squared. The two factors of \(n\) have no common prime other than three, and we impose \(a\equiv0\bmod3\). At \(q_j\) in the second version choose the lift so
\[
 \left(\frac{3p_j(a^2+a+1)/q_j}{q_j}\right)=1 .
\]
This is possible because the root of \(a^2+a+1\bmod q_j\) is simple. For a fixed large absolute \(Z\), impose also \(a\equiv0\bmod p\) at all remaining primes \(p\le Z\). These give one progression of modulus \(\asymp_Z D^2\), since all designed primes exceed \(Z\). Sample \(X\le a\le2X\) in it with \(X=D^{20}\), so its length in sample points is \(T\asymp_Z X/D^2\).

A positive absolute proportion of these sample points give squarefree \(n\). Apart from three the linear and quadratic factors are coprime; at every untreated \(p>Z\) they have at most three roots in total mod \(p^2\). Through \(p\le X^{2/3}\) the rejected count is \(O(T/Z+X^{2/3})\). For \(p>X^{2/3}\) only the quadratic could have a square factor, putting \((2a+1)^2-4kp^2=-3\) with \(k\ll X^{2/3}\). Each nonsquare \(k\) has \(O(\log X)\) possibilities: the algebraic integer \(2a+1+2p\sqrt k\) generates an ideal of norm three in its real quadratic field, with at most two such ideals. The generators in its archimedean interval are related by units. Their positive absolute values have ratio at least \((1+\sqrt5)/2\), uniformly by the integral trace and norm of a quadratic unit. Both embeddings lie between \(c/X\) and \(CX\) in absolute value. Square \(k\) gives at most boundedly many factorizations of \(-3\). This excludes \(O(X^{2/3}\log X)=o(T)\) more values. Choose fixed \(Z\) sufficiently large.

**The candidate divisor and its pinned polynomial.** Each subset of \(\{1,\ldots,h\}\) gives \(U=\prod p_j,\ V=\prod q_j,\ r=V/U,\ s=s_0r\), with products here over the subset. Adjacent pairing gives \(5/6\le r\le1\), since the sum of all log gaps is at most the length of the full log interval. Distinct subsets give distinct ratios, and all resulting \(s\mid n\) lie strictly above \(n^{1/3}\) and at most \((4n)^{1/3}\) for large \(a\). Discard the empty subset when asking for a new candidate. Since \(\gcd(s_0,s)=s_0/U\),
\[
 F_r=3V B(s)=F_0(s)=\frac{(2s+s_0)^2+3}{4}
                   =\frac{(2r+1)^2s_0^2+3}{4}.                       \tag{5}
\]
Here \(F_0(s)=s^2+s_0s+n/s_0\) denotes the anchor's quadratic. It is odd since \(2s+s_0\) is odd, and it has \(v_3=1\) since \(r\equiv1\bmod3\). For an odd inert prime the congruence \(x^2=-3\bmod p\) is impossible. Thus every \(B(s)\) is split-supported. Divisibility by \(V\) also follows from \(s\mid n\) and formula (3).

**Private and simple prime divisors.** Fix \(r\ne1\). Outside \(6D\), a common prime of \(F_r,F_t\), \(t\ne r\), divides the numerator of \((2r+1)^2-(2t+1)^2\), since (5) makes \(s_0\) a unit there. A prime outside \(6D\) common to \(F_r,n\) divides the numerator of \(r(r+1)\) by \(4(a^2+a+1)=s_0^2+3\). To exclude a repeated coordinate in the reduced rotated pair, also remove primes dividing \(a^3-(a+1)^3=-(3s_0^2+1)/4\). Among divisors of \(F_r\) away from \(6D\) these divide the numerator of \((r-1)(r+2)\). Let \(S_r\) be the primes of these nonzero fixed coefficient numerators, omitting primes of \(6D\). Its cardinality is \(O(2^h\log D)\) since each numerator has height \(D^{O(1)}\).

For \(p\in S_r\) not dividing the fixed small-prime progression modulus, divisibility \(p^k\mid F_r\) cuts out at most two classes of the sample index modulo \(p^k\), or none if \(p\mid 2r+1\). Summing the class-count bounds \(2(T/p^k+1)\) to \(k=O(\log X/\log p)\) gives an expected logarithmic contribution
\[
 \ll \sum_{p\in S_r}\frac{\log p}{p-1}+O(|S_r|\log X/T)
 \ll h+\log\log(3D).
\]
The second inequality follows by maximizing the decreasing prime weights at the smallest primes and using the PNT. Finitely many primes from the fixed progression may add a fixed bounded expected weight, as its local modulus is fixed and the roots are simple. For \(p\mid D\), the integer \(2s+s_0=(2V+U)s_0/U\) progresses with step of valuation at most two whenever it can be a unit mod \(p\). Indeed \(p\mid2V+U\) and \(p\mid U\) cannot both hold for odd \(p\). Simple-root counting beyond depth two gives, besides the deterministic \(2\log D\), expected contribution \(O(\sum_{p\mid D}\log p/(p-1)+h\log X/T)\).

The expected full log weight of primes outside \(6D\) appearing at exponent at least two in \(F_r\) is \(O_Z(1)+o(1)\). For \(p\le X^{2/3}\), add the class counts for \(k\ge2\) just used, observing that a valuation \(v\ge2\) contributes at most \(2(v-1)\log p\). This costs \(O(1+X^{2/3}\log X/T)\). For \(p>X^{2/3}\), the injective positive integer \(x=2s+s_0\ll X\) must satisfy \(x^2-4kp^2=-3\), \(k\ll X^{2/3}\). The same uniform norm argument excludes \(O(X^{2/3}\log X)\) sample points; each contributes \(O(\log X)\) weight.

Across all \(2^h-1\) candidates the expectation of the nonprivate and repeated-prime weight **in excess of \(2\log D\) per candidate** is \(O(2^h(h+\log\log(3D)))\). This refers to the upper bound formed from all \(S_r\) valuations, excess valuations above two at \(D\), and square-divisible terms. By Markov, with arbitrarily large fixed success probability this upper bound is at most an absolute constant times its expectation. Choose success probability large enough to intersect the positive-density squarefree set. Outside an \(O((h+\log\log D)/\log D)\) fraction of the candidates, the total excluded weight is then at most \(3\log D+O(1)\). Since \(\log F_r=2\log X+O(1)\), the remaining simple private external prime divisors have total log weight \(\gg\log X\), also in \(B(s)\) itself. At any such prime \(p\), the polynomial of the two possible anchor orbit sums has \(s\) as a root mod \(p\), and the associated rotated coordinate pair has distinct residues. The two roots of the coordinate quadratic \(x^2-sx+(s^3-n)/(3s)\) lift by Hensel's lemma, giving the stated local solution with sum precisely \(s\).

**All input and small-prime tests.** In the second version the residual integer \(s_0/\prod_{j=1}^h p_j\) has at most \((1+o(1))\log\log X\) prime factors with probability \(1-o(1)\) on the sample progression. For primes \(p\le T^{1/4}\) off its modulus, the divisibility indicators have mean \(1/p+O(1/T)\) and off-diagonal second moments \(1/(pq)+O(1/T)\). Their summed variance is \(O(\log\log X+T^{-1/2})\). Primes larger than \(T^{1/4}\) contribute at most \(O(\log X/\log T)=O(1)\), and the designed primes have exact prescribed valuations. Thus this additional high-probability event can be included in the preceding selection.

Impose on the subsets the binary kernel conditions \((r/p)=1\) for all odd primes of this residual. These are homogeneous linear conditions on the subset indicators, with \(U,V\) units at every such prime. The surviving fraction is at least \((\log X)^{-\log2-o(1)}\). As \(h\asymp(\log X)^\gamma\) and \(\gamma<1-\log2\), the previously bad fraction \(O(h/\log X)\) is negligible relative to this kernel. Almost all retained candidates still have their private simple primes.

The necessary coordinate-difference discriminant is
\[
 \Delta(s)=\frac{4n/s-s^2}{3},\qquad
 3\Delta(s)=s_0^2(r^{-1}-r^2)+3r^{-1}.                               \tag{6}
\]
It is a positive integer in the real window since \(r\equiv1\bmod3\). At \(p\le c\log L\) the prime choices give \(r\equiv1\bmod p\), hence \(\Delta(s)\equiv1\bmod p\) for \(p\ge5\). Since \(r\equiv1\bmod72\), also \(\Delta(s)\equiv1\bmod8\) and \(1\bmod3\); at 2 both \(s\) and a square root are odd. At \(p\mid n/s\) all primes are split since the inert part divides every \(s\); the nonzero class \(-s^2/3\bmod p\) is a square. At a residual \(p\mid s_0\) still dividing \(s\), the class \(4n/(3s)\) is the anchor class \(1\) times \(r^{-1}\), a square by the kernel. At a designed \(p_j\mid s\), its pair was not exchanged, and every exchanged ratio has Legendre symbol one at \(p_j\) by monochromaticity. At a switched-in \(q_j\mid s\), the square character equals that of \(3p_j(a^2+a+1)/q_j\) times the product of the other switched ratios, all of character one. This was ensured by the initial lift. All these odd-prime residues are nonzero, so the quadratic square roots lift; using \((s\pm\sqrt{\Delta(s)})/2\) gives the required integral local coordinates. Finally \(H\asymp\log X\asymp h\log h\) in the first version and \(H\asymp h^{1/\gamma}\) in the second.

### Gaps

These many candidate rows have one true anchor. The argument does not show that the other rows are globally represented, or prove all pairwise constraints amongst the candidates. It therefore rules out an inference from the single-anchor tests, even with the local tests and saturated rank above. It does not bound the size of an actual squarefree fiber or answer the unconditional Erdős question.
