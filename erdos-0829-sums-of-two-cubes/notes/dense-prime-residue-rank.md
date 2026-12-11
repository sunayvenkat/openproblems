# A rank bound from the cubic residue matrix on dense prime divisors

Let \(d\) be a positive cube-free integer. Write \(h\) and \(i\) for the numbers of split and inert rational primes dividing \(d\) in \(K=\mathbb Q(\omega)\), \(\omega^2+\omega+1=0\). Put \(\delta_3=\mathbf1_{3\mid d}\). Let \(M(d)\) be the [cubic residue matrix](cubic-residue-matrix.md), \(\nu(d)=h-\operatorname{rank}_{\mathbb F_3}M(d)\), and \(r_d=\operatorname{rank}_{\mathbb Z}\{x^3+y^3=d\}(\mathbb Q)\). Then

\[
               r_d\le 2\nu(d)+i+\delta_3.                                      \tag{1}
\]

For every fixed \(0<\eta<3/8\), suppose a sequence of \(d\)'s has \(Y^{1-o(1)}\) split prime divisors at most \(Y\), with \(Y\to\infty\). Then eventually

\[
                  \operatorname{rank}_{\mathbb F_3}M(d)\ge Y^{3/8-\eta}.       \tag{2}
\]

In particular, on any sequence of cube-free \(d\) having only split prime factors for which \(h\sim\log d/\log\log d\), the ordered representation count satisfies, for every fixed \(0<\eta<3/8\) and all sufficiently large \(d\) in the sequence,

\[
 \log\max\{1,R(d)\}\le \kappa h-h^{3/8-\eta},
 \qquad \kappa=0.31345334711247\ldots.                                         \tag{3}
\]

This is a secondary term in the exponent of the pointwise bound. A bound by a fixed power of \(\log d\) on this sequence remains open. The proof uses cubic reciprocity twice, the rational cubic large sieve, and the finite spherical-code inequality.

## Two local conditions for each independent matrix row

Over \(K\), consider the curve \(E\colon Y(Y-d)=X^3\) and the endomorphism \(\lambda=1-\omega\), where \(\omega(X,Y)=(\omega X,Y)\). The curve is rationally isogenous to the Fermat cubic of parameter \(d\). The degree-three descent identifies \(E(K)/\lambda E(K)\) with a subspace \(W\subset K^\times/K^{\times3}\). On a point with \(Y\ne0\) the descent map is represented by \(Y\), with the usual exceptional value at \((0,0)\) and value \(1\) at the identity. Indeed \(Y\) has divisor \(3(0,0)-3(O)\), and the dual isogeny of \(\lambda\) is an associate of \(\lambda\). The model, this rational descent function, and its special values give a conjugation-stable image for the usual action on \(K^\times/K^{\times3}\). Every class \(b\in W\) satisfies

\[
                         bU^3+b^{-1}V^3=dZ^3                                  \tag{4}
\]

