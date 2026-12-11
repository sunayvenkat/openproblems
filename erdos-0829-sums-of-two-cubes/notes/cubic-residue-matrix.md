# A cubic-residue matrix for primitive and imprimitive sums of two cubes

Let \(R_{\rm prim}(N)\) count ordered positive coprime pairs \(x^3+y^3=N>1\). List the split primes \(p_i\equiv1\pmod3\) dividing \(N\), with exponents \(e_i\). In \(\mathbb Z[\omega]\), where \(\omega^2+\omega+1=0\), choose one prime \(\pi_i\) over \(p_i\) with \(\pi_i\equiv1\bmod3\). Define \(c_i(z)\in\mathbb F_3\) by \((z/\pi_i)_3=\omega^{c_i(z)}\). For rational units modulo \(p_i\) this means raising to \((p_i-1)/3\) and using the image of \(\omega\) as generator. Put

\[
 M_{ij}=e_j c_j(p_i)\ (i\ne j),\qquad M_{ii}=-c_i(N/p_i^{e_i}),\qquad
 \gamma_i=(p_i-1)/3\bmod3,\qquad \nu(N)=\dim\ker M .
\]

**Primitive bound.** For an absolute constant \(C\),
\[
 R_{\rm prim}(N)\le C\,2.756^{\nu(N)}. \tag{1}
\]
When \(N\) is cube-free, this counts the full positive fiber. In particular (1) gives the conjectured logarithmic power on all cube-free inputs with \(\nu(N)=O(\log\log(3N))\). The matrix can have large nullity.

## The three local equations become one

Write \(s=x+y,\ \alpha=x+\omega y,\ \beta=\bar\alpha\). Then \(s\alpha\beta=N\) and \(s+\omega\alpha+\omega^2\beta=0\). At an inert prime dividing \(N\) only \(s\) has positive valuation. If \(3\mid N\), then \(v_3(s)\ge1\) and \(v_3(\alpha\beta)=1\), so \(v_3(N)\ge2\). Put \(\tau=\mathbf 1_{3\mid N},\ \lambda=1-\omega\), and \(c=3^{\max(0,v_3(N)-1)}\prod_{p\equiv2(3)}p^{v_p(N)}\). At \(\pi_i\) the factors \(s,\alpha,\beta\) are pairwise coprime: their differences are unit multiples of \(y\), and \(p_i\nmid xy\) by primitivity. Mark the factor divisible by \(\pi_i\) with the letter \(w_i=0,1,-1\), respectively. Unique factorization gives
\[
 s=c\prod_{w_j=0}p_j^{e_j},\qquad
 \alpha=\varepsilon\lambda^\tau
 \prod_{w_j=1}\pi_j^{e_j}\prod_{w_j=-1}\bar\pi_j^{e_j}.
\]
Here \(\varepsilon\) is an Eisenstein unit. With \(Z_0=s,\ Z_1=\omega\alpha,\ Z_2=\omega^2\beta\), the ratios \(Z_1/Z_2,\ Z_2/Z_0,\ Z_0/Z_1\) respectively reduce to \(-1\bmod\pi_i\) when \(w_i=0,1,-1\), so the relevant character exponent is zero.

Set \(x_j=c_i(\pi_j),y_j=c_i(\bar\pi_j)\) for \(j\ne i\). The contribution from \(j\), divided formally into \(e_j\) copies, is given by the following table in \(\mathbb F_3\).

| \(w_i\) | \(w_j=0\) | \(w_j=1\) | \(w_j=-1\) |
| --- | --- | --- | --- |
| \(0\) | \(0\) | \(x_j-y_j\) | \(y_j-x_j\) |
| \(1\) | \(-x_j-y_j\) | \(y_j\) | \(x_j\) |
| \(-1\) | \(x_j+y_j\) | \(-x_j\) | \(-y_j\) |

