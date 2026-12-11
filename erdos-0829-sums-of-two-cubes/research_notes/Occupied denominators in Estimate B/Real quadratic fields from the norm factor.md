# Real quadratic fields from the norm factor

Let \(n=dm^3\) with \(d\) cube-free. An occupied \(q\mid m\) has a primitive positive pair \(a^3+b^3=dq^3\), oriented by \(a\ge b\). Put
\[
 s=a+b,\quad t=a^2-ab+b^2,\quad \Delta=a-b,\quad
           D=\operatorname{sf}(3t),\qquad 3t=Dv^2 ,
\]
where \(\operatorname{sf}\) takes the positive square-free part. The identity \(4t=s^2+3\Delta^2\) gives a second splitting test in addition to the Eisenstein factorization of \(t\). For primes \(p\ge5\), a divisor of \(t\) must split in \(\mathbb Q(\sqrt{-3})\), and a divisor of \(s\) must satisfy \((D/p)=1\). The latter follows from \(3t\equiv (3a)^2\bmod p\) and primitivity. Also \(\gcd(s,t)\mid3\), with \(v_3(t)=1\) exactly when \(3\mid s\). Thus the two splitting tests constrain opposite factors at the same denominator.

## A finite bound from the factorization of the input

For primes \(p\mid dm\) put \(e_p=v_p(d)\), \(f_p=v_p(m)\). Form a list of possible \(D\) as follows. Start with
\[
     D=3^\sigma\prod_{p\in T}p^{x_p},\qquad x_p\in\{0,1\},\qquad
 T=\{p\equiv1\bmod3:\ p\mid m\ \text{or}\ e_p=1\}.
\]
Use \(\sigma=1\) when \(3\nmid dm\), \(\sigma=0\) when \(3\mid d\), and allow both in the remaining case. At odd inert core primes \(r\equiv2\bmod3\), impose \((D/r)=1\), since such \(r\mid s\). For fixed \(\sigma\) these are affine linear equations over \(\mathbb F_2\) on the \(x_p\), with coefficients read directly from Legendre symbols. The list includes every occupied class: \(2\nmid t\) by primitivity, and a prime \(p\equiv1\bmod3\) occurring only to the second power in \(d\) cannot contribute odd valuation to \(t\) if it does not divide \(m\).

For each proposed \(D\) and each \(p\ge5\) dividing \(dm\) use the following two sets of depths \(0\le j\le f_p\), with \(E=e_p+3j\).

- Put \(j\) in \(Z_p\) if \(E>0\) and \((D/p)=1\). These are possible depths for which \(p\mid s\).
- Put \(j\) in \(N_p\) if \(E=0\) and \(p\nmid D\), or if \(E>0,\ p\equiv1\bmod3\) and \(E\equiv v_p(D)\bmod2\). These are possible depths for which \(p\nmid s\).

Discard \(D\) if some union is empty. All these tests are necessary, including at primes common to \(d,m\). Use \((1/p)=1\) for the rational case \(D=1\). Set
\[
 \begin{split}
 L&=\log(3n),\\
 B(D)&=\prod_{\substack{p\mid dm\\p\ge5}}
             \big(\mathbf1_{N_p\ne\varnothing}+2|Z_p|\big),\\
 k(D)&=\#\{p\ge5:p\mid dm,\ Z_p\ne\varnothing\ \text{or}\ |N_p|\ge2\}.
 \end{split}
\]
For an absolute \(C>1\), the number of occupied denominators is at most
\[
             \sum_{D\ {\rm retained}}\min\{C L^2 B(D),\, C^{1+k(D)}\}.       \tag{1}
\]
Either bound in the minimum counts even the unordered primitive pairs in that class. In particular a polynomial number of retained fields suffices if each has \(k(D)=O(\log(2L))\) or \(\log B(D)=O(\log(2L))\). A prime with many potential nonneutral exponents and no possible neutral depth costs **one** in the product \(B(D)\). The two estimates treat varying prime powers differently.

