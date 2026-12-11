# Eisenstein product ideals and common factors of determinants

Let \(S\) be any set of \(M\) distinct ordered positive primitive solutions \(P=(a,b)\) of \(a^3+b^3=N>1\). Write \(s_P=a+b\), \(K=\mathbb Q(\omega)\), \(\omega^2+\omega+1=0\), and

\[
 \beta_P=-\omega(a+\omega b)/s_P,\qquad
 \beta_P+\bar\beta_P=1,\qquad |\beta_P|^2=N/s_P^3.
\]

All but \(O(M^{5/3})\) unordered endpoint pairs are uniquely determined within \(S\) by the fractional ideal \((\beta_P\beta_Q)\), including endpoints counted twice. There is also a bound \(O(M^{3/2}\sqrt{\log(3N)/\log\log(9N)}+M)\) for the exceptions. Both bounds hold for every \(N\). If \(N\) contains an inert prime, if \(27\mid N\), or if \(N\equiv\pm2\bmod9\), there are no exceptions. Here and below a pair is exceptional when it is one of two different unordered pairs with the same product ideal.

There is an unconditional consequence for every large fiber that does not require equal product ideals. For distinct \(P=(a,b)\), \(Q=(c,d)\) put \(g(P,Q)=\gcd(N,|ad-bc|)\). For \(0<\eta<1/24\) and \(k=\lfloor 2/(1-24\eta)\rfloor+1\),

\[
 \#\{\{P,Q\}\subset S:g(P,Q)\le N^\eta\}
       \ll_\eta M^{2-1/k}. \tag{1}
\]

For instance \(k=3\) works for every fixed \(\eta<1/72\). Thus for any sequence of growing fibers almost every pair of its primitive points has a determinant sharing a factor larger than \(N^{1/24-\epsilon}\) with \(N\), for each fixed \(0<\epsilon<1/24\). The proof uses the rational determinant and three-letter labels.

For unordered endpoints, both choices of relative orientation satisfy this lower bound outside the same order of exceptional pairs. Moreover one orientation always has a factor at least \(4^{-1/3}N^{1/6}\). In fact, writing \(-Q=(d,c)\) for the swap,

\[
 g(P,Q)g(P,-Q)=N\frac{\gcd(s_P,s_Q)^3}{s_Ps_Q}. \tag{4}
\]

At \(p^e\parallel N,\ p\ne3\), the exponent on each side is \(2e\) when both points are neutral, zero when exactly one is neutral, and \(e\) when both are active. In that last case exactly one relative orientation agrees. At three, if it divides \(N\), both sums have valuation \(e-1\) and the two ratios are nonidentity cube roots modulo \(3^e\); comparison with a root and its inverse contributes \(e\) and \(e-1\). This proves (4). The bound follows from \(s_Ps_Q\le(4N)^{2/3}\). Applying (1) in the set containing both orientations gives the almost-everywhere statement.

## When a unit can give a second decomposition

