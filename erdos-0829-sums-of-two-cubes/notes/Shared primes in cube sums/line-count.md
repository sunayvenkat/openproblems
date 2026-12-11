# Counting positive points on an affine line by split prime support

## What does the size or support of the common multiplier imply on one affine line?

### Takeaway

The original project already proves the sharp uniform cube-root bound on every affine line, including in arbitrary ambient rank. There is a further uniform bound when only the prime support of part of the multiplier is given. On any affine line or plane, the number of positive rational points whose split denominator primes belong to a prescribed set of \(s\) primes is \(O((1+s)^2)\). The exponent at every permitted prime is arbitrary, and any number of inert primes and the prime 3 may occur to arbitrary exponents. Equations (13)–(15) give the higher-dimensional bounds and allow a prescribed clearing integer at the remaining split primes.

### Cited Findings

- The original project gives the sharp uniform cube-root bound on an arbitrary translate in equations (1)–(3), with a refinement for a translate far from the origin and a matching lower bound on independent translates. Its equation (4) bounds the entire repeated denominator weight on an independent translate, and equation (5) gives an asymptotic maximum for distinct heights there. [Heights above the local order cutoffs](../Heights%20above%20the%20local%20order%20cutoffs.md)
- All denominator prime-power conditions are elliptic formal subgroups on the isogenous integral model. The positive height identity and the lower bound for the height of a nonzero rational point are uniform over the cube-free twists. [Project height and subgroup formulas](../geometry.md) · [Jędrzejak](https://doi.org/10.1017/S0004972700034997) · [Silverman, Chapters IV and VII](https://www.math.ens.psl.eu/~obenoist/refs/Silverman.pdf)
- The quantitative \(S\)-unit theorem of Győry and Yu bounds the logarithmic heights of the solutions using the degree, largest finite place, \(S\)-regulator, coefficient heights and an explicit factor depending on the number of places. [Győry, Theorem A](https://publi.math.unideb.hu/paper/2308/download/10_5486_PMD_2019_8557.pdf#page=3) · [Application to the Fermat twists with inert support unrestricted](<../Ranks in one cube class/clearing.md>)
- Everest and Shparlinski study prime divisors in translated elliptic progressions. Bérczes, Bhakta, Hajdu, Ostafe and Shparlinski give related local congruence estimates. Their linear semigroup bound assumes an eventually Zsigmondy sequence. [Everest and Shparlinski](https://arxiv.org/abs/math/0404129) · [Bérczes et al., Sections 3 and 5](https://doi.org/10.1007/s00605-026-02210-5)

### Inferences

#### Statement with an arbitrary set of unbounded primes

Let \(d>0\) be cube-free and \(F_d:x^3+y^3=d\). Fix rational points \(T,G\), with \(G\) nontorsion. Put \(X_k=T+[k]G\) for \(k\in\mathbb Z\), \(H(X)=\widehat h(\phi X)\), \(g=H(G)\), \(t=\log(2d)\), and \(\phi(x,y)=(-xy,x^3)\) on \(Y^2-dY=X^3\). Let \(q(X)\) be the reduced common denominator. Here and below a split prime means \(p\equiv1\bmod3\), including such primes dividing \(d\). Let \(S\) be any finite set of split primes, \(s=|S|\). Let \(M\ge1\) be any integer. Count those \(k\) for which \(X_k\) has both coordinates positive and the full split part of \(q(X_k)\) away from \(S\) divides \(M\). Then
\[
 \boxed{\quad
 \#\{k\}\ \ll\ (1+s)^2+
         \left(1+\frac{\log M}{g}\right)^{1/3}.\quad}                 \tag{1}
\]
The implied constant is absolute. The statement permits unbounded exponents at \(S\) and unrestricted inert prime divisors. For ordinary representations at \(n=dm^3\), choose \(M\) equal to the split part of \(m\) after removing any \(s\) full prime-power factors. In particular \(M=1\) gives the support-only estimate. If \(G\) is torsion, its affine translate contains an absolutely bounded number of distinct rational points, though each point repeats for infinitely many integer indices.

#### Height inputs

For all nonzero affine signed points, \(\log q(X)\le H(X)-(\log d)/3+C\), with equality up to an absolute error when \(X\) is positive, and \(g\ge c t\). If \(q_+\) is the split part, positive points satisfy
\[
                   \log q_+\ge \tfrac23H(X)-C_1t .                    \tag{2}
\]
Indeed, for a primitive pair \(a/q,b/q>0\), factor \(dq^3=(a+b)(a^2-ab+b^2)\). At an inert prime dividing \(q\), the quadratic factor is a unit because \(a,b\) are units and \(x^2-x+1\) has no roots there. At 3 its valuation is one if \(3\mid q\). Hence \((q/q_+)^3\mid 3(a+b)\), while \(a+b\le(4d)^{1/3}q\). This proves (2).

An absolute upper bound on the **individual** positive height, allowing unrestricted inert support, is
\[
 H(X)\ \le\
 \exp\!\left(C_2\left[t+\sum_{\substack{p\mid q(X)\\p\equiv1\bmod3}}
                                     \log p\right]\right).            \tag{3}
\]
For clarity, the standard unit-equation reduction giving this form is summarized here. Write \(K=\mathbb Q(\omega)\), \(\omega^2+\omega+1=0\), \(\alpha=x+\omega y\), \(\beta=x+\omega^2y\), and \(z=\alpha/\beta\). The number \(z\) has norm one, so its support is confined to the split primes dividing \(d q\), with opposite exponents at conjugate places. The Eisenstein ring is principal. Thus \(z=z_0u^3\), where \(h(z_0)=O(h_*)\) by reducing the split exponents modulo three using generators \(\pi/\bar\pi\); here \(h_*=\log(2d)+\sum_{p\mid q,\,p\ \mathrm{split}}\log p\). Put \(A=-\omega\), \(B=-\omega^2\). The identity \(d=\beta^3z(Az+B)\) gives \(W^3=1+(A/B)z\) in \(K((d/(Bz_0))^{1/3})\), by taking \(W=(d/(Bz_0))^{1/3}/(\beta u)\). The quantities \(W-1,W-\omega,W-\omega^2\) are units outside the places over the split divisors of \(d q\), since \(W\) is integral there and their product is a unit. Subtracting the first two gives an \(S\)-unit equation with constants of bounded height.

The field has degree at most six and log discriminant \(O(h_*)\), by clearing denominators in the defining cubic polynomial. With \(s'\) its number of selected places, \(s'\log(2+s')=O(h_*)\) since the distinct rational primes have product at least \((h+1)!\) for \(h\) such primes. The largest norm has logarithm \(O(h_*)\), and \(\log^+R_{S'}=O(h_*)\) by the bounded-degree class-number–regulator bound and \(R_{S'}\le h_KR_K\prod_{\mathfrak p\in S'_f}\log N\mathfrak p\), now using the class number and regulator of the extension. The explicit Győry–Yu theorem consequently gives \(h(W)\le\exp(C h_*)\). Recover \(z=(B/A)(W^3-1)\), invert the fixed Möbius map from \(a/b\) to \(z\), and use positivity to obtain \(\log q\le\exp(C h_*)\) and (3). The earlier note supplies the discriminant and regulator details and source links. [Detailed effective estimate](<../Ranks in one cube class/clearing.md>)

#### Marks controlled by the finite multiplier

Write \(q_0(X)\) for the split denominator part away from \(S\). At most \(O(1)\) indices have \(H(X_k)\le C t\). Indeed \(H(X_k)=B+g(k+a)^2\) for some \(B\ge0,\ a\in\mathbb R\), and \(g\gg t\). Choose a fixed small positive \(\delta\). Consider first the marks with \(\log q_0(X_k)\ge\delta H(X_k)\). For any consecutive block of indices of length \(b\ge1\), choosing one anchor at each occurring \(p^e\mid M\) and subtracting it from the other marked points at that level gives
\[
 \sum_{k\ {\rm marked\ in\ block}}\log q_0(X_k)
 \ \le\ \log M+\sum_{0<|i|<b}\log q(iG)
 \ \le\ \log M+Cg b^3 .                                                \tag{4}
\]
The differences in the middle sum are distinct. All selected points have \(q_0\mid M\); the signed height bound handles \(iG\). Take \(b=\lceil(1+\log M/g)^{1/3}\rceil\). The central interval \(|k+a|\le b\) contributes \(O(b)\). Each shell \(2^j b<|k+a|\le2^{j+1}b\) meets \(O(2^j)\) blocks, and each of its marked points costs \(\gg g4^j b^2\) in (4). Thus its contribution is \(O(b/2^j)\). This proves \(O(b)\) for all the marks in this case.

#### A large valuation at one of the unrestricted primes

If \(s=0\), equations (2) and (4) already finish the proof. Otherwise write \(s\ge1\). Every remaining point of height exceeding a sufficiently large multiple of \(t\) has an actual divisor \(p\in S\) with
\[
                  v_p(q(X_k))\log p\ \ge\ c_0 H(X_k)/s .               \tag{5}
\]
Assign it one such prime. For each \(p\), let \(u_p\) be the order of \(\phi G\) in the finite quotient \(E'_d(\mathbb Q_p)/E'_1(\mathbb Q_p)\). Put \(b_p=v_p(q(u_pG))\ge1\). We have \(b_p\log p\le C g u_p^2\), including at bad split primes, by the signed height bound. All indices assigned to \(p\) occupy one class modulo \(u_p\). Consequently those of height \(\le C_3 s g u_p^2\) number \(O(\sqrt{s})\) per prime: the completed-square formula puts their indices in an interval of length \(O(\sqrt{s}\,u_p)\). This costs \(O(s^{3/2})\) in total.

Suppose two remaining indices \(i,j\) are assigned to the same \(p\), with \(Y_i=H(X_i)\le Y_j=H(X_j)\). The common lower level in (5) belongs to \(\phi(X_j-X_i)\). The first formal subgroup on the integral Weierstrass model has an isometric logarithm for \(p\ge7\), even at bad reduction, so
\[
 v_p(q((j-i)G))=b_p+v_p((j-i)/u_p).
\]
Choose \(C_3\) so that \(b_p\log p\le c_0 Y_i/(2s)\). Then \(\log|j-i|\ge c_0Y_i/(2s)\). The height triangle inequality \(g|j-i|^2\le4Y_j\) and \(g\gg1\) give absolute \(c_1,c_2>0\) with
\[
                      Y_j\ \ge\ c_1\exp(c_2Y_i/s).                     \tag{6}
\]
This is an exponential gap because differences lie in one fixed cyclic subgroup.

Associate to each remaining mark its largest **actual** prime \(p_*\in S\) dividing \(q(X_k)\). A mark satisfying (5) has at least one such prime. Within one \(p_*\)-class, (3) gives for any two heights \(Y_i,Y_j\)
\[
  Y_j\le\exp(C_4[t+\log M+s\log p_*])
       \le\exp(C_5[\log M+sY_i]).                                      \tag{7}
\]
Here \(t\ll Y_i\) and \(\log p_*\le\log q(X_i)\ll Y_i\). Put \(U=\log M\). Discard all indices with
\[
           Y_i\le C_6s\{\log(2s)+\log(2+U)\}.                           \tag{8}
\]
Their total number is
\[
 O\!\left(1+\sqrt{s\{\log(2s)+\log(2+U)\}/g}\right)
 \ll (1+s)^2+(1+U/g)^{1/3}.
\]
Indeed \(g\gg1\) gives \(\log(2+U)/g\ll 1+\log(2+U/g)\); use \(2\sqrt{ab}\le a+b\) and \(\log(2+x)\ll(1+x)^{1/3}\).

There are at most two remaining marks for each ordered pair \((p,p_*)\). If three had increasing heights \(Y_1\le Y_2\le Y_3\), applying (6) twice would give
\[
 \log Y_3\ge\log c_1+(c_1c_2/s)\exp(c_2Y_1/s)
                  > C_5(U+sY_1),
\]
contrary to (7). To check the strict inequality uniformly, split the inner exponential as two equal factors. Once \(C_6\) is large, the first factor dominates a sufficiently large multiple of \(s^3(2+U)\) by (8). The second factor dominates a sufficiently large multiple of \(1+Y_1/s\) above the same cutoff. This suffices also for \(s=1,U=0\). Adding the at most \(2s^2\) pairs to the earlier counts proves (1).

#### Audit of the initial affine-line estimates

The proposed loss calculation with local order \(u\) is valid. The occurrences of \(p^e\) in a coefficient interval of diameter \(b\) lie in a single residue class modulo the order \(u\) of \(\phi G\bmod E'_e\). After its first occurrence, its multiplicity is at most \(b/u\), and the total weight of all levels of a given order \(u\) is at most \(\log q(uG)\ll gu^2\). This gives a block loss \(O(gb^3)\) and recovers the project's pre-existing cube-root bound. Taking \(b=\lceil(1+\log m/g)^{1/3}\rceil\) in all shells directly gives it. The initial \(3/8\) estimate is valid but weaker, and the old matching construction excludes a smaller uniform exponent in the full multiplier size.

For fixed independent \(T,G\) the proposed pairwise linear gcd estimate is valid as well. In the canonical-height norm let \(\Delta\) be the covolume of \(\mathbb Z T+\mathbb ZG\). The denominator subgroup for \(v=\gcd(q(X_i),q(X_j))\) contains the two independent vectors \(T+iG,T+jG\). It has sublattice index at most \(|j-i|\) in this rank-two lattice, hence contains a nonzero vector \(V\) with \(H(V)\ll\Delta|j-i|\) by Minkowski. Since \(v\mid q(V)\), \(\log v\ll\Delta|j-i|\), with an absolute coefficient (the positive absolute minimum of \(H\) gives \(\Delta\gg1\)). The project already proves a stronger collective \(O(\Delta b^2)\) repeated-level loss on a diameter-\(b\) interval. The support-only estimate (1) permits the multiplier itself to vary over all powers of the selected primes, a different quantifier from this old cube-root estimate. Its scope is one affine line in an ambient rational group of any rank; counting all occupied lines in one integer still remains necessary.

#### Induction on the affine dimension

The same idea bounds positive points on an arbitrary translate \(T+\Lambda\) of a rank-\(r\) rational subgroup in any ambient rational group. Keep \(S,M,t\) above. Uniformly in the cube-free twist, the translate, the sublattice and the sizes and exponents of the primes, one has, for \(r\ge1\),
\[
 \boxed{\quad
 \#\{X\in T+\Lambda:\ X>0,\ q_0(X)\mid M\}
 \ \ll_r\ (1+s)^{2r}+\left(1+\frac{\log M}{t}\right)^{r/3}.\quad}     \tag{9}
\]
In particular a full rank-two plane contributes \(O((1+s)^4)\) positive points under the support-only condition \(M=1\), even when the ambient rank is larger. The constants and powers in (9) depend on the dimension. This dependence still prevents the result from giving an absolute exponent at unrestricted rank.

Here is a proof with no regularity assumption on the lattice shape. We work with norm \(\sqrt H\), and put \(U=\log M\), \(L=1+U/t\). The minimum nonzero norm in any rational subgroup is \(\gg\sqrt t\). The preliminary bounds (2), (3) and the labeling (5) are independent of dimension. Dimension zero costs one point, and dimension one is (1). Suppose \(r\ge2\) and that (9) holds in smaller dimensions.

**Outside-\(S\) charges.** The points with \(\log q_0(X)\ge\delta H(X)\) cost \(O_r(L^{r/3})\). Normalize the norm by \(\sqrt t\). For any signed affine point \(W\), define \(F(W)\) to be \(t^{-1}\) times the sum of \(\log p\) over all split levels \(p^e\mid M\), \(p\notin S\), at which \(W\) belongs to the denominator subgroup. The total available weight is at most \(L\); \(F(W)\ll 1+H(W)/t\). Every marked point in the shell \(R\le\sqrt{H/t}<2R\) has \(F(X)\gg R^2\), so \(R\ll\sqrt L\).

In a subset of \(N\) marked points of diameter \(\rho\) in this shell, the total common weight of a distinct pair is at most \(F(X-X')\ll 1+\rho^2\). If \(N_h\) is the occupancy of level \(h\) of weight \(\mu_h\), Cauchy–Schwarz gives
\[
             cN^2 R^4\le L\sum_h\mu_hN_h^2
                \ll L\{NR^2+N^2(1+\rho^2)\}.
\]
For \(R\ge C L^{1/4}\), take \(\rho=c'R^2/\sqrt L\), with \(C\) large and \(c'\) small. Thus \(N\ll L/R^2\). Cover the affine ball by \(O_r((1+R/\rho)^r)\) such cells to get \(O_r(L^{1+r/2}R^{-r-2})\) for this shell. For every \(R\gg1\) there is independently a packing bound \(O_r(R^r)\) from the normalized minimum spacing. Use that bound through radius \(R_0=L^{(r+2)/(4(r+1))}\), then the decreasing shell bound beyond a sufficiently large constant times \(R_0\). Summing the two geometric tails gives exponent \(r(r+2)/(4(r+1))\le r/3\) for \(r\ge2\). When \(L\) is bounded enlarge the constant. This elementary pair argument is a weaker form of the project’s optimized packing estimate, and applies using only the selected prime powers. [Project covering and pair-weight argument](../geometry.md)

**Small heights and one local subgroup.** Assume \(s\ge1\); when \(s=0\), the outside-\(S\) argument handles all marks except a bounded-height ball. By packing, the entire set of points with
\[
 H(X)\le C_rt+C_rs\{\log(2s)+\log(2+U)\}
\]
has size \(O_r((1+s)^{2r}+L^{r/3})\). Use \(\log(2+U)/t\ll1+\log(2+U/t)\), then \(\sqrt{s\log(2+L)}\ll (1+s)^2+L^{1/3}\). Every other point in the class still to be counted is assigned a prime \(p\in S\) as in (5).

Put \(\Lambda_p=\{W\in\Lambda:\phi W\in E'_1(\mathbb Q_p)\}\). This full-rank sublattice has covolume \(V_p\) in the \(\sqrt H\) norm. Define \(b_p=\min_{0\ne W\in\Lambda_p}v_p(q(W))\). Minkowski and the signed height bound give
\[
       c_rt\ \le\ V_p^{2/r},\qquad b_p\log p\ \le\ C_r V_p^{2/r}.      \tag{10}
\]
Indeed a shortest nonzero vector has squared norm between \(ct\) and \(C_rV_p^{2/r}\), and its denominator bounds the minimum depth from above.

All marks assigned to \(p\) belong to one coset of \(\Lambda_p\). Those with \(H(X)\le C'_r s V_p^{2/r}\) can be covered by \(O_r(1+\sqrt{s})\) affine translates of rank-\((r-1)\) subgroups. Choose a nonzero primitive dual vector \(\xi\in\Lambda_p^*\) with \(\|\xi\|\ll_r V_p^{-1/r}\) by Minkowski on the dual. Its values on the coset are a translate of the integers, and the radius-\(O_r(\sqrt s V_p^{1/r})\) ball projects to an interval of length \(O_r(\sqrt s)\). Each projected value is carried by a translate of \(\Lambda_p\cap\xi^\perp\), of rank \(r-1\). Summing over \(p\) costs \(O_r(s^{3/2})\) such translates.

**Large points in simplices.** At \(e>b_p\) the subgroup \(\Lambda_{p,e}\) at depth \(e\) has index \(p^{e-b_p}\) in \(\Lambda_p\). This follows from the formal logarithm as its image in \(p^{b_p}\mathbb Z_p/p^e\mathbb Z_p\) contains an element of exact valuation \(b_p\). If \(r+1\) remaining marks assigned to \(p\) are affinely independent, denote their least and greatest heights by \(Y_{\min},Y_{\max}\). The minimum depth among them, \(e\), satisfies \(e\log p\ge c_0Y_{\min}/s\). We already removed \(Y\le C'_r sV_p^{2/r}\), so take \(C'_r\) large in (10) to obtain \((e-b_p)\log p\ge c_0Y_{\min}/(2s)\). The \(r\) differences from one vertex are linearly independent in \(\Lambda_{p,e}\), and each has norm \(\le2\sqrt{Y_{\max}}\). Their determinant bounds its covolume, hence
\[
 V_p\,p^{e-b_p}\le (2\sqrt{Y_{\max}})^r,\qquad
                 Y_{\max}\ge c_r\exp(c'_rY_{\min}/s).                  \tag{11}
\]

For each ordered label \((p,p_*)\), where \(p_*\) is the largest actual divisor from \(S\), all the remaining marks lie in at most two affine rank-\((r-1)\) subgroups. It suffices to prove this for any finite collection, uniformly in its cardinality, which in turn proves the cardinality bound for the entire set. Order a finite collection by nondecreasing height. If its affine span has dimension less than \(r\), one rational hyperplane suffices. Otherwise, take the first mark where the span reaches \(r\). All previous marks belong to an affine rational hyperplane. By (11), that pivot has height at least \(c_r\exp(c'_rY_1/s)\), where \(Y_1\) is the smallest height of the collection. If the tail from the pivot onward also spanned dimension \(r\), (11) would give a second exponential increase. It would contradict (7) just as after (8), using the removed \(C_r s\{\log(2s)+\log(2+U)\}\) cutoff. Thus the tail lies in a second rational hyperplane. Taking the intersection, or any rational affine hyperplane containing the spans, gives actual lower-dimensional affine sublattices of the original translate.

The total number of lower-dimensional translates used is \(O_r((1+s)^2)\). Apply (9) there with the same \(S,M\). The mixed term is harmless:
\[
 (1+s)^2 L^{(r-1)/3}\le (1+s)^{2r}+L^{r/3}
\]
by weighted arithmetic-geometric mean. This completes the inductive proof of (9).

#### Keeping the same prime labels in every smaller sublattice

A sharper count follows from retaining the information about the charged prime. For every \(r\ge1\) the bound is
\[
 \boxed{\quad
 \#\{X\in T+\Lambda:X>0,\ q_0(X)\mid M\}
 \ \ll_r\ (1+s)^{(r+3)/2}+
                        \left(1+\frac{\log M}{t}\right)^{r/3}.\quad}  \tag{12}
\]
In particular a rank-two affine plane has the support-only estimate \(O((1+s)^{5/2})\).

Fix the starting dimension \(r\), remove the outside-\(S\) charges as above, and then discard the small-height ball **once**. In its cutoff choose a constant working simultaneously in dimensions \(1,\ldots,r\), including the argument after (11). This ball costs \(O_r((1+s)^{(r+3)/2}+L^{r/3})\). To verify this, use
\[
 s\{\log(2s)+\log(2+U)\}/t
       \ll_r (1+s)^{1+3/r}+L^{2/3}.
\]
The \(s\log(2s)\) term satisfies the bound as written. For \(s\log(2+L)\), use Young's inequality at exponents \((r+3)/r,(r+3)/3\), then \((\log(2+L))^{(r+3)/3}\ll_r L^{2/3}\).

Take \(s\ge1\), define the charged label and largest-prime label of each remaining point once, and retain both under restriction. For a \(k\)-dimensional affine sublattice, let \(A_k\) be a uniform upper bound on the remaining points with the charged prime \(p\) fixed. Let \(B_k\) be the corresponding bound with both \(p,p_*\) fixed, and put \(A_0=B_0=1\). At dimension \(k\), recompute the covolume of its own first formal subgroup at \(p\); (10) and the dual covering apply. The early points are contained in \(O_r(1+\sqrt s)\) affine \((k-1)\)-lattices. For every fixed \(p_*\), the higher points lie in at most two such lattices by (11) and the individual height ceiling. The previously discarded absolute low-height cutoff continues to hold on every smaller affine sublattice. Therefore
\[
 B_k\ll_r (\sqrt s+2)B_{k-1}\ll_r s^{k/2},\qquad
 A_k\ll_r \sqrt s\,A_{k-1}+sB_{k-1}\ll_r s^{(k+1)/2}\quad(k\ge1).
\]
The first inequality for \(A_1\) follows directly using \(A_0=B_0=1\). Both recurrences hold for arbitrary finite subsets, which suffices for the cardinality assertion. Summing \(A_r\) over \(p\in S\) proves (12). Keeping the labels avoids the repeated factor \(s^2\) at each dimension in (9). Rank one retains the stronger \(H(G)\) normalization of (1).

#### Counting all large local weights

Retaining every local weight above a threshold improves (12). Define
\[
 \Psi_r(s)=
 \begin{cases}
 (1+s)^2,&r=1,2,\\
 (1+s)^2\log(2+s),&r=3,\\
 (1+s)^{(r+1)/2},&r\ge4.
 \end{cases}
\]
Then, with the same uniformity as (9),
\[
 \boxed{\quad
 \#\{X\in T+\Lambda:X>0,\ q_0(X)\mid M\}
      \ \ll_r\ \Psi_r(s)+\left(1+\frac{\log M}{t}\right)^{r/3}.
 \quad}                                                               \tag{13}
\]
In particular the quadratic dependence on the number of permitted split primes holds on a whole affine plane as well as on a line.

Keep the outside-\(S\) class bound and discard the same initial low-height ball. Its cost is actually \(O_r((1+s)^{(r+1)/2}+L^{r/3})\), by
\[
 s\{\log(2s)+\log(2+U)\}/t
        \ll_r (1+s)^{1+1/r}+L^{2/3}.
\]
For the mixed product use Young's inequality with exponents \((r+1)/r,r+1\), and \(\log^{r+1}(2+L)\ll_r L^{2/3}\).

For each remaining point \(X\), write \(\lambda_p(X)=v_p(q(X))\log p/H(X)\) for \(p\in S\). Equation (2) and the definition of the outside-\(S\) class give \(\sum_{p\in S}\lambda_p(X)\ge c>0\). Each \(\lambda_p(X)\) is at most an absolute constant \(D_0\) by the signed height bound. Assume \(s\ge1\) and put \(u_0=c/(2s)\). For each \(p\) and \(u_0\le u\le D_0\), let \(N_p(u)\) count the remaining marks satisfying \(\lambda_p(X)\ge u\).

In the affine-dimension proof, keep this specific \(p\) and local weight at least \(u\). At dimension \(k\) its early marks have \(H\le C_r V_p^{2/k}/u\), so the dual lattice covers them by \(O_r(u^{-1/2})\) lower-dimensional affine cosets. Its higher simplices have \(Y_{\max}\ge c_r\exp(c'_ruY_{\min})\). Two such jumps still contradict (7) at our common small-height cutoff since \(u\ge c/(2s)\). Therefore each class with a fixed largest actual \(p_*\) lies in at most two lower-dimensional affine cosets after removing its early points. With \(p,p_*\) both fixed the recurrence now gives \(O_r(u^{-k/2})\). With only \(p\) fixed, it gives \(A_k(u)\ll_r u^{-1/2}A_{k-1}(u)+s\,u^{-(k-1)/2}\), with \(A_0=1\). Hence
\[
                    N_p(u)\ll_r u^{-r/2}+s\,u^{-(r-1)/2}.             \tag{14}
\]
All these arguments concern the same retained points and permit an arbitrary finite subset.

Every mark supplies at least \(c/2\) to the integrated count:
\[
 \sum_{p\in S}(\lambda_p(X)-u_0)_+
       \ge\sum_{p\in S}\lambda_p(X)-s u_0\ge c/2 .
\]
Consequently their total number is bounded by a fixed multiple of
\[
       \sum_{p\in S}\int_{u_0}^{D_0}N_p(u)\,du
        \ll_r s\int_{c/(2s)}^{D_0}
                       \bigl(u^{-r/2}+s\,u^{-(r-1)/2}\bigr)\,du.
\]
For \(r=1,2\) this is \(O(s^2)\); when \(r=2\) the additional term \(s\log(2s)\) is absorbed. For \(r=3\) its order is \(O(s^2\log(2s))\). For \(r\ge4\) it is \(O_r(s^{(r+1)/2})\). This proves (13).

#### Sharper dependence on the finite part

In (13) one can replace \(L^{r/3}\) by
\[
 f_r(L)=
 \begin{cases}
 L^{1/3},&r=1,\\
 \sqrt L\,\log(2L),&r=2,\\
 L^{r/4},&r\ge3.
 \end{cases}                                                          \tag{15}
\]
In rank one the sharper \(H(G)\) in (1) is available. For rank two this gives \(O((1+s)^2+\sqrt L\log(2L))\).

To check (15) it suffices to improve the count of the outside-\(S\) charges. The shared small-height ball can absorb any fixed positive power \(L^\eta\) alongside \((1+s)^{(r+1)/2}\) by the same Young inequality, since \(\log^{r+1}(2+L)\ll_{r,\eta}L^{2\eta/r}\). For the charges, use the truncated weight \(F\) from the proof of (9). In a ball of normalized radius \(b=L^{1/(r+2)}\), the signed height bound and minimum spacing give the uniform anchored estimate
\[
 \sum_{X\ {\rm marked\ in\ ball}}F(X)
 \le L+\sum_{0\ne w\in(\Lambda\cap B_{2b})}F(w)
 \ll_r L+b^{r+2}\ll_r L .
\]
Thus for \(R\ge b\) a shell of normalized radius \(R\) costs \(O_r(L^{2/(r+2)}R^{r-2})\) points by covering and \(F(X)\gg R^2\). The inner ball costs \(O_r(b^r)\). For \(r=2\) each shell costs \(O(\sqrt L)\) and all radii are \(O(\sqrt L)\), proving (15). For \(r>2\) combine this increasing shell bound with the decreasing Cauchy–Schwarz bound \(O_r(L^{1+r/2}R^{-r-2})\) above \(CL^{1/4}\). Their crossover is \(R=L^{(r+4)/(4(r+2))}\), above both initial cutoffs up to fixed factors. Summing the geometric tails gives \(O_r(L^{r/4})\). These finite-part savings use the existing project's geometric packing mechanism; the prime-support terms come from (14).
