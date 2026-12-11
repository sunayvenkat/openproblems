# Removing ramified prime classes from the pure cubic descent

Let \(d>2\) be cube-free, \(K=\mathbb Q(\theta)\), \(\theta^3=d\), \(t=\omega(d)\), and \(\rho=\dim_{\mathbb F_3}\mathrm{Cl}(K)[3]\), for the ordinary ideal class group. Set

\[
 e(d)=
 \begin{cases}
     \rho-t+1,&3\nmid d,\ d\not\equiv\pm1\pmod9,\\
     \rho-t+2,&\text{otherwise}.
 \end{cases}
\]

Write \(C_3(n)\) for the maximum size of an affine cap in \(\mathbb F_3^n\), a set containing no three distinct elements with sum zero. **For every cube-free \(d>2\), the number \(M(d)\) of ordered positive representations as a sum of two cubes satisfies**

\[
                    M(d)\le C_3(e(d))\ll 2.756^{e(d)}.                \tag{1}
\]

A represented \(d\) requires \(e(d)\ge1\). When \(e(d)=1,2,3\), there are respectively at most \(1,2,4\) unordered positive pairs. Thus a fixed logarithmic power follows whenever \(\rho-\omega(d)=O(\log\log d)\), even when arbitrarily many ramified primes are \(1\bmod9\) or the field has many cyclic class-group factors divisible by nine. The previous pure-cubic genus condition involves the images of the order-three classes under independent characters; (1) instead removes the rational prime classes before projecting the descent. [Earlier genus bound](cubic-genus-obstruction.md) · [Cap-set bound of Ellenberg and Gijswijt](https://annals.math.princeton.edu/2017/185-1/p08)

## An explicit change between the two cubic Kummer classes

Put \(k=\mathbb Q(\omega)\), \(\omega^2+\omega+1=0\), \(L=Kk\). Let \(\sigma\in\operatorname{Gal}(L/k)\) send \(\theta\) to \(\omega\theta\). Take a rational point \(P=(a/q,b/q)\) of \(F_d:u^3+v^3=d\), in coprime projective coordinates. All of \(a,b,q\) are pairwise coprime and the affine variables \(a,b,a+b\) are nonzero for \(d>2\). Write \(T=\theta q,\ s=a+b,\ \alpha=a+\omega b\). Define

\[
 z(P)=\frac{T-a}{3s}\in K^\times,\qquad
 f(P)=-\omega^2\frac{a+\omega b}{a+\bar\omega b}\in k^\times .
\]

The second expression is the dual 3-isogeny Kummer class modulo cubes. Let

\[
 J(P)=\frac{T(a+\omega b-\omega T)}
                {(a+b-T)(a+\omega b)} .
\]

Then the following identity holds in \(L\).

\[
                \frac{\sigma z(P)}{z(P)}=-f(P)J(P)^3.                \tag{2}
\]

It can be checked by multiplication with \(T^3=a^3+b^3\) and \(\omega^2+\omega+1=0\). For a geometric verification on the projective cubic over \(L\), let \(A=(\theta,0), A'=(\omega\theta,0)\), \(I=[-\omega:1:0]\), \(\bar I=[-\bar\omega:1:0]\), and \(O=[-1:1:0]\). The function \(\sigma z/z\) has divisor \(3(A')-3(A)\); \(f\) has divisor \(3(I)-3(\bar I)\). The linear forms \(a+\omega b-\omega T\) and \(a+b-T\) vanish respectively at \(\{A',-A,I\}\) and \(\{A,-A,O\}\). Multiplying their ratio by \(T/(a+\omega b)\) gives divisor \((A')-(A)-(I)+(\bar I)\). At \(O\) the values of \(\sigma z/z,f,J\) are \(1,1,-1\), determining the sign. [Isogeny Kummer normalization](Cassels%E2%80%93Tate%20constraints%20on%20primitive%20cube%20pairs.md#the-class-of-an-individual-representation)

An anti-invariant class in \(k^\times/k^{\times3}\) stays distinct on restriction to \(L\). The kernel of restriction is \(\langle[d]\rangle\), which is fixed by complex conjugation: if \(y\in L\) has cube in \(k\), then \(\sigma y/y\) is a cube root of unity, so \(y\in k\), \(k\theta\), or \(k\theta^2\). The anti-invariant subspace has trivial intersection with that line. In particular (2) recovers \([f(P)]\) from the class of \(z(P)\) modulo \(\mathbb Q^\times K^{\times3}\). The normalization \(3s\) in \(z(P)\) therefore has no cost for this global projection.

## The ideal-class dimension

Let \(V\subset K^\times/K^{\times3}\) consist of classes of cube norm whose valuations are divisible by three away from the places above three. The class of \(z(P)\) belongs to \(V\). Its norm is \((b/(3s))^3\). Away from three, \(T-a\) is a unit at every place over \(p\mid dq\). At a remaining prime, divisibility determines the unique unramified degree-one prime where \(\theta\equiv a/q\); the polynomial for \(\theta\) has unit discriminant there, and the valuation equals the valuation of the norm \(b^3\). For \(p\mid s\), \(p\ne3\), the other factors of \(a^3+b^3\) are units, so \(v_p(s)=v_p(d)+3v_p(q)\). A prime dividing \(d\) is totally ramified in \(K\), since \(v_p(\theta)=v_p(d)/3\) has denominator three. The valuations of \(s\) in \(K\) therefore also vanish modulo three away from three.

Classes with all valuations divisible by three have dimension \(\rho+1\). Dividing the principal ideal by three on valuations maps onto \(\mathrm{Cl}(K)[3]\); its kernel is \(\mathcal O_K^\times/\mathcal O_K^{\times3}\), of dimension one by the signature \((1,1)\). All these classes have cube norm, since the rational prime valuations of their norm are multiples of three and both signs are cubes. [Dirichlet's unit theorem](https://kconrad.math.uconn.edu/blurbs/gradnumthy/unittheorem.pdf)

If \(3\mid d\), the place above three is totally ramified by the same valuation argument. If \(3\nmid d\) and \(d\not\equiv\pm1\bmod9\), the polynomial \(X^3-d\) has no root in \(\mathbb Q_3\), and cannot acquire a root in the unramified cubic extension: its putative residue is \(\pm1\), and cubing a unit of this residue gives \(\pm1\bmod9\). Thus three is totally ramified again. In either case the residue degree is one, so the cube norm forces the remaining valuation to vanish modulo three. When \(d\equiv\pm1\bmod9\), \(d\) is a 3-adic cube and \(K\otimes\mathbb Q_3=\mathbb Q_3\times\mathbb Q_3(\omega)\). Both residue degrees are one. The cube norm permits at most one dimension of valuation patterns modulo three. Consequently \(\dim V\le\rho+1+\mathbf 1_{\{d\equiv\pm1\bmod9\}}\).

Every rational \(\ell\mid3d\) lies in \(V\). The rational classes of these primes span a space \(D\) of dimension \(\omega(3d)-1\). Indeed a rational number with cube root \(y\in K\) has \(y=c\theta^j\) by the eigenvector argument above; \(y\) real forces \(c\in k\cap\mathbb R=\mathbb Q\). Hence the multiplicative vector of exponents of \(d\) is their only relation modulo cubes. In the split case the additional place pattern is absorbed by the rational class of three, with valuation vector \((1,2)\). These dimension calculations give

\[
                 \dim(V/D)\le e(d).
\]

The map \([z]\mapsto[\sigma z/z]\) kills \(D\). Thus all \([f(P)]\), simultaneously over all denominators, span a ternary space of dimension at most \(e(d)\). For classical pure-cubic class-group structure and the direct relation of binomial cubes to the isogenous Mordell curve, see [Gerth](https://www.cambridge.org/core/journals/bulletin-of-the-australian-mathematical-society/article/on-3class-groups-of-certain-pure-cubic-fields/BC6A096878CB4BB59C5D97304F35A159) and [Lemmermeyer, §6](https://www.numdam.org/item/10.5802/jtnb.817.pdf#page=13).

For integral primitive points, at each split \(p\mid d\) take the label \(w_p=0,1,-1\) according as the fixed place above \(p\) divides \(s,\alpha,\bar\alpha\). Valuation gives \(v_{\pi_p}(f)=v_p(d)w_p\bmod3\), hence these labels are linear functions of the Eisenstein class. At inert primes the sole possible root \(-a/b\) is one. At nine its digit is also linear on the Eisenstein class: after normalizing its residue at \(\lambda=1-\omega\) to one, write \(f\equiv1+k_0\lambda\bmod\lambda^2\). If \(9\mid d\), then \(-a/b\equiv1+3k_0\bmod9\). If \(3\parallel d\) there are no integral representations. [The ramified digit](Cassels%E2%80%93Tate%20constraints%20on%20primitive%20cube%20pairs.md#all-cube-free-inputs-with-the-inert-primes-counted-explicitly)

Equal full roots force \(d\mid ab'-a'b\), so the primitive pairs are equal by the strict determinant bound. Three words summing to zero force \(d\mid a_1a_2a_3+b_1b_2b_3\). Hölder's inequality bounds this positive integer by \(d\), with equality only for identical pairs. The zero word is impossible: if \(3\nmid d\), it gives \(s=d\) and \(s^3\le4d\), and if \(9\mid d\) the ramified digit is nonzero. The words of reversed pairs are negatives, hence the unordered pairs form a projective cap in vector space dimension at most \(e(d)\). This proves (1) and its small-dimensional consequences. [Full modular roots and cap proof](crt-lifts.md#lifts-of-the-modular-roots)

## Primes occurring only in the multiplier

Let \(N=dq^3\) and count ordered primitive pairs by \(M(N)\). Among split primes \(p\mid q,\ p\nmid3d\) for which \(d\) is a cube modulo \(p\), put the primes \(4,7\bmod9\) in \(\mathcal P\) and those \(1\bmod9\) in \(\mathcal B\). For \(p\in\mathcal P\) choose a generator \(\omega_p\) of the cubic roots and write \(c_p(x)\) for the exponent of \(x^{(p-1)/3}\) with that generator. Form the rectangular matrix

\[
                   H=(c_p(\ell))_{p\in\mathcal P,\ \ell\mid3d}.
\]

Then

\[
        M(N)\le 3^{\mathbf1_{3\mid N}}\,
                   C_3\!\left(e(d)+\operatorname{rank}H+|\mathcal B|\right). \tag{3}
\]

For example arbitrarily many multiplier primes in \(\mathcal P\) cost no dimension when every \(\ell\mid3d\) is a cube at those primes.

**Proof.** At a pure multiplier prime put \(-a/b\equiv\omega_p^{w_p}\bmod p\). When \(d\) is not a local cube, the Eisenstein class already determines \(w_p\): at a chosen split place \(f(P)\) is locally \(d^{w_p}\) modulo cubes. At \(w_p=0\) the residue is one. At \(w_p=1\) the equivalent representative \(12(3-\sqrt{-3})d\,\bar\alpha/s\) gives \(f(P)/d\) a cube unit, and negation gives the inverse class when \(w_p=-1\). [Local first isogeny calculation](Cassels%E2%80%93Tate%20constraints%20on%20primitive%20cube%20pairs.md#all-cube-free-inputs-with-the-inert-primes-counted-explicitly)

For \(p\in\mathcal P\cup\mathcal B\), \(K\) splits completely at \(p\). At any place over \(p\) one has

\[
                       [z(P)]_p=[\omega_p^{-w_p}]
                       \quad\text{in }\mathbb Q_p^\times/\mathbb Q_p^{\times3}.       \tag{4}
\]

For \(w_p=1\), the unit \(z\) reduces to \(\omega_p/[3(1-\omega_p)]=-\omega_p^2/(1-\omega_p)^3\) in the residue field. Replacing \(\omega_p\) with its inverse handles \(w_p=-1\). For \(w_p=0\), set \(j=v_p(q)\), \(q'=q/p^j\), \(s'=s/p^{3j}\). Then \(d q'^3\equiv3b^2s'\bmod p\), so the unit part of \(z\) reduces to \(b/(3s')\equiv b^3/(d q'^3)\), a cube. Hensel's lemma upgrades the residue computations to local cube classes. Thus the digit is read precisely when \(p\not\equiv1\bmod9\).

Augment \([z]\mapsto[\sigma z/z]\) on \(V\) by the local unit character at one place over each \(p\in\mathcal P\). Cubes remove the valuations there, so these are linear functions on \(V\). On \(D\) the first component vanishes and the remaining components have matrix \(H\). The joint image has dimension at most \(\dim(V/D)+\operatorname{rank}H\). The \(|\mathcal B|\) digits can be adjoined freely, and at three one partitions by the at most three possible roots modulo the full power. The same cap argument within each part proves (3). For fixed \(d\), Chebotarev gives infinitely many pure primes for which \(d\) and all \(\ell\mid3d\) are cubes while \(p\not\equiv1\bmod9\): in \(k^\times/k^{\times3}\) the class of \(\omega\) is anti-invariant and independent of the classes of rational primes. Prescribe trivial Frobenius on their cube roots over \(k\) and nontrivial Frobenius on a cube root of \(\omega\). Both inverse Frobenius choices have the required properties over \(\mathbb Q\).

## Exact checks

PARI/GP 2.17.4 gave the following class-group invariant factors; in each line \(\texttt{bnfcertify}\) returned \(1\). This command reproduces them.

~~~~gp
for(i=1,2, d=[1729,5520697][i]; K=bnfinit(x^3-d,1); print([d,K.cyc,bnfcertify(K)]))
~~~~

| \(d\) | Factorization | Invariant factors | \(e(d)\) | Unordered pairs |
| --- | --- | --- | --- | --- |
| \(1729\) | \(7\cdot13\cdot19\) | \(18,3,3\) | 2 | \(\{1,12\},\{9,10\}\) |
| \(5\,520\,697\) | \(7\cdot13\cdot19\cdot31\cdot103\) | \(3,3,3,3,3\) | 1 | \(\{41,176\}\) |

The pointwise bound and the displayed representations prove completeness in both rows. In the second row three is totally ramified. [PARI number-field routines](https://pari.math.u-bordeaux.fr/dochtml/html/General_number_fields.html#bnfcertify)

Conversely, the cube-free integer \(d=2\,724\,248\,230\,569\,896\,697\,541\) has ten distinct split prime factors and is \(1\bmod9\). At \(p=7,19,61\) take cubic roots \(2,7,13\). The three points \((10230894,11824693),(8518752,12818077),(3515718,13891669)\) give the columns of

\[
                  \begin{pmatrix}1&2&2\\2&0&2\\0&1&0\end{pmatrix},
\]

whose determinant is \(2\bmod3\). Therefore its pure cubic field has **3-class rank at least eleven**. [Exact pairs and prime factorization](secants.md#infinitely-many-genuine-parallelograms-with-four-positive-coprime-pairs)

The sign in (2) was checked by multiplication in the basis \(1,\omega,\theta,\omega\theta,\theta^2,\omega\theta^2\) for all \(1\le a\le11,1\le b\le14,\ q=1\), and for \((a,b,q)=(1,19,7),(17,90,19)\). In the first multiplier example \(d=20,\ p=7,\ \omega_p=2,\ w_p=-1\); the unit \(z\) reduces to \(5\), whose ratio to \(\omega_p\) is \(-1\), a cube. In the second \(d=107,\ p=19\); \(z\) reduces to \(-1\) and both nonidentity cubic roots are cubes, as (4) predicts.

## An infinite family with class-group excess

There are cube-free \(d\) with arbitrarily many split prime factors and \(\rho\ge\omega(d)+1\) for which a single multiple \(dq^3\) has four distinct positive primitive pairs. Use the four-pair genus-one family through the preceding seed. In sufficiently small neighborhoods at \(7,19,61\), the three valuations of \(N\) stay equal to one and the three rows above remain fixed. The positive real arc and the finite local conditions ensuring all four pairs are primitive remain available. Each such neighborhood containing an admissible rational parameter contains infinitely many: a finite-index subgroup of the parameter Mordell–Weil group preserves the local conditions, and the irrational rotation from any infinite-order point of the real identity component returns infinitely often to the open arc. For every resulting specialization the three labels come from the core, so (2) gives \(3\le e(d)\), including when other primes divide \(q\). [Parameter family and local conditions](secants.md#infinitely-many-genuine-parallelograms-with-four-positive-coprime-pairs)

To impose more split primes, write \(t=A/B\) for the degree-four parameter function, with \(A,B\) coprime and \(N=A^3+B^3\) in this family. On the parameter elliptic curve over \(k\), \(F=(t+\omega)/(t+\bar\omega)\) has four simple zeros and four simple poles. Each of \(-\omega,-\bar\omega\) avoids the branch loci of both component double covers. For one prescribed class \([c]\in k^\times/k^{\times3}\), parameters with \([F]=[c]\) lift to the smooth model of \(y^3=F/c\), of genus nine by Riemann–Hurwitz. Faltings's theorem gives only finitely many such rational parameters. [Twelve simple parameter zeros](cube-free%20parts%20of%20the%20four-pair%20family.md#the-parameter-and-its-twelve-zeros) · [Faltings's finiteness theorem](https://link.springer.com/article/10.1007/BF01388432)

For a fixed finite set of rational split primes, the cube classes of \(F\) supported modulo three over just this set are finite by unique factorization in \(\mathbb Z[\omega]\). Inert and ramified valuations of \(F\) vanish by conjugation. There is therefore an admissible rational parameter with a new split \(p\) at which the valuation of \(F\) is nonzero modulo three. Because \(A,B\) are coprime and \(p\ne3\), this prime divides exactly one conjugate factor of \(A^2-AB+B^2\), and does not divide \(A+B\). Hence \(v_p(N)\not\equiv0\bmod3\) and \(p\mid d\). Impose a further \(p\)-adic neighborhood of this parameter fixing that valuation, and repeat. This proves the assertion while preserving the original three rows at every step.

## An exact residue matrix for even radicands

Suppose \(n>2\) is cube-free and
\[
 n=2^f\prod_{i=1}^{w}p_i^{b_i},\qquad
 p_i\equiv1\pmod3,\quad f,b_i\in\{1,2\},\quad n\not\equiv\pm1\pmod9.
\]
Choose one prime \(\pi_i\) above each \(p_i\). Fix \(\zeta=\exp(2\pi i/3)\) and use the cubic residue character \((u/\pi_i)_3=\zeta^{c_i(u)}\). Define a \(w\)-by-\(w\) matrix \(M\) by
\[
 M_{ij}=b_jc_j(p_i)\quad(i\ne j),\qquad M_{ii}=-c_i(n/p_i^{b_i}).
\]
With \(\nu(n)=w-\operatorname{rank}_{\mathbb F_3}M\), the class-group rank and the dimension in (1) satisfy
\[
             \rho(n)=w+\nu(n),\qquad e(n)=\nu(n).                 \tag{5}
\]
These identities compare the pure cubic field directly with the matrix used to count integral points. [Definition of the residue matrix](cubic-residue-matrix.md) · [Das and Jha, equations (1.1)–(1.4) and Lemma 1.2, following Gerth](https://arxiv.org/html/2508.05361v2#S1.SS1)

**Proof.** Let \(U\) be the \((w+1)\)-dimensional space of rational cube classes generated by \(2,p_1,\ldots,p_w\). Reduction modulo nine up to sign maps \(U\) onto \((\mathbb Z/9)^\times/\{\pm1\}\). Write \(H\) for its kernel. The \(w\) rational arguments defining the rows of the matrix \(B\) in Das and Jha form a basis of \(H\). In fact the primes \(p_i\equiv1\bmod9\) occur individually. If any other primes occur, their displayed basis chooses one of them, \(p_*\), and uses \(p_*p_i^{h_i}\) for each remaining one, together with \(p_*2^\alpha\). The exponents \(h_i,\alpha\) are nonzero modulo three and chosen so all these elements are \(\pm1\bmod9\). Every row has a prime coordinate occurring in that row alone, which proves independence.

On \(H\), the exceptional column above three vanishes because a rational 3-adic unit congruent to \(\pm1\bmod9\) is a cube in \(\mathbb Q_3\). For example the map \(t\mapsto t+3t^2+3t^3\) has derivative one modulo three and lifts every residue to \(\mathbb Z_3\), giving \((1+3\mathbb Z_3)^3=1+9\mathbb Z_3\). At two every rational unit is a cube, by ordinary simple-root lifting. Rational local cube classes are generated by \(2\), and the alternating cubic Hilbert symbol vanishes on a one-dimensional space. Thus the exceptional column at two also vanishes. At a split prime the columns above \(\pi_j,\bar\pi_j\) are negatives because both arguments are rational and conjugation inverts \(\zeta\).

For the remaining columns consider the linear map \(T:U\to\mathbb F_3^w\) given by the exponents of \((u,n)_{\pi_j}\). Alternation gives \(T([n])=0\). Since \(n\not\equiv\pm1\bmod9\) and \(v_2(n)=f\not\equiv0\bmod3\), the line generated by \([n]\) is complementary both to \(H\) and to the span of \(p_1,\ldots,p_w\). The image of \(T\) on either subspace is therefore its full image. On the latter generators the tame-symbol formula gives exactly the rows of \(M\). At \(i=j\) the additional sign is a cube. Thus \(\operatorname{rank}B=\operatorname{rank}M\). Das and Jha's form of Gerth's class-rank formula gives \(\rho(n)=2w-\operatorname{rank}B\), and \(\omega(n)=w+1\) gives (5). [Das and Jha, §1.1](https://arxiv.org/html/2508.05361v2#S1.SS1)

As a numerical check, for \(n=14,38,74,182,266,4732,3724,3458\), the respective \((\nu(n),\rho(n))\) are \((0,1),(0,1),(0,1),(1,3),(0,2),(0,2),(1,3),(1,4)\). The class groups were computed using PARI's \(\mathrm{bnfinit}(X^3-n,1)\) and each returned \(1\) under \(\mathrm{bnfcertify}\). The two nonsquare-free examples include exponents two at both split and inert primes. One represented example is \(66\,278=2\cdot31\cdot1069=25^3+37^3\). Its certified class group is \((\mathbb Z/3)^4\), and exact testing of every \(0\le a\le\lfloor\sqrt[3]{66\,278}\rfloor\) gives the sole unordered pair \(\{25,37\}\).

## Large class-group excess with exactly one primitive pair

There is an absolute \(c>0\) and an infinite sequence of even square-free \(n\equiv2\bmod9\), each with **exactly one unordered representation as a sum of two nonnegative integer cubes**, for which
\[
     \dim_{\mathbb F_3}\mathrm{Cl}(\mathbb Q(\sqrt[3]{n}))[3]-\omega(n)
                      \ \ge\ c\sqrt{\log n}.                      \tag{6}
\]
More quantitatively, for every \(\epsilon>0\) and all sufficiently large \(X\) there are \(\gg_\epsilon X^{2/3-\epsilon}\) such \(n\le X\) with the constant \(c_\epsilon>0\) in (6). Every displayed representation is positive and primitive.

**Construction.** Fix a sufficiently large multiple of three \(h\). The nine-color Ramsey construction supplies \(h\) primes \(p_i\equiv1\bmod9\), with \(P=\prod p_i\) and \(\log P\ll h^2\), for which \(M(P)\) has nullity at least \(h/3-1\). Its off-diagonal transpose entries are constant on each side of the diagonal, and its row sums after transposition are zero. Consecutive rows of the transpose coincide at indices divisible by three, or all rows coincide. [Ramsey construction and row calculation](represented-large-selmer.md#a-core-with-small-matrix-rank)

Take \(Y\ge P^K\) with a sufficiently large absolute \(K\ge200\). For each prime \(\ell\in(Y,2Y]\) with \(\ell\equiv1\bmod9P\) put
\[
 s=2P\ell,\quad x=6+Pz,\quad y=s-x,\quad q=x^2-xy+y^2,
 \qquad \ell/4\le z\le\ell/2,\quad z\equiv1\pmod6.
\]
Both coordinates are odd and are \(1\bmod3\), so \(x^3+y^3=sq\equiv2\bmod9\). They satisfy \(0<x<s/2<y\). At every marked \(p_i\) one has \(q\equiv108\bmod p_i\). Excluding at most one \(z\) with \(\ell\mid x\) ensures \(\gcd(x,s)=\gcd(x,y)=1\). Also \(\gcd(s,q)=1\), since \(q\equiv3x^2\bmod s\) and \(3\nmid s\). A prime divisor of \(q\) is distinct from two and three, and \(-x/y\) modulo that prime is a nonidentity cubic root of unity. Thus all prime factors of \(q\) are \(1\bmod3\).

For each \(\ell\), \(\gg\ell\) of the admissible \(z\) have \(q\) square-free and \(\omega(q)\ll\log\log\ell\). Here are the estimates verifying the sieve after the change of progression. Let \(J\asymp\ell\) be the progression length. At \(p\nmid6s\), the discriminant of the quadratic in \(z\) is \(-3P^2s^2\), so it has at most two roots modulo \(p^2\), also after substituting \(z=6j+1\). Only \(p\ge7\) can divide an admissible \(q\). Squares at \(p\le\ell^{0.99}\) eliminate at most \(2J\sum_{m\ge7}m^{-2}+O(\ell^{0.99})<J/3+o(J)\). For larger \(p\) write \(q=kp^2\); since \(q\le s^2\le\ell^{2.02}\) for large \(\ell\), one has \(k\le\ell^{0.04}\). The identity \(4kp^2-3(2x-s)^2=s^2\) gives only \(\ell^{o(1)}\) choices per \(k\). In detail, \(2kp+(2x-s)\sqrt{3k}\) has norm \(ks^2\) and polynomially bounded positive conjugates. Each of the at most \(\tau(ks^2)\) quadratic ideals of this norm contributes \(O(\log\ell)\) generators since every totally positive real quadratic unit greater than one is at least \((3+\sqrt5)/2\). For square \(3k\) integral factorization gives the bound directly. This excludes \(o(J)\) further values. The root count modulo \(p\le\sqrt\ell\) gives \(\sum_z\omega(q)\ll J\log\log\ell\), since there are at most four larger prime factors per value. Taking a sufficiently large constant in the cutoff eliminates at most \(J/4\) choices. [Quadratic sieve and norm count](represented-large-selmer.md#adding-a-positive-primitive-representation)

For every remaining \(n=2P\ell q\), the principal submatrix of \(M(n)\) on the primes of \(P\) equals \(M(P)\). The only potential change is the diagonal, where \(2\ell q\equiv216=6^3\bmod p_i\). The number of new split primes is \(j=1+\omega(q)\). Bordered by \(j\) rows and columns, a matrix loses at most \(j\) dimensions of nullity, by imposing the new rows on its old kernel extended by zeros. Formula (5) now gives
\[
              \rho(n)-\omega(n)=\nu(n)-1
                  \ \ge\ h/3-O(\log\log\ell).
\]

To establish uniqueness, the progression for \(\ell\) contains \(\gg Y/(P^{3/2}\log Y)\) primes, by Thorner and Zaman's uniform prime number theorem in progressions with modulus \(9P\). The counts above therefore supply \(\gg Y^2/(P^{3/2}\log Y)\) different unordered pairs. One recovers \(\ell=s/(2P)\) and \(z=(x-6)/P\) from the sum and smaller coordinate. A second positive pair yields a nontrivial integral point on the Fermat cubic surface with all coordinates at most \(4PY\). Heath-Brown's bound for such quadruples is \(O((PY)^{4/3+1/100})\), which is \(o(Y^2/(P^{3/2}\log Y))\) uniformly when \(Y\ge P^K\). Removing these candidate pairs proves uniqueness. A square-free \(n>1\) is not a cube, so a zero coordinate cannot give an additional pair. [Thorner and Zaman, Theorem 1.1](https://arxiv.org/abs/2108.10878) · [Heath-Brown, Theorem 1 and its Fermat-surface corollary](https://doi.org/10.4064/aa-79-1-17-30) · [Uniform progression and collision estimates](represented-large-selmer.md#removing-all-repeated-representations)

Taking \(Y=P^K\) gives \(\log n\ll h^2\) and \(\log\log\ell=O(\log h)\), proving (6). For the quantitative assertion, take \(h\) the largest multiple of three below \(\eta\sqrt{\log X}\), and \(Y=X^{1/3}/(4P)\). Since \(P\le\exp(C h^2)\), choosing \(\eta>0\) sufficiently small in terms of \(\epsilon\) ensures \(Y\ge P^K\) and \(P^{7/2}\le X^{\epsilon/2}\). Every constructed \(n\le(4PY)^3=X\), and the surviving count is \(\gg X^{2/3}P^{-7/2}/\log X\). This proves the stated estimate. On these inputs the hypothesis \(\rho(n)-\omega(n)=O(\log\log n)\) fails even though the number of ordered positive representations equals two. A pointwise upper bound on representation counts still requires control over which classes are realized.
