# Spherical collisions after rational division

Let \(N=dq^3>2\), with \(d\) cube-free. Choose one orientation of each primitive positive pair \(a^3+b^3=N\). Give a prime \(p\mid N\) weight \(w_p=v_p(N)\log p/\log N\). The weights sum to one. The letter at \(p\ne3\) is the cube root of unity to which \(-a/b\) reduces. At split primes this is the usual signed Eisenstein word after choosing a prime above \(p\). Inert primes have a single possible letter. Fix a division level \(n\ge1\).

**Theorem.** Consider a set of pairs in one coset of \(nF_d(\mathbb Q)\), where \(F_d\) is the Fermat cubic with its rational infinity flex as origin. Fix a set \(T\) of primes. Suppose primes outside \(T\) carrying total weight \(v\) have a prescribed letter on this set. Prime 3 may be included in that prescription only with its actual nearest infinity flex, defined below. Write \(t=\sum_{p\in T}w_p\). If
\[
                    (3n^2-1)t+2v\ \ge\ 1+\epsilon ,
                    \tag{1}
\]
then there are at most \(C_{n,\epsilon}^{\,1+|T|}\) pairs in the set, uniformly in \(d,q\) and the rational rank. A bounded number of small \(N\) can be absorbed into the constant. At \(n=18\), with no prescribed letters, any \(t\ge(1+\epsilon)/971\) suffices. At \(n=1\) the coset hypothesis disappears.

More generally one may impose the Eisenstein graph, cubic rows and ramified ninth-order ideal rows on the same words. Divide the survivors into cells using those restrictions. In each cell let \(\mathcal W\) be its allowed words. For every probability distribution on \(\mathcal W\), write \(f_{pj}\) for the frequency of letter \(j\) at \(p\). In place of (1) it suffices that
\[
      3n^2t+3\sum_{p\notin T}w_p\sum_j f_{pj}^2\ \ge\ 2+\epsilon .
                    \tag{2}
\]
Here and below sums over \(p\) in this criterion are restricted to \(p\mid N\). At 3 one can always insert the lower bound \(1/3\) for the collision probability. Thus the same quadratic functional on the prime digits used in the sphere argument still applies after division. To sum the bounds one needs the number of occupied cell–coset combinations. A rational level-18 coset fixes the genuine binary and ninth-order Kummer classes together by the Chinese remainder theorem. Its identity does not follow from passing the ideal rows.

## Proof

Transport \(F_d\) to the fixed cubic \(F:X^3+Y^3=Z^3\) by multiplying the last coordinate by \(\sqrt[3]d\). Write \(Q_i=[a_i:b_i:\sqrt[3]N]\). This transport preserves the origin. Choose one member \(P_0\) of the coset and one \(n\)-division point of its transport. For \(P_i=P_0+nS_i\) lift \(Q_i\) to \(R_i\) by adding the transport of \(S_i\) to that division point. All \(R_i\) belong to a **single field** \(L\) of degree bounded in terms of \(n\): adjoin \(\sqrt[3]d\), the coordinates of one point in a fiber of degree \(n^2\), and the fixed preimages of the three infinity flexes. Denote those \(3n^2\) preimages by \(\mathcal B\).

The primitive coordinates give \(h_{\rm pl}(Q_i)=(\log N)/3\) exactly. At each archimedean embedding the largest coordinate has modulus \(N^{1/3}\), and at finite places there is a unit among \(a_i,b_i\). A tangent at the origin cuts out three times that flex. Thus \(h_{\rm pl}=3\widehat h+O(1)\) on the fixed curve, with \(\widehat h\) normalized for the origin divisor, giving
\[
                 \widehat h(R_i)=\frac{\log N}{9n^2}+O_n(1).
                    \tag{3}
\]
Use the local degree weights \([L_w:\mathbb Q_p]/[L:\mathbb Q]\), summing to one at each \(p\), and normalize \(v_w(p)=1\).

At \(p\mid N\) both \(a_i,b_i\) are units. In the chart \(b_i=1\) the last coordinate has valuation \(v_p(N)/3\). The three factors of \((a_i/b_i)^3+1\) have valuations summing to \(v_p(N)\). At least one therefore has valuation at least \(v_p(N)/3\). This puts \(Q_i\) within that depth of an infinity flex at each \(w\mid p\). At \(p\ne3\) the letter identifies the flex uniquely. At 3 choose a nearest flex, allowing ties. For rational \(a_i/b_i\), the two nonrational roots are conjugate with equal distance at 3; any use of a prescribed flex there must specify it at every place.