with a nonzero projective triple over \(K\). For an ordinary point write \(Y=bU^3\) and \(d-Y=b^{-1}V^3\), using \(Y(d-Y)=(-X)^3\). The exceptional classes are \(1,d,d^{-1}\) and also have points on (4). One can see the kernel from the degree-three isogeny \((u,v)\mapsto(-uv,u^3)\) from \(u^3+v^3=d\) to \(E\). The class \(Y\) is trivial precisely on its image, with the same test at the exceptional points. Its degree is three because \(Y\) has divisor \(3(0,0)-3(O)\) and is not a cube in the function field. The Fermat curve is isomorphic to \(E\) over \(K\): their short models have constants \(-432d^2\) and \(16d^2\), whose ratio is \((\sqrt{-3})^6\). A degree-three endomorphism of this curve is an Eisenstein associate of \(\lambda\). [Cohen and Pazuki, Definition 1.3, Corollary 2.3 and Theorem 3.1](https://arxiv.org/html/0903.4963v3) · [The elliptic models and ranks](height-root-spherical-code.md)

If a prime of \(K\) does not divide \(d\), a nonzero valuation \(v(b)\bmod3\) would give three distinct term valuations modulo three in (4), precluding cancellation. The same argument applies with a zero projective coordinate by comparing the two remaining terms. Hence \(W\) belongs to the class space \(S\) supported at the primes over \(d\). In particular the valuation above three is zero modulo three when \(3\nmid d\). Since \(\mathbb Z[\omega]\) is a principal ideal domain, \(\dim S=2h+i+\delta_3+1\). The final dimension comes from units modulo cubes.

The torsion-free quotient of \(E(K)\) is a free Eisenstein module. Its rank over that ring equals \(r_d\). Indeed multiplication by \(\sqrt{-3}\) exchanges the two conjugation eigenspaces after tensoring with \(\mathbb Q\), and the plus eigenspace has rational dimension \(r_d\). On the finite torsion subgroup the quotient by \(\lambda\) has the order of its kernel, which is three since \(O,(0,0),(0,d)\) are defined over \(K\). Freeness of the torsion-free quotient therefore gives \(\dim W=r_d+1\).

Choose primary primes \(\pi_j\equiv1\bmod3\) above the split \(p_j\mid d\). Write \(e_j=v_{p_j}(d)\), \(c_j(z)=\log_\omega(z/\pi_j)_3\) for a local unit, and \(D=\operatorname{diag}(e_j)\) over \(\mathbb F_3\). At \(\pi_j\) the rational \(p_j\) is a uniformizer. For \(\rho=v_{\pi_j}(b)\), equation (4) imposes the linear equation

\[
 \ell_j(b)=
 c_j(b p_j^{-\rho})-(\rho/e_j)c_j(d/p_j^{e_j})=0.                           \tag{5}
\]

To check it, multiply \(b\) locally by a cube so its valuation is one of \(0,e_j,-e_j\). In the three cases the terms that can have equal least valuation are respectively the first and second, first and third, and second and third terms of (4). Their unit parts agree up to a cube and a sign. Taking the character gives (5). Multiplication of \(b\) by a cube preserves (5).

The supported class space decomposes as \(S^+\oplus S^-\) under conjugation, and so does \(W\). In \(S^+\), impose (5) on the \(h\) independent columns \(p_k^{e_k}\). In \(S^-\), impose the same equations on the independent columns \((\pi_k/\bar\pi_k)^{e_k}\). In the plus matrix the \((j,k)\) entry for \(j\ne k\) is \(e_k c_j(p_k)\). In the minus matrix it is \(e_k c_k(p_j)\), by cubic reciprocity and conjugation. Both diagonals equal \(-c_j(d/p_j^{e_j})\). For the minus diagonal its additional unit \( (\pi_j/\bar\pi_j)p_j^{-1}=\bar\pi_j^{-2}\) has zero character, since reciprocity makes \((\bar\pi_j/\pi_j)_3\) equal to its conjugate. Thus the two matrices are \(D^{-1}M(d)^{\mathsf T}D\) and \(M(d)\). Each eigenspace loses at least \(\operatorname{rank}M(d)\) dimensions. Subtracting these losses from \(\dim S\), then the torsion dimension from \(\dim W\), proves (1). [Selmer, §9.1, cubic reciprocity and conjugation](https://archive.ymsc.tsinghua.edu.cn/pacm_download/117/5734-11511_2006_Article_BF02395746.pdf)

A consequence for arbitrary cube multipliers is that bounding the single computable integer \(2\nu(d)+i+\delta_3\) gives a uniform polylogarithmic upper bound for \(R(dm^3)\) for all \(m\), by the [bounded-rank common-denominator theorem](geometry.md). The number \(h\) of split prime divisors can be arbitrarily large in this criterion. For example start with a split prime and, given its square-free product \(P\), choose a split prime \(q\equiv1\bmod9P\) at which \(P\) is a noncube. Such primes have positive density by the field-disjointness argument in the [cube-multiplier theorem](cubic-residue-matrix.md). In the rational plus matrix for \(Pq\), the new entries in the old rows and new column vanish, the old principal submatrix is preserved, and the new diagonal \(-c_q(P)\) is nonzero. This preserves \(\nu=1\) for this entire sequence of cube-free cores. Every tower over these cores consequently has rank at most two.

For \(1729=7\cdot13\cdot19\), take primary generators \(-2-3\omega,1-3\omega,-5-3\omega\) in that order. The rational plus matrix is \(\left(\begin{smallmatrix}2&0&1\\1&1&1\\0&1&2\end{smallmatrix}\right)\), of rank two over \(\mathbb F_3\). Equation (1) gives \(r_{1729}\le2\). The pairs \(\{1,12\}\) and \(\{9,10\}\), together with the bound of one unordered integral pair at rank one and the trivial torsion for this twist, give \(r_{1729}=2\). A direct residue check at all 80 split primes up to 1000 verified \(c_p(\bar\pi_p)=0\) and each of the 6,320 identities \(c_q(\pi_p/\bar\pi_p)=c_p(q)\) for \(p\ne q\). [Everest, Ingram and Stevens, Corollary 1.3](https://arxiv.org/abs/math/0703553)

## The rank of a rectangular matrix of rational cubic characters

Let \(\mathcal P,\mathcal Q\) be disjoint sets of split primes at most \(Y\), of sizes \(u,v\). Put \(t=\operatorname{rank}_{\mathbb F_3}(c_p(q))_{p\in\mathcal P,q\in\mathcal Q}\). When these primes divide \(d\), the transpose of this matrix, with nonzero scalings of its columns, is a submatrix of \(M(d)\). In particular \(t\le\operatorname{rank}M(d)\).

Take \(1\le k\le u\) and \(1\le l\le v\). Form the \(2^k\binom uk\) products of characters \(\chi_p^{\pm1}\), for \(k\) distinct \(p\in\mathcal P\), where \(\chi_p=\omega^{c_p}\) on rational integers prime to \(p\). These are distinct primitive cubic Dirichlet characters, of square-free conductors at most \(Y^k\). Their vectors of values on \(\mathcal Q\) take at most \(3^t\) values because the exponents belong to the row space. One value therefore occurs for at least \(2^k\binom uk/3^t\) characters. Fix a character \(\chi_0\) with that value. Support the coefficients \(a_b=\overline{\chi_0(b)}\) on integers \(b\) that are products of \(l\) distinct primes in \(\mathcal Q\). There are exactly \(\binom vl\) such square-free integers, all prime to three and at most \(Y^l\). Every character in the chosen class has \(\sum_b a_b\chi(b)=\binom vl\).

The ordinary multiplicative large sieve gives the explicit inequality

\[
       3^t\ge \frac{2^k\binom uk\binom vl}{Y^{2k}+Y^l}.                        \tag{6}
\]

For instance, put \(l=2k\). If \(J=(uv^2/Y^2)^{1/3}\) is sufficiently large, \(k=\lfloor J/4\rfloor\) is admissible because \(J\le\min(u,v)\) when \(1\le u,v\le Y\). Using \(\binom nk\ge(n/k)^k\), the right hand side is at least \(\tfrac12(uv^2/(2Y^2 k^3))^k\), giving \(t\gg J\) with an absolute constant. [Montgomery and Vaughan, multiplicative form of the large sieve](https://personal.science.psu.edu/rcv4/571s25/montgomery-vaughanII.pdf)

The Baier–Young inequality for primitive cubic Dirichlet characters gives for every fixed \(\epsilon>0\)

\[
       3^t\gg_\epsilon
       \frac{2^k\binom uk\binom vl}
       {Y^{\epsilon(k+l)}\big(Y^{5k/3}+Y^l\big)}.                            \tag{7}
\]

Their theorem is stated on dyadic conductor and coefficient intervals. Partition both ranges dyadically, apply Cauchy–Schwarz to the sum of coefficient intervals and sum over conductor intervals. The resulting logarithmic factors are absorbed into \(Y^{\epsilon(k+l)}\) after starting with a smaller positive exponent. The implicit constant depends only on \(\epsilon\), including when \(k,l\) grow. [Baier and Young, Theorem 1.4, first alternative](https://arxiv.org/pdf/0804.2233#page=3)

For \(u,v=Y^{1-o(1)}\), choose any fixed \(0<\gamma<3/8\), \(k=\lfloor Y^\gamma\rfloor,\ l=\lceil5k/3\rceil\). The logarithm of the right side of (7), divided by \(k\log Y\), is at least
\[
                 \tfrac83(1-\gamma-\epsilon)-\tfrac53-o(1).
\]
Choose \(\epsilon<3/8-\gamma\). This positive lower bound gives \(t\gg_\gamma Y^\gamma\log Y\) for all sufficiently large \(Y\) on the sequence. Partitioning the small split prime divisors into two comparable sets proves (2). This conclusion holds deterministically for every such choice of primes.

## The finite-size error in the point estimate

Write \(h_N\) for the number of split primes of \(N=dm^3\). With the constants \(A,B\) of the [spherical and ternary inequality, equations (2)–(6)](height-root-spherical-code.md), one has
\[
 \log\max\{1,R_*(N)\}\le A r_d+B h_N+
    O\!\left((1+r_d)^{1/3}+(1+h_N)^{1/3}\right).                             \tag{8}
\]
The implied constant is absolute. Here \(R_*\) counts primitive ordered representations.

For the spherical Jacobi matrix in dimension \(m_1=\max(r_d,m_*)\) put \(J=\lfloor\tau m_1+C m_1^{1/3}\rfloor\). Use the trial vector \(\sin(\pi j/(L+1))\), \(1\le j\le L=\lfloor m_1^{1/3}\rfloor\), supported on the last \(L\) indices up to \(J\). Pad the sphere to the fixed absolute minimum \(m_*\) when necessary. At indices in this interval the off-diagonal coefficients equal
\[
 a(J/m_1)+O(L/m_1+1/m_1),\qquad a(s)=\sqrt{s(1+s)}/(1+2s).
\]
For the path with unit off-diagonal the sine vector has Rayleigh quotient \(2\cos(\pi/(L+1))\). The spherical eigenvalue is consequently at least \(2a(J/m_1)-O(m_1^{-2/3})\). The estimate is uniform when \(J/m_1\) is in a fixed compact neighborhood of \(\tau>0\).

For the ternary ball pad to \(m_2=\max(h_N,m_*)\), put \(J'=\lfloor\beta m_2+C m_2^{1/3}\rfloor\), and use the same sine trial on the last \(\lfloor m_2^{1/3}\rfloor\) normalized Hamming shells. Its quotient is unchanged by replacing the nonnegative weights with equal weights, including when there are zero weights. The diagonal and off-diagonal entries on this interval differ from their functions at \(s=J'/m_2\) by \(O(m_2^{-2/3})\). Hence the eigenvalue is at least \(b(s)-O(m_2^{-2/3})\), where \(b(s)=s/2+\sqrt{2s(1-s)}\).

Both \(2a\) and \(b\) have strictly positive derivatives at \(\tau,\beta\), respectively. Choose the absolute \(C\) large enough and then the fixed \(m_*\) large enough that the two lower bounds exceed their limiting target by \(m_j^{-2/3}\) separately. Their target sum is \(1/2\). For the split weight \(0\le\theta\le1\), the difference between the two limiting eigenvalues combined with weights \(1,\theta\), and \(\theta-1/2\), equals \((1-\theta)(1-b(\beta))\ge0\). Since \(m_1\ll1+\log N\) by (1), the \(O(1/\log N)\) error of the local height comparison is absorbed in \(\tfrac12 m_1^{-2/3}\) for sufficiently large \(N\). The positive margin in the denominator of the finite bound (6) in the linked proof makes its prefactor \(O(m_1^{2/3})\). Stirling's estimate, and the bounded derivatives of the two entropy functions near \(\tau,\beta\), give exponents \(A m_1+O(m_1^{1/3})\) and \(B m_2+O(m_2^{1/3})\). The fixed padding and orientation factor are absorbed in the error in (8).

For cube-free all-split \(d\), (1) and (8) now give
\[
 \log\max\{1,R(d)\}\le\kappa h-2A\,\operatorname{rank}M(d)+O((1+h)^{1/3}).    \tag{9}
\]
To deduce (3), put \(H=\log d\). Under \(h\sim H/\log H\), choose a positive \(\xi=\xi(H)=o(1)\) with \(\xi\gg\sqrt{|1-h\log H/H|}+1/\sqrt{\log\log H}\), for example twice this sum. At most \(H/((1+\xi)\log H)\) prime divisors exceed \(Y=H^{1+\xi}\). Thus \(\gg\xi H/\log H=Y^{1-o(1)}\) prime divisors are at most \(Y\). Equation (2) gives \(\operatorname{rank}M(d)\ge h^{3/8-o(1)}\) in the sense of every fixed smaller exponent. Use any exponent strictly between \(\max(1/3,3/8-\eta)\) and \(3/8\) in (9). It absorbs the error and gives the stated coefficient one for the lower power in (3).

Equation (7) gives a sublinear rank loss in a matrix with \(h\) columns. An improvement by a fixed positive multiple of \(h\), or a means to control the rational points when this rank loss is sublinear, is still needed for a first-order change by this argument.

## Prescribing an entire submatrix on a uniquely represented integer

For some absolute \(D_0,c,C>0\), let \(T\) be sufficiently large, \(1\le h\le c\sqrt{\log T}\), and take **any** \(h\)-by-\(h\) matrix \(G\) over \(\mathbb F_3\) with zero row sums. In either of the classes \(1,7\bmod9\), there are at least
\[
           \frac{T^{2/3}}{(\log T)^2}\exp\!\big(-C(h+1)^2\big)                 \tag{10}
\]
square-free all-split integers \(d\le T\) having exactly one unordered positive representation, \(h\le\omega(d)\le h+D_0\), and \(G\) as a principal submatrix of the plus matrix \(M(d)^{\mathsf T}\), with a suitable indexing and choice of primary generators. In particular every matrix with rank from zero to \(h-1\) satisfying the row-sum requirement can occur. The additional rows and columns change nullity by at most \(D_0\) and increase rank by at most \(2D_0\). For these represented integers the nullity is also a rational isogeny Selmer dimension. [Local Selmer comparison](cubic-residue-matrix.md)

Choose a sufficiently large fixed \(C_0\) and primes congruent to \(1\bmod9\) in \([Y/2,Y]\), with \(Y=\exp(C_0(h+1))\). Divide these primes into \(h\) disjoint pools of comparable size, and fix one primary generator for each prime. For a future pool \(\mathcal B\) and a proposed pivot \(\lambda\), the two cubic symbols \(U=(\pi/\lambda)_3,\ V=(\bar\pi/\lambda)_3\) determine \((c_{N\lambda}(N\pi),c_{N\pi}(N\lambda))\) by the invertible map \((u,v)\mapsto(u+v,u-v)\) on their logarithms. The character expansion for any required ordered pair of entries of \(G\) differs from that for \((0,0)\) only by factors of absolute value one. For each of the eight nonconstant terms the second moment over pivots is \(O_\epsilon(Y^{3/2+\epsilon}|\mathcal B|)\), by the [two-symbol estimate and its primal and dual large-sieve proofs](prime-factor-congruences.md). Thus outside \(O_\epsilon(Y^{3/2+\epsilon}/|\mathcal B|)\) exceptional pivots, all eight sums have magnitude at most \(|\mathcal B|/20\). Every prescribed ordered pair keeps at least \(|\mathcal B|/20\) choices. The initial pools have size \(\gg Y/(h\log Y)\), by the prime number theorem in the fixed progression. With \(C_0\) sufficiently large they all stay above \(Y^{0.9}\) during the \(h\) selections, since each loses a factor of at most 20 at each step. The union of the bad pivot sets over the at most \(h\) future pools is smaller than the current pool, for instance with \(\epsilon=1/100\). Hence primes \(p_1,\ldots,p_h\) can be chosen with every required off-diagonal entry. The diagonal entries follow from the row sums. [Heath-Brown, Theorem 2](https://ora.ox.ac.uk/objects/uuid%3A16c3966e-61cb-499d-839c-559b3794fcff) · [Baier and Young, Theorem 1.4](https://arxiv.org/pdf/0804.2233#page=3)

Put \(P=\prod_j p_j\le\exp(C_1(h+1)^2)\). Apply the [square-free, bounded-prime-factor construction and collision removal](represented-large-selmer.md) with this prescribed \(P\) and parameter \(X=(T/8)^{1/3}/P\). All of its estimates for adding a representation are uniform for \(X\ge P^{K_0}\) once \(K_0\) is a sufficiently large absolute constant. Our upper bound on \(h\), with \(c\) small, guarantees this. It gives \(\gg X^2/(P^{3/2}(\log X)^2)\) distinct, uniquely represented \(d=P\ell q(z)\), with \(\ell\equiv1\bmod9P\), \(q(z)\equiv27\bmod P\), and \(1+\Omega(q(z))\le D_0\). Since \(\ell q(z)\) is a cube modulo every \(p_j\), all the old diagonal entries are preserved, as are the off-diagonal entries. This proves (10) and the rank and nullity claims by adjoining at most \(D_0\) rows and columns.

In particular the zero matrix gives represented integers with \(\operatorname{rank}M(d)\le2D_0\) even when \(\omega(d)\gg\sqrt{\log d}\). To obtain bounded nullity instead, use the row-sum-zero matrix with its first row zero and row \(j\) equal to \(\boldsymbol e_1-\boldsymbol e_j\) for \(2\le j\le h\). It has rank \(h-1\). This gives uniquely represented cube-free integers with \(\nu(d)\le D_0+1\) and arbitrarily many prime factors. Equation (1) then bounds the elliptic ranks of these positive fibers uniformly, so a fixed logarithmic power bounds every cube multiple of every one of these \(d\).