**Proof of the product bound.** Work in \(K=\mathbb Q(\sqrt D)\), or in \(\mathbb Q\) if \(D=1\), and take the positive square root in the real embedding. Define
\[
 U=2v\sqrt D+3\Delta,\qquad V=2v\sqrt D-3\Delta,\qquad R=U/V .
\]
Both \(U,V\) are positive algebraic integers and \(UV=3s^2\). Since \(0\le\Delta<s\) and \(4t=s^2+3\Delta^2\), the quantity \(3\Delta/(2v\sqrt D)\) lies in \([0,\sqrt3/2)\). Thus \(1\le R<(2+\sqrt3)^2\). The ratio \(R\) determines \(\Delta/s\): it determines \(3\Delta/(2v\sqrt D)\), and \(3\Delta^2/(s^2+3\Delta^2)\) is strictly increasing with \(\Delta/s\). This recovers the oriented primitive pair and its denominator at fixed \(d\).

Outside \(2,3\), a prime not dividing \(s\) has \(U,V\) units at all its places. At \(p\mid s\) their sum \(4v\sqrt D\) is a unit. In the genuine quadratic case conjugation takes \(U\) to \(-V\); thus the ideal of \(R\) has valuations \(2v_p(s),-2v_p(s)\) above this split prime, in one of two orders. In the rational case the valuation is either \(2v_p(s)\) or \(-2v_p(s)\). The available positive values of \(v_p(s)\) are the \(e_p+3j\) for \(j\in Z_p\). This gives the factors in \(B(D)\). At 2 and 3, \(UV=3s^2\) bounds the absolute valuation of \(R\) by \(O(L)\) with the prime ideal valuation normalized to integers: \(s\mid n\) and the ramification index is at most two. In the quadratic case conjugate valuations are opposite, so each rational prime costs at most \(O(L)\) choices, including when it has a single place.

Within a fixed fractional ideal, quotients of the possible \(R\)'s are totally positive norm-one units when \(D>1\). Such a unit \(u>1\) has integral trace \(u+u^{-1}\ge3\), hence \(u\ge(3+\sqrt5)/2\). The interval for \(R\) therefore admits at most three generators of that kind relative to any fixed one. When \(D=1\) each rational fractional ideal has just one positive generator. This proves the first bound, uniformly in the regulator and class number of \(K\).