The lift \(R_i\) approaches one preimage of this flex to depth at least \(v_p(N)/3-O_{n,p}(1)\). The constants vanish at \(p\nmid 3n\). At good primes away from \(n\), the multiplication map is finite étale on the smooth integral model and is an isomorphism of formal neighborhoods over each chosen geometric preimage. At the finitely many remaining primes the same inequality follows over the local field from the divisor identity \([n]^*(B)=\sum_{[n]D=B}(D)\). Local Weil functions for the point divisors are bounded below; the pairwise distances of the finitely many distinct \(D\)'s bound all but the largest proximity from above. All constants concern fixed maps and torsion points, so their normalized sums are \(O_n(1)\), including over extensions.

Group the lifts according to the chosen element of \(\mathcal B\) at every place over \(T\). There are at most \((3n^2)^{[L:\mathbb Q]|T|}\) groups. In one group of size \(M\), sample two members independently and uniformly. At the places over \(T\) the targets agree with probability one. At other places, among lifts above a base letter \(j\) there are only \(n^2\) possible targets. Cauchy–Schwarz gives target agreement probability at least \(\sum_j f_{pj}^2/n^2\). Conjugating permutes the letters, leaving the sum of squares unchanged.

For distinct members that agree locally, the local height of \(R_i-R_k\) is at least the common depth times \(\log p\), up to the fixed local constant. This follows by subtracting points in the formal group after translating their common target to the origin. All omitted local heights have total lower bound \(-O_n(1)\), by good reduction away from a fixed finite set and the lower bounds for local heights at the remaining places. On the diagonal use zero for the true height and charge at most \((\log N)/3\) for the missed depth. Hence
\[
 \frac{\log N}{3}\left(t+\frac1{n^2}
  \sum_{p\notin T}w_p\sum_j f_{pj}^2-\frac1M\right)-O_n(1)
 \ \le\ \mathbb E\widehat h(R_i-R_k)
 \ \le\ \frac{2\log N}{9n^2}+O_n(1).
                    \tag{4}
\]
The upper bound is the variance identity in the canonical-height inner product and (3). Condition (2) applies also to the empirical distribution of this smaller group. It gives \(M=O_{n,\epsilon}(1)\) for sufficiently large \(N\). Finally \(\sum_j f_{pj}^2\ge1/3\) everywhere, and it equals one at a prescribed letter. Substitution gives (1).

The bare threshold at level 18 is \(1/(3\cdot18^2-1)\). Recording only the selected primes and discarding the contributions of all others would give \(2/(3\cdot18^2)=1/486\). Keeping collisions even at primes with completely free letters accounts for the change. The theorem still permits a large count if the prime weight is diffuse, the permitted letter distributions are close to uniform, or the pairs occupy many rational division classes.

## The rational torsion at each prime improves the collision bound

The difference between two chosen lifts is the transport of a **rational** point of \(F_d\). This gives the following stronger version of (2). Set
\[
 k_p=\begin{cases}
 |F_d[n](\mathbb F_p)|,&p\nmid 3nd,\\
 \gcd(3,n),&p\mid d,\ p\nmid 3n,\\
 n^2,&p\mid 3n .
 \end{cases}
\]
It suffices that every allowed distribution in the cell satisfy
\[
  3n^2t+3\sum_{p\notin T} w_p\frac{n^2}{k_p}\sum_j f_{pj}^2
                   \ \ge\ 2+\epsilon .                              \tag{5}
\]
In particular one may take \(T=\varnothing\). This can treat diffuse prime weight without recording a single lifted digit.

Explicitly, with \(h=\omega(N)\) and \(\zeta=\exp(2\pi i/3)\), the oriented digit vector \((\sqrt{w_p}\,\zeta^{j_p})_{p\mid N}\) lies on \(S^{2h-1}\). Write \(\mu_p=\mathbb E[\zeta^{j_p}]\) on the cell. The identity \(3\sum_j f_{pj}^2=1+2|\mu_p|^2\) makes the left side of (5) exactly \(3n^2t+\sum_{p\notin T}(n^2/k_p)w_p(1+2|\mu_p|^2)\). Thus the worst distribution is obtained by minimizing a weighted squared norm on the convex hull of the words allowed by the graph, the cubic and ninth-order rows, and the localized class. At three one may instead use the constant lower bound 1 in this expression.

To prove this, fix a good place of the **fixed** curve with \(p\nmid3n\), and two members having the same base flex there. Their chosen preimages differ by an \(n\)-torsion point. Its reduction equals the reduction of \(R_i-R_j=\iota(S_i-S_j)\), with \(\iota\) the transport. Torsion of order prime to \(p\) specializes injectively. If \(p\nmid d\), \(\iota\) extends to an isomorphism of good models after adjoining the cube root of the unit \(d\). The reduction of the difference is in the transported group \(F_d(\mathbb F_p)\). If \(p\mid d\), every transported rational point reduces to an infinity flex: write its coordinates \([u:v:\sqrt[3]d\,z]\) in primitive integers before transport. A common factor \(p\) of \(u,v\) is impossible since \(d\) is cube-free and \(z\) would be a unit. This also handles the identity directly. The three infinity flexes form a subgroup of order three. In both cases, for each occupied base letter the distinct lifted targets lie in a translate of a subgroup of size at most \(k_p\). Thus their collision probability is at least \(\sum_j f_{pj}^2/k_p\). Substituting this in (4) proves (5).