The element \(z=\beta_P\beta_Q\) itself always recovers the unordered endpoints. Indeed \(\beta_P+\beta_Q=1+z-\bar z\), and the two factors are roots of one quadratic. The identity \(\beta=(1+i\sqrt3(b-a)/(a+b))/2\) distinguishes the points at fixed \(N\). Equal fractional ideals therefore give a unit quotient \(B\in\mu_6\), and each ideal has at most six candidate pairs. [Two-factor recovery](divisor-products.md#a-multiplicative-restriction-visible-at-each-prime)

If \(3\nmid N\), every \(\beta\) reduces to \(-1\) at \(\pi=1-\omega\), so \(B\in\mu_3\). If \(3\mid N\), write \(e=v_3(N)\). Then \(e\ge2\), and \(s_P=3^{e-1}t_P\) with \(t_P\equiv N/3^e\bmod3\). In fact \(a^2-ab+b^2=s_P^2-3s_Pb+3b^2\equiv3b^2\bmod9\), with \(3\nmid b\). The leading residue of \(3^{e-1}\beta_P/\pi\) modulo \(\pi\) is \(b/t_P\), the same fixed multiple of \(b\) for every point.

The unit \(B=-1\) is impossible also in this ramified case. If \(\beta_1\beta_2=-\beta_3\beta_4\), the two root-sum identities give \(\sum_{i=1}^4\beta_i=2\), hence \(\sum_i(b_i-a_i)/s_i=0\). Multiply by \(3^{e-1}\) and reduce modulo three. Since \(b_i-a_i\equiv 2b_i\bmod3\) and all \(t_i\) have the same nonzero residue, the four \(b_i\)'s include exactly two of each nonzero residue. Their product is \(1\bmod3\). The displayed leading residues now give \(B\equiv1\bmod\pi\), contradicting \(B=-1\). If \(e\ge3\), each \(\beta\) has \(\pi\)-valuation \(3-2e\), so \(\beta/\bar\beta=-1+1/\bar\beta\equiv-1\bmod\pi^{2e-3}\). Consequently \(B^2=B/\bar B\equiv1\bmod\pi^{2e-3}\). Every nonidentity cube root differs from one to \(\pi\)-valuation exactly one. Thus \(B=\pm1\), leaving only \(B=1\).

At \(p^v\parallel N,\ p\ne3\), record which of \(s_P,a+\omega b,a+\bar\omega b\) vanishes at a chosen place over \(p\). The factors are pairwise coprime at these places. At split primes the valuation pair of \(\beta_P\) above \(p\), divided by \(v\), is one of \((-1,-1),(1,0),(0,1)\). Pairwise sums of these three vectors distinguish the six unordered pairs of labels. At an inert prime only the first label occurs. [Prime-factor valuations](primitive-meridians-and-units.md#the-two-valuation-matrices)

Suppose the endpoints \(P,Q\) have the same label at such a prime. Any competing endpoint pair has that same repeated label by equality of the ideals. For a nonneutral label, all four factors \(\beta\) have positive valuation at one conjugate place, and at the opposite place they all reduce to \(1\). Hence \(B\equiv1\) there. Since \(p\ge7\) all six units remain distinct. At a neutral label every \(\beta\) has a pole. Thus \(\beta/\bar\beta\equiv-1\) at the chosen place and \(B^2\equiv1\). The cube roots remain distinct also in characteristic two, giving \(B=\pm1\), and the negative sign was excluded above. In particular one inert prime dividing \(N\) gives uniqueness for every pair. For \(N\equiv\pm2\bmod9\), both summands have the same nonzero residue modulo three. Expanding \(\beta=-(1-\pi)(1-\pi b/s_P)\) gives \(\beta\equiv-1\bmod\pi^2\), independently of orientation. The three cube roots are distinct modulo \(\pi^2\), again giving uniqueness.

## Counting endpoint pairs whose labels all differ

For every \(p^j\mid N\) give the level weight \(\log p\) and label a point by \(-a/b\bmod p^j\), a cube root of unity. The denominator is a unit. Each level has at most three labels. The sum of the weights of the agreeing levels of two points is exactly \(\log g(P,Q)\). Distinct points have nonzero determinant of absolute value strictly less than \(N^{2/3}\), since their coordinates are positive and smaller than \(N^{1/3}\). Thus their total disagreement weight exceeds \(H/3\), where \(H=\log N\). For \(p\ne3\) the cube roots lift uniquely and a disagreement is the same at every level. At three the first \(e-1\) levels are fixed and the last has at most two labels. Indeed \(-a/b=1-3^{e-1}t_P/b\) with \(3\nmid t_Pb\).

Join two distinct endpoints whenever their labels differ at **every** prime \(p\ne3\) dividing \(N\). Repeated endpoints have unique product ideals whenever \(N\) has a prime other than three, by the preceding argument. For \(N=3^e\), the only remaining case is \(N=9\), where there are just the two endpoints \((1,2),(2,1)\). These bounded cases can be absorbed in the estimates.

This graph contains no \(K_{3,3}\). In such a subgraph, at every prime other than three the sets of letters used by its two triples would be disjoint. At least one triple would be constant and the other would use at most two letters. Their six within-triple pairs would therefore disagree at this prime at most twice in total. If \(e=v_3(N)\ge2\), the two triples could contribute at most four disagreements at the last binary level and zero at the other levels above three. Their combined weight is at most \(4\log3\le2e\log3\). Altogether their six differences would have weight at most \(2H\). Each must have weight strictly exceeding \(H/3\). Every exceptional endpoint pair is an edge of this graph. Counting common neighbors of triples gives \(\sum_v\binom{\deg v}{3}\le2\binom M3\), hence \(O(M^{5/3})\) edges. The case \(v_3(N)\ge3\) already has exact uniqueness.

For the second bound, let \(T\) be the common neighborhood of two distinct vertices, and \(H_3=v_3(N)\log3\). Write \(D\) for the weight of their disagreeing primes outside three. Then \(D>H/3-H_3\). At those primes the common neighbors can use only one letter. At the remaining primes outside three they can use at most two letters. The sum of squared label frequencies is therefore at least \(1\) and \(1/2\), respectively. The established critical branch estimate records one common label at three, so its collision statistic satisfies \(I(T)\ge H_3+D+(H-H_3-D)/2\ge 2H/3\). It yields \(|T|\ll\log(3N)/\log\log(9N)\). Counting common neighbors of pairs now proves the second exceptional-pair estimate. [Critical branch estimate and its determinant proof](aggregate-secants.md#critical-branch-concentration-with-unrestricted-rank)

In particular for \(3\nmid N\), at most \(O(M^{5/3})\) ordered quartets of distinct unordered pairs can have both their norm and phase valuation matrices deficient. The earlier four-column classification associates every such quartet, after reordering and choosing orientations, with a collision of two different ideal-product decompositions. The full oriented set has at most \(2M\) elements, and an ideal has at most six decompositions. The same link gives multiplicative rank at least seven for every quartet in the exact-uniqueness classes with \(3\nmid N\). This rank conclusion extends to \(27\mid N\) and to every \(N\) with an inert prime factor, even at \(3\mid N\). The required input in the classification is that any three sets of active primes have a common member. Otherwise \(s_1s_2s_3/N\) would be an integer strictly between one and four. If \(e=v_3(N)\ge3\), its 3-adic valuation is \(2e-3\ge3\). If an inert prime \(p\ne3\) divides \(N\), the quotient contains \(p^{2v_p(N)}\ge4\). Either condition is impossible. The valuation at three in the norm matrix is a constant row, and in the phase matrix it is zero, so the four-column argument with its split rows applies verbatim. [Four-column classification](primitive-meridians-and-units.md#a-four-point-exclusion-for-even-square-free-inputs)

## A positive-power common factor for almost all determinants

For any two probability vectors \(u,v\) on three letters,

\[
 \|u\|^2+\|v\|^2+4u\cdot v\ \ge\ 3/2. \tag{2}
\]

Fix \(u+v\). The left-hand side is a concave quadratic in \(u-v\), so a minimum occurs at a vertex of the feasible polytope. There is at most one coordinate where \(u\) and \(v\) are both positive at such a vertex, since otherwise mass can move in opposite directions in those two coordinates. If the supports are disjoint one distribution is a point mass and the other uses at most two letters. If there is one shared coordinate with masses \(s,t\) and one exclusive letter per side, the left side equals \(3/2+2(s+t-1/2)^2\). Finally, if one side is a point mass and the other assigns mass \(t\) to its letter, the expression is at least \(1+t^2+(1-t)^2/2+4t\ge3/2\). This proves (2).

For sets of \(k,l\) distinct endpoints let \(u,v\) be their respective empirical frequencies at one prime-power level. Within the first set the average agreement weight with replacement is less than \(H(2/3+1/(3k))\) for \(k\ge2\), by the strict determinant bound off the diagonal. The second set has the analogous estimate with \(l\). Summing (2) with the actual prime-power weights therefore gives

\[
 \frac1{kl}\sum_{P\in A,\,Q\in B}\log g(P,Q)
   > H\left(\frac1{24}-\frac1{12k}-\frac1{12l}\right) . \tag{3}
\]

Here \(g(P,P)=N\) when the sets overlap. Choose \(k\) as in (1) and a fixed \(l\ge k\) large enough that the bracket is at least \(\eta\). The graph of pairs with \(g\le N^\eta\) has no \(K_{k,l}\). Counting \((k+1)\)-vertex stars gives \(\sum_v\binom{\deg v}k\le(l-1)\binom Mk\), proving (1). The threshold \(1/24\) is optimal for the particular argument using only (2) and the two asymptotic within-set budgets \(2/3\): mix disjoint distributions \((1,0,0),(0,1/2,1/2)\) with weight \(1/3\) and overlapping distributions \((3/4,1/4,0),(0,1/4,3/4)\) with weight \(2/3\), symmetrizing the sides in each case. Both squared norms average \(2/3\), and the cross agreement averages \(1/24\). This local extremum makes no assertion about realizability on a cubic.

There is also a geometric interpretation. For two distinct points with primitive chord direction \((u,-v)\) and \(u^3\ne v^3\), its third intersection has reduced denominator \(D\) with \(|u^3-v^3|/D\ge g(P,Q)\). If \(u=v\), the endpoints are a swapped pair, since a fixed sum determines the two summands. There are at most \(M/2\) such pairs. Consequently for any fixed \(0<\alpha<1/72\), all but \(O_\alpha(M^{2-\delta_\alpha})\) pairs have \(\max(|u|,|v|)>N^\alpha\), for some \(\delta_\alpha>0\). Use (1) with \(3\alpha<\eta<1/24\) and \(|u^3-v^3|\le 2\max(|u|,|v|)^3\). In particular a density at least \((\log(2N))^{-C}\) of chords of height at most \(N^\alpha\) gives a rank-independent logarithmic-power bound for that fiber. Control of that density for general \(N\) remains open. [Exact chord identity](crt-lifts.md#the-exact-chord-denominator-from-the-modular-roots)

There is a second rank-independent criterion involving only divisors of the given input. Suppose exactly \(t\) distinct values of \(g(P,Q)>N^\eta\) occur, with \(P\ne Q\), and let \(h\) be the number of split prime factors of \(N\) plus \(\mathbf1_{9\mid N}\). Then

\[
 M\ll_\eta \binom{2h+t}{t}^{k}. \tag{5}
\]

Indeed a graph on \(M\) vertices of average degree \(D\) has an independent set of size at least \(M/(1+D)\), by taking the vertices occurring before all their neighbors in a random ordering and applying Jensen's inequality. Equation (1) gives an independent set of size \(\gg_\eta M^{1/k}\). Its pairwise agreement weights assume at most \(t\) values. Embed the three labels of each nonconstant coordinate as the vertices of an equilateral triangle centered at zero, at squared radius \(2w/3\) for a coordinate of weight \(w\). Then \(w\) times the indicator of agreement differs from the vertex inner product by the constant \(w/3\). The same representation works for the binary coordinate at three by retaining two vertices. All other levels are fixed or duplicate a split-prime label, so the combined dimension is at most \(2h\). For each embedded point \(v\) take the polynomial \(\prod_{\lambda}(\langle v,X\rangle-\lambda)\) over the at most \(t\) off-diagonal inner products. Its value vanishes at every other point and is nonzero at \(v\), since the diagonal agreement has weight \(H\). These polynomials are linearly independent. The space of polynomials of degree at most \(t\) has dimension \(\binom{2h+t}{t}\), proving (5). In particular a bounded number of large determinant factors implies a fixed logarithmic power, even if arbitrarily many smaller factors occur. A superpolylogarithmic sequence would require \(t\to\infty\) for every fixed \(\eta<1/24\).

## Two more exact congruence classes and a finite check

Suppose \(3\nmid N\), \(p=13\) or \(19\), and \(N\in 2(\mathbb F_p^\times)^3\). In \(\mathbb Z[\omega]/p\simeq\mathbb F_p^2\), every factor is \((u,1-u)\) with \(u(1-u)\in 2(\mathbb F_p^\times)^3\), by its norm. The only possible \(u\)'s in either field are \(-1,1/2,2\), by listing the \(p-2\) residues different from zero and one. Below are their six unordered product residues. For the displayed cube root \(w\), multiplication by \((w,w^2)\) sends every entry outside its row. The inverse rotation therefore does also. All ideal products on the full oriented fiber have unique decompositions.

| \(p\) | \(w\) | Products in \(\mathbb F_p^2\) |
| --- | --- | --- |
| 13 | 3 | \((4,1),(1,6),(11,11),(10,10),(6,1),(1,4)\) |
| 19 | 7 | \((4,1),(1,9),(17,17),(5,5),(9,1),(1,4)\) |

At \(p=19\) the row is also disjoint from its rotations by the negatives of \((1,1),(w,w^2),(w^2,w)\). Thus this particular uniqueness criterion holds even when \(3\mid N\).

On the eight oriented points from the four-pair square-free example \(N=2724248230569896697541\), all 36 products with repetition had distinct ideals. Exactly two unordered pairs of these eight vertices disagreed at all ten primes. For \(1729\) the four oriented endpoints gave ten distinct ideals and two all-disagreeing pairs. These checks use \(\beta=(b+(b-a)\omega)/s_P\), ordinary multiplication with \(\omega^2=-1-\omega\), and testing equality against the six unit rotations. Two vertices disagree everywhere on these square-free examples precisely when \(\gcd(N,|ad-bc|)=1\). [Four-pair input and factorization](secants.md#infinitely-many-genuine-parallelograms-with-four-positive-coprime-pairs)

An actual collision occurs at \(N=9\). The factors for \((1,2),(2,1)\) are \((2+\omega)/3,(1-\omega)/3\); their ratio is \(1+\omega\). All three unordered pairs with repetition give the same product ideal.

The exact check also ran on all 261 repeated primitive fibers in the box \(1\le a<b\le1000\), testing 2,610 products. It verified the unit and determinant identities and checked the common neighborhoods of all triples. [Reproduce with Node](../code/check_829_product_ideals.mjs)

Neither (1) nor the bound on ideal collisions alone controls the size of a fiber. For example ternary words of length \(h\), with equal coordinate weights, allow exponentially many words whose pairwise agreement fractions all lie strictly between \(1/6\) and \(1/2\). Take \(\lfloor e^{c h}\rfloor\) independent uniform words for sufficiently small \(c>0\). Each pair has binomial agreement count of mean \(h/3\), and the probability of either tail is exponentially small in \(h\), so the union bound gives the claim. One may also forbid duplicate unordered letter multisets among the coordinatewise sums of two words. For four distinct independent words this coincidence has per-coordinate probability \(5/27\); a coincidence sharing an endpoint forces two words equal, and a repeated-word pair can coincide only with itself once the words are distinct. A second union bound preserves the exponential size. These are abstract words. The example isolates the remaining need to use the global integer lifts.