Every entry is \((x_j-y_j)w_j-(x_j+y_j)w_i\). The self contribution from \(\pi_i,\bar\pi_i\) is \(e_i c_i(\bar\pi_i)w_i=0\) by cubic reciprocity and conjugation. The unit and fixed anchors contribute
\[
 -c_i\big(\omega\varepsilon(\bar\lambda/\lambda)^\tau\big)-c_i(3^\tau c)w_i .
\]
For example the three constant terms before collecting \(w_i\) are \(2c_i(\omega\varepsilon)+\tau c_i(\lambda/\bar\lambda)\), \(-c_i(\omega\varepsilon)+\tau c_i(\bar\lambda)-c_i(c)\), and \(-c_i(\omega\varepsilon)-\tau c_i(\lambda)+c_i(c)\). Use \(\lambda\bar\lambda=3\) and \(3^\tau c=\prod_{p\not\equiv1(3)}p^{v_p(N)}\). Reciprocity gives \(c_i(\pi_j)=c_j(\pi_i)\) and \(c_i(\bar\pi_j)=-c_j(\bar\pi_i)\), hence \(x_j-y_j=c_j(p_i)\). Finally \(\bar\lambda/\lambda=-\omega^2\), so for one common \(k\in\mathbb F_3\) the equations are
\[
 M w=k\gamma,\qquad \omega\varepsilon(\bar\lambda/\lambda)^\tau=\pm\omega^k. \tag{2}
\]
Conjugating the chosen prime above \(p_i\) changes the sign of column \(i\) and of \(w_i\). This leaves (2) unchanged. The reciprocity statements, including the conjugate-prime identity, are classical. [Selmer, §9.1, especially (9.1.2), (9.1.5) and (9.1.6)](https://archive.ymsc.tsinghua.edu.cn/pacm_download/117/5734-11511_2006_Article_BF02395746.pdf)

For (1), choose \(k\) and, if \(9\mid N\), fix the residue \(-x/y\bmod3^{v_3(N)}\). There are at most two choices in the latter case since \(v_3(x+y)=v_3(N)-1\). At every split prime the letter is precisely the exponent of the unique Hensel lift of \(\omega\bmod\pi_i\) in the root \(-x/y\bmod p_i^{e_i}\). At inert primes this root is one. Thus the words in the chosen class distinguish the full roots modulo \(N\). Equal roots yield equal positive pairs: the cross determinant is a multiple of \(N\) of absolute value below \(N\), and the two fractions are reduced. For any three words summing to zero, the product of their full roots is one, also at three because the fixed root has cube one. Therefore \(N\mid x_1x_2x_3+y_1y_2y_3\). Hölder bounds this strictly positive integer by \(N\), with equality only when all three ordered pairs coincide. The words in each affine space (2) form a cap, which retains this property when translated into \(\mathbb F_3^{\nu(N)}\). The cap-set bound gives (1) after at most six choices. [Ellenberg and Gijswijt](https://annals.math.princeton.edu/2017/185-1/p08)

## The square-free all-split case and classical isogeny descent

Suppose \(n=\prod_{i=1}^h p_i>1\) is square-free. Then \(M=A^{\mathsf T}\), where \(A_{ij}=c_i(p_j)\) off the diagonal and the diagonal makes every row sum zero. Here \(s\equiv1\bmod3\), and \(\alpha=s+(\omega-1)y\equiv1+(\omega-1)y\bmod3\). The three units reducing to one modulo \(\lambda\) are \(1,\omega,\omega^2\). Thus \(\varepsilon=\omega^{y\bmod3}\) and \(k=1+y\bmod3\). Cubes modulo nine show that \(n\equiv4\bmod9\) is impossible, \(n\equiv7\bmod9\) requires \(k=0\), and \(n\equiv1\bmod9\) requires \(k=1\) or \(-1\).

Let \(\psi:E_{-432n^2}\longrightarrow E_{16n^2}\) be dual to the quotient of \(E_{16n^2}:Y^2=X^3+(4n)^2\) by its rational order-three subgroup. For this isogeny the rational Kummer classes \(b\in\mathbb Q^\times/\mathbb Q^{\times3}\) have diagonal coverings \(bX^3+b^{-1}Y^3=n Z^3\). Indeed the sum of the two cubic terms in the standard formula is \(8n\) times a cube, and \(8\) is itself a cube. [Cohen and Pazuki, Theorem 3.1 and §5](https://arxiv.org/html/0903.4963v3#S3)

If \(q\nmid n\), a locally soluble covering requires \(v_q(b)=0\bmod3\); otherwise the three coefficient valuations are distinct modulo three and the minimum term valuation cannot cancel. Take \(b=\prod p_i^{v_i}\) with \(v_i\in\{0,1,-1\}\). At \(p_i\) let \(b'=b/p_i^{v_i}\) and \(n'=n/p_i\). For \(v_i=0,1,-1\), the respective local tests are \(c_i(b')=0,\ c_i(b'/n')=0,\ c_i(b'n')=0\). This follows by comparing the lowest valuations and reducing their unit parts. Conversely, each test suffices by setting the third, second, or first coordinate to zero, respectively, and lifting the required unit cube. Hence the complete system at the primes dividing \(n\) is \(Av=0\). Away from \(3n\) the diagonal cubic has smooth reduction and a point over the residue field by the genus-one Hasse bound; Hensel lifts it. A real point always exists.

At three the possible unit classes have order three as a group. If \(n\equiv4,7\bmod9\), the globally soluble class \(b=n\) generates this group, so the local condition holds automatically. If \(n\equiv1\bmod9\), a unit \(b\equiv1\bmod3\) must be \(1\bmod9\): for \(b\equiv4,7\bmod9\), the possible nonzero-coordinate sums \(\pm b,\pm b^{-1},\pm b\pm b^{-1}\) never equal \(0,1,-1\bmod9\). This contradicts primitivity of the local projective coordinates. Conversely \(b\equiv1\bmod9\) is a local cube. Thus
\[
 \operatorname{Sel}^{\psi}(E_{-432n^2}/\mathbb Q)
 \simeq
 \begin{cases}
 \ker A,&n\equiv4,7\bmod9,\\
 \ker A\cap\gamma^\perp,&n\equiv1\bmod9.
 \end{cases}
\]
In the last case an actual integer representation requires \(Mw=\pm\gamma\), which forces \(\gamma\in\operatorname{im}A^{\mathsf T}=(\ker A)^\perp\). Consequently \(\nu(n)\) equals this single isogeny Selmer dimension for every represented \(n\) in this family. The matrix computation uses classical local descent. The restriction on actual integral words comes from the exact factorization and real cap argument above.

## Aggregation across all coordinate gcds

Write \(n=dm^3\) with \(d\) cube-free, and write an actual pair as \(A=gx,B=gy\) with \(g=\gcd(A,B)\) and \(v=m/g\). The reduced pair represents \(N=dv^3\). Let \(I=\{q\mid d:q\equiv1\bmod3\}\), \(t_q=v_q(d)\), \(u_p=v_p(m)\), and take \(M_0=M(d)\) from the displayed definition, even when \(d\) itself has no primitive pair. Fix \(w\in\mathbb F_3^I\) and \(k\in\mathbb F_3\) such that \(M_0w=k\gamma_I\). For each split \(p\mid m,\ p\nmid d\) put
\[
 L_p=\sum_{q\in I}t_q c_q(p)w_q-k(p-1)/3,\qquad c_p^*=c_p(d).
\]
For \(j=v_p(v)>0\), the row of (2) at \(p\) is \(c_p^*w_p=L_p\). In the active rows, the columns of the split primes outside \(d\) vanish off the diagonal because their exponents in \(N\) are multiples of three. The remaining coefficients depend only on \(d\). This proves the claimed fixed active system simultaneously for every divisor \(v\).

The ratio \(\alpha/\bar\alpha\) determines the rational direction \(A:B\) by an invertible fractional linear map and hence the ordered point at \(n\). Its precise factorization is
\[
 \frac{\alpha}{\bar\alpha}=(-1)^\tau\omega^{1+2k}
 \prod_{\substack{p\mid N\\p\equiv1(3)}}
  (\pi_p/\bar\pi_p)^{v_p(N)w_p}.
\]
Indeed \(\lambda/\bar\lambda=-\omega\) and (2) determines the square of the unit. The following table counts possible exponents in this expression as the divisor \(v\) varies over *all* divisors of \(m\).

| Prime | Number of choices |
| --- | ---: |
| \(q\in I,\ w_q=0\) | \(1\) |
| \(q\in I,\ w_q\ne0\) | \(1+u_q\) |
| \(p\mid m,\ p\nmid d,\ p\equiv1(3),\ c_p^*\ne0,\ L_p=0\) | \(1\) |
| Same, \(c_p^*\ne0,\ L_p\ne0\) | \(1+u_p\) |
| Same, \(c_p^*=0,\ L_p\ne0\) | \(1\) |
| Same, \(c_p^*=0,\ L_p=0\) | \(1+2u_p\) |
| Inert primes and three | \(1\) |

For the third row, a positive \(j\) forces branch zero and the ratio exponent still vanishes. For the fifth row, a positive \(j\) is impossible. For the fourth row, the sign is fixed whenever \(j>0\). The sixth row has the possible exponents \(0,\pm3,\ldots,\pm3u_p\). Define \(B(w,k)\) as the product of the table entries. Then the **full fiber** satisfies
\[
 R(dm^3)\ \le\ 2\!\!\sum_{k\in\mathbb F_3}\ 
 \sum_{\substack{w\in\mathbb F_3^I\\M_0w=k\gamma_I}} B(w,k). \tag{3}
\]
The factor two allows either \(\tau\) when three divides \(m\) but not \(d\). This bound involves no sum over divisors of \(m\). In particular if \(m\) has only inert and ramified prime factors, \(R(dm^3)\le 6\cdot3^{\nu(d)}\), uniformly over all such multipliers and for arbitrarily many split prime factors of \(d\). More generally, even when the number of split prime factors of \(m\) is unbounded, the table assigns no cost to primes forced into the rational branch, or excluded from the reduced denominator. When many split primes qualify for the last nontrivial row, the product in (3) can still exceed every fixed power of \(\log n\).

For \(d\ne2\) there is also a bound for each fixed \((w,k)\) independent of all exponents \(u_p\). Let \(E(w,k)\) consist of the primes \(p\mid m,\ p\nmid d,\ p\equiv1\bmod3\) for which either \(c_p^*\ne0,\ L_p\ne0\) or \(c_p^*=L_p=0\). Put \(a(w)=|\{q\in I:q\mid m,\ w_q\ne0\}|\). Let \(K_d=\mathbb Q(\sqrt[3]{d/2})\), \(H_d=|\operatorname{Cl}(K_d)[2]|\), and let \(k_d(p)\) count its primes above \(p\). For absolute constants \(C_0,C_1,C_2\) the size of this part of the full fiber is at most
\[
 \min\left\{2B(w,k),\
 C_0 2^{a(w)}H_d^{C_1}
 \prod_{p\in E(w,k)}(1+C_2^{k_d(p)-1})\right\}. \tag{4}
\]
Indeed, on \(F_d\) consider the square class of \(s'=(x+y)/v\). At an active \(q\in I\), with \(j=v_q(v)\), its valuation is \(t_q+2j\) when \(w_q=0\), and \(-j\) otherwise. Thus only the \(a(w)\) active primes can contribute a choice of parity. For \(p\notin I\) split and outside \(E(w,k)\), either \(j=0\) or the forced branch is neutral, in which case \(v_p(s')=2j\). The parity at each inert prime is fixed by \(d\), and there are at most two choices at three. In the genus-two squareclass argument, primes over \(q\mid d,\ q>3\) contribute no extra Selmer dimensions since they are totally ramified in \(K_d\). A chosen odd parity at \(p\in E(w,k)\) costs at most \(C_2^{k_d(p)-1}\). Summing the point bounds for the individual genus-two twists gives (4). The minimum can be taken separately for every part before summing. [Genus-two curves, their split Jacobians and the rank estimates](denominator-squareclasses.md)

## Cube multipliers that preserve every representation

**Theorem.** Fix any \(N=d m_0^3\) with \(d>1\) cube-free. There is an explicit set of primes \(\mathcal S_N\) of natural density

\[
 \frac12+\frac{1}{3^{s+1}},\qquad
 s=\dim_{\mathbb F_3}\{(w,k): M(d)w=k\gamma\},
\]

such that for **every** \(m\) supported on \(\mathcal S_N\), the map \((x,y)\mapsto(mx,my)\) is a bijection from the nonnegative representations of \(N\) onto those of \(Nm^3\). In particular \(R(Nm^3)=R(N)\) simultaneously for all choices of exponents and all numbers of prime factors. For a cube \(N\), Fermat's theorem for exponent three gives the same conclusion for every multiplier.

Here is the prime test. Exclude primes dividing \(3N\) and those at most \((4N)^{1/6}\). Keep every remaining prime \(p\equiv2\bmod3\). For \(p\equiv1\bmod3\), keep it when \(d\) is a noncube modulo \(p\) and \(L_p(w,k)=0\) for every \((w,k)\) in the displayed space, using the linear form from (3). It is enough to test a basis. A simpler sufficient test is \(p\equiv1\bmod 9\prod_{q\in I}q\) and \(d\) a noncube modulo \(p\).

To prove the bijection, let \(A,B\) be a representation of \(Nm^3\) and divide by their coordinate gcd \(g\). The resulting primitive \(x,y\) satisfy \(x^3+y^3=d(vu)^3\), where \(v\mid m_0,\ u\mid m\) and \(vu=m_0m/g\). There are no zero coordinates because \(d>1\). At every \(p\mid u\), the factor \(x+y\) contains the entire \(p\)-power of \(d(vu)^3\). This holds directly for inert primes. At a kept split prime the equation \(c_p(d)w_p=L_p(w,k)\) forces the neutral letter. Hence \(x+y=u^3 t\) with \(t\) a positive integer and

\[
 t(x^2-xy+y^2)=dv^3,\qquad
 u^6t^3\le 4dv^3\le4N .
\]

The inequality follows from \(4(x^2-xy+y^2)=(x+y)^2+3(x-y)^2\). Every prime of \(u\) would exceed \((4N)^{1/6}\), which forces \(u=1\). Therefore \(m\mid g\), and division of \(A,B\) by \(m\) proves surjectivity.

For the density, extend \(\gamma_9(p)=(p-1)/3\bmod3\) on primes \(p\equiv1\bmod3\) to the cubic Dirichlet character exponent on \((\mathbb Z/9)^\times/\{\pm1\}\), taking the representative \(1,4,7\). Each \((w,k)\) gives the character with exponent \(\sum_{q\in I}v_q(d)w_q c_q(p)-k\gamma_9(p)\). The exponents \(v_q(d)\) are nonzero modulo three. The characters at the distinct moduli \(q\) and \(9\) are independent by the Chinese remainder theorem, so this \(s\)-dimensional collection cuts out an abelian extension of degree \(3^s\). Its compositum \(F\) with \(\mathbb Q(\omega)\) has degree \(2\cdot3^s\). A prime splitting in \(F\) satisfies all the required linear equations and is \(1\bmod3\).

The real pure cubic field \(\mathbb Q(\sqrt[3]d)\) is non-Galois and cannot be a subfield of the abelian extension \(F/\mathbb Q\). Thus \(F(\sqrt[3]d)/F\) has degree three. The extension over \(\mathbb Q\) is Galois since \(F\) contains \(\omega\). The two nonidentity elements of its relative order-three subgroup form a union of conjugacy classes. Their unramified rational primes split in \(F\) and give a noncube \(d\bmod p\). Chebotarev gives them density \(2/(6\cdot3^s)\). The inert primes supply the additional \(1/2\), and the finite exceptions preserve natural density. [Chebotarev and the splitting interpretation](https://msp.org/ant/2019/13-5/ant-v13-n5-p02-s.pdf)

Small primes in the same residue classes admit an exact truncation. Keep the exclusion \(p\mid3N\) and drop the size cutoff. Put \(T=(4N)^{1/6}\) and let \(D\) be the product, over the eligible primes \(p\le T\), of the largest power of \(p\) at most \(T\). The same proof gives \(u\le T\), hence \(u\mid\gcd(m,D)\). Every pair on \(Nm^3\) therefore descends by scaling to \(N\gcd(m,D)^3\), and conversely. In particular

\[
 R(Nm^3)=R\big(N\gcd(m,D)^3\big)
\]

for all such \(m\).

One may further restrict the character test to the pairs \((w,k)\) realized by rational points on \(F_d\), putting \(O\) at the zero vector. These form a subspace \(W\) of dimension at most the rational rank \(r_d\). Indeed, for \(x^3+y^3=d\), put \(s'=x+y,\ \alpha'=x+\omega y,\ \beta'=\bar\alpha'\). In Weierstrass coordinates \(Y=36d(x-y)/s'\),

\[
 Y-12d\sqrt{-3}=(2(1-\omega)\beta')^3(-\omega^2\alpha'/\beta').
\]

The class of the left side modulo cubes is the ordinary \(3\)-isogeny descent homomorphism, with value one at \(O\). Formula (2) and the ratio factorization above identify its class with \(\omega^{2k}\prod_{q\in I}(\pi_q/\bar\pi_q)^{v_q(d)w_q}\). The valuations at the split primes recover \(w\), and \(\omega\) is not a cube in \(\mathbb Q(\omega)\), so the remaining unit class recovers \(k\). The cubic has no rational point of order three for noncube \(d\), since its rational flexes consist only of \(O\). Thus its rational group modulo three has dimension \(r_d\), bounding the image dimension. Replacing \(s\) by \(\dim W\) gives a set of density \(1/2+3^{-1-\dim W}\ge1/2+3^{-1-r_d}\). The matrix version above can be used without computing the Mordell–Weil group. [Cohen and Pazuki, §2](https://arxiv.org/abs/0903.4963)

For \(N=1729\) one has \(s=2\) and total density \(1/2+1/27\). The split primes \(139,223\) both pass the test. In particular \(1729\cdot139^{3i}223^{3j}\) has exactly the two unordered pairs obtained by scaling \((1,12)\) and \((9,10)\), for all \(i,j\ge0\).

## Exact checks

At \(1729=7\cdot13\cdot19\), take the images of \(\omega\) to be \(2,3,7\), respectively. Then
\[
 M=\begin{pmatrix}1&2&0\\0&2&2\\2&2&1\end{pmatrix},\qquad
 \gamma=(2,1,0)^{\mathsf T},\qquad \nu=1 .
\]
Each of the two affine lines \(Mw=\pm\gamma\) contains at most two members of a cap. The ordered pairs \((1,12),(12,1),(9,10),(10,9)\) attain that upper bound of four. The words are \((-1,0,-1),(1,0,1),(-1,1,0),(1,-1,0)\), respectively.

The [Node validator](../code/check_829_cubic_residues.mjs) checked the exact phase, every matrix row, and the full Eisenstein ratio by division-free multiplication for all 14,400 ordered inputs \(1\le A,B\le120\) after removing their gcd. This includes 3,608 ramified inputs and 42 forced, 34 free occurrences of split primes with exponent divisible by three. Exhaustive searches of two additional complete positive fibers give the following unordered coordinates. Both orderings passed the residue checks. Formula (3), using only the possible ramified signs, gives respective ordered upper bounds of 30 and 54; both actual ordered counts are six.

| \(n\) | \((A,B)\) | \(\gcd(A,B)\) | Reduced \(v\) | \(\nu(dv^3)\) |
| ---: | ---: | ---: | ---: | ---: |
| \(175959000\) | \((70,560),(198,552),(315,525)\) | \(70,6,105\) | \(3,35,2\) | \(1,1,1\) |
| \(119824488\) | \((11,493),(90,492),(346,428)\) | \(1,6,2\) | \(6,1,3\) | \(2,2,2\) |
