# How many prime powers distinguish a higher-rank point?

Let \(F_d:x^3+y^3=d\) with \(d>0\) cube-free, \(r=\operatorname{rank}F_d(\mathbb Q)>0\), and \(t=\log(2d)\). Write \(q(P)\) for the reduced denominator and \(H(P)=3\widehat h_{F_d}(P)\). An unsigned point is the pair \(\{P,-P\}\). A list of prime powers **distinguishes** \(P\) if they all divide \(q(P)\) and the only unsigned nonzero point \(W\) satisfying
\[
             H(W)\le H(P),\qquad p^a\mid q(W)\text{ for every listed }p^a
\]
is \(\{P,-P\}\). This tests the entire rational group, including mixed-sign points and exact height ties.

**Theorem.** Assume the bounded-degree Vojta inequality with empty boundary used in the [independent-pair gcd estimate](Which%20shorter%20points%20can%20cover%20a%20denominator.md#an-inequality-for-every-independent-pair). There is an absolute \(B\) such that every positive \(P\) with \(H(P)>Bt\) can be distinguished by at most \(2r+4\) split prime powers. Each exponent can be chosen to be a power of two. With a cutoff \(B_r t\), at most \(r+2\) suffice. Assuming also rational \(abc\), the entries in either assertion can all be good split primes occurring to exponent exactly one in \(q(P)\).

Ordinary empty-boundary Vojta for rational points over fixed number fields also suffices in every use of the independent-pair estimate here. A variable scaling of the cubic twist gives the same estimate for every independent pair, including mixed-sign competitors. [Fixed-field proof](Which%20shorter%20points%20can%20cover%20a%20denominator.md#obtaining-the-same-estimate-from-ordinary-vojta)

There is also an **unconditional** replacement for the distinguishing theorem. Allow each prime-power test to specify which of at most three cubic roots the numerator ratio occupies. Then \(C(r+1)\) tests from the primitive integer \(dq(P)^3\) suffice for every positive \(P\) above an absolute constant height, even against all signed points. This includes denominator one. For \(H(P)>B\log(2d)\) all tests can instead be drawn from \(q(P)\) alone. At the fifth taxicab number, one representation requires exactly two such tests.

Two further estimates apply to divisibility tests alone.

- Unconditionally, above an absolute cutoff, at most \(r+2\) split prime powers suffice to leave a list of at most \(C^{r+1}\) unsigned points up to the given height, including \(P\). The constant \(C\) is absolute.
- Under the indicated Vojta inequality, **two** split prime powers distinguish a density-one set of positive points on each fixed positive-rank twist, in the shells \(Y\le H(P)<2Y\). Under \(abc\) both can be ordinary good split primes of exact exponent one. The points distinguished by two have at most \(O((1+\log m)^2)\) different heights at every \(n=dm^3\), with an absolute constant independent of rank.

The first assertion controls every high point, including those with many smaller points at every individual prime. Its list length still depends on rank. The two-entry assertion leaves a sparse exceptional set on each fixed twist.

## A packing bound for the competitors of one point

Put \(Y=H(P)\). Write \(P=[j]G\), with \(G\) a generator of the saturated rational line through \(P\). Use the split primes \(p\) first occurring at \(j\) on this line. For each such \(p^e\parallel q(P)\) use the level \(p^a\) with \(a=2^{\lfloor\log_2 e\rfloor}\) and weight \(a\log p\). At most one level per prime is used. At \(Y>Ct\) their total weight \(D\) satisfies
\[
                       cY\le D\le CY.                                      \tag{1}
\]
Indeed the split primes new on the line carry a fixed fraction of height and rounding retains at least half. Under \(abc\) use the good split primes of exact exponent one, with weight \(\log p\). They too satisfy (1). The constants are absolute. [Proof of the weight on the saturated line](Which%20shorter%20points%20can%20cover%20a%20denominator.md#how-much-of-a-denominator-is-new-on-its-own-line)

Sample a level with probability its weight divided by \(D\). For \(W\ne O\), let \(f(W)\) be the probability that its denominator contains this level. If \(W\ne W'\), the probability that both contain it is at most
\[
   \frac{\log q(W-W')}{D}\le C_0\frac{H(W-W')}{Y}.                      \tag{2}
\]
Every level gives a subgroup upon adjoining the origin. The sum of the weights reached by a nonzero difference is at most its log denominator, since the primes are distinct. Finally \(\log q(V)\le H(V)+O(1)\) and \(H(V)\gg t\) for each nonzero \(V\) on a positive-rank twist. Such twists have trivial rational torsion. These facts hold also when a difference has coordinates of opposite signs. [Height comparisons and denominator subgroups](Occupied%20denominators%20in%20growing%20rank.md#the-facts-used)

For \(0<u\le1\), let \(N(u)\) count signed nonzero points of height at most \(Y\) with \(f(W)\ge u\). There is an absolute \(A\ge2\) such that
\[
                          N(u)\le 2 A^r u^{-(r+1)}.                       \tag{3}
\]
In the Euclidean norm \(\sqrt H\), cover the ball of radius \(\sqrt Y\) by at most \((A/u)^r\) balls of radius \(\kappa u\sqrt Y\), by maximal separated packing. Choose an absolute \(\kappa>0\) small enough that (2) is at most \(u^2/2\) for any two distinct points in one ball. If a ball contains \(h\) qualifying points and \(X\) is the number of them hit by one random level, then \(S=\mathbb E X\ge hu\). Counting ordered pairs and then applying the variance inequality gives
\[
           S^2\le \mathbb E X^2\le S+h(h-1)u^2/2\le S+S^2/2.
\]
Thus \(S\le2\) and \(h\le2/u\). Summing over the balls proves (3). In particular it is the logarithm of the one point's denominator that pays for this estimate. The possibly much larger common multiplier has disappeared.

## Simultaneous first occurrence

Take \(k\) independent samples with replacement. A specified competitor survives all tests with probability \(f(W)^k\). Shorter multiples on the same line have \(f(W)=0\), and the only ties on that line are \(\pm P\). For any collection \(\mathcal W\) of the remaining competitors with \(f(W)\le\eta\le1\), (3) and integration give, for \(k>r+1\),
\[
 \mathbb E\#\{W\in\mathcal W:W\text{ survives}\}
 =\sum_{W\in\mathcal W} f(W)^k
 \le \frac{2k A^r}{k-r-1}\,\eta^{k-r-1}.                              \tag{4}
\]
The same upper bound applies if both signs are counted. There are finitely many competitors at bounded height. Setting \(k=r+2,\eta=1\) proves the unconditional list bound after including \(P\) and enlarging the absolute constant.

For every independent competitor, \(Df(W)\le\log\gcd(q(P),q(W))\). The cited bounded-degree Vojta consequence bounds the right hand side by \(\epsilon(H(P)+H(W))+C_\epsilon t\), with no exceptional independent pair. Thus for *any fixed* \(\eta>0\), every such \(W\) has \(f(W)\le\eta\) whenever \(Y>B_\eta t\), uniformly in the rank. For \(k=r+2\) choose \(\eta\) depending on \(r\) so the right side of (4) is at most \(1/2\). For \(k=2r+4\), the exponent of \(\eta\) is \(r+3\), so a single absolute choice, for example \(\eta=1/(16A)\), makes (4) less than \(1/2\) for every \(r\ge1\). In both cases with probability at least \(1/2\) there is no surviving competitor. Removing repetitions gives the claimed distinguishing list. The argument also gives a common cutoff for \(k=\lceil(1+\delta)(r+1)\rceil+1\) for each fixed \(\delta>0\).

At \(n=dm^3\) the actual levels come from the list of \(p^{2^i}\mid m\). Write \(s(m)=\sum_{p^b\parallel m}(1+\lfloor\log_2 b\rfloor)\). Any fixed nonempty collection of these levels distinguishes at most one unsigned point across *all* heights. Of two distinct points, the one at greater or equal height would still see the other. Thus the count of high represented heights, or of high unsigned representations themselves, is at most \(\sum_{i=1}^{\min(k,s(m))}\binom{s(m)}{i}\). In the unconditional list version multiply this bound by \(C^{r+1}\), using monotonicity of each level intersection's prefix up to its largest qualifying height. Also \(s(m)\ll 1+\log(2m)/\log(2+\log(2m))\). [Counting available levels](Counting%20heights%20by%20early%20occurrences%20of%20prime%20powers.md#why-the-bound-at-a-single-integer-is-uniform)

The positive probability in the proof gives a weighted version. Take high positive unsigned points with \(Y_0\le H(P)<2Y_0\) and choose the same \(k\) for all of them. Ordered distinguishing tuples, allowing repeats, are disjoint between different points. Each point accounts for at least \((cY_0)^k/2\) of their weight under the product of the unnormalized level weights. In the universal list for \(m\) the single weights \(2^i\log p\), summed over \(2^i\le v_p(m)\), total at most \(2\log m\). Consequently the number of such points is at most \(2(2\log(m)/(cY_0))^k\). For exact exponent-one witnesses, the numerator can use the logarithm of the product of the good split primes in \(m\), without the factor two.

## Why two suffice almost everywhere

Fix \(d\). Over positive \(P\) with \(Y\le H(P)<2Y\), let \(\Delta_d(Y)\) be the maximum of \(f_P(W)\) over independent \(W\) with \(0<H(W)\le H(P)\), using zero for an empty set. The uniform gcd inequality and (1) imply \(\Delta_d(Y)\to0\). Choose integers \(U(Y)\to\infty\) with \(U(Y)=o(\log Y)\) and \(U(Y)\Delta_d(Y)\le1/2\) for large \(Y\). For example take the integer part of the smaller of \(\sqrt{\log Y}\) and \(1/(2\Delta_d(Y))\), with the second term infinite at zero.

Outside a proportion \(O_d(U(Y)/\log Y+U(Y)^{-2/r})\) of the positive shell, there is a first good split dyadic level, based on \(p>Y^{r/2}\), with at most \(U(Y)\) unsigned nonzero points up to \(H(P)\). This is the box estimate for a single shell, which permits choosing the parameter separately at each \(Y\). Under \(abc\) that first level can be a prime of exact exponent one. Among those competitors the probability that the second, sampled level hits even one independent competitor is at most \(U(Y)\Delta_d(Y)\le1/2\). Every shorter collinear point already misses the sampled level. Thus some choice of the second level distinguishes \(P\) together with the first. The bound at an individual multiplier follows by counting at most \(s(m)+\binom{s(m)}2\) lists. [Single-shell estimate for early occurrences](Counting%20heights%20by%20early%20occurrences%20of%20prime%20powers.md#why-most-points-meet-the-test)

The explicit point \((719,1656)/35\) on \(F_{114589}\) illustrates the difference between the individual and joint requirements. Both 5 and 7 already occur at lower heights, while their joint level distinguishes the point including signed competitors. This finite example uses the nonsplit prime 5 and concerns unrestricted primes. [Exact height and integer checks](Which%20shorter%20points%20can%20cover%20a%20denominator.md#an-integer-which-needs-two-primes-simultaneously)

## Recording the cubic root removes the conjectural input

Use an orientation of the positive point \(P=(u/q,v/q)\), put \(N_P=u^3+v^3=dq^3\), and write \(Y=H(P)\). For each \(p^e\parallel N_P\), let \(a\) be the greatest member at most \(e\) of
\[
    \{1,2,3\}\ \cup\ \{j2^i:i\ge0,\ j\in\{4,5,6,7\}\}.
\]
Then \(4e/5\le a\le e\). Attach weight \(a\log p\) to the test
\[
         p^a\mid N_W,\qquad
         u_W/v_W\equiv u/v\pmod{p^a}.                                 \tag{5}
\]
Here \(N_W=dq(W)^3\) and the congruence uses primitive integer numerators. Both are \(p\)-units whenever the first condition holds. The residue is a root of \(z^3=-1\bmod p^a\). There are at most three roots for every prime and exponent. At odd primes the unit group is cyclic, while at 2 the cube map on the unit group has trivial kernel. This includes primes dividing the core. There are only four exponent choices per octave beyond the initial values. Since \(N_P\mid n\) for a representation of \(n\), the number of available tests at any \(n\), **including** the choice of root, is \(O(s(n))\).

Let \(D\) be the total weight. Then \(D\ge(4/5)\log N_P\) and \(\log N_P=3Y+O(1)\) by positivity. For a signed point \(W=(u'/q',v'/q')\) of height at most \(Y\) the numerator bound in both coordinates is
\[
                   \log\max(|u'|,|v'|)\le H(W)+C_1.                   \tag{6}
\]
Indeed \([u':v':q'\sqrt[3]d]\) lies on the fixed plane cubic \(F_1\). Its ordinary projective height equals \(\log\max(|u'|,|v'|,q'd^{1/3})\) by primitive coordinates at every finite place and the equal absolute values of the archimedean conjugates of the cube root. The hyperplane bundle on \(F_1\) is \(\mathcal O(3O)\) because the tangent at the origin flex cuts out \(3O\). Its naive height therefore differs from \(3\widehat h_{F_1}=H\) by an absolute bounded amount. This argument needs positivity only for the point whose denominator contributes \(D\). [Plane height and the fixed cubic](high-rank.md#the-two-height-estimates) · [Canonical heights, Chapter VIII](https://www.math.ens.psl.eu/~obenoist/refs/Silverman.pdf)

For \(W\ne P\) affine on this twist, \(uv'-u'v\ne0\). Otherwise the vectors of numerators are proportional. Their coprimality and the positivity of their cube sums make them equal, and then the denominators agree. Let \(g\) be the product of the powers \(p^a\) for which \(W\) passes (5). The congruences give \(g\mid uv'-u'v\). Thus, by (6),
\[
      f(W)=\frac{\log g}{D}\le \frac{2Y+2C_1+\log2}{D}\le\frac9{10}   \tag{7}
\]
for \(Y\) above an absolute constant. The coefficient three in \(\log N_P=3Y+O(1)\) exceeds the two numerator heights in the determinant. The bound holds for dependent competitors as well, and for both signs separately.

If two distinct competitors \(W,W'\) pass the same test, both denominators contain \(p^{\max(0,\lceil(a-v_p(d))/3\rceil)}\). The positive levels are subgroups after adjoining the origin. Thus the total weight of tests passed by both is at most \(\log d+3\log q(W-W')\ll H(W-W')\). Here the minimum nonzero height controls the \(\log d\) term. Consequently (2), (3), and (4) hold with an absolute \(A\) for this sampling rule too. Apply (4) with \(\eta=9/10\) and \(k=\lceil C_2(r+1)\rceil\), for an absolute \(C_2\) large enough that its right side is less than \(1/2\) in every rank. Some list of at most \(k\) tests singles out \(P\), including among signed competitors at tied heights. The points below the absolute cutoff have bounded integer numerators and \(N_P\), by (6). No conjecture enters this argument.

At one \(n\), the number of high points is bounded by the sum of \(\binom{C s(n)}{i}\) for \(1\le i\le k\), using an integral upper bound on the available tests. Also \(\sum_P H(P)^k\le (C_3\log(2n))^k\) over these points. Indeed at least half of each point's ordered sampled tuples distinguish it, and distinguishing tuples for different points are disjoint. Summing \(a\log p\) over the exponent grid and its at most three roots costs \(O(\log n)\) in total.

For \(Y>B t\) one can use **only the denominator**. For each \(p^e\parallel q\) round down as before, give weight \(a\log p\), and test \(p^a\mid q(W)\) and equality of the numerator ratios modulo \(p^{3a}\). The total weight is at least \((4/5)\log q\), and now \(g^3\mid uv'-u'v\). Since \(\log q=Y-(\log d)/3+O(1)\), the analog of (7) follows for an absolute \(B\). There are \(O(s(m))\) available tests. Under rational \(abc\), use just first levels at good primes with \(v_p(q)=1\), still recording the ratio modulo \(p^3\). Take a sufficiently small fixed exponent error in the coprime cube equation. The total weight at primes of exponent at least two is at most \(2\log(q/\operatorname{rad}q)\ll\epsilon\log q+O_\epsilon(t)\), and removing the exponent-one primes of \(3d\) costs \(O(t)\). Hence \(D\ge(4/5)Y\) above a suitable \(B t\) in this version as well.

At one integer each distinguishing list singles out at most one point. In particular if the largest \(b\) exact prime-power factors of \(N_P\) have product \(g\) with \(\log g>2H(P)+2C_1+\log2\), their \(b\) residue tests suffice without a rank condition. This gives \(O_b((1+\log n)^b)\) points in this class, since all exponents together offer at most \(3\Omega(n)\) tests. The denominator-only test similarly gives \(O_b((1+\log m)^b)\) whenever its largest \(b\) exact components have product \(g\) with \(3\log g>2H(P)+2C_1+\log2\). For example the latter applies to every sufficiently high point with at most \(b\) distinct denominator primes.

On the example at \(d=114589\), the actual earlier competitor with denominator divisible by 7 has ratio \(3/340\equiv342\bmod343\) in either orientation. The target ratio \(719/1656\equiv325\bmod343\), and its inverse is 19. These are all three roots of \(z^3=-1\bmod343\). The exhaustive height-window calculation cited above therefore proves that a **single** test at 7 with residue 325 distinguishes the oriented point, although the prime 7 alone fails even up to sign.

## A representation requiring exactly two tests

The fifth taxicab number is
\[
 n=48\,988\,659\,276\,962\,496=107839^3+362753^3=d\cdot84^3,\qquad
 d=7\cdot13\cdot19\cdot43\cdot73\cdot97\cdot157.
\]
Take \(P=(107839,362753)/84\). The table gives, for each **full prime power** dividing \(N_P=n\), a point of strictly smaller canonical height that passes the same test (5). All five witness denominators divide 84. Swapping the coordinates changes the orientation and preserves the height. [The fifth taxicab number](https://www.cs.auckland.ac.nz/~cristian/taxicab.pdf)

| Modulus | Residue of the target ratio | Earlier oriented point |
|---|---:|---|
| \(64\) | 63 | \((1847,17417)/4\) |
| \(27\) | 17 | \((23711,16537)/6\) |
| \(2401\) | 1354 | \((51323,85738)/21\) |
| \(13\) | 4 | \((1847,17417)/4\) |
| \(19\) | 18 | \((-24328,25525)/3\) |
| \(43\) | 42 | \((1847,17417)/4\) |
| \(73\) | 65 | \((17417,1847)/4\) |
| \(97\) | 62 | \((2636,4007)\) |
| \(157\) | 13 | \((2636,4007)\) |

Smaller powers inherit the same witnesses. For the denominator-only tests, all three witnesses can even be taken positive at the same integer \(n\). The first three rows give them at \(2,3,7\), with the modulus at 7 reduced to \(343\).

The tests at \(64\) and \(27\) together isolate \(P\) among **all signed rational points of height at most \(H(P)\)**. Any point satisfying both has \(12\mid q(W)\). The exact height interval gives \(q(W)\le84\sqrt3/2^{1/3}<116\). For each multiple \(w\) of 12 in this range, enumerate positive divisors \(s\) of \(dw^3\) with \(s^3\le4dw^3\). Retain \(4dw^3/s-s^2=3z^2\) and \(s\equiv z\bmod2\). The primitive numerators must be \((s-z)/2,(s+z)/2\) in one of the two orders. Exactly one ordered triple in the entire enumeration has both target residues, namely \((107839,362753,84)\). The same integer verifier checks the strict height inequalities in the table using disjoint rational intervals. This establishes necessity and sufficiency at this point. It leaves the single-prime question at arbitrarily large relative height open. [Exact height interval](Four%20primitive%20points%20and%20their%20signed%20halves.md#an-exact-height-interval) · [Integer verifier](../code/check_829_cm_annihilator.py)

## A limitation of the overlap estimates

The factor linear in the dimension cannot be removed using just the pairwise overlap inequalities above. For each \(h\ge1\), choose \(s=10h\) columns in \(\mathbb F_3^h\) and form the length-\(s\) words of their scalar products with each \(v\in\mathbb F_3^h\). Columns exist for which any two different words agree in at most \(2s/3\) positions. Indeed for uniformly independent columns the number \(Z\) of zeros for each nonzero input is binomial of parameters \(s,1/3\). Markov applied to \(2^Z\) gives probability at most \(((4/3)2^{-2/3})^s\) for \(Z\ge2s/3\). The union bound over fewer than \(3^h\) inputs is below one.

With uniform position weights the agreement probability is therefore at most \(2/3\). The co-occurrence estimate has a Euclidean realization too. Map each symbol to a vertex of the unit equilateral triangle centred at zero and scale the product vectors by \(\sqrt{Y/s}\). Their squared norm is \(Y\), and squared distances between different words are at least \(Y\). Thus the normalized squared distance bounds any joint test probability. Nevertheless fixing fewer than \(h\) coordinates always leaves at least three words in the same fiber, by the kernel dimension of the coordinate map. If the heights must be distinct, multiply the vectors by different factors in \([1,1.01]\). The separation remains an absolute multiple of \(\sqrt Y\), and the highest word still has a lower competitor for every list of fewer than \(h\) tests. There are \(3^h\) words on only \(10h\) positions.

This construction realizes the metric and overlap inequalities, without producing integer ratios or a cubic twist. An absolute list length for the actual representations would therefore require arithmetic information beyond these inequalities, for instance about which collections of roots can occur as small primitive integer ratios.
