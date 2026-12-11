# Saturation of the quartic elliptic points at square-free inputs

## How many coefficients does higher divisibility require?

### Takeaway

Let \(N>2\) be square-free with \(M>0\) positive unordered representations \(N=a^3+b^3\). Use the points \(W_s\) on \(E:y^2=x^3-x\) from the quartic-twist construction, with \(s=a+b\), \(Q_s=N/s\), \(K_0=\mathbf Q(\zeta_{24})\), \(36Ns=C_sk_s^4\) and \(F=K_0(C_s^{1/4}:s\text{ represented})\). Take \(\lambda=1+i\) as a complex multiplication endomorphism and \(B=E(F)/E(F)_{\rm tors}\). If

\[
           \sum_s a_s W_s\in\lambda^k B,\qquad
           a_s\in\mathbf Z,\quad k\ge2,
\]

and some \(a_s\) is odd, **at least \(2^k\) coefficients are odd**. Thus divisibility by \(2^j\) needs at least \(4^j\) odd coefficients. If equality \(2^k\) holds, their incidence vectors \((1_{p\mid Q_s})_{p\mid N,\ p\equiv1\bmod3}\) form a full affine \(k\)-dimensional subspace over \(\mathbf F_2\).

### Cited Findings

- We use \(t=a-b>0\), \(x(W_s)=-s/(2\sqrt{Q_s})\), and the Galois action \(gW_s=\chi_s(g)W_s\) for \(\chi_s(g)=g(C_s^{1/4})/C_s^{1/4}\), with \(i(x,y)=(-x,iy)\). Taking the other orientation changes \(W_s\) to its negative and leaves the assertions unchanged. The original proof gives the complete first-halving criterion in \(E(F)\). [Quartic points and ordinary two-descent](Fourth%20powers%20in%20the%20factors%20of%20primitive%20cube%20sums.md#which-sums-of-the-elliptic-points-have-a-rational-half)
- At a prime of good reduction, all torsion of order prime to the residue characteristic is unramified. A unit of a local field has an \(m\)-th root in its maximal unramified extension when \(m\) is prime to the residue characteristic. [Silverman, *The Arithmetic of Elliptic Curves*, Chapters VII and X](https://www.math.brown.edu/johsilve/AECHome.html)

### Inferences

**The first halving step including elliptic torsion.** Put \(\gamma_s=(s+\sqrt{-3}\,t)/2\), \(\delta_s=\gamma_s/\bar\gamma_s\), and let \(u_s(p)=1_{p\mid Q_s}\). The \(Q_s>1\) are distinct square-free products of split primes \(p\ge7\). In fact \(3\mid N\) would force \(9\mid N\), and a primitive Eisenstein norm \(Q_s\) has no inert prime factor. For a subset \(I\) whose sum lies in \(2B\), the two-descent criterion implies

\[
                \sum_{s\in I}u_s(p)=0\pmod2\quad\text{for every }p.       \tag{1}
\]

To include torsion, adjoin enough \(E[2^b]\) to halve its two-primary part, with the odd part already divisible by two. Set \(D=K_0(E[2^b])\). The criterion over \(D(C_s^{1/4}:s)\) says that \(\prod_{s\in I}\delta_s\) is a rational product of powers of \(C_s\) times a fourth power in \(D\). This follows from full two-descent and Kummer theory exactly as over \(K_0\). At two conjugate Eisenstein primes over \(p\mid N,\ p\equiv1\bmod3\), the valuations of the left side are opposites and each is congruent to \(\sum_{s\in I}u_s(p)\) modulo two. Indeed \(\gamma_s\bar\gamma_s=Q_s\) and a prime over \(p\) occurs at most once. The rational product has the same valuation at both primes, and \(D\) is unramified at \(p\). Equality modulo four forces (1). For one or two distinct labels the square product of their \(Q_s\) is impossible. For three, a square product would divide \(N^2\), and its square quotient lies strictly between \(1\) and \(4\) because \(N<s^3<4N\) for every label. Hence a nonempty relation modulo \(2B\) has at least four odd coefficients.

**An exact test over the rational primes.** For every split \(p\mid N\), fix an Eisenstein factorization \(p=\pi_p\bar\pi_p\). Define \(\epsilon_s(p)=v_{\pi_p}(\delta_s)\in\{-1,0,1\}\); put \(\epsilon_s(p)=u_s(p)=0\) at inert primes. Write \(A_p=\sum_{s\in I}\epsilon_s(p)\). The following two conditions are jointly necessary and sufficient for either \(\sum_{s\in I}W_s\in2B\) or \(\sum_{s\in I}W_s\in2E(F)\):

1. Every \(A_p\) is even.
2. There are \(z_s\in\mathbf Z/4\), indexed by all represented sums, such that
   \[
       \sum_s z_s(2-u_s(p))=A_p\pmod4\qquad(p\mid N,\ p\ge5).
   \]

Indeed the Eisenstein units are fourth powers in \(K_0\). For even \(A_p\) the factor \((\pi_p/\bar\pi_p)^{A_p}\) is \(p^{A_p}\) modulo fourth powers, since \((\pi_p/\bar\pi_p)^2=\pi_p^4/p^2\). Thus the product of the \(\delta_s\) is represented by the positive rational \(\prod_p p^{A_p}\). Necessity of the second condition follows by valuation over the torsion extension \(D\) above, unramified at \(p\ge5\). For sufficiency the positive rational quotient by \(\prod C_s^{z_s}\) then has every valuation at \(p\ge5\) divisible by four. Its valuations at two and three are even automatically because \(v_2(C_s)\in\{0,2\}\) and \(v_3(C_s)=2\). Both \(4\) and \(9\) are fourth powers in \(K_0\), so this quotient is already a fourth power in \(K_0\). The full criterion implies divisibility in \(E(F)\). In particular, if the incidence rows \(u_s\) span the full \(\mathbf F_2^h\) on the \(h\) split primes dividing \(N\), condition 1 alone suffices. The doubled rows \(2(2-u_s(p))\) then span every even vector on those primes and vanish at the inert primes.

**Separating active and neutral summands.** Choose a split \(p\mid N\) distinguishing two labels. There is a single \(g_p\in{\rm Gal}(F/K_0)\) which acts on each \(W_s\) as \(i\) if \(p\mid Q_s\), and as \(-1\) otherwise. Indeed the local valuation of \(C_s\) is \(1\) and \(2\), respectively. Over the maximal unramified completion all unit factors have fourth roots. Choose a tame inertia element multiplying a fourth root of \(p\) by \(i\) and restrict it to \(F\). Thus \(g_p+1\) kills the neutral terms and multiplies the active terms by \(\lambda\). The operator \(g_p-i\) kills the active terms and multiplies the neutral terms by \(-\lambda\). On the torsion-free group \(B\), multiplication by \(\lambda\) is injective. Each of the two partial sums of a \(\lambda^k\)-divisible combination belongs to \(\lambda^{k-1}B\).

At \(k=2\) the result is (1) and the three-label argument; \(\lambda^2=2i\). Induct on \(k\). The nonempty odd support has at least four labels already, and two have different \(u_s\). Filter at a distinguishing prime. Both partial sums have an odd coefficient, and each needs at least \(2^{k-1}\) such coefficients. This proves the stated bound.

**Equality.** Repeating the filters and then applying (1) shows that the odd support \(S\) annihilates, by summation over \(\mathbf F_2\), every nonconstant square-free monomial of degree at most \(k-1\) in the \(u_s(p)\). When \(|S|=2^k\), the same holds for the constant polynomial. A nonempty set annihilating every polynomial of degree at most \(e-1\) has size at least \(2^e\). For \(e=1\) its size is even. In the induction step, cut at a nonconstant affine linear form on the set. Multiplying a polynomial of degree at most \(e-2\) by the indicator of either half proves that both smaller sets satisfy the induction hypothesis. Consequently every nonconstant affine linear form on an extremal \(S\) is balanced. The indicator of \(S\) on its affine span then has vanishing Fourier coefficient at every nontrivial additive character; finite Fourier inversion gives the full span. Its dimension is \(k\).

In an extremal affine flat, at least \(2k\) distinct split primes change active status. Indeed each changing coordinate is a nonzero linear form on the flat plus an affine constant. Group coordinates with the same linear part. If their two affine constants contribute prime products \(U,V\), the difference of the mean of \(\log Q_s\) over the two halves of that form is \(\pm\log(U/V)\), by cancellation of the other linear parts. The total range of \(\log Q_s\) is strictly less than \(\log(4)/3\). Since each participating prime is at least seven, both products must contain a prime. At least \(k\) distinct linear parts are needed to separate the \(2^k\) masks.

Write \(A=\gcd_{s\in S}Q_s\) and \(D=\gcd_{s\in S}s\). Every changing prime occurs in half the masks, so their geometric mean is \((NA/D)^{1/2}\). The interval for each \(Q_s\) consequently gives \(4^{-2/3}N^{1/3}<A/D<N^{1/3}\). In particular even a first-halving circuit of size four requires a common divisor larger than \(4^{-2/3}N^{1/3}\) of all four quadratic factors.

### Gaps

The support estimate allows binary halving relations with four terms. The three published square-free four-way examples checked below have no such relation. An arithmetic realization of the extremal affine pattern remains undetermined.

## Which primes can divide the saturation index?

### Takeaway

Put \(\Lambda=\sum_s\mathbf Z W_s\) and \(\Gamma=(\Lambda\otimes\mathbf Q)\cap B\), viewing \(B\) in \(B\otimes\mathbf Q\). Then \(\Gamma/\Lambda\) is a two-group of exponent at most \(2^{\lfloor\log_4 M\rfloor}\). Moreover

\[
                   \min_{0\ne R\in\Gamma}\widehat h(R)
                        =\min_s\widehat h(W_s)
                        =\tfrac16\log N+O(1).                            \tag{2}
\]

The implicit constant is absolute. Thus adjoining all rational division points in the span preserves its shortest canonical height at every square-free input.

### Cited Findings

- On the rational twist \(E_C^-:Y^2=X^3-CX\), the point is \(P_s=(-3s^2/k_s^2,9s^2t/k_s^3)\). We use the explicit height inequalities on the curve and its two-isogenous partner, including the cancellation factors \(c_0\) and \(g_0\). [Proved height inequalities](Fourth%20powers%20in%20the%20factors%20of%20primitive%20cube%20sums.md#two-uniform-height-estimates)
- The finite checks below use only rational inequalities, divisor enumeration and multiplication on elliptic curves over prime fields. [PARI/GP certificate](../code/check_829_quartic_saturation.gp)

### Inferences

**Indivisibility on the rational twist.** For square-free \(N\), \(k_s=1\) for odd \(N\) and \(k_s=2\) for even \(N\). The positive parameter of the normalized two-isogenous curve is exactly \(B_s=9Ns\) in both cases. The earlier height estimates give, for every nontorsion \(R\in E_{C_s}^-(\mathbf Q)\),

\[
\begin{split}
  \widehat h(R)&\ge L_s=\frac1{32}\log(9Ns/256)+\frac16\log(15/16),\\
  \widehat h(P_s)&\le U_s=\frac14\log\!\left(\frac{4N}{sc_0}\right)
                        -\frac1{16}\log g_0+\frac13\log2 ,
\end{split}
\]

where \(c_0=\gcd(s^2,4N/s)\), \(g_0=16\) for even \(N\) and \(g_0=1\) otherwise. For the first inequality apply the bound for all points on the positive isogenous curve with denominator at least one, and divide by two for the isogeny degree. It gives \((\log B_s-\log4-\log64)/32+\log(15/16)/6\). The superscript minus on the source means its equation has coefficient \(-C_s\).

If an odd prime \(\ell\) divides \(P_s\) in the rational group, then \(\ell^2L_s\le U_s\). For \(N\ge2400\) one has \(9L_s>U_s\). Substituting \(s>N^{1/3}\), \(c_0,g_0\ge1\) reduces this to the exact inequality \(2400^{20}>(256/9)^{27}2^{80}(16/15)^{144}\). The verifier checks all 27 unequal square-free positive pairs at \(3\le N<2400\). At every pair \(25L_s>U_s\); fourteen pairs lack the sharper inequality \(9L_s>U_s\). For each of those the verifier gives a good prime \(p\in\{11,23,47,59\}\) with \(3\mid\#E_{C_s}^-(\mathbf F_p)\) and \([\#E_{C_s}^-(\mathbf F_p)/3]P_s\ne O\), proving indivisibility by three. The height tests exponentiate after multiplying by \(96\), and use rational arithmetic throughout.

**Separation modulo odd primes.** The field \(F/\mathbf Q\) is Galois of two-power degree. If \(W_s\) had an \(\ell\)-division point modulo torsion over \(F\), transfer to the rational twist and trace to \(\mathbf Q\). Rational torsion on \(E_{C_s}^-\) has order dividing four, so its trace contribution is \(\ell\)-divisible. Since \([F:\mathbf Q]\) is prime to \(\ell\), \(P_s\) would be divisible by \(\ell\) over \(\mathbf Q\), which was excluded above.

Distinct labels have independent images in \(B/\ell B\). For a fixed \(s\), filter all other labels out by applying the distinguishing inertia operators from the first section, retaining the part containing \(s\) each time. The surviving coefficient is multiplied by a power of \(\lambda\), a unit modulo every odd prime. Thus a purported relation would make every nonzero coefficient zero modulo \(\ell\). This proves \(\ell\)-saturation for all odd primes simultaneously and shows that \(\Gamma/\Lambda\) is a finite two-group.

For a coset with order \(2^j\), write \(2^j R=\sum a_sW_s\); some \(a_s\) is odd, since the ambient group is torsion free. The support estimate gives \(4^j\le M\), proving the exponent bound. Distinct \(W_s,W_t\) are orthogonal for the canonical height pairing: the square of an inertia element distinguishing their supports fixes one and negates the other, and Galois preserves the height. Hence

\[
     \widehat h(R)=4^{-j}\sum_s a_s^2\widehat h(W_s)
         \ \ge\ \min_s\widehat h(W_s).
\]

For \(j=0\) the same inequality holds directly on \(\Lambda\). A displayed point attains the minimum, and its height estimate on the source yields (2) since the scaling is an isomorphism of elliptic curves.

**The full complex multiplication span.** There is also an exact description below the shortest displayed height when coefficients range over \(\mathcal O=\mathbf Z[i]\). Every \(W_s\) is divisible by \(\lambda\) in \(E(F)\): the two-isogeny with kernel \(\{O,(0,0)\}\) tests its image by the square class of \(x\), and its dual is \(\bar\lambda=-i\lambda\). Explicitly \(x(\lambda P)=(y(P)/(\lambda x(P)))^2\). Conversely, for \(x(W)=u^2\ne0\), the quadratic for \(x(P)\) has discriminant \(4(1-u^4)=(2i\,y(W)/u)^2\), and \(y(P)=\lambda u x(P)\) gives a preimage of \(W\) up to sign. Therefore, for Gaussian coefficients \(c_s\), the class of \(\sum c_sW_s\) modulo \(\lambda^2B\) is the binary sum over \(\lambda\nmid c_s\). The filters prove the same \(2^k\) support bound at every \(\lambda\)-depth \(k\ge2\).

No odd Gaussian prime can divide a displayed point modulo torsion. For an inert odd prime this was proved above. For a split prime \(\ell=\pi\bar\pi\), complex conjugation fixes \(W_s\) since its coordinates use positive real fourth roots. Divisibility by \(\pi\) in \(B\) would give divisibility by \(\bar\pi\) and therefore by \(\ell\), since these Gaussian primes are coprime. The same distinguishing operators separate all labels modulo each Gaussian prime away from \(\lambda\).

Consequently an element of the saturated Gaussian span has the form \(R=\lambda^{-k}\sum c_sW_s\), with some \(\lambda\nmid c_s\) when \(k>0\). Orthogonality now gives \(\widehat h(R)=2^{-k}\sum |c_s|^2\widehat h(W_s)\). At \(k\ge2\) the support theorem bounds this below by \(H=\min_s\widehat h(W_s)\). At \(k=0\) it is also at least \(H\) for nonzero \(R\). At \(k=1\) it can be below \(H\) only when exactly one coefficient is nonzero and that coefficient is a Gaussian unit. Hence the shortest positive height in the saturated Gaussian span is exactly \(H/2\). Every point there of height in \((0,H)\) is, modulo torsion and a Gaussian unit, a \(\lambda\)-division point of a single displayed \(W_s\).

**Four-way inputs.** Hollerbach reports exactly three cube-free inputs with at least four positive representations in his complete search through \(2.4\cdot10^{22}\). Each is square-free, and for each our verifier independently enumerates the entire fiber and obtains four independent incidence rows. Thus \(\Gamma=\Lambda\) in each case by (1) and odd saturation. The square-free parts of the corresponding products of all four \(Q_s\) are \(75\,944\,149\), \(181\,996\,321\) and \(5\,259\,577\), in order of increasing input. Combined with the published search, the first square-free halving relation would have to occur above that range. The certificate enumerates the three named fibers; the completeness of the larger numerical range is Hollerbach's computation. [Hollerbach's four-way data, April 2, 2008](https://oeis.org/A003825/a003825.html) · [Exact verification](../code/check_829_quartic_saturation.gp)

### Gaps

The exponent of the saturation quotient can be small even if its two-rank is large. Formula (2) gives a height gap uniform in the number of summands. The rank of the displayed lattice, which equals the number of representations, can still grow.

## Can a complementary odd descent count all occupied labels?

### Takeaway

For every fixed \(a\ge1\), two cyclic factors of order divisible by \(3^a\) are forced per occupied label in a relative ray class group. They already occur separately in each occupied cyclic quartic field, relative to its quadratic subextension. This gives an upper bound on \(M\) with no binary saturation term.

### Cited Findings

- A rational \(3^a\)-division cocycle is a homomorphism into \(E[3^a]\) when the torsion is rational. At good places above primes different from three, division induces an étale map and is bijective on the kernel of reduction. The local multiplicative reciprocity map identifies the conductor condition for characters with triviality on the corresponding units. [Silverman, Chapters VII and X](https://www.math.brown.edu/johsilve/AECHome.html) · [Milne, *Class Field Theory*, Chapters I and V](https://www.jmilne.org/math/CourseNotes/CFT.pdf)

### Inferences

Write \(K_1=K_0(E[3])\), \(L=K_1(C_s^{1/4}:s\text{ represented})\), \(D_a=K_1(E[3^a])\), and \(L_a=D_aL\). The \(3\)-torsion is a one-dimensional \(\mathbf F_9=\mathbf F_3[i]\)-space, and Galois over \(K_0\) commutes with \(i\). Thus \([K_1:K_0]\) divides eight. The field \(K_1\) is unramified at \(p\ge5\). The field \(D_a/K_1\) has three-power degree by reduction modulo three; it is linearly disjoint from the abelian two-extension \(L/K_1\).

Let \(G={\rm Gal}(L/K_1)\) and let \(L_a^{(2)}\) be the fixed field of \(G^2\) in \(L_a/D_a\), the maximal intermediate extension of exponent two. For each of these fields \(V\) write \(H_a(V)\) for its ray class group modulo \(2\cdot3^{2a+1}\mathcal O_V\), divided by the classes of every prime over \(p\mid N,\ p\ge5\). Then

\[
       2M\ \le\ \rho_{3^a}
       \ker\!\left(H_a(L_a)\xrightarrow{\rm N}H_a(L_a^{(2)})\right).
                                                                    \tag{3}
\]

Here \(\rho_{3^a}\) counts cyclic factors divisible by \(3^a\).

Indeed each \(W_s\) is indivisible by three over \(L\), since \(L/\mathbf Q\) still has two-power degree. Its Kummer homomorphism on the absolute Galois group of \(L\) is nonzero, and conjugation by a lift of \(g\in G\) multiplies its values by \(\chi_s(g)^{-1}\). This follows by comparing a third of \(W_s\) with its translate and using rationality of the three-torsion. At an active prime \(\chi_s\) attains \(i\), which acts irreducibly on \(E[3]\). Thus its image is the full \(\mathbf F_9\), and its scalar components span a simple two-dimensional \(G\)-module. The only possible coincidence of two types is \(\chi_t=\chi_s\) or \(\chi_t=\chi_s^{-1}\), by the two Frobenius conjugates of \(i\) in \(\mathbf F_9\). Distinct supports exclude equality. At an active prime for \(s\), the exponent for \(t\) is \(1\) or \(2\), never the inverse exponent \(3\). All \(M\) modules sum directly.

On restriction to \(L_a\) every killed scalar cubic character factors through \({\rm Gal}(L_a/L)\), on which \(G\) acts trivially by linear disjointness. The displayed sum has no invariant vectors, so all \(2M\) mod-three dimensions survive. Over \(L_a\), reducing the \(3^a\)-Kummer characters of every \(W_s\) modulo three recovers these components.

The higher characters are unramified outside \(2,3\). At \(p\mid N,\ p\ge5\), \(x(W_s)=-s/(2\sqrt{Q_s})\) has valuation \(-1/2\) or \(1\) in the normalization \(v_p(p)=1\). The point reduces to \(O\) or \((0,0)\), respectively. Both are divisible by \(3^a\) in the reduction, with \([3^a](0,0)=(0,0)\). Local division then exists in characteristic zero by étaleness on the kernel of reduction. At two every element of \(1+2\mathcal O\) has a \(3^a\)-th root by Hensel's lemma. At three the same holds for \(1+3^{2a+1}\mathcal O\), since the valuation of \(3^{2a+1}\) exceeds twice that of \(3^a\). Thus all scalar characters factor through \(H_a(L_a)\). For a finite abelian group \(H\), the reductions of \({\rm Hom}(H,\mathbf Z/3^a)\) span a space of dimension \(\rho_{3^a}(H)\).

Every occupied \(\chi_s\) attains \(-1\) on \(G^2\), so its \(3^a\)-division homomorphism vanishes on the \(G^2\)-invariants. On the three-primary part of the ray quotient, norm splits since \(|G^2|\) is a power of two: extension after norm is \(\sum_{g\in G^2}g\), and norm after extension is multiplication by \(|G^2|\). This proves (3). The same construction with just \(C_s^{1/4}\) gives \(\rho_{3^a}\ge2\) already for the norm kernel from \(D_a(C_s^{1/4})\) to \(D_a(\sqrt{C_s})\).

**An everywhere-unramified version.** A fixed field \(F_a\supset D_a\), depending only on \(a\), makes (3) hold for ordinary class groups with all primes over \(6N\) inverted. Over each completion \(k\) of \(D_a\) above \(2,3\), form its maximal abelian exponent-four extension \(V\) and then the maximal abelian exponent-\(3^a\) extension \(U/V\). Both are finite by local reciprocity. Every completion of \(D_aL\) there embeds in \(V\), and its \(3^a\)-division extension embeds in \(U\) after composing with \(V\).

Choose one \(S_m\)-extension \(H/K_1\), \(m\ge5\), whose local splitting fields at \(2,3\) contain the normal closures of these finitely many \(U\). We impose one further condition. Choose a sufficiently large rational prime \(q\) splitting completely in \(K_1\). The unique quadratic subfield of \(H\) must ramify at one place above \(q\) and split at another. To construct \(H\), take \(m\) larger than the local degrees and prescribe locally separable monic polynomials of this degree. At the first \(q\)-place prescribe one factor \(X^2-q\) with the remaining factors distinct linear units; at the second prescribe a split polynomial. At \(2,3\) prescribe the primitive polynomials of the required normal fields with extra linear factors. Krasner's lemma makes these conditions open. At three further primes prescribe separable factorizations giving an \(m\)-cycle, an \((m-1)\)-cycle and a transposition. Weak approximation realizes all prescriptions. Transitivity and the \((m-1)\)-cycle give double transitivity, so the transposition forces \(S_m\). [Local field construction and the related two-primary argument](Prym%20two-descent%20for%20the%20coordinate%20sums.md#what-does-each-occupied-sum-force-in-a-class-group)

Set \(F_a=D_aH\). The extensions \(D_a\) and \(H\) are disjoint over \(K_1\), since a nontrivial three-group quotient would give a quotient of order three of \(S_m\). Hence the only quadratic subfield of \(F_a/K_1\) is the prescribed quadratic resolvent of \(H\). In contrast, every quadratic subfield \(K_1(\sqrt d)\) of \(L\) has uniform ramification behavior at the places above \(q\). Indeed \(d^2\) is a rational product of powers of \(C_s\) modulo fourth powers of \(K_1\), by Kummer theory. Thus the parity of \(v_{\mathfrak q}(d)\) is the same at every \(\mathfrak q\mid q\), and at this odd prime it decides ramification. The quadratic resolvent cannot be contained in \(L\) for any \(N\). As \(L/K_1\) is a two-extension, this proves \(F_a\cap L=K_1\) for all inputs.

Repeat the restriction argument with \(F_aL\) in place of \(D_aL\). The two groups in the composite again commute, so none of the \(2M\) independent directions is lost. Our local prescription kills the division characters at every place over \(2,3\), while their previous unramified and splitting properties persist at the good primes. Hence the same \(\rho_{3^a}\) lower bound holds in the relative norm kernel of the class groups with \(6N\) inverted, over the maximal intermediate extension of exponent two of \(F_aL/F_a\). In the individual relative quadratic extension \(F_a(C_s^{1/4})/F_a(\sqrt{C_s})\) it gives two cyclic factors divisible by \(3^a\) for every occupied label.

### Gaps

No bound for the right-hand side of (3) by a fixed power of \(\log N\) follows here. Nor does the binary support theorem bound the number of independent first-halving relations by such a power. Both obstacles concern individual inputs.