**Proof of the exponent-independent bound.** Put \(X=U/(4v\sqrt D)\), \(Y=V/(4v\sqrt D)\), so \(X+Y=1\). Omit empty classes and use any one solution as a reference \((X_0,Y_0)\). At \(p\ge5\) with no neutral state and exactly one possible depth, \(U,V\) are units and \(v_p(t)=e_p+3j\) is fixed, including at depth zero if the prime is absent. Hence the valuations of both \(X\) and \(Y\) agree with those of the reference at every place above \(p\). Outside \(6dm\) all quantities are units. Thus \(X/X_0,Y/Y_0\) are units outside the places over 2, 3 and the \(k(D)\) counted primes. Dirichlet's unit theorem bounds the rank of these units by \(1+2(k(D)+2)\). Adjoining the reference pair to the product of two such unit groups gives a group of rank at most \(1+2(1+2(k(D)+2))\). Beukers and Schlickewei bound the solutions of \(X+Y=1\) in a group of rank \(r\) by \(2^{8(r+1)}\); each solution recovers \(R=X/Y\). [Beukers and Schlickewei, Theorem 1.1](https://webspace.science.uu.nl/~beuke106/s-units.pdf#page=1) · [Dirichlet's unit theorem](https://www.jmilne.org/math/CourseNotes/ANT.pdf)

## Removing primes from the multiplier exactly

Suppose \(3\nmid dm\) and keep \(T\) as above. Every new prime \(\ell\nmid 6dm\) with
\[
          \ell\equiv5\bmod12,\qquad (p/\ell)=1\quad(p\in T)             \tag{2}
\]
may be added to the multiplier to **any exponent**. Adding arbitrarily many such primes simultaneously leaves exactly the same occupied denominators and exactly the same primitive witnesses at them. The primes in (2) have density \(2^{-|T|-2}\) for each fixed input. Indeed no new prime can divide a norm factor \(t\), since it is inert in the Eisenstein field. Thus no new squareclass bit appears. But \((D/\ell)=(3/\ell)=-1\) in every possible class, so it cannot divide \(s\) either. This excludes it from every actual \(q\). The density follows from the independence of the squareclasses \(-1,3\) and the distinct primes in \(T\), or directly by quadratic reciprocity and equidistribution of prime residue classes. No lower size cutoff relative to \(d\) or \(m\) is required. More generally an odd Eisenstein-inert multiplier prime can be removed in a particular field whenever \((D/\ell)=-1\); if it divides the core this eliminates that field.

One can test just the nonempty list of retained classes. Fix one of them, \(D_0\), and let \(j\) be the binary rank of the squareclasses \(D/D_0\) in the list. The set of new Eisenstein-inert primes that are inert in **every retained field** has density \(2^{-j-2}\). Indeed the ratios span a space with even valuation at three, \(D_0\) has odd valuation there, and \(-3\) is independent of their positive squareclasses. Prescribe trivial Frobenius on the ratios and nontrivial Frobenius on \(D_0\) and \(-3\) in the multiquadratic compositum. The tests at old primes remain necessary after the simultaneous additions. This density describes the specified character test; further arithmetic can remove more primes.

In fact on \(d=4123=7\cdot19\cdot31\), the **only** occupied denominators supported entirely on primes \(2\bmod3\) are \(1,5\). Here the norm factor \(t\) divides \(d\) and \(s=(d/t)q^3\). Testing the eight subsets of \(\{7,19,31\}\) gives just \(D=93,651,12369\): each prime outside the subset must have \((D/p)=1\). The corresponding \(t\)'s are \(31,217,4123\). Positivity gives \(\sqrt t<s\le2\sqrt t\). The first case has \(s\ge133\) and is impossible. The second has \(s=19q^3\) and forces \(q=1\). The third has \(s=q^3\) and forces \(q=5\). Both occur, by \(3^3+16^3=4123\) and \(54^3+71^3=4123\cdot5^3\). In particular every inert prime may be added to the multiplier 5 to arbitrary powers simultaneously. The narrower test (2) already certifies the primes \(149,233,617,653,701,\ldots\) by the same procedure that works on arbitrary inputs prime to three.

For a diffuse class of inputs, take \(d\) coprime to \(6\) and a square, and let all primes of \(m\) be \(5\) or \(11\bmod12\). Then \(D=3\) for every witness. Any prime \(5\bmod12\) in \(d\) rules out a witness, and every such multiplier prime is removable. The bound \(C^{1+k(D)}\) gives uniform Estimate B if the total number of primes \(1\) or \(11\bmod12\) dividing \(dm\) is \(O(\log(2L))\). Core primes \(7\bmod12\) and multiplier primes \(5\bmod12\) may be arbitrarily numerous. All multiplier exponents are unrestricted. For general inputs the list of fields and the number of primes that can split in them can both grow too quickly for (1) to imply uniform Estimate B.

## A constant bound after dividing out common norm factors

There is a different estimate when the part of the core forced into the coordinate sum is large. Let
\[
 Z=\sum_{\substack{p\mid d\\p\not\equiv1\ (3)}}v_p(d)\log p,\qquad
 m_+=\prod_{\substack{p\mid m\\p\equiv1\ (3)}}p^{v_p(m)},\qquad
 h=\omega(m_+).
\]
Suppose \(Z\ge(1/3+\epsilon)\log d\) with fixed \(\epsilon>0\), and \(d>1\). Then
\[
 D_d(m)\ \ll_\epsilon\
 \min\!\left\{\prod_{p\mid m_+}(1+2v_p(m)),\
        [C_\epsilon(1+\log m_+/\log d)]^h\right\}.                    \tag{3}
\]
The size and number of the other multiplier primes do not enter. For example, (3) proves uniform Estimate B if \(h\le K\log(2L)\) and \(m_+\le d^A\), for fixed \(K,A\), or if \(h\) is bounded with no size restriction. If the **whole** multiplier has \(\omega(m)\le K\log(2L)\), uniform Estimate B holds here for all \(m\): use (3) on the witnesses with \(q\le d\) using the rounded records below with \(\log d\) in place of \(\log m_+\), and use (20) of the height note at \(q>d\). These statements allow the unfixed part of the core to contain arbitrarily many split primes. [Large-denominator estimate (20)](Heights%20and%20denominator%20masks.md#mean-agreement-with-a-square-root-error-and-arbitrary-prime-powers)

For a witness \(i\), let \(c_i\) be the log weight of core primes dividing \(s_i\), using their full exponents in \(d\), including at three. Let \(b_i\) be the product of the full factors of \(q_i\) at split primes on the norm side \(t_i\). Then
\[
        t_i=3^{\mathbf1_{3\mid s_i}}d\,e^{-c_i}\,b_i^3 .
\]
At an active split prime exactly one Eisenstein prime divides \(\alpha_i=a_i+\omega b_i'\), where \(a_i,b_i'\) are the two primitive coordinates. This follows since a common prime factor of \(\alpha_i,\bar\alpha_i\) away from three would divide both coordinates.

Consider a cell of \(M\) witnesses with a common \(b_0\mid b_i\) and a common choice of Eisenstein prime at each \(p\mid b_0\). Let \(u=\max_i\log(b_i/b_0)\). We claim \(M\ll_\epsilon1\) whenever \(u\le\epsilon\log d/4\), independently of \(b_0\) and all the neutral multiplier factors. Divide every \(\alpha_i\) by the same Eisenstein integer of norm \(b_0^3\), using the specified prime powers, and call the result \(\gamma_i\). Then
\[
             \log|\gamma_i|^2\le\log d-c_i+3u+\log3.
\]
The coordinate determinant of \(\gamma_i,\gamma_j\) in the basis \(1,\omega\) is a nonzero integer for distinct witnesses: a real proportionality of the original \(\alpha\)'s gives the same primitive pair. Each core prime where the two roots agree divides this determinant to its full core exponent away from three. At a nonneutral agreement both \(\gamma\)'s belong to the same prime ideal power of index \(p^{v_p(d)}\), since only common multiplier powers were removed. At a neutral agreement \(p\nmid b_0\), and both belong to the kernel of the primitive linear congruence \(a+b'\equiv0\bmod p^{v_p(d)}\) after the common multiplication, invertible at \(p\). Omitting three costs at most \(2\log3\). The absolute determinant is at most \(2|\gamma_i||\gamma_j|/\sqrt3\). Thus the agreeing core weight for every unequal pair is at most
\[
             \log d-(c_i+c_j)/2+3u+O(1),                              \tag{4}
\]
with absolute error, even when the common multiplier is arbitrarily large.

Let \(I_d\) be the average agreeing core weight for two independent draws with replacement and let \(c\) be the mean \(c_i\). The forced neutral levels have weight \(Z\). On the other \(W=\log d-Z\) levels the mean neutral weight is \(c-Z\). Weighted Cauchy–Schwarz on the three frequencies gives
\[
       I_d\ge Z+W/2-(c-Z)+3(c-Z)^2/(2W),
\]
omitting the last term when \(W=0\). Averaging (4) with diagonal contribution \(\log d\) now yields
\[
        M\bigl((3Z-\log d)/2-3u-O(1)\bigr)\le O(1+\log d).
\]
This proves the cell bound for sufficiently large \(d\) in terms of \(\epsilon\). For bounded \(d\) the \(\gamma_i\) have bounded norm and are distinct, which proves it there too.

Recording \(b_i\) and its orientations exactly gives the first count in (3), including \(h=0\). For the second take \(h>0\) and at each split multiplier prime record absence or one of two active orientations. Record also \(\lfloor h v_p(b_i)\log p/(\delta\log d)\rfloor\), with \(\delta=\min(1,\epsilon/4)\). The sum of these integers is at most \(h\log m_+/(\delta\log d)\); if restricting to \(q\le Q\), replace \(\log m_+\) by \(\min(\log m_+,\log Q)\). Stars and bars bounds the number of records, including orientations, by the second expression in (3). The componentwise minimum of the actual exponents in a cell defines \(b_0\), and \(u\le\delta\log d\). Applying the constant bound in every cell completes the proof.

**At the threshold.** Write \(g=1+\omega(d)\). In a cell with the exact oriented \(b_i=b_0\), for every fixed \(C\) one has
\[
       Z\ge (\log d)/3-C(\log d)/\sqrt g
              \quad\Longrightarrow\quad M\ll_C g^{O_C(1)} .           \tag{5}
\]
In particular the first product in (3), times this polynomial in \(g\), still bounds the whole fiber in this wider range, with no dependence on the sizes of any neutral multiplier factors.

If \(g\) is bounded, each core word prescribes the ideal of \(\gamma_i\) up to the extra ramified factor of norm three. There are at most twelve generators to consider per word, by the six Eisenstein units. Assume now \(g\) sufficiently large in terms of \(C\), so \(Z\ge(\log d)/4\). Represent word \(i\) by a unit vector \(w_i\) with one coordinate equal to \(\sqrt{v_p(d)\log p/\log d}\) at the occupied root of each \(p\mid d\), all other entries zero. Its inner products are the agreeing core weights divided by \(\log d\). Put \(\mu=M^{-1}\sum_i w_i\). The lower bound on \(I_d\) gives \(1-c/\log d-\|\mu\|^2\le 3C/(2\sqrt g)\). For a fraction \(\gg1/\sqrt g\) of the rows, the bounded score \(-c_i/(2\log d)-\langle w_i,\mu\rangle\) is at most its mean plus \(1/\sqrt g\), by balancing positive and negative deviations. For this subset, (4) with \(u=0\) bounds the centered off-diagonal products by \(O_C(1/\sqrt g)\). The uncentered squared distances between different rows are at least \(2Z/\log d-O(1/\log d)\). Thus at most one centered vector has norm below \(1/5\). Normalize all the others and use the fixed-degree spherical polynomial bound in dimension at most \(3g\); it gives \(g^{O_C(1)}\) points. Restoring the discarded fraction proves (5). [One-sided spherical bound and proof after (13)](Heights%20and%20denominator%20masks.md#a-larger-tolerance-for-pairwise-disagreement)

**Arithmetic checks.** On all \(31{,}972\) primitive pairs \(1\le b\le a\le324\), integer arithmetic checked the exact neutral and norm factors, the squareclass at three, and the two local depth lists at every prime at least five; 49 pairs had \(D=1\). On \(F_{1729}\), coefficients in \([-7,7]^2\) on \((1,12),(9,10)\) supplied 37 different positive denominators. In 44 unequal-denominator comparisons there was a common oriented norm factor at split primes below 1000. Each raw coordinate determinant was divisible by its cube times the product of the agreeing core primes. Finally, complete enumeration of divisors \(s\) at each \(q\mid5\cdot149^2\cdot233\) on \(F_{4123}\) gave exactly the two pairs displayed above.
## A determinant that counts signed agreements on both factors

Use \(s,t,\Delta,D,v\) as above. Fix \(D\). For witnesses \(i,j\) with different primitive pairs put
\[
 T_{ij}=4D v_i v_j-9\Delta_i\Delta_j-3s_i s_j.
\]
This is a **positive integer** of size \(O(s_i s_j)\), with an absolute constant. Indeed it is the product of the lengths of \((\sqrt3\,s_i,3\Delta_i)\) and \((\sqrt3\,s_j,3\Delta_j)\) minus their scalar product. Equality in Cauchy–Schwarz would require equal \(\Delta/s\), hence the same oriented primitive pair. Writing \(H_i=\log(dq_i^3)/3\) gives \(\log s_i=H_i+O(1)\).

At a present prime \(p\) write \(e_i=v_p(dq_i^3)\). Call its role neutral if \(p\mid s_i\), and active otherwise. Each role has two signs. For an active \(p\ge5\), the sign records which root of \(-3\bmod p\) is \(3\Delta_i/s_i\). For a neutral \(p\ge5\), fix a place over \(p\) in \(\mathbb Q(\sqrt D)\) (use \(\mathbb Q\) if \(D=1\)); the sign records which of \(+1,-1\) equals \(3\Delta_i/(2v_i\sqrt D)\bmod p\). Then
\[
 2\sum_{\rm same\ neutral\ sign}\min(e_i,e_j)\log p+
   \sum_{\rm same\ active\ sign}\min(e_i,e_j)\log p
           \ \le\ H_i+H_j+O(1).                                      \tag{6}
\]
At a common neutral prime put \(z_i=3\Delta_i/(2v_i\sqrt D)\). Since \(1-z_i^2=3s_i^2/(4Dv_i^2)\), it agrees with its chosen sign modulo \(p^{2e_i}\) at \(p\ge5\). Thus \(4Dv_i v_j(1-z_i z_j)-3s_i s_j=T_{ij}\) vanishes to at least twice the smaller depth. At a common active prime, \((3\Delta_i/s_i)^2+3=12t_i/s_i^2\). Equal simple roots modulo \(p\) lift to equal roots modulo the smaller prime power. Also \(v_p(4Dv_i v_j)=(e_i+e_j)/2\). These two facts give the active contribution.

Both 2 and 3 are neutral when present. For their signs use whichever of \(\pm1\) is closer to \(z_i\) at a fixed place, with an arbitrary tie choice. Normalize the valuation by \(v_p(p)=1\). The valuation of \(2v_i\sqrt D=2\sqrt{3t_i}\) is bounded absolutely since \(v_2(t_i)=0,\ v_3(t_i)\le1\). Also \(v_p(s_i)=e_i+O(1)\). For large depth the identity for \(1-z_i^2\) gives agreement to precision \(2e_i-O(1)\): the two sign distances cannot both have valuation exceeding \(v_p(2)\). Integrality handles bounded smaller depth. The same formula for \(T_{ij}\) therefore loses only an absolute additive amount in (6). This includes arbitrary powers of two and three in the multiplier.

**Count in a field.** Let \(h=\omega(m)\), and let \(u(D)\) count the primes \(p^2\parallel d,\ p\nmid 6m\), for which \(p\equiv1\bmod3\) and \((D/p)=1\). The number of distinct occupied denominators admitting a witness in this class is
\[
 \ll 2^{u(D)} C^h\{1+\log d+\log(2+\log m)\},                         \tag{7}
\]
with absolute constants. In particular the factor \(2^{u(D)}\) is one for **every square-free core**, regardless of how many core primes split. Sum (7) over retained fields; a polynomial number of fields and \(h=O(\log\log(3dm^3))\) suffice in the square-free case. The positive-rank test for \(C_{d,D}\) can also discard an entire field, except for the primitive diagonal at \(dq^3=2\). [Second elliptic quotient](../Coupling%20constraints%20for%20Estimate%20A/The%20second%20elliptic%20quotient%20and%20its%20common%20binary%20class.md)

To prove (7), select one witness per denominator in the class. Work in a shell \(S\le\log q<2S\), initially with \(S\) larger than an absolute constant. Freeze the role at the \(u(D)\) primes. At \(p\nmid6m\) of odd core valuation, parity determines its role. At even positive valuation both roles are possible only at the counted primes. At every \(p\mid m\), record absence or the occupied role and sign, even if \(p\mid d,\ p\nmid q\). For \(h>0\) record also
\[
        \left\lfloor h\,v_p(q)\log p/(\delta S)\right\rfloor
\]
with fixed \(\delta=1/16\). The sum of the recorded integers is at most \(2h/\delta\), so stars and bars costs at most \(C^h\) including signs. The total discrepancy between a witness's multiplier log weights and the componentwise minima in its cell is at most \(\delta S\). For \(h=0\) there is only \(q=1\).

In a cell of size \(M\), let \(b=\mathbb E\log q,\ w=\mathbb E\sum_{p\mid q,\ {\rm neutral}}v_p(q)\log p,\ A=(\log d)/3\), and let \(c\) be the neutral core log weight, constant in the cell. The factorization of \(s\) gives \(c+3w=A+b+O(1)\), including the correction at three. Average the left side of (6) over independent draws including the diagonal. Each fixed-role core prime has sign agreement probability at least \(1/2\). The neutral coefficient is two and the active coefficient one, so the mean core contribution is at least \((3A+c)/2\). The recorded multiplier signs and depths contribute at least \(3(b+w)-6\delta S\). Together these exceed \(2(A+b)\) by at least \(3(b+w)/2-6\delta S-O(1)\). On the other hand (6) bounds the average by \(2(A+b)+O(1)+O((A+S)/M)\), since only diagonal pairs were omitted. Therefore \(M\ll1+A/S\). Summing over dyadic \(S\) proves (7); the finitely many small integer \(q\)'s count only once.

There is also a bound with **no factor \(2^{u(D)}\)** for denominators satisfying
\[
 \log q\ \ge\ (1/4+\eta)\sum_{p\ {\rm counted\ by}\ u(D)} v_p(d)\log p
 \qquad(\eta>0).
\]
The constant \(C\) in (7) may now depend on \(\eta\). Keep the multiplier records and leave the exceptional core roles free. If \(f\) is the empirical neutral frequency at a core level, its mean contribution per unit weight is at least \(f^2+(1-f)^2/2=(1+f)/2-3f(1-f)/2\). Thus with \(c\) now averaged the previous margin loses at most \(3/2\) times the sum of \(f(1-f)v_p(d)\log p\), at most one quarter of the displayed exceptional weight before that factor. By the restriction on \(q\) a positive proportion of \(b\) remains. Taking \(\delta\) sufficiently small in terms of \(\eta\) proves the assertion.

**Finite check.** Among all coprime \(1\le b\le a\le150\), 10,318 pairs of different witnesses shared \(D\). The exact divisibilities in (6) at \(p\ge5\) passed 1,216 neutral and 35,116 active sign matches, counting all four choices of signs on the second witness's radical and difference in the determinant. The archimedean positivity argument uses the unmodified positive signs.