For a numerical form of the simultaneous binary and ninth-order criterion take \(n=18\), \(T=\varnothing\). Let \(J\) be good primes \(p\mid N,\ p\nmid 18d\) where neither \(F_d[2]\) nor \(F_d[9]\) is fully rational over \(\mathbb F_p\). The Chinese remainder decomposition gives \(18^2/k_p\ge2\cdot3=6\) there. Let \(s\) be the total weight of \(J\), and \(u\le s\) the weight within \(J\) where the graph and residue equations, or any other valid constraints in the chosen cell, prescribe a letter. Then (5) follows from
\[
                         5s+12u\ \ge\ 1+\epsilon .                  \tag{6}
\]
Indeed the local summand without its weight is at least 1 everywhere, at least 6 on \(J\), and at least 18 on its prescribed letters. With \(s=u\), weight above \(1/17\) suffices. With \(u=0\), weight above \(1/5\) suffices. These bounds apply to each genuine rational coset and each cell. The local test \(k_p\) can be computed on the reduced curve. Over a good unramified prime, full rationality is equivalently complete splitting in the corresponding torsion field.

There is a logarithmic bound at the exact threshold in (6). If \(5s+12u\ge1\), the same reasoning gives \(O_n(1+\log N)\) pairs in a cell–coset, without any strict margin. Here is the endpoint argument for \(n=18\). Write \(b_p\) for the lower coefficient \(1,6,18\) used at a prime. Recording its lifted target increases that coefficient to \(3n^2=972\) in (5), whatever its earlier value. Select a bounded number of primes dividing \(N\) so that \(\sum_{p\in T}v_p(N)\log p\) exceeds a sufficiently large constant depending only on \(n\). This is possible for large \(N\): use all primes if their number is small, or take a fixed number, each contributing at least \(\log2\). The increase is at least \(954\sum_{p\in T}v_p(N)\log p/\log N\). In (4) its unnormalized contribution exceeds the fixed height error by a positive constant, leaving \(M\ll_n 1+\log N\) in each of boundedly many groups. This argument uses the uniform lower coefficients in (6) on every refined cell.

For an arithmetic check, \(19^3+1^3=6860=20\cdot7^3\). On the reduced curve \(X^3+Y^3=20Z^3\bmod7\) there are six affine points and three infinity points. Its group has order nine, so both torsion tests are incomplete and multiplication by 18 kills the entire group. Consequently the three flexes have distinct classes in the local quotient. The actual pair gives the nonidentity flex \([5:1:0]\). The weight of 7 is \(3\log7/\log6860=0.660865\ldots\). This verifies the local signature and prime test on an occupied input.

## Counting the classes by a Selmer localization map

One can replace the unknown number of occupied rational cosets in this bound by arithmetic data at the input \(N\). Take any set \(V\) of good primes dividing \(q\) and coprime to \(18d\). Use the localization homomorphism
\[
 \ell_V:\operatorname{Sel}_{18}(F_d/\mathbb Q)\longrightarrow
              \prod_{p\in V}F_d(\mathbb F_p)/18F_d(\mathbb F_p).
\]
The local Selmer condition identifies the image with local point classes, and reduction gives the indicated target since the formal kernel is 18-divisible. For a word \(w\) surviving the graph and the cubic and ninth-order ideal rows, let \(\sigma_V(w)\) be the classes of its infinity flexes in this product. At split primes this is a signed linear map on the ternary letters. At inert primes only the identity flex is rational. Each image has zero binary component since the flex subgroup has order three. The ninth component at a split prime is either identically zero or distinguishes all three letters. In the latter case specifying a global class automatically prescribes the letter, and the graph can propagate it to other vertices.

Let \(\mathcal W\) be the surviving words in one cell. Every positive pair supplies a rational Kummer class in \(\ell_V^{-1}(\sigma_V(\mathcal W))\): the integral model \([a:b:q]\) reduces to exactly the designated flex. Injectivity of rational Kummer descent and elementary counting therefore bound the number of rational cosets to be counted by
\[
        |\ker\ell_V|\,
        |\operatorname{im}\ell_V\cap\sigma_V(\mathcal W)|.           \tag{7}
\]
For each \(y\) in this intersection use (5) on the smaller word set \(\mathcal W\cap\sigma_V^{-1}(y)\). Thus if every such set passes (6) with the same strict margin, \(P_d(q)\) on this cell is at most \(C_\epsilon\) times (7); at the endpoint the cost is \(C(1+\log N)\) times (7). With several cells sum these expressions. This uses the binary and ninth-order Selmer localizations on the **same** word as the quadratic graph. It gives an input-wise sufficient test for Estimate A even when the total Selmer group is large. A bound for (7) and for the residual collision deficit on arbitrary prime products is missing.

