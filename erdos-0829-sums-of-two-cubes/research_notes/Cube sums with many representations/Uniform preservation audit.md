# Simultaneous preservation under a prime multiplier

## What is uniform over the base integer?

### Takeaway

Let \(R(N)\) count ordered nonnegative cube pairs. Choose \(m\) uniformly from products of \(s\) distinct primes in \([X,2X]\), with \(L\) primes in the pool. For every fixed \(A>0\), all \(n_0\le X^A\) obey

\[
 \mathbb E\big[R(n_0m^3)-R(n_0)\big]\le 2z,\qquad
 z=\frac{s}{L}\exp\!\left(C_A\frac{\log X}{\log\log X}\right),
 \qquad z\le\tfrac12 .
\]

In particular, for \(s\le X^{1-\eta}\) with fixed \(\eta>0\), the probability of any new representation is at most \(X^{-\eta+o_A(1)}\). The same proof works for every deterministic pool within the interval, with its actual \(L\). The pool can contain primes dividing \(n_0\).

### Cited findings

- The project gives a rational \(3\)-descent bound \(\operatorname{rank}F_d(\mathbb Q)\le2\omega(d)+2\) for cube-free \(d>0\), where \(F_d\) is the smooth projective cubic \(a^3+b^3=dq^3\) with origin \([1:-1:0]\). The proof over \(\mathbb Q(\omega)\) counts primes above \(3d\) using the class number one property of the Eisenstein integers. [Rank bound and deduction](../../notes/height-root-spherical-code.md#removing-the-rank-and-the-common-gcd) · [Cohen and Pazuki on explicit cubic descent](https://arxiv.org/abs/0903.4963)
- Canonical height attached to \((O)\) gives a positive quadratic form on the rational Mordell–Weil group modulo torsion. Hyperplanes on this smooth cubic are linearly equivalent to \(3(O)\) because \(O\) is a flex. [Silverman, *The arithmetic of elliptic curves*, Chapter VIII](https://www.math.ens.psl.eu/~obenoist/refs/Silverman.pdf)

### Inferences

**Exact divisor test.** Write \(n_0=dm_0^3\) with \(d\) cube-free. Choose primitive projective coordinates \([a:b:q]\) with \(q>0\) for each nonnegative rational point. Cube-freeness implies \(\gcd(a,b)=1\), since a common prime divisor would divide \(q\). The ordered representations are exactly the points with \(q\mid m_0m\), via \((a m_0m/q,b m_0m/q)\). The scaled original pairs are those with \(q\mid m_0\). Define \(q_0=\gcd(q,m_0)\) and \(e=q/q_0\). The first divisibility condition is equivalent to \(e\mid m\), prime by prime, including at primes dividing \(m_0\). A new witness therefore has \(e\) the product of \(k\ge1\) distinct pool primes. The probability that this particular point contributes is \((s)_k/(L)_k\le(s/L)^k\) for \(k\le s\), and zero otherwise. The axes, when present, have denominator one.

**Explicit height inequalities.** Set \(H(P)=\log\max(|a|,|b|)\), extending it by zero at \(O\). The slope map \([a:b:q]\mapsto[a:b]\) pulls back \(\mathcal O(1)\) to the hyperplane bundle on the cubic. The third intersection of the tangent at \(P\) is \(-2P\). Negation exchanges the two slope coordinates and preserves \(H\), so \(H(2P)=H(-2P)\). The slope of \(-2P\) is

\[
 [a(a^3+2b^3):-b(2a^3+b^3)] .
\]

If \(a,b\) are coprime, the gcd of these outputs divides three. A prime dividing the gcd cannot divide \(ab\), and \(2(a^3+2b^3)-(2a^3+b^3)=3b^3\). At the real place put \(T=\max(|a|,|b|)\). If the smaller absolute coordinate is at most \(T/2\), the output at the larger coordinate has absolute value at least \(3T^4/4\). If both exceed \(T/2\), then \(\max(|a^3+2b^3|,|2a^3+b^3|)\ge T^3\) by the previous identity and its symmetric version. Both outputs are bounded above by \(3T^4\). Thus \(4H-\log6\le H(2P)\le4H+\log3\), also at \(O\). Geometric summation yields

\[
 H(P)-\frac{\log 6}{3}\le3\widehat h(P)\le H(P)+\frac{\log3}{3}.
\]

Indeed, \(\lim_{n\to\infty}4^{-n}H(2^nP)\) is the canonical height of the slope map's line bundle, hence \(3\widehat h(P)\).

The defining equation gives \(H(P)\ge\frac13\log(d/2)+\log q\). A nontorsion point has \(T\ge2\). The slopes of size one can only give the two axial flexes of \(F_1\), the order-two diagonal of \(F_2\), or \(O\). Thus \(\widehat h(P)\ge\log(4/3)/9\) and also \(\widehat h(P)\ge\log(d/12)/9\). Splitting at \(d=144\) proves \(\widehat h(P)\ge\log(2d)/200\) for every nontorsion \(P\). Conversely the displayed comparison forces every torsion slope to have size one, so any twist contributes a torsion factor of at most three. A nonnegative witness with \(k\) excess primes has

\[
 H(P)\le\log(d)/3+\log q\le\log(n_0)/3+k\log(2X).
\]

**Ball count.** Write \(x=\log X,\ u=\log(2d)\), and \(r=\operatorname{rank}F_d(\mathbb Q)\). In a Euclidean lattice of shortest length \(\lambda\), disjoint open balls of radius \(\lambda/2\) around lattice points of norm at most \(R\) fit in the ball of radius \(R+\lambda/2\). The count, also for \(r=0\), is at most \((1+2R/\lambda)^r\). Applied with squared norm \(\widehat h\), the count of eligible \(k\)-prime points is at most

\[
 B_k=3\left(1+C_A\sqrt{kx/u}\right)^r.
\]

The elementary distinct-prime bound \(\omega(d)\ll1+u/\log(2+u)\) follows from \(d\ge\omega(d)!\). In particular \(r\ll_A x/\log x\). If \(u\le\sqrt x\), then \(\log B_1\ll_A\sqrt{x}\log x\ll_A x/\log x\). If \(u>\sqrt x\), then \(r\ll u/\log x\). Since \(u\le(A+1)x\), the inequality \(\log(1+t)\le t\) gives \(u\log(1+C_A\sqrt{x/u})\ll_A x\). Thus \(\log B_1\ll_A x/\log x\) in both cases. From \(1+C_A\sqrt{kx/u}\le\sqrt{k}(1+C_A\sqrt{x/u})\) obtain

\[
 \log B_k\ll_A (1+\log k)\frac{x}{\log x}\le C_A k\frac{x}{\log x}.
\]

Summing the inclusion probabilities over witnesses gives the stated geometric series. This counts every new ordered pair. Markov's inequality or the union bound gives the failure probability. If a full multiplier \(m\) preserves the fiber, so does each \(v\mid m\), since \(R(n_0)\le R(n_0v^3)\le R(n_0m^3)\) by scaling.

### Gaps

The saving applies to a sampled multiplier. The uniform pointwise bound over all \(N\) in the original question remains open. For fixed bases the existing project already has a prime set of density one whose supported square-free multipliers preserve all representations. The present estimate allows the core to vary and quantifies failure for a common pool. [Fixed-base theorem](../../notes/mixed-multiplier-density.md) · [Erdős Problem 829](https://www.erdosproblems.com/829)

## How many base integers can share one multiplier?

### Takeaway

For every fixed \(0<\beta<1\) and \(0<\gamma\le3/2\) with \(\gamma<3(1-\beta)\), let \(s=\lfloor X^\beta\rfloor\). With probability at least \(1-X^{\gamma+3\beta-3+o(1)}\), **every** \(n_0\le X^\gamma\) satisfies \(R(n_0v^3)=R(n_0)\) for **every** \(v\mid m\). For \(\beta=\gamma=2/3\), the saving is \(X^{-1/3+o(1)}\).

### Cited findings

- A primitive positive cube pair satisfies \(s_0=a+b,\ Q=a^2-ab+b^2,\ s_0Q=a^3+b^3\), \(\gcd(s_0,Q)\mid3\), and \(s_0^2/4\le Q<s_0^2\). These follow by expansion and coprimality. [Coordinate-sum factorization and prime allocation](../../notes/Three%20split%20primes%20and%20the%20cyclic%20square%20system.md)

### Inferences

**The first two possible excess lengths.** Take \(X>3\), so every excess prime avoids three. Partition the \(k\) excess primes between \(S\), their product on the sum side, and \(T\), their product on the quadratic side. The full cube of each such prime divides the indicated factor. This remains valid if that factor contains more powers because the prime also divides the base. Thus \(s_0=bS^3,\ Q=cT^3\) for positive integers \(b,c\), and \(bc=dq_0^3=:M\le n_0\).

For \(k=1\), if \(S=1\) then \(M\ge s_0>\sqrt Q\ge X^{3/2}\). If \(T=1\) then \(M\ge Q\ge s_0^2/4\ge X^6/4\). For \(k=2\), two primes on the quadratic side give \(M\ge s_0>\sqrt Q\ge X^3\). Two primes on the sum side give \(M\ge Q\ge X^{12}/4\). With one on each side, \(M\ge c=Q/T^3\ge X^6/(4(2X)^3)=X^3/32\). For all large \(X\), none of these is compatible with \(n_0\le X^{3/2}\). Consequently the geometric series above starts at \(k=3\), with sum at most \(2z^3\). Taking the union over \(n_0\le X^\gamma\) and then using the deterministic monotonicity for subproducts gives the theorem.

For \(s=\lfloor X^\beta\rfloor\), \(\log\log(n_0m^3)=\beta\log X+O_{A,\beta}(\log\log X)\). Each divisor \(s_0\mid n_0\) determines at most two ordered base pairs through \(ab=(s_0^3-n_0)/(3s_0)\). Hence \(R(n_0)\le2\tau(n_0)\). For \(n_0\le X^A\), the elementary divisor bound gives \(\log(2\tau(n_0))\ll_A\log X/\log\log X\). For instance, split primes at \(\sqrt{\log X}\), bounding the small-prime logarithmic contribution by \(O_A(\sqrt{\log X}\log\log X)\) and using \(e+1\le2^e\) at larger primes. At a preserved full multiplier the resulting bound is \(R(n_0m^3)\le(\log(n_0m^3))^{o(1)}\), uniformly in this base range.

### Gaps

For \(1/2<\beta<1\), this argument establishes simultaneous preservation up to every \(\gamma<3(1-\beta)\). Locating the optimal cutoff in that range remains a separate issue.

## Where does simultaneous preservation break?

### Takeaway

For \(0<\beta\le1/2\), the power \(3/2\) is the sharp threshold in the range of base integers. For each \(\gamma>3/2\), the chance that one random \(m\) preserves all \(n_0\le X^\gamma\) tends to zero. For \(0<\beta<1/2\), the exponent \(3/2\) itself belongs to the preservation range.

### Cited findings

- The Eisenstein integers are Euclidean for \(N(a+b\omega)=a^2-ab+b^2\). Every \(p\equiv1\bmod3\) splits there, and the unit group consists of the six rotations through multiples of \(60^\circ\). [Eisenstein arithmetic and representations](../../notes/cubic-residue-matrix.md)
- The prime number theorem in the fixed progression \(1\bmod3\) supplies \((1/2+o(1))L\) such primes in the dyadic pool. This also follows by taking the full angular range in the class number one prime-ideal theorem and counting the two prime ideals above each split rational prime. [Prime ideals of rational-prime norm, introduction](https://arxiv.org/pdf/2008.09677#page=1)

### Inferences

For each split \(p\) in the pool choose a generator \(\pi\) above \(p\). Multiply \(\pi^3\) by a unit so \(a+b\omega\) has \(a,b>0\). The cone spanned by \(1,\omega=e^{2\pi i/3}\) has angle \(120^\circ\) and at least one of the six rotations is strictly inside. Then \(a^2-ab+b^2=p^3\) and \(\gcd(a,b)=1\). A common rational prime factor would have to be \(p\) by norms, while the conjugate prime above \(p\) does not divide \(\pi^3\). Put \(n_0=a+b\). This gives

\[
 a^3+b^3=n_0p^3,\qquad p^{3/2}<n_0\le 2p^{3/2},\qquad p\nmid n_0 .
\]

The size follows from \(s_0^2/4\le Q<s_0^2\), and \(p\mid s_0\) would give \(3a^2\equiv Q\equiv0\bmod p\) against coprimality. Whenever \(p\mid m\), \((ma/p,mb/p)\) is a new ordered representation at \(n_0m^3\) since its coordinates are not both divisible by \(m\). In particular for every fixed \(A>3/2\) one can take a base \(n_0\le X^A\) with failure probability at least \(s/L\). For the simultaneous event with \(\gamma>3/2\), each such split prime supplies a permitted base. The probability that none of the \(s\) sampled primes splits is at most \((1/2+o(1))^s\) by sampling without replacement. This proves the threshold statements.

### Gaps

At \((\beta,\gamma)=(1/2,3/2)\) the union bound expressed above yields no convergence statement. On either open side of the base exponent \(3/2\) its direction is established for \(0<\beta\le1/2\).

### The first base and its limiting distribution

For \(m>1\) define \(B(m)=\min\{n\ge1:R(nm^3)>R(n)\}\). Broughan introduced \(\eta(v)\), the least positive \(c\) for which \(cv\) is a sum of two coprime nonnegative cubes. For every \(m>1\),

\[
                  B(m)=\min_{\substack{r\mid m\\r>1}}\eta(r^3).
\]

Indeed a new pair has the form \(g(a,b)\) with \(a,b\) coprime, \(h=\gcd(g,m)\), \(r=m/h>1\). From \((g/h)^3(a^3+b^3)=nr^3\) and \(\gcd(g/h,r)=1\), one obtains \(n/(g/h)^3=(a^3+b^3)/r^3\ge\eta(r^3)\). Conversely a primitive witness at \(r^3\eta(r^3)\) remains new after multiplication of its coordinates by \(m/r\). [Broughan, *Characterizing the sum of two cubes*, §4, Definition 2](https://researchcommons.waikato.ac.nz/server/api/core/bitstreams/4a1a0d3c-da5d-4d2e-9be1-729932d462c9/content#page=6)

For a split prime \(p\ge7\), the preceding Eisenstein construction shows \(B(p)\le2p^{3/2}\). A minimal witness can be taken primitive by the identity with \(\eta\). It cannot have \(p^3\mid a+b\), which would cost \(n\ge p^6/4\). Thus \(a^2-ab+b^2=up^3\), whence \(n=u(a+b)>u^{3/2}p^{3/2}\). The bound just constructed excludes \(u\ge2\). It follows that

\[
 B(p)=\min\{a+b:a,b>0,\ (a,b)=1,\ a^2-ab+b^2=p^3\}.
\]

For an odd inert prime \(p\), primitivity forces \(p^3\mid a+b\). This gives \(n\ge\lceil p^6/4\rceil=(p^6+3)/4\), attained at \(((p^3-1)/2,(p^3+1)/2)\). In fact for a square-free product of odd inert primes, every primitive witness with excess \(r>1\) has \(r^3\mid a+b\), so \(B(m)=(p_{\min}^6+3)/4\) exactly.

For any fixed \(\eta>0\) and \(1\le s\le X^{1/2-\eta}\), apply the \(k\ge3\) tail of the geometric-series proof to all bases \(n\le6X^{3/2}\). The chance of any such witness is at most \(X^{-3\eta+o(1)}\). An excess of size \(k=2\) also costs at least \(X^3/32\). Therefore, outside this event, if the multiplier contains a split prime then

\[
             B(m)=\min_{\substack{p\mid m\\p\ {\rm split}}}B(p).
\]

The upper bound follows by scaling the single-prime witness. It is less than \(6X^{3/2}\) because \(2(2X)^{3/2}<6X^{3/2}\). For the lower bound, a putatively earlier witness in this range must have \(k=1\), so it was already new at \(np^3\) for its excess prime \(p\). Odd inert primes have much larger first base.

In fact \(B(35)=19<20=\min(B(5),B(7))\). In a primitive witness at \(n35^3\) with \(n\le19\), write \(s_0=a+b\). Then \(5^3\mid s_0\). If \(7^3\mid s_0\) the bound \(n\ge35^6/4\) contradicts the range, so \(s_0=125b_0\), \(Q=343c\), \(n=b_0c\). The inequality \(Q\ge s_0^2/4\) implies \(n\ge15625b_0^3/1372\), forcing \(b_0=1\), \(12\le c\le19\). Now \(3(a-b)^2=1372c-15625\) requires \(c\equiv1\bmod3\), and \(c=13,16,19\) give respective square candidates \(737,2109,3481\). Only \(3481=59^2\) works, giving \(92^3+33^3=19\cdot35^3\) with coprime coordinates. Direct enumeration up to the single-prime upper bounds gives \(B(5)=3907,\ B(7)=20,\ B(13)=70,\ B(19)=107\).

For the angular calculation, write \(p=\pi\bar\pi\) and \(\phi=6\arg\pi\bmod2\pi\). Primitive elements of norm \(p^3\) are the unit multiples of \(\pi^3\) and \(\bar\pi^3\). Put \(\alpha=\mathrm{dist}(3\phi,2\pi\mathbb Z)/6\in[0,\pi/6]\). For \(\theta=\arg(a+b\omega)\) in the positive cone, \((a+b)/p^{3/2}=\cos\theta+\sqrt3\sin\theta=2\cos(\theta-\pi/3)\). The available angle nearest either boundary of \((0,2\pi/3)\) has distance \(\alpha\). Those boundaries cannot occur for a split prime, since that would make the ideal generated by \(\pi^3\) invariant under conjugation. Consequently

\[
                    B(p)/p^{3/2}=\cos\alpha+\sqrt3\sin\alpha .
\]

In particular \(B(m)/X^{3/2}\to1\) in probability if \(s\to\infty\) in the above range. For any fixed tolerance, the fixed-sector prime-ideal theorem gives a positive fraction of pool primes with both \(p/X-1\) and \(\alpha\) positive and small enough. The probability of missing all of them is at most \(\exp(-c s)\), where \(c\) depends on the tolerance. The lower bound \(B(m)\ge X^{3/2}\) outside the exceptional event follows from the single-prime formulas. [Angular prime number theorem, Proposition 3.1](https://nntdm.net/papers/nntdm-24/NNTDM-24-2-055-062.pdf#page=2)

**Fluctuation theorem.** Fix \(\eta>0\). If \(s=s(X)\to\infty\) and \(s\le X^{5/12-\eta}\), then for every \(t\ge0\),

\[
 \lim_{X\to\infty}\Pr\!\left[
 \sqrt s\left(\frac{B(m)}{X^{3/2}}-1\right)>t\right]
              =\exp\!\left(-\frac{t^2}{\pi\sqrt3}\right).
\]

For \(t>0\), put \(h=t/\sqrt s\), \(u=p/X-1\). Coleman's theorem for prime ideals of rational-prime norm gives an asymptotic on any rectangle consisting of a norm interval of length at least \(x^{19/24+\epsilon}\) and angle \(\phi\) in an interval of length exceeding \(x^{-5/24+\epsilon}\), with main term \(\Delta p\,\Delta\phi/(2\pi\log x)\) in the class number one, trivial modulus case. Its angular character on principal ideals in the Eisenstein field is \(\lambda((\pi))=(\pi/|\pi|)^6\). The folding map \(\phi\mapsto\alpha\) sends uniform angular measure to density \(6/\pi\) on \([0,\pi/6]\), since multiplication by three preserves uniform circle measure and distance to \(2\pi\mathbb Z\) has uniform density \(1/\pi\) on \([0,\pi]\). Conjugate ideals above a split prime give the same \(\alpha\); dividing by two gives the joint density \(3/\pi\) for rational primes per unit \(u\) and \(\alpha\), normalized by the whole pool. [Coleman, Theorem 2.1](https://doi.org/10.1112/plms/s3-61.3.433) · [Explicit asymptotic, exponents and normalization](https://arxiv.org/pdf/2008.09677#page=1)

The test \(B(p)\le X^{3/2}(1+h)\) is contained in \(u+\alpha=O(h)\), by monotonicity and positive derivatives at zero. On this region its left side after normalization and subtraction of one is

\[
 (1+u)^{3/2}(\cos\alpha+\sqrt3\sin\alpha)-1
   =\tfrac32 u+\sqrt3\alpha+O((u+\alpha)^2).
\]

In coordinates \(U=u/h,V=\alpha/h\), the region tends to the triangle \(U,V\ge0,\ 3U/2+\sqrt3 V\le1\), of area \(1/(3\sqrt3)\). To justify shrinking regions, sandwich it by unions of boxes of side \(1/K\) in a fixed bounded rectangle of these coordinates, first holding the integer \(K\) fixed. Only boxes within distance \(O(1/K+h)\) of the boundary can be undecided. Each full box has radial length \(Xh/K\), and its preimage under angular folding is a bounded union of angular intervals of lengths comparable to \(h/K\). The slack \(h\ge tX^{-5/24+\eta/2}\) makes both widths valid for Coleman, with \(\epsilon<\eta/2\). Endpoint multiplicities can be handled by disjoint half-open boxes; any boundary of positive angular length can also be thickened by one further mesh cell. Taking \(X\to\infty\) and then \(K\to\infty\), the number \(G\) of good rational primes satisfies

\[
                   \frac{G}{L}\sim\frac{h^2}{\pi\sqrt3}.
\]

Sampling without replacement avoids this set with probability \(\prod_{i=0}^{s-1}(1-G/(L-i))\). Since \(s=o(L)\), \(G/L\to0\) and \(sG/L\to t^2/(\pi\sqrt3)\), its logarithm tends to \(-t^2/(\pi\sqrt3)\). The preceding single-prime reduction differs only on an event of probability \(o(1)\); a multiplier made entirely of inert primes also exceeds the threshold for all large \(X\). At \(t=0\), the reduction gives a strict lower bound outside that event. This proves the law.

The law concerns a minimum over base integers at one randomly sampled multiplier. Neither this argument nor the exact single-prime formulas bound every fiber of Erdős #829 by a power of its logarithm. A targeted literature search found Broughan's primitive minimum and Coleman's prime-sector theorem. Publication priority for their combination with the lattice estimate and the resulting distribution is unverified.
