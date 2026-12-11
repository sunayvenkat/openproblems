# Rank-two projections and division indices of primitive pairs

Let \(M\) be the number of unordered coprime positive pairs \(a^3+b^3=N=dq^3>2\), with \(d\) cube-free. Choose one of the two points \(\pm(a/q,b/q)\) on the elliptic curve \(F_d:u^3+v^3=d\) for each pair. Write \(\Gamma\) for the group they generate and \(s\) for its rank. It is torsion-free, and different pairs give different rational directions. These facts also hold for any subset of the pairs. The descent bound gives \(s\le 2\omega(d)+2\ll\log(2N)/\log\log(3N)\). [Arithmetic facts and descent references](primitive%20pairs%20and%20the%20height%20regulator.md)

## A cyclic quotient of one basis group

For \(s\ge2\), contract any \(s-2\) independent represented points: quotient \(\Gamma\otimes\mathbb Q\) by their rational span. Let \(K\) be the maximum, over such contractions, of the number of distinct nonzero rational directions occupied by the remaining points. For a full independent set \(B\) of represented points write \(G_B=\Gamma/\mathbb ZB\). This finite abelian group need not be cyclic.

**Theorem.** One has

$$
 K\le M\le s+(K-2)\binom{s}{2}.                                      \tag{1}
$$

For each integer \(m\ge2\), write \(\psi(m)=m\prod_{p\mid m}(1+1/p)\). If \(K>\psi(m)\), some \(G_B\) has a cyclic quotient of order \(m\). On a single contraction attaining \(K\), one surjective character \(\Gamma\to\mathbb Z/m\) annihilates the contracted points and at least \(\lceil K/\psi(m)\rceil\) distinct projected directions, meaning the chosen represented point on each of those directions maps to zero. Appending any two of them to the contracted points gives a full basis \(B\) annihilated by that character.

Consequently the primitive logarithmic-power bound is equivalent to \(K\ll(\log(2N))^C\) for some absolute \(C\). A sufficient arithmetic condition is that for each \(N\) there exists some \(2\le m\le(\log(2N))^A\) which occurs as a cyclic quotient of no \(G_B\), for a fixed \(A\). Under this condition,

$$
 M\le s+(\psi(m)-2)\binom{s}{2}\ll_A(\log(2N))^{A+2}.                \tag{2}
$$

Here \(\psi(m)\le m\sum_{j\le m}1/j\), and ranks zero and one contribute at most one pair. Conversely, on any sequence with \(\log M/\log\log N\to\infty\), eventually every \(m\le(\log(2N))^A\) occurs. For any fixed \(a>0\) take \(m=\operatorname{lcm}(1,\ldots,\lfloor a\log\log N\rfloor)\), whose logarithm is \(O_a(\log\log N)\) by Chebyshev's bound. A **single** \(G_B\) then surjects onto cyclic groups of every order up to \(\lfloor a\log\log N\rfloor\) simultaneously.