## Complex multiplication automatically determines more letters

At \(p\equiv1\bmod3,\ p\nmid18d\), the order-three automorphism \([X:Y:Z]\mapsto[X:Y:\omega Z]\) fixes the origin and is defined over \(\mathbb F_p\). Its fixed subgroup is the infinity-flex subgroup \(\Phi\). In \(\mathcal O=\mathbb Z[\omega]\), put \(\lambda=1-\omega\), so \(\Phi=F_d[\lambda]\) and \((9)=(\lambda^4)\). If a nonzero infinity flex is in \(9F_d(\mathbb F_p)\), some rational point has exact \(\lambda\)-power order \(\lambda^5\). Its \(\mathcal O\)-multiples form a rational subgroup isomorphic to \(\mathcal O/(\lambda^5)\): its annihilator contains \((\lambda^5)\) but does not contain \(\lambda^4\), and every ideal above \((\lambda^5)\) is a power of \((\lambda)\). This subgroup contains all \(3^4=81\) geometric points killed by 9. Consequently **incomplete ninth-order torsion already distinguishes all three letters on each rational level-18 coset**. For the binary part \(\mathcal O/(2)=\mathbb F_4\). A single rational nonzero 2-torsion point generates all four over \(\mathcal O\). Incomplete binary torsion at a split prime therefore costs a factor of four.

Let \(s'\) be the total prime weight of split good multiplier primes where both torsion groups are incomplete. Their coefficient in (5) is at least \(3\cdot4\cdot3=36\), without prescribing any letters using the graph. Hence
\[
 s'\ge (1+\epsilon)/35
 \quad\Longrightarrow\quad O_\epsilon(1)\text{ pairs per rational level-18 class}.      \tag{8}
\]
At \(s'=1/35\) the bounded-prime recording argument gives \(O(1+\log N)\). If \(v'\) is the weight **outside** these primes whose letter is fixed by the combined graph and residue rows on a cell, the same conclusions hold under \(35s'+2v'\ge1+\epsilon\), or at equality with \(1\), respectively. For the endpoint use the uniform coefficients \(1,3,36\) before recording.

There is also a criterion requiring a splitting test in just one field. Set \(M_d=\mathbb Q([18]^{-1}\Phi)\), adjoining the coordinates of all preimages. This extension is Galois since the divisor and multiplication map are rational, and is unramified at good primes prime to 18. At a good prime \(p\nmid18d\), complete splitting means precisely that the full 18-torsion and all preimages of the three flexes are rational after reduction. At an inert prime there is only one rational base letter. At a split prime with incomplete 18-torsion the torsion index is at least three by the binary calculation above and the primary decomposition. If the 18-torsion is complete but splitting in \(M_d\) fails, no nonzero flex is 18-divisible over \(\mathbb F_p\): a single rational preimage, its negative, and the rational kernel would give the entire preimage set. Therefore the letter is fixed on each coset in this case too. The coefficient in (5) is at least three in all these cases. At \(p\mid d,\ p\nmid18\) it is at least \(18^2/3\); record 2 and 3 at bounded cost.

It follows that if the good primes splitting completely in \(M_d\) carry at most \((1/2-\epsilon)\log N\) in log weight, there are \(O_\epsilon(1)\) pairs in each rational level-18 class. At half the log weight one gets \(O(1+\log N)\) per class by the endpoint argument, using lower coefficients 1 on the completely split primes and 3 elsewhere (with 2 and 3 already recorded). Alternatively, recording every completely split prime yields \(C^{1+j}\) pairs per class if there are \(j\) such prime divisors of \(N\), without any weight hypothesis. These conclusions continue to require control of the occupied rational classes for a uniform bound on \(P_d(q)\).

As a separate finite-field check, take each prime \(7\le p<1200\) congruent to one modulo three and one \(d\) from each of the three nonzero cube classes. On each of the 282 curves \(y^2=x^3-432d^2\), enumerate all points, count the rational two- and nine-torsion, and check whether a ninefold multiple has \(x=0\), the nonzero infinity-flex subgroup in this model. The binary count was always one or four. Eleven curves had full nine-torsion and three had a nonzero flex divisible by nine; all three were among the eleven. Both torsion groups were incomplete on 179 curves.

[Eisenstein graph and higher rows](../../reports/Coupling%20constraints%20for%20Estimate%20A.md) · [Prior affine spherical bounds](geometry.md#the-affine-height-bound-on-every-primitive-stratum) · [Canonical and local heights, Silverman](https://www.math.brown.edu/johsilve/AECHome.html)
