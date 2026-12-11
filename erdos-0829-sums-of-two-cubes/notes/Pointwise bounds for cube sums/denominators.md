# Prime-power tests on simultaneous cube representations

## How many denominator tests can one cyclic orbit, or a subgroup of rank \(r\), realize?

### Takeaway

On every fixed rational cyclic subgroup of positive rank, the largest number of prime-power denominator tests for which a single integer realizes every binary pattern has limsup \(\tfrac12\log\log n/\log\log\log n\), in the sense of equation (4). On subgroups or translates of rank at most \(r\), the corresponding uniform upper coefficient is \(r/2\). Section 2 attains coefficient \(1\) in rank two with the twist allowed to vary.

### Cited Findings

- Write \(n=dm^3\) with \(d>0\) cube-free. Let \(F_d:u^3+v^3=d\) with identity \(O=[1:-1:0]\). For an affine rational point \(R=(a/W,b/W)\) in lowest terms, \(\phi R=(-ab/W^2,a^3/W^3)\) on \(E'_d:Y^2-dY=X^3\) is the image under a rational isogeny. The predicate \(p^e\mid W(R)\) is membership of \(\phi R\) in the depth-\(e\) subgroup \(E'_e(\mathbf Q_p)\), including at primes of bad reduction on this integral model. Indeed a prime dividing \(W\) divides neither \(a\) nor \(b\), and \(v_p(-X/Y)=v_p(W)\) there. At other primes \(X,Y\) are integral. The subgroup has finite index by compactness. [Project proof and local conventions](../Heights%20above%20the%20local%20order%20cutoffs.md), [Silverman, Chapters IV and VII](https://doi.org/10.1007/978-0-387-09494-6)
- Put \(H(R)=\widehat h(\phi R)\) with the usual half-\(x\)-height normalization. Uniformly in \(d\) and positive \(R\), \(\left|H(R)-\log W(R)-\tfrac13\log d\right|\le C\). At any affine \(R\), \(\log W(R)+\tfrac13\log d\le H(R)+C\). Every nontorsion \(R\) has \(H(R)\ge c\log(2d)\) for an absolute \(c>0\). For verification, scale to the fixed curve \(Y^2-Y=X^3\) over \(\mathbf Q(\sqrt[3]d)\). The transformed \(x\)-coordinate is \(-ab/(d^{2/3}W^2)\). At every prime dividing \(dW\), both \(a,b\) are units by cube-freeness and lowest terms. The finite part of half its height is exactly \(\log W+\tfrac13\log d\). The positive real arc has bounded normalized \(|X|\). On the fixed curve the canonical height differs from half the \(x\)-height by an absolute constant. Northcott finiteness in degree at most three supplies a positive minimum on the bounded-\(d\) range. [Project height calculation](../Which%20shorter%20points%20can%20cover%20a%20denominator.md), [Silverman, Chapter VIII](https://doi.org/10.1007/978-0-387-09494-6)
- For every non-torsion \(P\in F_d(\mathbf Q)\), each term \(W([j]P)\) with \(j>1\) has a prime divisor appearing at no positive smaller index. [Everest, Ingram and Stevens, Theorem 1.1](https://arxiv.org/abs/math/0703553)
- On every fixed rational elliptic curve with complex multiplication, the normal order of \(\omega(\#E(\mathbf F_p))\) over its good primes is \(\log\log p\), unconditionally. In particular the primes at which \(\#E(\mathbf F_p)\) has a bounded number of distinct factors have relative density zero. [Yu-Ru Liu, Theorem 1.1 and Corollary 1.2](https://doi.org/10.1112/S0024609305004558)

### Inferences

Say that a subgroup or translate \(\mathcal L\subset F_d(\mathbf Q)\) **shatters** the \(k\) tests \(p_i^{e_i}\) at \(n=dm^3\) if for every subset \(I\subset\{1,\ldots,k\}\) there is \(R\in\mathcal L\) with both coordinates positive, \(W(R)\mid m\), and \(p_i^{e_i}\mid W(R)\) precisely for \(i\in I\). Clearing by \(m\) gives positive integer cube representations. The tests are invariant under interchanging the summands, since negation interchanges the coordinates on \(F_d\).

**Cyclic upper bound.** For \(\mathcal L=\mathbf ZP\), the \(i\)th test is \(h_i\mid j\), where \(h_i\) is the order of \(\phi P\) in the local quotient. A witness missing just \(i\) shows that \(h_i\nmid\operatorname{lcm}_{j\ne i}h_j\). Some prime has strictly larger exponent in \(h_i\) than in all the other \(h_j\). These private primes are distinct across \(i\). If \(p_j^*\) is the \(j\)th prime, the all-present witness \([j_*]P\) therefore satisfies
\[
 |j_*|\ \ge\ \operatorname{lcm}_{i}h_i\ \ge\ \prod_{i=1}^k p_i^*,
 \qquad
 j_*^2 H(P)\ \le\ \tfrac13\log n+C. \tag{1}
\]
The index is nonzero because \(O\) is outside the positive affine arc. The prime number theorem now gives the upper coefficient \(1/2\), uniformly in \(d,P\). For an affine translate, the all-present residue class may contain a small index. The rank argument below handles this case.

**Cyclic lower bound.** Fix \(d,P\). The real cubic group is a connected circle, as its Weierstrass discriminant is negative. Identify it with \(\mathbf R/\mathbf Z\) taking \(O\) to zero. The angle \(\alpha\) of \(P\) is irrational. Take a nonempty open interval \(I\) inside the positive arc. Let \(\ell_i\) be the primes from \(5\) onwards, \(D_k=\prod_{i\le k}\ell_i\). A primitive denominator prime \(p_i\) of \([\ell_i]P\) has first occurrence \(\ell_i\), so the local subgroup criterion gives
\[
 p_i\mid W([j]P)\quad\Longleftrightarrow\quad\ell_i\mid j. \tag{2}
\]
Distinct index primes give distinct denominator primes.

Here is a simultaneous quantitative return to \(I\) which works at **every sufficiently large \(k\)**. Approximate a nonnegative continuous function supported in \(I\), of positive integral and bounded by \(1\), uniformly from below by a real trigonometric polynomial \(f\) of positive mean. Let \(h_0\ge1\) be its degree, \(H_0=\operatorname{lcm}(1,\ldots,h_0)\), and \(q=\ell_{k+1}\). Select a product \(D\) of \(k\) primes from \(\ell_1,\ldots,\ell_{k+1}\) satisfying
\[
 \|H_0D\alpha\|\ \ge\ (2q)^{-1}.
\]
Start with \(D_k\). If it fails the inequality, write \(H_0D_k\alpha=A+\delta\) with \(A\) the nearest integer and \(|\delta|<1/(2q)\). For every sufficiently large \(k\), \(D_k\nmid A\), since otherwise the irrational \(H_0\alpha\) is within \(1/(2qD_k)\) of an integer. Choose a prime \(\ell_s\mid D_k\) not dividing \(A\) and take \(D=D_kq/\ell_s\). The distance of \(qA/\ell_s\) to an integer is at least \(1/\ell_s\), and the perturbation is less than \(1/(2\ell_s)\). This proves the required lower bound.

It follows that \(\|hD\alpha\|\ge(2H_0q)^{-1}\) for \(1\le h\le h_0\). The geometric-sum bound makes the average of \(f((r+jD)\alpha)\), for \(0\le j<J\), differ from its positive mean by \(O_f(H_0q/J)\), uniformly in \(r\). Thus every residue class mod \(D\) has a positive-arc representative of index at most \(C_IqD\), taking \(1\le r\le D\). Choose residues \(0\) or \(1\) mod each prime of \(D\) by CRT for all \(2^k\) masks and clear their denominators with \(m\). The height bound gives
\[
 \log(dm^3)\ \ll_{d,P}\ 2^k(qD)^2,\qquad D\le qD_k. \tag{3}
\]
If \(v_P(n)\) denotes the largest \(k\) on this orbit, equations (1) and (3), with \(\log D_k=(1+o(1))k\log k\), give the exact conclusion
\[
 \limsup_{m\to\infty}v_P(dm^3)
       \frac{\log\log\log(dm^3)}{\log\log(dm^3)}=\tfrac12 . \tag{4}
\]

**Exact squarefree residuals at the same sharp coefficient.** One can strengthen this conclusion from tests to complete multiplier behavior of the exhibited points. Given a baseline \(m_b\), let \(b(R)=W(R)/\gcd(W(R),m_b)\). There are baselines and sets of \(k'\to\infty\) distinct primes \(S\) such that every one of the \(2^{k'}\) squarefree numbers \(\prod_{p\in I}p,\ I\subset S\), occurs as \(b(R)\) for a positive mark on the fixed orbit. Normalize by the integer at the *top* of this family, \(n=d(m_b\prod_{p\in S}p)^3\). Its limsup coefficient for \(k'\) is again \(1/2\). For the upper direction, membership at an active prime is the test \(p^{1+v_p(m_b)}\mid W(R)\), and all the selected points clear at the top.

For the lower direction choose the index primes \(\ell_i\) successively as the least prime above \(\ell_{i-1}\) which is not one of the previously selected denominator primes \(p_j\). Start beyond the orders in the depth-one quotient at the finitely many bad primes and \(2,3\), and beyond \(100\). After choosing \(\ell_i\), choose any primitive denominator prime \(p_i\) at this index. It is good by the starting choice. The group \(E'_d(\mathbf F_{p_i})\) contains the image of \(\phi P\) of order \(\ell_i\), and the rational flex \((0,0)\) of order \(3\) (the tangent \(Y=0\) meets the cubic three times there). Thus \(3\ell_i\) divides its order, and Hasse gives \(p_i>2\ell_i\). In particular \(p_i\) cannot equal any earlier \(\ell_j\). The greedy rule also excludes it from *all future* \(\ell_j\). Each chosen index skips at most one new future prime, so \(\ell_i\) lies between the \(i\)th and \((2i+C_{d,P})\)th primes. In particular \(\ell_i\asymp i\log(2i)\) for all large \(i\), \(\log D_k\sim k\log k\), and every \(p_i\) is prime to every \(D_k\).

The same one-prime exchange works for this new sequence at every \(k\). For \(J=\lceil C_I\ell_{k+1}\rceil\), it gives at least \(c_I J\) positive indices among the \(J\) candidates in every class mod the selected \(D\). In fact the minorant polynomial \(f\le1\) has averaged value at least half its strictly positive mean. Retain the selected indices \(i>k^{1-\eta}\) for a sufficiently small fixed \(\eta>0\). Their number \(k'=k-O(k^{1-\eta})\). For any one residue class mod \(D\), the candidates having some retained \(p_i\mid j\) number at most
\[
 J\sum_{k^{1-\eta}<i\le k+1}\frac1{p_i}+k
 \ \le\ J\{C\log(1/(1-\eta))+o(1)\}+k .
\]
Indeed the progression step \(D\) is a unit at each \(p_i\), and the sum bound follows by comparison with \(1/(i\log i)\). Choose \(\eta\) so the bracket is less than \(c_I/2\). Since \(J/k\to\infty\), every class then contains a positive witness index divisible by none of the retained \(p_i\). As before, for each mask prescribe \(j\equiv0\) or \(1\bmod\ell_i\), taking \(j\equiv1\) at discarded indices of the selected product. Each retained \(p_i\) now has denominator valuation exactly zero or exactly \(e_i=v_{p_i}W([\ell_i]P)\): when \(\ell_i\mid j\), the formal logarithm gives \(e_i+v_{p_i}(j/\ell_i)=e_i\). If \(m\) is the lcm of the selected denominators, set \(m_b=m/\prod_{i\ {\rm retained}}p_i\). All remaining prime powers are already cleared at \(m_b\), while each active \(p_i\) lacks exactly one power. Thus \(b(R)\) is precisely the squarefree product prescribed by its mask, irrespective of the size of \(e_i\).

This proves a two-term estimate for the **least endpoint at each level**, stronger than a limsup. Let \(N_P(k)\) be the least \(d(m_b\prod_{p\in S}p)^3\) realizing the exact residual property on this orbit for \(k=|S|\). Start the argument with a pool of \(k+O(k^{1-\eta})\) index primes, large enough to retain at least \(k\); take any \(k\) retained primes and use the masks omitting the rest. Inequality (3) costs at most \(2\log D+O_{d,P}(k)\) in \(\log\log N_P(k)\). Since the \(j\)th index prime is between the \(j\)th and \((2j+C_{d,P})\)th primes, each \(\log\ell_j=\log j+\log\log j+O_{d,P}(1)\) at \(j\ge2\). The pool padding costs \(O(k^{1-\eta}\log k)=o(k)\), and the final exchange costs only \(O(\log k)\). For the lower bound use (1) with the prime-power thresholds at the baseline. We obtain
\[
 \log\log N_P(k)=2k\log k+2k\log\log k+O_{d,P}(k)\qquad(k\to\infty).
\]
The same two terms hold for the least endpoint of ordinary shattering, since it is bounded below by the same primorial argument and above by \(N_P(k)\).

**Sharp linear term for the cyclic orbit.** In fact, writing \(p_k^\#=\prod_{i=1}^k p_i^*\),
\[
 \boxed{\log\log N_P(k)=2\log(p_k^\#)+o_{d,P}(k)
       =2k(\log k+\log\log k-1)+o_{d,P}(k).} \tag{4a}
\]
This also holds for the least endpoint of ordinary shattering. The proof saves the factor \(2^k\) from simultaneously clearing all the masks, up to \(\exp(o(k))\).

First the set of skipped denominator primes in the greedy rule has relative density zero among the primes. For a fixed \(B>1\), those \(p_i\le X\) whose index \(\ell_i\le X/B\) contribute at most \(\pi(X/B)\). For \(\ell_i>X/B,\ p_i\le X\), Hasse gives \(\#E'_d(\mathbf F_{p_i})=\ell_i t_i\) with \(t_i\le2B\) for sufficiently large \(X\). The number of distinct prime divisors is bounded in terms of \(B\). The curve \(E'_d\) has \(j=0\), so Liu's CM normal-order theorem in the Cited Findings makes this latter set have relative density zero for each \(B\). Letting \(B\to\infty\) proves the assertion. Thus \(\ell_i/p_i^*\to1\), and the sum of the first \(k\) logarithms of the \(\ell_i\) differs from \(\log(p_k^\#)\) by \(o(k)\).

Fix \(0<\rho<1\), eventually to be arbitrarily small. Put \(\beta=H_0\alpha\), the irrational used for the circle minorant. Beginning at index \(\lfloor k^{1-\eta}\rfloor+1\) of the greedy sequence, take a pool \(\mathcal P\) of \(k+L_\rho\) consecutive index primes, where \(L_\rho=\lceil3/\rho\rceil+2\). Choose \(\eta>0\) fixed and small enough that the sum of the reciprocals of these index primes and of all their associated denominator primes is eventually smaller than half the positive proportion given by the minorant. This is possible by the reciprocal estimate above and \(p_i>2\ell_i\). Let \(D_0=\prod_{\ell\in\mathcal P}\ell\); then \(\log D_0=\log(p_k^\#)+o_\rho(k)\). The missing initial indices cost \(O(k^{1-\eta}\log k)=o(k)\).

Let \(A_0\) be the nearest integer to \(D_0\beta\). For each integer \(|c|\le \exp(3k)\) form the set \(S_c=\{\ell\in\mathcal P:\ell\mid A_0-c\}\). Two different such sets intersect in \(O(k/\log k)\) primes: their common prime product divides their nonzero difference \(c-c'\), and every pool prime is at least \(k^{1-\eta}\). There are fewer than \(\lceil3/\rho\rceil\) integers \(c\) with \(|S_c|\ge\rho k\). Otherwise the first two inclusion–exclusion terms for the union of that many sets give at least \(3k-O_\rho(k/\log k)>|\mathcal P|\). None of the \(S_c\) equals the whole pool, since \(|c|\le \exp(3k)=o(D_0)\) and \(\|\beta\|>0\) is fixed. Remove one pool prime outside each of the sets of size at least \(\rho k\), and one outside \(S_0\), then remove arbitrary further primes to leave exactly \(k\). Write \(T\) for the product of removed primes, \(D=D_0/T\). Here \(T=k^{O_\rho(1)}\); for each large set at least one removed prime is outside it.

Write \(\beta D=A+\gamma\) with \(A\) the nearest integer, \(|\gamma|\le1/2\). Since \(T\nmid A_0\), \(|\gamma|\ge1/(2T)\). For \(|a|\le \exp(k)\) we have
\[
 \omega(\gcd(D,A-a))<\rho k. \tag{4b}
\]
Indeed \(c=A_0-TA+Ta\) has \(|c|\le T(\exp(k)+1/2)+1/2<\exp(3k)\). All removed primes are in \(S_c\) because \(A_0-c=T(A-a)\). If \(A-a\) shared at least \(\rho k\) pool primes with \(D\), then \(S_c\) would be one of the sets for which a removed prime lies outside. This proves (4b).

For a mask, let \(e\) be the product of its present index primes and \(f=D/e\). Choose an index \(j=e t\) with \(1\le t\le C_I(k+\|\beta e\|^{-1})\) such that \([j]P\) is positive and \(t\) avoids every marked denominator prime and every absent index prime. To justify this uniform bound, the finite harmonic minorant on the progression \(e t\alpha\) gives positive proportion \(c_I>0\) among the first \(J\) integers as soon as \(J\ge C_I/\|\beta e\|\), since \(\|h e\alpha\|\ge\|\beta e\|/H_0\). The prohibited prime divisors remove at most \(J\sum 1/p+2k\) candidates, less than that proportion after fixing \(\eta\) small and \(C_I\) sufficiently large. None of the denominator primes divides \(e\). Thus \(j\) encodes the requested mask and again has only the two permitted depths at each tested prime.

Let \(u_f\) be the signed least absolute residue of \(A\) modulo \(f\), choosing either in a tie. Since \(\beta e=(A+\gamma)/f\), its distance to an integer is at least \((|u_f|-1/2)/f\) when \(u_f\ne0\), and equals \(|\gamma|/f\ge1/(2Tf)\) when \(u_f=0\). The chosen index therefore satisfies
\[
 j^2\ \ll_I\ k^2(D/f)^2+\frac{T^2D^2}{(1+|u_f|)^2}.
\]
For each \(|a|\le \exp(k)\), the number of divisors \(f\mid D\) with \(u_f=a\) is at most \(2^{\rho k}\) by (4b), since \(f\mid A-a\). For residues larger than \(\exp(k)\), their total reciprocal-square weight is at most \(2^k \exp(-2k)\). Summing over the masks, using \(\sum_{f\mid D}f^{-2}\le\zeta(2)\), gives
\[
 \log N_P(k)\ \ll_{d,P}\sum_{f\mid D}j_f^2+1
               \ \ll_{d,P}D^2\bigl(k^2+T^2 2^{\rho k}\bigr).
\]
Here clear the common denominators and reduce the baseline by one copy of each tested denominator prime, exactly as in the proof of the exact residual statement. For fixed \(\rho\), this yields \(\log\log N_P(k)\le 2\log(p_k^\#)+\rho k\log2+o_{d,P,\rho}(k)\). Inequality (1) gives the reverse bound \(2\log(p_k^\#)-O_{d,P}(1)\). Let \(\rho\) decrease to zero. The standard \(p_j^*\sim j\log j\) and Stirling's formula give the last form of (4a).

For the actual positive counts this says that all mixed finite differences on the corresponding Boolean family are positive. More explicitly, with \(w_J=\prod_{p\in J}p\), inclusion–exclusion gives the exact identity
\[
 \sum_{J\subseteq I}(-1)^{|I|-|J|}U(d(m_bw_J)^3)
   =\#\{\text{positive unordered }R:b(R)=w_I\}\ \ge1
 \qquad (I\subseteq S).
\]
Additional points from other rational directions can only increase the right side.

**Uniform rank-\(r\) upper bound.** For a coset \(T+\Gamma\) of a free subgroup of rank at most \(r\), subtract an all-present witness \(x_0\) from each witness missing just \(i\). The \(z_i=x_i-x_0\in\Gamma\) miss just \(i\) among the actual subgroup tests \(K_i=\phi^{-1}(E'_{e_i}(\mathbf Q_{p_i}))\), since \(x_0\) belongs to every \(K_i\). Each has \(H(z_i)\le4(\tfrac13\log n+C)\) by the triangle inequality for the height norm. Pick \(s\le r\) of them, indexed by \(I\), forming a rational basis of their span. Let \(B\) be their integer span and \(\Lambda=\Gamma\cap (B\otimes\mathbf Q)\). Every nonzero vector of \(\Lambda\) has height norm at least \(c^{1/2}\sqrt{\log(2d)}\). Lattice packing of balls of half this radius and Hadamard's determinant bound imply
\[
 [\Lambda:B]\ \ll_r\left(\frac{\log(2n)}{\log(2d)}\right)^{s/2}. \tag{5}
\]
Put \(J=\{1,\ldots,k\}\setminus I\) and \(K=\Lambda\cap\bigcap_{j\in J}K_j\). Then \(B\subset K\). Under the injection \(\Lambda/K\hookrightarrow\prod_{j\in J}\Lambda/(\Lambda\cap K_j)\), each \(z_j\), \(j\in J\), has a nonzero coordinate in position \(j\) and zero elsewhere. Their cyclic groups form a direct product of orders \(o_j\ge2\). Because a finite quotient of \(\mathbf Z^s\) has at most \(s\) dimensions of \(p\)-torsion, each prime divides at most \(s\) different \(o_j\). Assign each \(o_j\) any one prime factor. Their product is at least the product of the smallest \(k-s\) primes counted with allowed multiplicity \(s\), and is at most \([\Lambda:B]\). Using (5) and inverting \(k\log k\), for fixed \(r\),
\[
 v_{T+\Gamma}(n)\ \le\ (r/2+o_r(1))
           \frac{\log\log n}{\log\log\log n}, \tag{6}
\]
as \(n\to\infty\), uniformly also in the twist, subgroup, translate, and choices of tests. The family below uses free \(\Gamma\). Torsion can be incorporated by saturating modulo torsion and bounding its finite factor, or removed using the rational torsion classification of the Fermat twists. Nontrivial torsion occurs only at the cube-free cores \(d=1,2\), both of rank zero. [Everest, Ingram and Stevens, discussion after Theorem 1.1](https://arxiv.org/pdf/math/0703553#page=2)

### Gaps

The bound (6) concerns the number of simultaneous binary tests, not the total number of positive representations. A large set can have small shattering dimension. Section 2 settles sharpness for two-generator groups with varying twists. The same coefficient on a specified fixed rank-two twist, and sharpness for higher rank, are open within this argument.

## Can the rank-two upper bound be attained among actual positive cube representations?

### Takeaway

Yes, when the twist varies. There are positive integers \(n=dm^3\) tending to infinity and free subgroups \(\Gamma\subset F_d(\mathbf Q)\) on two generators for which the limsup normalized as in (4) is \(1\). Only ordinary primes, with exponent one in the tests, are needed.

### Cited Findings

- Linnik's least-prime theorem provides absolute \(C_0,L>0\) such that each invertible residue class mod \(q\) contains a prime at most \(C_0q^L\). [Xylouris, introduction](https://arxiv.org/abs/0906.2749)
- Mazur's rational torsion theorem implies that a rational elliptic curve has no rational point of prime order \(\ell\ge17\). [Mazur, *Modular curves and the Eisenstein ideal*](https://www.numdam.org/item/PMIHES_1977__47__33_0/)
- The uniform positive-arc height comparison and its absolute constants are proved in the project note used in Section 1. [Height comparison for positive rational cube pairs](../Which%20shorter%20points%20can%20cover%20a%20denominator.md)

### Inferences

**A rational chart with a usable inverse over inert primes.** Use \(\omega^2+\omega+1=0\). For \(t\in\mathbf Q(\omega)\), let \(z=\bar t,\ x=\omega(1-tz^2),\ y=\bar x=\omega^2(1-t^2z)\). Define rational coordinates
\[
 A=-\omega x-\omega^2y,\quad B=x+y,\quad
 C=-\omega tx-\omega^2zy,\quad D=tx+zy. \tag{7}
\]
They satisfy \(A^3+B^3=C^3+D^3\). Indeed
\[
 (-\omega x-\omega^2y)^3+(x+y)^3
  =3xy\{(1-\omega)x+(1-\omega^2)y\}.
\]
Subtract the corresponding expression at \((tx,zy)\). The remaining linear factor is
\((1-\omega)x(1-t^2z)+(1-\omega^2)y(1-tz^2)=0\), because \((1-\omega)\omega+(1-\omega^2)\omega^2=0\).

At a prime \(p\equiv2\bmod3,\ p\ge5\), conjugation in \(\mathbf F_{p^2}\) is Frobenius. Given two distinct ordered affine rows \((a,b),(c,d')\in F_2(\mathbf F_p)\), their common sum is \(2\). The unique parameter in this chart is
\[
 t_p=\frac{c+\omega^2 d'}{a+\omega^2 b},\qquad z_p=t_p^p. \tag{8}
\]
The denominator is nonzero since \(1,\omega^2\) are linearly independent and \(a,b\) cannot both vanish. To see (8) gives (7) projectively, solve the invertible linear map \((x,y)\mapsto(-\omega x-\omega^2y,x+y)\) on \((a,b)\). Both coordinates are nonzero and conjugate. Applying the inverse to \((c,d')\) gives \((t_px,z_py)\). Thus \((x,y)\) satisfies the same linear equation displayed after (7). Its coefficients could both vanish only if \(t_p^2z_p=t_pz_p^2=1\), which forces \(t_p=z_p\) and \(t_p^3=1\). In \(\mathbf F_p\) this means \(t_p=1\), contradicting distinct rows. The solution line consequently is spanned by the pair in (7). The resulting common projective scale lies in \(\mathbf F_p^\times\) because the coordinates of both 4-tuples are in \(\mathbf F_p\). As an exact check of the inverse, at \(p=5,11,17,23,29,41,59\) the respective \(20,110,272,506,812,1640,3422\) distinct ordered pairs of affine rows were enumerated. Every reconstruction was nonzero and proportional by all six cross-products.

**Two independent local tests per index prime.** Let \(\ell_1,\ldots,\ell_h\) be the first \(h\) primes starting at \(17\), and \(D_h=\prod_{j\le h}\ell_j\). Choose an auxiliary prime \(b_0\in(2\ell_h,4\ell_h)\). For each \(j=1,\ldots,h\) and \(i=1,2\), choose the least prime in the invertible CRT class
\[
 p_{ji}\equiv-1\pmod{3\ell_j},\qquad
 p_{ji}\equiv 2j-2+i\pmod{b_0}. \tag{9}
\]
The \(2h\) residues in the second condition are distinct, nonzero, and less than \(b_0\). All the \(p_{ji}\) are distinct and inert in \(\mathbf Q(\omega)\). Linnik's bound yields \(p_{ji}\le C_0(3\ell_jb_0)^L\). Hence
\[
 M_*=\prod_{j,i}p_{ji},\qquad
 \log M_*=O(h\log(2h)),\qquad \log D_h=(1+o(1))h\log h. \tag{10}
\]
The constants here are absolute.

The smooth reduction \(F_2/\mathbf F_{p_{ji}}\) has \(p_{ji}\) affine points because the cube map is bijective, and only \(O\) at infinity. Its group order \(p_{ji}+1\) is divisible by \(3\ell_j\). It has finite affine elements of orders exactly \(\ell_j\) and \(3\) by Cauchy's theorem. At \(p_{j1}\), prescribe as first row a point of order \(\ell_j\), and as second row a nonzero point of order \(3\). At \(p_{j2}\), prescribe the reverse order. For completely deterministic residues in (8), either required point may be the lexicographically first affine pair of that exact order in the standard representatives \(0,\ldots,p-1\).

**Simultaneous positive real approximation.** Write \(\vartheta=\omega-\omega^2=1+2\omega\) and \(\delta=D_h^{-2}\). At the real place require
\[
 t=1+\delta\vartheta+O(\delta^2). \tag{11}
\]
To satisfy (8) and (11) together take \(N=1+M_*\lceil\delta^{-2}\rceil\). Write \(t=(a_0+a_1\omega)/N\). At each \(p_{ji}\) prescribe \(a_0,a_1\) as the two coefficients of \(Nt_{p_{ji}}\). In their CRT classes mod \(M_*\), take the nearest respective integers to \(N(1+\delta)\) and \(2N\delta\). The coefficient errors in \(t\) are at most \(M_*/(2N)\le\delta^2/2\). None of the test primes divide \(N\), and \(\log N=O(h\log(2h))\).

From (11), \(z=1-\delta\vartheta+O(\delta^2)\), \(x=\delta\omega\vartheta+O(\delta^2)\) and \(y=-\delta\omega^2\vartheta+O(\delta^2)\). Each of \(A,B,C,D\) in (7) is \(-3\delta+O(\delta^2)\). For sufficiently large \(h\), change their common sign, multiply by \(N^4\), and divide the common integer content to obtain four positive integers \(A_0,B_0,C_0,D_0\). The integrality after multiplying by \(N^4\) follows because the four rational, conjugation-invariant coefficients belong to \(\mathbf Z[\omega,1/N]\) with degree at most four in \(t,z\). Their sizes are \(O(N^4)\). At each \(p_{ji}\) the recovered tuple is nonzero, so content removal preserves its projective class.

Write \(n_0=A_0^3+B_0^3=C_0^3+D_0^3=d\,m_0^3\) with \(d\) positive cube-free. Thus \(\log(2n_0)=O(h\log(2h))\) uniformly. Put
\[
 P_1=(A_0/m_0,B_0/m_0),\qquad P_2=(C_0/m_0,D_0/m_0)
           \quad\text{on }F_d.
\]
At every test prime \(p\), the common sum is \(2\lambda^3\pmod p\) for a nonzero \(\lambda\), so \(p\nmid d m_0\). The scaling by \(\lambda/m_0\bmod p\) identifies \(F_2\) with \(F_d\) there, fixes \(O\), and identifies the target orders with the reductions of \(P_1,P_2\). The two points are independent modulo rational torsion. In fact if coprime \(a,b\) had \(aP_1+bP_2\) torsion of order \(t_0\), then \(t_0\) is prime to \(\ell_j\) by Mazur. Reducing \(3t_0(aP_1+bP_2)=O\) successively at \(p_{j1},p_{j2}\) would give \(\ell_j\mid a,b\), a contradiction.

Over the reals, scaling \(F_d\to F_1\) by \(d^{-1/3}\) makes the normalized coordinates of \(P_1,P_2\) equal to \((A_0/n_0^{1/3},B_0/n_0^{1/3})\) and its counterpart. Each tends to \((2^{-1/3},2^{-1/3})\) with error \(O(\delta)\), as all four initial entries in (7) equal \(-3\delta+O(\delta^2)\). Negation interchanges coordinates and the fixed real circle has a unique nonidentity element of order two, the diagonal point. In a fixed smooth circle coordinate its angle is \(1/2\), and both \(\alpha_i=\angle(P_i)\) satisfy \(\alpha_i=1/2+O(\delta)\) with an absolute constant. Under this scaling all these groups use the same positive arc containing a fixed open interval about \(1/2\).

**Realize all masks and clear.** For arbitrary prescribed membership of \(2h\) tests, use CRT to take \(1\le a,b\le6D_h\) with
\[
 a\equiv 3\pmod 6,\qquad b\equiv 0\pmod6.
\]
Set \(a\equiv0\bmod\ell_j\) when \(p_{j1}\) is present and \(a\equiv1\bmod\ell_j\) otherwise. Use the same prescription for \(b\) and \(p_{j2}\). The angle of \(R=aP_1+bP_2\) is \(1/2+O(D_h\delta)\), so all masks give positive affine points for large \(h\). Each test prime is good and inert. Therefore \(p\mid W(R)\) if and only if the reduction is the unique rational point at infinity \(O\). This also follows directly by reducing the primitive integral triple \([a':b':W]\) of \(R\). Because \(3\mid a,b\), the order-three component of each prescribed local pair is killed. Consequently the two exact tests are
\[
 p_{j1}\mid W(R)\iff\ell_j\mid a,\qquad
 p_{j2}\mid W(R)\iff\ell_j\mid b. \tag{12}
\]

Finally \(W(P_i)\mid m_0\), and the absolute height comparison in Section 1 gives \(H(P_i)\le \tfrac13\log n_0+C\). By the canonical-height triangle inequality,
\[
 H(R)\ \le\bigl(a\sqrt{H(P_1)}+b\sqrt{H(P_2)}\bigr)^2
                \ \ll\ D_h^2 h\log(2h).
\]
Every constant here is uniform in the varying twists. Let \(m\) be the lcm of all \(2^{2h}\) values \(W(R)\), and \(n=dm^3\). Then
\[
 \log(2n)\ \ll\ 2^{2h}D_h^2 h\log(2h),\qquad
 \log\log n\ \le\ (2+o(1))h\log h. \tag{13}
\]
The integers tend to infinity, as they realize \(2^{2h}\) different masks. With \(k=2h\), (13) gives lower coefficient \(1\). Uniform rank-two upper bound (6) gives the matching upper coefficient.

**Exact residual version in rank two.** Here too one may require that every squarefree product of the \(2h\) test primes occurs *as an entire residual denominator at one common baseline*. The same upper coefficient \(1\) applies since a residual prime is a threshold test at the top. To achieve the lower bound make two changes to the construction. Choose \(b_0\) prime in \((12D_h,24D_h)\) and in (9) use the residues \(b_0-(2j-2+i)\) modulo \(b_0\). Thus every test prime is greater than \(6D_h\). Linnik gives \(\log p_{ji}=O(\log D_h)\), so now \(\log M_*=O(h^2\log(2h))\).

Work on the smooth integral cubic \(F_2\) modulo \(p^2\) at each marked prime. The kernel of reduction from its points mod \(p^2\) to its points mod \(p\) is cyclic of order \(p\), by smoothness and the formal parameter at \(O\). Lift the order-three row to the unique point killed by \(3\) modulo \(p^2\). Lift the order-\(\ell_j\) row to any point whose \(\ell_j\)-multiple is nonzero in this kernel. These lifts exist, since multiplication by each of \(3,\ell_j\) is invertible on the kernel. Both rows stay affine with common sum \(2\pmod{p^2}\). The inverse chart (8) lifts over \((\mathbf Z/p^2)[\omega]\): the denominator and one coefficient of the linear equation used in the inverse proof are units, since they are units mod \(p\). Use the algebraic involution \(\omega\mapsto\omega^2\) for \(z\). Thus CRT for the parameters modulo \(M_*^2\) gives the prescribed projective pairs mod \(p^2\). Replace \(M_*\) by \(M_*^2\) in the archimedean approximation. The resulting \(\log n_0\) and \(H(P_i)\) are \(O(h^2\log(2h))\). Common content and \(m_0\) are units at all marked primes, so the resulting scaling identifies the two smooth groups mod \(p^2\) and preserves their formal kernels.

At \(p_{j1}\), the term \(bP_2\) is zero mod \(p^2\). When \(\ell_j\mid a\), the nonzero kernel element \([\ell_j]P_1\) is multiplied by the nonzero residue \(a/\ell_j\bmod p_{j1}\), since \(0<a\le6D_h<p_{j1}\). Thus \(aP_1+bP_2\) reduces to \(O\bmod p\) and to a nonzero point of the formal kernel mod \(p^2\). Consequently \(v_{p_{j1}}W(R)=1\): \(W/A\) is an integral uniformizer at \(O=[1:-1:0]\). When \(\ell_j\nmid a\), the valuation is zero. The same proof with \(b\) works at \(p_{j2}\). Let \(m\) be the lcm of all denominators and \(m_b=m/\prod_{ji}p_{ji}\). Every one of the \(2^{2h}\) squarefree products occurs as \(W(R)/\gcd(W(R),m_b)\). Replacing \(h\log(2h)\) by \(h^2\log(2h)\) in (13) leaves the limiting coefficient unchanged. The finite-difference identity of Section 1 now holds for a varying rank-two subgroup at coefficient \(1\).

In fact let \(N_2(k)\) be the least top integer for which some two-generator rational subgroup, on any cube-free twist, realizes every exact residual product on \(k\) primes. Taking \(h=\lceil k/2\rceil\) in (13) gives \(\log\log N_2(k)\le k\log k+k\log\log k+O(k)\), since \(\log D_h=h\log h+h\log\log h+O(h)\). When \(k\) is odd keep masks omitting one test. Conversely (5) and the lower bound for the order of \(\Lambda/K\) give the corresponding lower bound: each prime can appear at most twice among the private factors, and \(2\sum_{j\le(k-2)/2}\log p_j^*=k\log k+k\log\log k+O(k)\). Therefore for every \(k\to\infty\),
\[
 \log\log N_2(k)=k\log k+k\log\log k+O(k),
\]
with an absolute error constant in the \(O(k)\). This also holds for ordinary shattering over the same family. No rank bound on \(F_d(\mathbf Q)\) is needed; the witnesses lie in a subgroup generated by two independent points.

For even \(k=2h\) a further elementary saving gives
\[
 2\log(p_h^\#)-O(\log h)\le\log\log N_2(2h)
       \le2\log(p_h^\#)+h\log2+O(\log h).
\]
For the upper bound choose the coefficients directly as \(a=3e_1,\ b=6e_2\), with each \(e_i\mid D_h\) the product of the present index primes in its column. These obey all parity, positivity, depth and missing-index conditions above. Summing \(a^2+b^2\) over the \(2^{2h}\) masks costs \(O(2^h D_h^2)\), since \(\sum_{e\mid D_h}e^2\le\zeta(2)D_h^2\). The \(O(h^2\log h)\) initial heights cost only \(O(\log h)\) after taking the second logarithm. The shift from the first \(h\) primes to the first \(h\) starting at \(17\) also costs \(O(\log h)\). The lower bound is (5) with each private prime used at most twice.

### Gaps

The varying twist is essential to the proof of this lower bound. Its cubic surface parametrizes precisely two common cube representations. Prescribing three or more rational directions independently would require a different construction or a fixed-twist local-independence theorem with a sufficiently strong bound for the test primes.

## What do generalized gcd bounds and the density of preserving multipliers control?

### Takeaway

The old fixed-twist lower estimate for the density of multipliers preserving the count has matching examples in every positive rank. Independently, the project's uniform surface gcd conjecture gives an explicit, order-sharp \(O(1/\theta)\) bound on the number of positive marks with \(W\mid m,\ W\ge m^\theta\), once \(\log m\) is sufficiently large relative to \(\log(2d)\) in terms of \(\theta\).

### Cited Findings

- Ordinary Vojta for the blowup of a fixed abelian surface at the origin implies a generalized gcd inequality with arbitrary relative error outside a finite union of translates. Its constant depends on the surface and the error. [Silverman, Proposition 9](https://arxiv.org/pdf/math/0407415#page=17)
- For this isotrivial family the project's reduction gives the following specific inequality under bounded-degree Vojta on fixed surfaces and their exceptional curves, or ordinary rational-point Vojta on fixed varieties up to dimension three over fixed number fields. For every \(\epsilon>0\), every cube-free \(d\), and any independent rational \(P,Q\in F_d\),
  \(\log\gcd(W(P),W(Q))\le\epsilon(H(P)+H(Q))+C_\epsilon\log(2d)\). The project also proves unconditionally that for each positive \(P=[j]G\), relative to a generator of the saturated rational line, the split primes first appearing at \(j\), with their full powers in \(W(P)\), carry total logarithm at least \(H(P)/12\) when \(H(P)>C\log(2d)\). The primitive *weight* estimate is stronger than existence of one primitive prime. [Project proof of both inputs](../Which%20shorter%20points%20can%20cover%20a%20denominator.md)
- For fixed cube-free \(d\), set \(\delta_d(m)=\operatorname{dens}\{t\ge1:U(d(mt)^3)=U(dm^3)\}\), where \(U\) counts unordered positive representations. The prior project proves that this natural density exists and \(\delta_d(m)\gg_d 1/\log(2+\log(2m))\). Its version with ordered nonnegative summands gives the same stability event, since the axis and diagonal contributions are constant under this scaling. [Prior density theorem and conventions](../mixed-multiplier-density.md)

### Inferences

**Counting relatively large denominators under the gcd inequality.** Let \(0<\theta\le1,\ L=\log m\). Under the cited uniform gcd inequality, whenever \(L\ge C_\theta\log(2d)\), one has
\[
 \#\{R\ {\rm positive,\ unordered}: W(R)\mid m,\ \log W(R)\ge\theta L\}
             \ \le\ C/\theta, \tag{14}
\]
with absolute \(C\). For each of the \(M\) marks retain all levels \(p^u,\ 1\le u\le v_pW(R)\), at the cited primes first appearing on its saturated line. Give level \(p^u\) weight \(\log p\). The weight of each retained set \(A_R\) is at least \(c\theta L\) by the positive height comparison and a large enough \(C_\theta\). Two different unordered points on the same line have distinct absolute indices, so their retained sets are disjoint. Two marks on different lines have overlap of weight at most their log gcd. For any fixed absolute \(\delta>0\) this is at most \(\delta\theta^2 L\), by first choosing \(\epsilon\ll\delta\theta^2\), then taking \(C_\theta\) sufficiently large to absorb \(C_\epsilon\log(2d)\). Here \(H(R)\le2L\) for every mark.

The universe of prime-power levels of \(m\) has weight \(L\). Set \(T=\sum_R w(A_R)\ge cM\theta L\). Weighted Cauchy–Schwarz applied to the occupancies \(\nu_f=\#\{R:f\in A_R\}\) gives
\[
 T^2\le L\sum_f w_f\nu_f^2\le L(T+\delta M^2\theta^2L).
\]
Take \(\delta<c^2/2\); then \(T\le2L\), proving (14). Its dependence on \(\theta\) has the right order: on any fixed rank-two subgroup generated by independent \(P,Q\), take the \(M\) points \(t(P+jQ)\), \(M\le j<2M\). Arbitrarily large positive integers \(t\) put \(tP\) near the real circle midpoint and \(tQ\) within \(O(1/M)\) of zero, by Kronecker approximation since \(1,\angle P,\angle Q\) are independent over \(\mathbf Q\). Choose the implicit constants to put every mark in the positive arc. The heights, hence log denominators, are all \(\asymp_{d,P,Q}t^2M^2\) for large \(M,t\). Clearing with their lcm therefore gives \(W(R)\ge m^{c_{d,P,Q}/M}\) at all \(M\) different marks. This lower construction uses no conjecture and one can make \(L\) exceed any fixed value depending on \(M,d\).

**Sharpness of the fixed-twist stability bound.** Fix a rational nontorsion \(P\in F_d(\mathbf Q)\), e.g. \(d=9,\ P=(1,2)\). Let \(p\) range over all good primes \(5\le p\le K\) for \(E'_d\). Put \(h_p=\operatorname{ord}(\phi P\bmod p)\le 4K\) by Hasse. If \(h_p\nmid j\), \(v_p W(jP)=0\). Otherwise
\[
 v_pW(jP)=c_p+v_p(j/h_p),\qquad c_p=v_pW(h_pP)\ge1
\]
by the isometric formal logarithm. Put \(b=\max_p v_2(h_p)\) and
\[
 k_p=h_p\,2^{b-v_2(h_p)}p^{\,\lceil\log_p(4K)\rceil+1}.
\]
Then \(k_p\ll K^5\), \(v_2(k_p)=b\), and \(v_p(k_p)>v_p(k_q)\) for all other marked \(q\). Indeed \(p\ge5\) and \(v_p(k_q)=v_p(h_q)\le\log_p(4K)\). Take a convergent denominator \(Q\to\infty\) of the irrational real angle \(\alpha\) of \(P\); here the letter \(Q\) denotes an integer. Set \(K=\lfloor Q^{1/7}\rfloor\). If \(a/Q\) is the convergent, the residues \(ta/Q,\ 1\le t\le Q\), form a uniform grid and \(|t(\alpha-a/Q)|<1/Q\). Hence choose one \(t\le Q\) with
\(\|t\alpha-1/(2\cdot2^b)\|\le2/Q\). All \(tk_p\alpha\) are within \(O(K^5/Q)\) of \(1/2\), so all \([tk_p]P\) are positive for large \(Q\).

Let \(q_p=W([tk_p]P)\) and \(m=\operatorname{lcm}_p(q_p/p)\). At each marked prime \(p\), the \(p\)-adic depth of \(q_p\) is strictly larger than that of every \(q_s,\ s\ne p\). Indeed the latter either vanishes or shares the same offset \(c_p+v_p(t)-v_p(h_p)\) in the displayed valuation formula. Thus
\[
 q_p/\gcd(q_p,m)=p. \tag{15}
\]
Every multiple of \(p\) introduces this new positive unordered representation. Mertens' product theorem now gives \(\delta_d(m)\le\prod_p(1-1/p)\ll_d 1/\log K\), since only fixed bad primes were omitted. Also \(\log(dm^3)\ll_{d,P} \sum_p(tk_p)^2\ll_{d,P} K^{25}\) by the height comparison, \(Q<(K+1)^7\), and the number of primes being at most \(K\). The baseline \(m\to\infty\): choose marked primes \(p\to\infty\), for which positive \(W([tk_p]P)/p\) tends to infinity by the quadratic height formula. Thus along this sequence
\[
 \delta_d(m)\ \asymp_d\frac{1}{\log(2+\log(2m))}. \tag{16}
\]
The lower inequality is precisely the old result. A fixed \(P\) may be chosen for each fixed \(d\). As a numerical check, on \(F_9\) the sixth multiple of \((1,2)\) has positive numerator pair \((676702467503,415280564497)\) and denominator \(348671682660\). Its eighth multiple has positive numerator pair \((487267171714352336560,1243617733990094836481)\) and denominator \(609623835676137297449\). Taking \(m=164137890791383884409828382652\), the residuals are respectively \(5\) and \(37\).

**Arbitrary prescribed residuals.** Any finite list \(r_i>1\), including repetitions and even residuals, occurs as \(W(R_i)/\gcd(W(R_i),m)=r_i\) for distinct positive marks in a single fixed cyclic group, after a suitable common choice of \(m\). Let \(S\) be their joint prime support. Choose one integer \(L\) placing \(\phi([L]P)\) in the local depth-two group at all \(p\in S\), and put \(c_p=v_pW([L]P)\). The formal logarithm is isometric there, including at 2. Choose pairwise distinct indices \(k_i=L r_i u_i\) with \(u_i\equiv1\bmod\prod_{p\in S}p\) and \([k_i]P\) positive. Each progression is dense on the real circle, so choices can be made successively and with arbitrarily large gaps. Then \(v_p W([k_i]P)=c_p+v_p(r_i)\) for every \(p\in S\). Taking \(m=\operatorname{lcm}_i(W([k_i]P)/r_i)\) proves the claim at all primes. There may be further new representations at any of these residuals.

### Gaps

Bound (14) leaves simultaneous growth in the small-denominator range \(\log W(R)/\log m\to0\). In particular \(W=1\) is invisible to every denominator-level test. Ordinary Vojta on each individual fixed surface does not give the uniform \(C_\epsilon\log(2d)\) needed in (14) across twists. Neither the surface input nor the unconditional shattering and stability estimates here prove the unrestricted polylogarithmic bound in Erdős 829.
