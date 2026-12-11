# Prime factors that switch between two primitive cube representations

## Which two representations can give a prescribed change of prime factors?

### Takeaway

Orient every positive coprime pair \(P=(a,b)\) by \(a\le b\). Across **all** such pairs, the fractional Eisenstein ideals \((-\omega(a+\omega b)/(a+b))\) form a multiplicative Sidon set. For two pairs representing the same integer, their differing prime allocations reconstruct both pairs and the integer itself. There is an explicit converse, including an exact positivity test.

### Cited findings

The three local allocations come from the factorization of \(a^3+b^3\) in \(\mathbb Z[\omega]\), with \(\omega=(-1+\sqrt{-3})/2\). The earlier product-ideal estimate allows independently chosen orientations. The angular restriction below uses the same orientation for every unordered pair. [Local valuations and product ideals](Eisenstein%20product%20ideals%20and%20common%20determinant%20factors.md) · [Marmon, *Hexagonal lattice points on circles*, §1.3](https://people.kth.se/~kurlberg/eprints/marmon.pdf)

### Inferences

Write \(s_P=a+b,\ w_P=a+\omega b,\ B_P=-\omega w_P/s_P\). Then

\[
 B_P=\tfrac12(1+i\sqrt3(b-a)/s_P),\qquad
 0\le\theta_P=\arg B_P<\pi/3,\qquad |B_P|=1/(2\cos\theta_P).
\]

Distinct primitive pairs have different angles. For an ordered pair of distinct points the ideal \((r)=(B_Q/B_P)\) determines \(|r|\), hence the sign of \(\theta_Q-\theta_P\). This difference lies in an open interval of length \(\pi/3\) of the indicated sign. The six generators differing by units have angular spacing \(\pi/3\), so there is just one possible \(r\). Since \(B_P+\bar B_P=rB_P+\bar r\bar B_P=1\), it follows that

\[
 B_P=(1-\bar r)/(r-\bar r),\qquad B_Q=rB_P.
\]

The two slopes then recover the primitive integral pairs. This proves uniqueness for every nonidentity quotient of ideals, hence for every unordered two-factor product, including a repeated factor.

Now suppose \(a^3+b^3=c^3+d^3=N\), with \(Q=(c,d)\) coherently oriented. Order the two distinct representations by \(s_P>s_Q\). Write \(s_P/s_Q=u/v\) in lowest terms. Let \(T\) be the product of full prime powers at which both representations use the quadratic factor and their chosen Eisenstein primes are conjugate. Define

\[
                         D=uvT .
\]

The three integers \(u,v,T\) are pairwise coprime, and every prime dividing them is \(1\bmod 3\). At an inert prime both points use the sum factor. At three, if it divides \(N\), both sums have valuation \(v_3(N)-1\) and both \(w\)'s have valuation one at the ramified prime. Thus \(D\) consists of exactly the full split prime powers at which the ternary allocations differ. At such a prime the directed difference of the valuation pairs of \(B_P,B_Q\) admits six possibilities. It follows from quotient uniqueness that **at most \(6^{\omega(D)}\) witness pairs over all integers** have the given \(D\).

Here is the converse. Choose primitive Eisenstein integers \(x,y,z\) of norms \(u,v,T\) with the stated coprimality and split support. Primitivity means that the two integral coordinates are relatively prime. Put

\[
 \alpha=xz,\quad \beta=y\bar z,\quad E=v\beta-u\alpha,\quad
 t_0=-\omega^2\sqrt{-3}\,\bar E,\quad G=\operatorname{cont}(t_0).
 \tag{1}
\]

Here \(\operatorname{cont}(a+b\omega)=\gcd(|a|,|b|)\). The ideals \((\alpha),(\beta)\) are coprime, with norms \(uT,vT\). The two primitive Eisenstein coordinates of the completed pairs are

\[
             w_P=t\beta,\quad w_Q=t\alpha,\qquad t=\pm t_0/G .
\]

Indeed \(s(w)=\operatorname{Tr}(-\omega w)\), so the condition \(v s(t\beta)=u s(t\alpha)\) cuts out the rational line \(\operatorname{Tr}(-\omega tE)=0\). Equation (1) generates it. At \(p\mid u\) the term \(v\beta\) is a unit at both places and \(u\alpha\) vanishes at both. At \(p\mid v\) the roles reverse. At \(p\mid T\), precisely one of the two terms vanishes at each place. Thus \(E\) is a unit above every \(p\mid D\), so \(t\) is also a unit there. At \(p\nmid D\) the two factors \(\alpha,\beta\) are units, and \(t\) is primitive. This proves primitivity at every prime. The equalities \(v s_P=u s_Q\) and \(\operatorname{Nm}\alpha/\operatorname{Nm}\beta=u/v\) prove equality of the cube sums. Conversely reducing \(w_Q/w_P\) in the Eisenstein integers gives \(\alpha/\beta\) above. At a prime dividing \(u\) or \(v\) the surviving ideal lies over just that number. At an opposite active prime the numerator and denominator acquire conjugate prime powers. Factoring these three disjoint parts gives \(x,y,z\), up to units.

Define \(\rho=(u/v)^{3/2}\). Positive sorted points occur exactly when \(1<\rho<2\) and a unit choice gives

\[
 \delta=\arg(\alpha/\beta)\ \in\
 I(\rho)=\big(\pi/3-\arccos(\rho/2),\ \arccos(1/\rho)\big).
 \tag{2}
\]

Indeed \(\cos\theta_Q=\cos\theta_P/\rho\), so \(\delta=\theta_Q-\theta_P\) decreases strictly from \(\arccos(1/\rho)\) to \(\pi/3-\arccos(\rho/2)\) as \(0<\theta_P<\arccos(\rho/2)\). The two trace-one factors then yield positive sorted coordinates on choosing the common sign of \(t\). The equal-coordinate endpoint can only represent \(2\), which has no second primitive pair.

For \(\Delta=|ad-bc|\), evaluation of (1) gives the exact identities

\[
 G\mid 3(u^3-v^3),\qquad 3D\Delta=GN,\qquad
 \frac{G^3 N}{D^3}
 =6\sqrt3\sin\delta\big(\rho+\rho^{-1}-2\cos\delta\big).
 \tag{3}
\]

For the divisibility, \(G\) is coprime to \(D\) and \(G/\gcd(G,3)\) divides \(E\) in the ring, by multiplying \(t_0\) by \(\sqrt{-3}\). Taking norms of \(v\beta\equiv u\alpha\) gives \(v^3T\equiv u^3T\) modulo the same integer. To check the equalities, let \(J=|\det(\beta,\alpha)|=2\sqrt{uv}\,T\sin\delta/\sqrt3\), using coefficient coordinates in \(1,\omega\). Then \(\Delta=\operatorname{Nm}(t)J,\ s_P=3uJ/G\), and \(\operatorname{Nm}(t)=3T(u^3+v^3-2(uv)^{3/2}\cos\delta)/G^2\). Substitute into \(N=s_P vT\operatorname{Nm}(t)\).

**Pointwise consequence.** At fixed \(N,u,v,T\) there are at most \(\tau(3(u^3-v^3))\) unordered witness pairs, even if \(T\) has arbitrarily many prime factors. For each possible \(G\), the last member of (3) is strictly increasing in \(\delta\in I(\rho)\). The resulting \(\delta\) and \(\rho\) specify \(r\), hence the two pairs. For example the ordered-by-sum representations \((9,10),(1,12)\) of \(1729\) give \(u=19,\ v=13,\ T=1,\ \Delta=98,\ G=42\).

### Gaps

Different values of \(u,v,T\) can occur at the same \(N\). The inverse bounds the multiplicity of each such datum and leaves their total pointwise number open.

## How often can a determinant share a nearly maximal divisor with the input?

### Takeaway

The number of distinct witness pairs over all inputs with \(D\le Y\) is \(\asymp Y\log Y\). More precisely, for every fixed \(0<\eta<2^{-1/3}\),

\[
 \sum_{N\le X}\#\{\{P,Q\}:\ \gcd(N,\Delta)\ge\eta N^{2/3}\}
                   \asymp_\eta X^{1/3}\log X.                         \tag{4}
\]

The lower bound already holds with **square-free** \(N\) prime to three and \(\Delta\mid N\). For example, \(24767171=50^3+291^3=123^3+284^3\) has \(\Delta=21593=11\cdot13\cdot151\), \(D=31\cdot37\) and \(N=\Delta D\). At \(\eta\ge2^{-1/3}\) the count vanishes. Each term counts pairs of distinct positive primitive representations, with both endpoints sorted. An integer with several qualifying pairs contributes their number.

### Cited findings

The congruence interpretation of \(\gcd(N,\Delta)\) is the comparison of the two projective cubic roots. Fixed rational ratios \(u/v\) of the divisor sums have a separate square-free input count via ternary conics and binary sextics. Formula (4) sums over changing ratios and imposes an additional large common determinant divisor. [Projective root comparison](Separation%20of%20the%20coordinate%20sums.md) · [Fixed-ratio square-free asymptotic](Occupied%20quadratic%20characters%20on%20square-free%20cube%20sums.md)

### Inferences

At \(p\ne3\) dividing \(N\), distinct branches differ already modulo \(p\), while equal branches agree modulo \(p^{v_p(N)}\). Thus \(\gcd(N,\Delta)\le N/D\). For positive sorted pairs \(\Delta<N^{2/3}/2^{1/3}\), since the smaller coordinate is at most \((N/2)^{1/3}\) and the larger is less than \(N^{1/3}\). To prove the upper bound, it suffices to count \(D\le Y=\eta^{-1}X^{1/3}\). The number of primitive Eisenstein integers of given norm, summed over norms up to \(V\), is \(O(V)\) for \(V\ge1\), by the area bound on a lattice disk. In (1) the possible \(u\) and \(v\) are within a factor \(4^{1/3}\) of each other. On each dyadic range \(u,v\asymp U\), there are \(O(U^2)\) choices for \(x,y\) and \(O(Y/U^2)\) choices for \(z\), including a bounded number of units. There are \(O(\log(2Y))\) ranges. This proves both upper bounds.

For the lower bounds choose \(Y^{1/20}\le U\le Y^{1/12}\) in dyadic steps and \(W=Y/U^2\). Take \(x,y,z\) in fixed open annular sectors dilated by \(\sqrt U,\sqrt U,\sqrt W\). Choose their radial intervals so that \(u/v\) is near a fixed ratio strictly below \(4^{1/3}\), \(v\) is in \([U,1.1U]\) and \(cY\le uvT\le Y\) for some \(c>0\). Choose the angular intervals so \(\arg x-\arg y+2\arg z\) belongs to a compact subinterval of (2). We will impose \(G=3\). As \(\rho\to2\), the endpoints of (2) both tend to \(\pi/3\), and the right side of (3), divided by \(27\), tends to \(1/2\). Consequently the sectors can ensure \(N^{1/3}/D>\eta\), for any specified \(\eta<2^{-1/3}\), and \(N\asymp_\eta Y^3\).

We show that \(\gg_\eta Y\) triples per range have these properties, coprime norms, primitive coordinates, \(3\nmid uvT\) and \(G=3\). At \(3\) impose \(x=z=1,\ y=\omega\bmod 9\). Then \(E\equiv\omega-1\bmod 9\) has valuation one at \(\sqrt{-3}\), and \(v_3(G)=1\). At any \(p\ne3\) the relevant bad conditions are a coordinate pair divisible by \(p\), two norms divisible by \(p\), or \(p\mid\operatorname{cont}(E)\) with all three norms units. If just one primitive norm is divisible by \(p\), \(E\) is a unit there as in (1).

The bad density is \(O(p^{-2})\). The first condition costs \(O(p^{-2})\) directly. A split norm vanishes on two residue lines, while vanishing of an inert norm requires both coordinates zero, giving the second estimate. In the last condition \(p\mid u^3-v^3\). For each unit \(x\bmod p\), there are at most three possible norms for \(y\), each with at most \(p+1\) elements. This last assertion follows from the norm on \(\mathbb F_{p^2}^\times\) or on \(\mathbb F_p^\times\times\mathbb F_p^\times\). The condition \(v y\bar z-u x z=0\) then cuts out at most a line of \(z\)'s. With both coefficients units conjugation is not scalar multiplication, since \(p\ne3\). These constraints cost \(O(p^{-2})\) together. All local densities of good classes are positive. The choice \(x=z=1,y=-1\) works at odd \(p\ne3\), and \(x=z=1,y=\omega\) works at two.

For a fixed cutoff \(P_0\), counting lattice residue classes in the three growing sectors and applying the Chinese remainder theorem gives the corresponding product of good densities times their volume, plus \(o_{P_0}(Y)\). The products are bounded below independently of \(P_0\). Here are uniform bounds for omitted primes.

* A nonzero element of norm \(O(V)\) divisible by the rational prime \(p\) has \(O(V/p^2)\) possibilities whenever any exist. An element divisible by one of the two primes above a split \(p\) similarly has \(O(V/p)\) possibilities. Divide by the corresponding lattice element and count a disk. Thus the first two kinds of bad events above \(P_0\) lose \(O(Y\sum_{p>P_0}p^{-2})\).
* For \(P_0<p\le U^{1/4}\) all three sector diameters exceed \(p\) by a growing factor. Each residue class has \(O(V/p^2)\) representatives for its sector of norm \(O(V)\). The preceding count of bad residue classes gives \(O(Y\sum_{p>P_0}p^{-2})\) again.
* For \(p>U^{1/4}\) in the last condition, fix \(x,y\). Such \(p\) divides the nonzero \(u^3-v^3=O(U^3)\), and \(p\ll U^3\ll\sqrt W\). The line restriction on \(z\) therefore costs \(O(W/p)\). The sum of \(1/p\) over these prime divisors is \(O(U^{-1/4}\log(2U))=o(1)\). Summing over \(x,y\) loses \(o(Y)\).

Fix \(P_0\) large enough to leave a positive proportion. Each successful triple has \(G=3\). Its \(t=t_0/3\) is a unit at \(\sqrt{-3}\), as are \(\alpha,\beta\), so the primitive cube sum is prime to three. By (3), \(\Delta=N/D\) divides \(N\) and exceeds \(\eta N^{2/3}\). Each witness recovers \(u,v,T\) and the three factor ideals, so at most \(6^3\) of these triples count the same witness. The disjoint \(v\)-intervals for \(\asymp\log Y\) choices of \(U\) yield \(\gg_\eta Y\log Y\) witnesses. Scaling \(Y\) by a fixed multiple of \(X^{1/3}\) to ensure \(N\le X\) proves (4).

**Keeping the entire input square-free.** Use the same sectors with \(Y^{1/100}\le U\le Y^{1/80}\), still giving \(\asymp\log Y\) disjoint choices. At \(G=3\), write \(J=|\det(\beta,\alpha)|\) and \(C=\operatorname{Nm}(E)\). Then \(N=uvTJC/3\). At \(p\mid uvT\) the local allocations show both \(J,C\) are units. At \(p\nmid 3uvT\) with \(p\mid J\), \(\alpha/\beta\) reduces to a scalar in \(\mathbb F_p\). If \(p\) divides \(C\), the scalar \(v-u\alpha/\beta\) vanishes, so \(p\mid\operatorname{cont}(E)\), excluded. Hence away from three it suffices to make the five factors square-free individually. At three the input is already a unit.

At a split prime \(p\), a primitive Eisenstein integer with norm divisible by \(p^2\) is divisible by \(\pi^2\) or \(\bar\pi^2\), for \(p=\pi\bar\pi\). Its disk count is \(O(V/p^2)\) in norm \(O(V)\). This handles the square-free requirements on \(u,v,T\) with the same uniform tail estimate as above. For the other two factors fix \(x,y\) with coprime square-free norms. If \(x\bar y=A+B\omega,\ z=c+d\omega\), the signed determinant is

\[
       Bc^2+2(A-B)cd-Ad^2,\qquad {\rm discriminant}=4uv.
\]

At \(p\nmid 6uv\) this binary quadratic has at most two simple projective roots modulo \(p\), lifting uniquely modulo \(p^2\). The quadratic \(C\) has the same root bound when also \(p\nmid u^3-v^3\), since the coefficient matrix of the linear map \(E=v y\bar z-u x z\) has determinant \(u^3-v^3\), up to sign, and the norm form is nonsingular. At \(p\mid u^3-v^3,\ p\nmid 6uv\), a primitive \(E\bmod p\) has nonzero norm: in the split case the two coordinate linear forms of \(E\) are proportional with nonzero scalar since both coefficients are units, and in the inert case the residue ring is a field. Thus admissible triples have \(p\nmid C\) there. At \(p\mid uv\) the two forms are already units. For \(P_0<p\le W^{1/8}\) each lifted line contains \(O(W/p^2)\) possible primitive \(z\)'s, by counting residues in boxes of side \(O(\sqrt W)\). This also proves the additional bad local densities are \(O(p^{-2})\), conditional on the preceding admissibility conditions. Simultaneous good classes exist at every small prime, including two and three: the displayed square-free example \(24767171\) has \(G=3\) and supplies one global triple by the inverse in (1).

For \(p>W^{1/8}\), the number of possible positive values \(m\le L\) divisible by any such \(p^2\) is \(O(L/W^{1/8})\), by summing \(\lfloor L/p^2\rfloor\). A value \(m\) of \(C\) has at most \(6\tau(m)\) preimages in \(z\), since the linear map to \(E\) is injective and the number of Eisenstein ideals of norm \(m\) is at most \(\tau(m)\). Here \(L\ll U^3 W\).

A nonzero value \(k\) of the signed determinant has \(O_\epsilon((UW)^\epsilon)\) preimages, uniformly in \(x,y\). Indeed \(x\bar y z^2=(L_0+k\sqrt{-3})/2\) gives \(L_0^2-4uvT^2=-3k^2\). The positive integer \(uv>1\) is square-free at this stage. The algebraic integer \(L_0+2T\sqrt{uv}\) in its real quadratic field has absolute norm \(3k^2\) and both embeddings are \(O(UW)\). There are at most \(\tau(3k^2)\) ideals of that norm, by factoring rational primes. Generators of each such ideal in the indicated height box number \(O(\log(2UW))\) uniformly in the real quadratic field. The absolute values of the units at the first embedding form a cyclic group whose least element greater than one is at least \((1+\sqrt5)/2\), by the integral trace and norm \(\pm1\). The second embedding gives the reciprocal lower cutoff for a generator. Each \(L_0,T,k\) gives at most two \(z\)'s. Here \(|k|\ll UW\), and \(k\ne0\) on our sectors. [Dirichlet's unit theorem and factorization of ideals](https://www.jmilne.org/math/CourseNotes/ANT.pdf)

The two large-square tails together are \(O_\epsilon(W U^3 (U^3W)^\epsilon/W^{1/8})=o(W)\) per \(x,y\), since \(W\asymp Y/U^2\) and \(U\le Y^{1/80}\). Taking, for instance, \(\epsilon=1/100\) suffices. The fixed-cutoff residue count and the uniform tails therefore retain a positive proportion in every dyadic range, giving (4) with square-free inputs in the lower bound.

### Gaps

Estimate (4) controls an aggregate of actual pairs. A single integer can have many pairs whose determinants share smaller divisors with it.

## How many different true pairs can have exactly the same changed primes?

### Takeaway

For infinitely many square-free \(D\) with \(h=\omega(D)\) and \(\log D\sim h\log h\), the number of actual positive witness pairs with that precise \(D\) is \(\exp((\log6-o(1))h)\). Even after fixing \(s_P/s_Q=19/13\), it can exceed \(c\,2^h\) on **distinct** represented integers \(N\asymp D^3\).

### Cited findings

The prime number theorem in the fixed residue class \(1\bmod3\) provides \(\gg L/\log L\) possible primes in \([L,2L]\). Arguments of products of Eisenstein prime factors add modulo \(\pi/3\). [Marmon, Theorem 4 and Corollaries 36–37](https://people.kth.se/~kurlberg/eprints/marmon.pdf#page=47) · [Previous angular estimates for a prescribed norm](angles%20of%20primitive%20represented%20multiples.md)

### Inferences

Start with the factors \(19\mid u,\ 13\mid v\). If \(u/v\) is within a sufficiently small fixed logarithmic distance of \(19/13\), (2) contains a fixed open interval \(I_0\) whose closure is contained in every such \(I(\rho)\). Reserve finitely many other distinct split primes, all assigned to \(T\), so that their signed angular contributions \(2\sum\pm\arg\pi_i\) meet every translate of \(I_0\) on the circle of length \(\pi/3\). These primes can be chosen square-free. To see this, use the distribution of Eisenstein primes in fixed angular sectors to choose each \(4\arg\pi_i\) arbitrarily close modulo \(\pi/3\) to \((\pi/3)2^{-i}\), for \(1\le i\le k\). The subset sums of the target angles give a mesh of step \((\pi/3)2^{-k}\), and the total approximation error can be made smaller than half that step. Take \(k\) sufficiently large. Changing the initial all-negative signs to a selected subset adds precisely \(4\sum\arg\pi_i\).

For a large integer \(m\), put \(b=\lceil\log m\rceil\). By the prime number theorem and pigeonholing, some subinterval of \([L,2L]\) of logarithmic width at most \(\epsilon/b\) contains \(m\) split primes, for \(L=C_\epsilon m(\log m)^2\) with a sufficiently large constant. Sort \(b\lfloor m/b\rfloor\) of them in consecutive blocks of \(b\). In each block assign them to \(u,v,T\), using equal numbers for \(u\) and \(v\). At least \(3^b/(2b+1)\) choices do so. Indeed the central coefficient of \((1+X+X^2)^b\) is its largest by symmetry and unimodality under convolution. The absolute logarithmic contribution of a block to \(u/v\) is at most \(b\) times its logarithmic diameter. The diameters sum to at most \(\epsilon/b\), so all these choices stay in the desired ratio interval. Each prime then admits independently two choices of conjugate ideal in \(x,y\), or \(z\), respectively. The reserved angle switches guarantee positivity for at least one choice of reserved signs. Distinct nonreserved words give distinct directed difference ideals and hence distinct witnesses. Their number is \(6^{h-o(h)}\). Since all nonreserved primes have \(\log p\sim\log m\) and \(h\sim m\), this \(D\) has the asserted size.

Alternatively assign all nonreserved primes to \(T\). This gives at least \(2^{h-O(1)}\) different positive witnesses with fixed \(u=19,v=13\). Equation (3) confines \(G\) to the divisors of the fixed nonzero \(3(19^3-13^3)\). Keeping \(\delta\) in \(I_0\) gives \(N\asymp D^3\), and the pointwise consequence of (3) bounds the number of witnesses per \(N\) by a fixed constant. This proves the distinct-input assertion.

The exact computation uses Euclidean division in \(\mathbb Z[\omega]\). The coordinate box of side 600 contains 127 witness pairs. All 127 satisfy the inverse formulas, 99 have \(3\nmid N\), and two have \(\Delta\mid N\). The 140 primitive pairs with both coordinates at most 21 give 19,460 distinct directed nonidentity quotient ideals across all inputs. Exhausting the allocations for \(D=247,\ 7657,\ 12182287\) gives respectively 2, 4 and 118 positive witness pairs, on the same numbers of distinct inputs in these three finite examples. Run \(\texttt{node check\_829\_prime\_switches.mjs}\) from this directory. [Integer verifier](../code/check_829_prime_switches.mjs)

### Gaps

A pair of local allocation words can be globally completable in exponentially many ways across different inputs. A uniform bound for one arbitrary primitive fiber requires simultaneous compatibility of many such inverses with the same \(N\).
