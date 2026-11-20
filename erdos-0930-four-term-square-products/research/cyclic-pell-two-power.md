# No new block-curve sections in the power-of-two Pell tower

Let \(K=\mathbb Q(\sqrt2)\), \(\beta=3+\sqrt8\), and let \(E\) denote the elliptic curve with quartic model \(\chi^2=(a^2-1)(a^2-9)\) and origin \((3,0)\). For every \(N=2^a,\ a\ge0\), and \(b\ne0\) in characteristic zero, let \(C_{N,b}\) be the smooth projective model of
\[
               W^2=b^4z^{4N}-34b^2z^{2N}+1 .
\]
Every morphism \(C_{N,b}\to E\), even over \(\overline{\mathbb Q}\) for algebraic \(b\), factors through
\[
           C_{N,b}\longrightarrow C_{1,1},\qquad
                         (z,W)\longmapsto (b z^N,W).
\]
For a morphism defined over a number field containing \(b\), the descended morphism is defined there as well. In particular no second independent rational section of the block twist appears on any of these covers. The Pell parameter for \(j=B+Nk\) is \(v=(b z^N-b^{-1}z^{-N})/(2\sqrt8)\) with \(b=\beta^B,\ z=\beta^k\). Adjoining \(\sqrt{v^2-1}\) gives precisely \(C_{N,b}\) over \(K\). On \(C_{1,1}\) the known degree-two isogeny to \(E\) generates the homomorphism group even over \(\overline{\mathbb Q}\). The assertion concerns sections over a function field. Individual Pell specializations can have independent points. [Original isogeny and its primitivity](mixed-geometry.md)

## Two reductions of a hyperelliptic Jacobian

We may scale \(z\) by an \(N\)-th root of \(b\) over \(\overline{\mathbb Q}\) and write \(C_N=C_{N,1}\). For \(N>1\) use the quotient \(\pi:C_N\to C_{N/2}\) given by \(z\mapsto z^2\). On a Jacobian write \(P_N=(\ker\pi_*)^0\) for the complementary abelian subvariety. The identity \(\pi_*\pi^*=[2]\) gives an isogeny
\[
                         J(C_N)\ \sim\ J(C_{N/2})\times P_N .
\]
The differential basis is \(\omega_i=z^{i-1}dz/W,\ 1\le i\le 2N-1\). The involution \(z\mapsto-z\) acts by \((-1)^i\). At primes \(q=7,17\) both the curves and their Jacobians have good reduction, and the odd-index differentials give precisely the part belonging to \(P_N\): the idempotent projecting to this part only requires division by 2. A geometric isogeny factor in characteristic zero remains an isogeny factor after extension and good reduction. The \(q\)-rank, the dimension of the geometric \(q\)-torsion over \(\mathbb F_q\), is additive under isogeny products. An ordinary abelian variety can have only ordinary isogeny factors, and an abelian variety of \(q\)-rank zero can have no ordinary elliptic factor.

For \(W^2=f(z)\) in odd characteristic \(q\), set \(c_j=[z^j]f(z)^{(q-1)/2}\). The Cartier operator sends \(\omega_j\) to \(\sum_i c_{qi-j}^{1/q}\omega_i\), and its stable rank on the differentials gives the \(q\)-rank. The coefficients below lie in the prime field. [Achter and Howe, §3](https://arxiv.org/pdf/1710.10726) · [Borges and Gonçalves, \(p\)-rank for Fermat-type curves](https://doi.org/10.1016/j.ffa.2024.102430)

**Every level \(N\ge8\).** At 17 let \(D=4N=2^s\), so \(s\ge5\). Then \(f(z)=z^D+1\) and \(1\le i\le D/2-1\). A nonzero coefficient requires \(17i\equiv j\bmod D\), leaving at most one target index for \(\omega_j\). The equality
\[
                  v_2\bigl(17^{2^{s-5}}-1\bigr)=s-1
\]
follows from repeated squaring, since each factor \(17^{2^h}+1\) has 2-adic valuation one. Therefore \(\langle17\rangle\bmod D\) contains \(1+D/2\). For every odd \(j\), the orbit under \(17^{-1}\) contains \(j+D/2\bmod D\). One member of this pair is outside the differential index range, so some Cartier iterate kills \(\omega_j\). Thus \(P_N\) has 17-rank zero. In contrast \(C_1\) at 17 has nonzero Hasse invariant \([z^{16}](z^4+1)^8=\binom84=70\bmod17\). Since \(E\) is geometrically isogenous to \(J(C_1)\), its ordinary reduction excludes it from \(P_N\) at every one of these levels.

**The levels \(N=2,4\).** At 7 the polynomial is \(z^{4N}+z^{2N}+1\), and the coefficients of its cube, in powers of \(z^{2N}\), are
\[
                         1,\ 3,\ 6,\ 0,\ 6,\ 3,\ 1 .
\]
For \(N=1\) the Hasse invariant is the middle coefficient, zero, so \(E\) is supersingular. For \(N=2\) the matrix on the odd indices 1 and 3 exchanges them with coefficients 3 and 3. For \(N=4\) it exchanges 1 and 7 with coefficients 1 and 1, and 3 and 5 with coefficients 6 and 6. Thus the entire complementary part at both levels is ordinary. It cannot contain the supersingular reduction of \(E\). This proves \(\operatorname{Hom}_{\overline{\mathbb Q}}(P_N,E)=0\) throughout the tower.

## Why the morphism descends without a multiplication factor

More generally suppose \(\pi:C_{N,b}\to C_{m,b}\) is given by \(z\mapsto z^{N/m}\) and \(\operatorname{Hom}((\ker\pi_*)^0,E)=0\) over the relevant base field. For any \(\phi:C_{N,b}\to E\), use the common rational point \((0,1)\) to subtract the constant \(\phi(0,1)\). The based map factors through the Jacobian. The isogeny decomposition gives \([h]\phi=\psi\circ\pi\) for some positive integer \(h\) and based morphism \(\psi:C_{m,b}\to E\). For every geometric deck transformation \(\tau:z\mapsto\zeta z\), the difference \(\phi\circ\tau-\phi\) now takes values in the finite group \(E[h]\). The source is connected and \(\tau\) fixes \((0,1)\), so the difference is identically zero. Thus \(\phi\) is invariant under the deck group and factors through its quotient. The factorization is unique because \(\pi\) is surjective, so Galois conjugation descends the resulting map to its field of definition. Adding back the constant proves the exact assertion for the original map.