**Proof.** Every simple rank-two minor of the represented configuration has at most \(K\) elements. Indeed, contract the points specified by the minor, retaining a two-dimensional span of projected points. Extend the contracted basis and two independent retained points to a basis using represented points. The additional basis elements can also be contracted without identifying directions in the retained plane. Conversely each of the configurations defining \(K\) is a minor after deleting loops and repeated directions. The real configuration is simple and representable over \(\mathbb C\). The excluded-line-minor theorem of Kroeker and Lund with \(\ell=K+1\) now gives (1). This sharp uniform bound is Theorem 1.5 in their October 2026 preprint. [Kroeker and Lund, statement and proof](https://arxiv.org/html/2610.21415v1#S1.SS2)

Let \(Q\) be the contracted points in a contraction attaining \(K\). The lattice \(\Lambda=\Gamma/(\Gamma\cap\operatorname{span}_{\mathbb Q}Q)\) is free of rank two. Write one point on each occupied direction as an integral multiple of a primitive vector \(v\) of \(\Lambda\). The reductions of the primitive vectors lie in \(\mathbb P^1(\mathbb Z/m)\), whose size is \(\psi(m)\). Indeed for \(p^e\) the quotient of the number \(p^{2e}-p^{2e-2}\) of primitive pairs by the number \(p^e-p^{e-1}\) of units gives \(p^e+p^{e-1}\), and the Chinese remainder theorem multiplies these counts. In a largest class choose one primitive lift \(v\). Then \(x\mapsto\det(v,x)\bmod m\) is surjective on \(\Lambda\) by Bézout. It kills every vector on the chosen directions that was used in the configuration, since modulo \(m\) their primitive generators differ by units. Pull the character back to \(\Gamma\). Distinct rational directions give an independent pair after contraction, proving the cyclic-quotient statement. In Smith normal form this conclusion says that \(m\) divides the *largest* invariant factor of \(G_B\).

There is a published route to the qualitative logarithmic-power equivalence independent of the sharp preprint. At rank \(t\ge14\), put the \(n\) projective points in an affine chart of dimension \(t-1\). The quantitative Sylvester–Gallai theorem of Dvir, Saraf and Wigderson furnishes a pivot with at most \(12(n-1)/(t-1)\) other points on lines containing a third point of the set. Otherwise their bound \(12/\delta\) on affine dimension, with \(\delta\) the minimum such fraction, is contradicted. Contracting the pivot and keeping distinct directions leaves at least \((n-1)(1-12/(t-1))\ge n(t-13)/t\) points. Iterating to rank 13 loses at most a factor \(\binom{s}{13}\). In rank \(u\le13\), lines through one pivot have at most \(K-1\) further points each, so iteration bounds the size by \(\sum_{j=0}^{12}(K-1)^j\). This yields \(M\ll (1+s)^{13}(1+K)^{12}\) with absolute constants and proves the same qualitative equivalence. [Dvir, Saraf and Wigderson, Definition 1.7 and Theorem 1.9](https://www.cambridge.org/core/journals/forum-of-mathematics-sigma/article/improved-rank-bounds-for-design-matrices-and-a-new-proof-of-kellys-theorem/771DDF0924A4BC7D0A9D82A8499F491D)

## Saturation of six or seven represented points

Write \(G_q\subseteq F_d(\mathbb Q)\) for the subgroup consisting of the origin and the points whose reduced denominator is divisible by \(q\). For \(t\) independent represented points \(P_1,\dots,P_t\), put

$$
 A_t=(G_q\cap\operatorname{span}_{\mathbb Q}\{P_i\})/\sum_i\mathbb ZP_i .
$$

Here \(G_q\) is embedded in its rational vector space, using the positive lower bound on the height of its nonzero points. The following are restrictions on possible quotients. Existence for every listed order is a separate question.

| Independent points \(t\) | Possible group \(A_t\) |
|---|---|
| \(1\le t\le4\) | trivial |
| \(5\) | cyclic of order 1 or 2 |
| \(6\) | cyclic of order 1, 2 or 3 |
| \(7\) | cyclic of order 1, 2, 3, 4 or 5 |

**Proof.** Let \(H=\widehat h_{E'_d}\circ\phi\), with \(\phi(u,v)=(-uv,u^3)\) and \(E'_d:Y^2-dY=X^3\). Put \(D=\log(27/16)/12\) and \(L=(\log N)/3-\delta\log(3)/4\), where \(\delta=1\) for \(N\equiv\pm2\bmod9\), and zero otherwise. Prior height and division calculations give \(H(R)\ge L\) for every nonzero \(R\in G_q\) and \(H(P_i)\le L+D\). They give trivial \(A_t\) for \(t\le4\). For \(t\le7\), the coefficient vector of any order-\(p\) class in the coordinates \(P_i\), taken modulo \(\mathbb Z^t\), has at least 5, 6, or 7 nonzero entries for \(p=2,3,5\), respectively, and no prime \(p\ge7\) occurs. [Exact height interval and prime support bounds](Four%20primitive%20points%20and%20their%20signed%20halves.md)

Each Sylow subgroup of \(A_t\) is cyclic. Two independent binary words of length at most seven and weight at least five would sum to a word of weight at most four. If a two-dimensional ternary subspace existed, each nonzero word would have at most one zero coordinate. Each of the \(t\ge6\) coordinates vanishes on at least one of the four projective lines in this subspace, yielding at least \(t>4\) incidences with zeros, a contradiction. For \(p=5\), two independent vectors could cancel a coordinate, contradicting weight seven. Thus \(A_t\) is cyclic.

For an element of order \(m>1\), choose \(R\) in its coset, and orientations of the \(P_i\), so \(mR=\sum_i n_iP_i\) with \(0\le n_i\le m/2\). Put \(\sigma=\sum_i n_i\). Expansion of the quadratic height gives

$$
 (2m-\sigma)H(R)+\sum_i n_i H(R-P_i)=\sum_i n_iH(P_i).
$$

If \(\sigma<2m\) then \((2m-\sigma)L\le\sigma D\). This applies also to every nonzero multiple of the given class, after reducing its coefficients by integers and signs. Five distinct unordered pairs already imply \(N\ge2\cdot5^3\), since their smaller summands are distinct. Thus \(L>17D\) whenever we use the following contradictions. [Watson's identity in minimal-vector lattices](https://jamartin.perso.math.cnrs.fr/Publications/arch2a.pdf)

- For order four at \(t\le6\), at least five numerators are odd by the order-two support bound, giving \(\sigma\le7<8\).
- For order six, let \(a,b,c\) count coordinates of respective exact denominator \(6,3,2\). The two prime-order multiples force \(a+c\ge5,\ a+b\ge6\). Since \(a+b+c\le7\), we have \(b\le2,\ c\le1\) and \(\sigma=a+2b+3c\le11<12\).
- For order eight let \(a,b,c\) count odd numerators, those congruent to \(2\bmod4\), and those congruent to \(4\bmod8\). Then \(a\ge5\), and the order-four multiple requires \(a+2b\ge8\). If \(c\ge1\), one has \(a+b\le6\), which contradicts this inequality. Thus \(c=0\). Multiplying by units modulo eight makes the mean magnitude two on every nonzero coordinate, giving some \(\sigma\le14<16\).
- For order nine at least six numerators are units. Their mean magnitude over unit multiples is \((1+2+4)/3=7/3\); a remaining nonzero nonunit has magnitude three. Some \(\sigma\le17<18\).
- For order 25 all seven entries are units. Their mean magnitude is \((1+2+3+4+6+7+8+9+11+12)/10=63/10\), giving an integer \(\sigma\le44<50\).
- For order ten all seven entries are nonzero modulo five and at least five are odd. The mean magnitudes are two on odd units and three on even nonzero entries, so some \(\sigma\le16<20\). For order fifteen all seven entries are nonzero modulo five and at least six are units modulo three. Their mean magnitudes are \(7/2\) on units and \(9/2\) on the possible remaining entry, giving \(\sigma\le25<30\).

Every displayed bound has \(\sigma/(2m-\sigma)\le17\), contrary to \(L>17D\). Every excluded order would be divisible by one of the excluded prime powers or pairwise products. This proves the table.

There is also a support bound in every rank. For any element of order \(m\) in \(G_B\), write a representative in the basis \(B\) modulo integral coefficients, and let \(h\) be the number of nonzero fractional coordinates. Subtract the integral coordinates to obtain \(R\) in the rational span of those \(h\) basis points. Adjoining \(R\) to their integer span enlarges it by index \(m\). Its enlarged lattice lies in \(G_q\) and has shortest length at least \(\sqrt L\) in the height norm. Disjoint balls of radius \(\sqrt L/2\) bound its covolume from below by \(V_h(\sqrt L/2)^h\), where \(V_h=\pi^{h/2}/\Gamma(1+h/2)\) is the Euclidean unit-ball volume. Hadamard bounds the original covolume from above by \((L+D)^{h/2}\). Hence

$$
 m\le \frac{2^h}{V_h}(1+D/L)^{h/2}\le (C\sqrt h)^h,\qquad
 h\ge (2-o(1))\frac{\log m}{\log\log m}\quad(m\to\infty).
$$

A finite abelian group surjecting onto \(\mathbb Z/m\) contains an element of order \(m\). Thus (2) forces actual rational division points with unbounded support on any sequence whose multiplicities grow faster than every fixed logarithmic power.

The unresolved point is a uniform bound on the number of directions after contraction by a span of growing rank, or an arithmetic exclusion of one of the small cyclic quotient orders in (2). The small-support classification excludes some quotients in dimensions at most seven. A large-index quotient of a higher-rank basis can involve many coordinates.

## A covering-radius bound after imposing a denominator

Use \(H\) as the squared Euclidean norm on \(\Gamma\otimes\mathbb R\), and put \(T=L+D\) as above. Fix a contraction with \(k\ge2\) occupied directions and let \(W\) be the real span of its contracted points. For any integer \(b\ge1\) define

$$
 \Gamma_b=\Gamma\cap G_{qb},\qquad
 W_b=\Gamma_b\cap W,\qquad
 J_b=[\Gamma:\Gamma_b+(\Gamma\cap W)] .
$$

These subgroups have finite index in their respective ambient lattices by reduction and the formal group filtration. Let \(\rho_b\) be the covering radius of \(W_b\) on \(W\), in the height norm. When \(W=0\) use \(\rho_b=0\). Then **on the same contraction simultaneously for every \(b\)**,

$$
 k\bigl(L+\log b-\rho_b^2\bigr)
       \ \le\ \frac{2\pi}{\sqrt3}\,J_bT .                             \tag{3}
$$

In particular, if on each contraction one can find \(b\) with \(J_b\le(\log(2N))^A\) and \(\rho_b^2\le L+\log b-c\) for constants \(A,c>0\), then \(M\ll_{A,c}(\log(2N))^{A+3}\). This uses only the charge of the two projected directions in the reduction quotient, rather than its entire order. For example \(J_b=1\) whenever \(\Gamma\cap W\) already surjects onto \(\Gamma/\Gamma_b\).

**Proof.** Write \(\pi\) for orthogonal projection onto \(W^\perp\), and let \(a\) be the area of the planar lattice \(\pi\Gamma\). Among \(k\) directions on a projective circle of length \(\pi\), some angular gap is at most \(\pi/k\). Two occupied vectors at its ends have projected lengths at most \(\sqrt T\). Their nonzero determinant is an integral multiple of \(a\), so \(a\le T\sin(\pi/k)\le\pi T/k\). The sublattice \(\pi\Gamma_b\) has index \(J_b\). Its shortest nonzero \(v\) satisfies \(\|v\|^2\le2J_ba/\sqrt3\). Indeed, extending a shortest vector to a planar basis and subtracting its nearest multiple from the other vector gives perpendicular spacing at least \(\sqrt3\|v\|/2\). Choose a lift \(R\in\Gamma_b\) of \(v\), and subtract an element of \(W_b\) within \(\rho_b\) of its \(W\)-component. The resulting rational point has reduced denominator at least \(qb\) and height at most \(\|v\|^2+\rho_b^2\). The exact local lower bound \(H(R)\ge L+\log(w/q)\) proves (3). [Denominator height bound (3)](Four%20primitive%20points%20and%20their%20signed%20halves.md#an-exact-height-interval)

In fact, write \(0<\eta<1\) with \(\eta T<L+\log b\). The real torus \(W/W_b\) contains at least \(\eta k/(16J_b)\) points in a subgroup generated by two elements, at pairwise distance at least \(\sqrt{L+\log b-\eta T}\). Each point \(v\in\pi\Gamma_b\) yields a well-defined torus point by lifting \(v\) to \(\Gamma_b\) and projecting the lift to \(W/W_b\). Averaging the number of lattice points in a translate of the planar disk of radius \(\sqrt{\eta T}/4\) gives its area divided by \(J_ba\). Subtracting a point in a translate attaining the mean gives at least \(\pi\eta T/(16J_ba)\) points of \(\pi\Gamma_b\) in a disk of radius \(\sqrt{\eta T}/2\). Any difference has projected squared length at most \(\eta T\). A difference of distinct projected points lifts only to nonzero points of \(\Gamma_b\), giving the stated torus separation.

For \((b,3N)=1\), reduction modulo good primes and the Hasse bound give

$$
 J_b\le[\Gamma:\Gamma_b]\le
        b\prod_{p\mid b}(1+p^{-1/2})^2\ll_\varepsilon b^{1+\varepsilon}.
$$

At \(p^e\parallel b\) one reduces \(\phi(\Gamma)\) first modulo \(p\), in a group of order at most \((\sqrt p+1)^2\), then through \(e-1\) formal quotients of order \(p\). Thus on a hypothetical superpolylogarithmic sequence, a single maximizing \(W\) must satisfy \(\rho_b^2\ge L+\log b-o(1)\) simultaneously for every such \(b\le(\log N)^A\), for every fixed \(A\). This requires more than a single small determinant of projected height vectors. [Reduction of elliptic curves and formal groups, Silverman, Chapters IV and VII](https://www.math.brown.edu/johsilve/AECHome.html)

## How much saturation can coexist with long projections?

Even integral saturation on every subset of size \(s^{1/2-\varepsilon}\), with no short rational dependencies, would leave a gap. The following construction shows this on an abstract lattice whose points can also be given ternary prime labels from actual square-free inputs.

Take an even integer \(u\), put \(Q=2^u\) and \(S=Q^2\), and index \(S\) Euclidean coordinates by \(\mathbb F_Q^2\). For \(1\le t<u\), mark the integer indicator vectors \(x_f\) of the graphs of

$$
                  f(z)=\sum_{j=0}^t c_jz^{2^j},\qquad c_j\in\mathbb F_Q .
$$

There are \(Q^{t+1}\) different marks, since these polynomials have degree \(<Q\). They generate a lattice of minimum squared length exactly \(Q\). Indeed the graph is a binary subspace of dimension \(u\) in \(\mathbb F_2^{2u}\). In the Barnes–Wall lattice \(\Delta_{2u}\), a codimension-\(u\) subspace contributes the generator \(2^{u/2}x_f\). Its squared norm is \(Q^2\), which is the minimum of \(\Delta_{2u}\). Scaling back and taking the subgroup generated by the \(x_f\) proves the assertion. [Nebe, Definition 2.1 and Theorem 2.3, with the original Barnes–Wall minimum formula](https://www.math.rwth-aachen.de/~Gabriele.Nebe/papers/BW.pdf#page=3)

Two distinct graphs intersect in at most \(2^t\) coordinates. In a collection of at most \(Q/2^t\) graphs, each graph therefore contains a coordinate lying on none of the others. Restriction to one such private coordinate per graph gives an identity matrix. Every such collection is independent and spans a saturated sublattice even in the full \(\mathbb Z^S\). Its columns remain independent modulo **every** integer \(m\ge2\). All normalized pairwise inner products are at most \(2^t/Q\). The rank of the full marked set is exactly \(1+(Q-1)^2\). Indeed two evaluations \(f(x),f(y)\) of a uniform \(f\) at distinct nonzero arguments are independent uniform values: the coefficients of \(c_0,c_1\) have determinant \(xy(y-x)\ne0\). The \(Q-1\) centered indicator spaces at the nonzero arguments are therefore pairwise orthogonal, each of dimension \(Q-1\), and there is one common constant. Directly at \(Q=16,t=1\), the 256 graphs have 3,840 pairs intersecting in one point and 28,800 in two, and their incidence matrix has rank 226 modulo both three and five.

Evaluation of the sum over one fixed vertical coordinate fiber is an integral linear functional \(e\) with \(e(x_f)=1\). There is also an injective homomorphism of the generated group to the real circle placing every mark in any prescribed open subinterval of the positive Fermat arc. Perturb \(\theta_0 e\), with \(\theta_0\) inside the interval, by sufficiently small real coordinate coefficients linearly independent together with \(1,\theta_0\) over \(\mathbb Q\), choosing \(\theta_0\) irrational.

For \(t=\lfloor\sqrt u\rfloor\), there are \(\exp(\Omega((\log S)^{3/2}))\) marks, while saturation holds through \(S^{1/2-o(1)}\) columns. The rank \(s\) of their span lies between \(Q/2^t\) and \(S\). Thus their number exceeds every power of \(s\), even as every set of at most \(s^{1/2-\varepsilon}\) columns remains saturated for each fixed \(\varepsilon>0\). By (1) some rank-two contraction has superpolynomially many directions. It exhibits the large cyclic basis quotients proved above. Taking \(t=\lfloor\alpha u\rfloor\) with any fixed \(0<\alpha<1\) instead gives \(\exp(\Omega_\alpha((\log S)^2))\) marks and saturation through \(S^{(1-\alpha)/2}\).

**Arithmetic labels.** One may retain superpolynomially many marks while assigning each a different actual divisor \(s_f\) of one and the same unrepresented square-free integer \(N\), with \(N<s_f^3<4N\). The associated ternary orientations arise from common homomorphisms on the lattice. All pass the complete Eisenstein quadratic and cubic residue tests for \(N\), and each candidate has an exact positive real pair and primitive local pairs at every \(p\mid N\) and every \(p\le c\sqrt{\log N}\).

To see this, use the compatible-prime construction with \(h\asymp S\) primes, \(3\mid h\), in an interval of multiplicative width \(1+O(h^{-2})\), and with \(\log N\asymp h^2\). It permits arbitrarily large \(S=2^{2u}\) by choosing the prime search parameter with logarithm proportional to \(S\). Its two symbol matrices vanish. Any division of the \(h\) primes into three equal classes gives three candidate products whose product is \(N\). At least one is \(>N^{1/3}\), since \(N\) is square-free, and each is \(<(4N)^{1/3}\) by the interval width. For every such candidate in the positive interval the cited construction proves the claimed local solubility. [Compatible prime cliques, discriminants, and unrepresented inputs](joint%20quadratic%20and%20cubic%20filters.md#simultaneous-failure-of-the-quadratic-and-cubic-filters)

Assign each prime an independent, uniform homomorphism \(\chi_p\) from the marked lattice to \(\mathbb F_3\). On each mark these values are independent uniform letters. The probability of equal class sizes is \(\gg1/h\) by the multinomial formula. Conditional on equal sizes, the zero class is as likely as either other class to be the one giving a product \(>N^{1/3}\). A given mark thus produces an admissible zero-class product \(s_f\) with probability \(\gg1/h\). Distinct marks are a saturated independent pair, so their words are independent. Their zero supports agree with probability \((5/9)^h\). For either sign the probability that their words differ in fewer than \(h/2\) positions is \(\exp(-\Omega(h))\), by the binomial tail with mean \(2h/3\). The union of these bad events over all pairs has probability \(\exp(-\Omega(h))\), because the original number of marks is \(\exp(O((\log S)^2))\). Its contribution to the expected admissible count is negligible. Some labeling therefore retains \(\gg Q^{t+1}/h\) marks, with distinct divisor sums and pairwise logarithmic disagreement \(>(\log N)/3\), also after reversing either orientation. A word and its own reverse disagree on exactly the two nonzero classes. All small-support saturation statements persist on the retained subgroup.

The homomorphisms realize the ternary orientations simultaneously. The exact local solutions for the assigned divisor vary with the prime. The auxiliary circle homomorphism enforces positivity on an arc; matching its phase to the exact real pair determined by \(s_f,N\) is an additional arithmetic requirement. These integers \(N\) have no positive global pair. The construction identifies which local and lattice restrictions still permit long projections; (3) supplies a condition on the actual arithmetic lattices that would rule them out.

## Finitely many completions of a fixed set of projected directions

There is a restriction which uses the **exact** archimedean height on actual rational points. Work on \(E=E'_d:Y^2-dY=X^3\), with \(d>0\) fixed and cube-free. Fix \(s-2\) rational points \(B_1,\dots,B_{s-2}\) independent modulo torsion. They can be arbitrary rational anchors. For integer rows \(w_i=(u_i,a_i,b_i)\in\mathbb Z^{s-2}\times\mathbb Z^2\), let

$$
 A_i=\sum_j u_{ij}B_j,\qquad f_i(X,Y)=A_i+[a_i]X+[b_i]Y,\qquad 1\le i\le k.
$$

Assume the \(k\) directions \((a_i:b_i)\) are defined and distinct and every three rows \(w_i\) are rationally independent. These hypotheses hold when selecting one point per occupied direction from any primitive fiber, using an integral basis of the saturated contracted lattice and extending it to a basis of \(\Gamma\). Indeed, any rank-two rational span contains at most two unsigned primitive pairs.

**Theorem.** If \(k>4s+1\), only finitely many ordered \((X,Y)\in E(\mathbb Q)^2\) make all \(f_i(X,Y)\) images under \(\phi\) of positive primitive pairs on \(F_d\) of one common reduced denominator \(q\). The bound depends only on the integer rows and holds across all \(q\) at once. The anchors are fixed across the completions and need not themselves be represented at \(q\). The equations used in the proof depend on \(d\) and on the anchors; their degrees admit a bound uniform in both.

**Proof.** Form the integer matrix with columns indexed by \(i\) and rows

$$
 1,\quad a_i^2,\quad a_ib_i,\quad b_i^2,\quad
 (a_i u_{ij})_{j=1}^{s-2},\quad (b_i u_{ij})_{j=1}^{s-2}.
$$

Its rank \(r_0\) is at most \(2s\). For each integral vector \(c\) in its kernel, expansion of the Néron–Tate pairing gives

$$
           \sum_i c_i\widehat h_E(f_i(X,Y))=\sum_i c_i\widehat h_E(A_i).
$$

At a completion, the finite local contributions of the \(f_i\) are identical at each prime by the exact primitive height formula on \(E'_d\), also at three. They cancel because \(\sum_i c_i=0\). Thus \(\sum_i c_i\lambda_\infty(f_i(X,Y))\) is constant across all completions, even when \(q\) varies. The isogeny \(\phi\) has only the identity as a real kernel point, so passage to its image identifies no distinct rational points. [Local Néron functions at all primes and the real-place formula](Four%20primitive%20points%20and%20their%20signed%20halves.md#an-exact-height-interval)

Choose real elliptic logarithms \(\beta_j,x,y\) of \(B_j,X,Y\); the real elliptic circle here is connected. Set \(\alpha_i=\sum_j u_{ij}\beta_j\) and \(l_i=\alpha_i+a_ix+b_iy\). For a real-compatible uniformization, the Weierstrass sigma function is real on the real axis, and
\(\lambda_\infty(z)=-\log|\sigma(z)|+Cz^2+C_0\) for real \(z\) away from periods. The constraints on \(c\) imply \(\sum c_il_i^2=\sum c_i\alpha_i^2\), so

$$
                F_c(x,y)=\prod_i \sigma(l_i)^{\,2c_i}                 \tag{4}
$$

takes one fixed positive value at every completion. It is meromorphic and doubly periodic in each complex variable. For a period \(\omega\) the transformation of \(\sigma(z+n\omega)\) has a sign and an exponential with exponent \(n\eta(\omega)(z+n\omega/2)\). The even powers remove the signs. On shifting \(x\), the exponential terms cancel by \(\sum c_i a_il_i=0\) and \(\sum c_i a_i^2=0\), and analogously for \(y\). Thus (4) gives a meromorphic function on the projective complex abelian surface \(E^2\), hence an algebraic rational function over \(\mathbb C\). Its divisor is \(2\sum_i c_iD_i\) with \(D_i=f_i^*(O)\). All levels here are independent of \(q\). This derivation uses no height rationality or independence assumption. [Stange, §3, sigma transformation (15) and Proposition 3.3](https://arxiv.org/pdf/0710.1316#page=15) · [Silverman, *Advanced Topics*, Chapter VI](https://www.math.brown.edu/johsilve/ATAECHome.html)

Remove all \(D_i\) from the surface and impose the level equations for an integral basis of the rational kernel of the matrix. Suppose their common locus in this open surface contained a curve. Normalize its projective closure, calling the resulting curve \(C\). At most one \(f_i|_C\) is constant, since two different projected directions give a finite isogeny \(E^2\to E^2\) followed by translation. Every nonconstant \(f_i|_C\) has a nonempty effective divisor over \(O\). No three of these divisors share a point. At any point \((X,Y)\) the \(\mathbb Q\)-linear map taking the standard basis of \(\mathbb Q^s\) to \(B_1,\dots,B_{s-2},X,Y\) in \(E(\mathbb C)\otimes_{\mathbb Z}\mathbb Q\) has kernel of dimension at most two. Any three simultaneously vanishing \(f_i\) would give three independent kernel vectors.

Form the matrix of multiplicities of the \(k\) divisors on \(C\), with one row per point in their combined support. Each row is supported on at most two columns, and at least \(k-1\) columns are nonzero. A row basis must cover all nonzero columns, so this matrix has rank at least \((k-1)/2\). On the other hand its kernel contains every \(c\) used in (4), since the pullback of \(F_c\) is constant and nonzero on the curve. This pullback is legitimate even at boundary points: the curve meets the complement of the \(D_i\), and the divisor of the meromorphic restriction on its normalization is the restriction of \(2\sum_i c_iD_i\). Its rank is thus at most \(r_0\). This is impossible if \(k>2r_0+1\), in particular if \(k>4s+1\). The relevant common locus is zero-dimensional.

For explicit uniformity put \(U=\max(1,\max_{ij}|w_{ij}|)\). By fixing an invertible \(r_0\)-column minor on independent rows and adjoining one column at a time, take a kernel basis over \(\mathbb Q\) of integer vectors of support at most \(r_0+1\) and coefficients at most \((\sqrt{r_0}U^2)^{r_0}\), by Hadamard. In the Segre embedding from the \(|3O|\) embedding of each elliptic factor, \(\deg D_i=3(a_i^2+b_i^2)\), by intersecting with horizontal and vertical fibers. Each nontrivial level curve therefore has degree at most

$$
       D_*=12(r_0+1)U^2(\sqrt{r_0}U^2)^{r_0}.
$$

Indeed, a finite nonzero level has degree equal to the pole divisor degree; different \(D_i\) share no component by distinct slopes. Take one of the nontrivial level curves. For each of its irreducible components that meets the open surface, there is another level curve not containing that component, by zero-dimensionality. Bézout bounds the number of common points on it by its degree times \(D_*\). Summing bounds gives at most \(D_*^2\) completions. Components contained in the removed divisors contain no completions.

**A twist-independent identity before fixing anchors.** Treat all \(s\) parameters as variable, and use the fixed curve \(E'_1\). For integer rows \(w_i\) and any integral relation

$$
                \sum_i c_iw_iw_i^{\mathsf T}=0,\qquad \sum_i c_i=0 ,
$$

the rational function on \((E'_1)^s\)

$$
                    \prod_i\Psi_{w_i}(Z_1,\ldots,Z_s)^{\,2c_i}
$$

equals **one** at the normalized parameter tuple of every positive primitive realization, for every \(d,q\). The \(\Psi_w\) are Stange's normalized elliptic net functions. In their sigma expression all denominator exponents cancel by the displayed tensor relation, so the product equals \(\prod_i\sigma_1(w_i\cdot z)^{2c_i}\). This identity of rational functions handles any removable indeterminacies from individual net functions.

Indeed normalize each parameter by the real isomorphism \(\iota_d(X,Y)=(X/d^{2/3},Y/d)\). The archimedean local functions satisfy \(\lambda_{\infty,d}=\lambda_{\infty,1}\circ\iota_d+\tfrac13\log d\), as follows from their normalization at the origin and invariance of the canonical Green function up to a constant. The finite primitive heights and this additive constant cancel by \(\sum c_i=0\). The quadratic global heights cancel by the tensor relation, and so do the quadratic terms in the local sigma expression, since for real lifts \(\sum c_i(w_i\cdot z)^2=0\). The even powers turn absolute value one into equality to one. The function and its level are now independent of both \(d\) and \(q\). The earlier sliced argument uses fewer linear constraints by holding the anchors fixed, which introduces the anchor-dependent constants. [Stange, Definition 3.1 and Theorems 4.4 and 4.6](https://arxiv.org/pdf/0710.1316#page=15)

This controls repetitions of a *fixed* integer configuration after the \(s-2\) anchors are specified. A single primitive fiber can give one isolated completion, and the rows and anchors can change from fiber to fiber. The argument leaves the pointwise cardinality of such a fiber open.
