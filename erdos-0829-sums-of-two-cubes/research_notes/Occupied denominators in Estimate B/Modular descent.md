# The mod-three Frey torsor and occupied denominators

Let \(F_d:U^3+V^3=dW^3\), with origin \(O=[1:-1:0]\), for a positive cube-free integer \(d\). Write \(G=F_d(\mathbb Q)\). A primitive affine point has coordinates \(P=[a:b:q]\), with \(q>0\), \(\gcd(a,b)=1\), and \(a^3+b^3=dq^3\). Negation interchanges \(a,b\). The conclusions below count points and hence bound the number of distinct occupied divisors \(q\mid m\).

## What does the projective mod-three Frey representation measure?

### Takeaway

The four lines of \(E_{a,b}[3]\), where \(E_{a,b}:y^2=x^3+3abx+a^3-b^3\), form the Galois set of the four halves of \(P\) on \(F_d\). For \(d\ne2\), this gives projective image \(S_3\) exactly on \(2G\) and \(S_4\) on every other coset. The common \(S_3\) quotient cuts out \(\mathbb Q(\omega,\sqrt[3]{4d})\).

### Cited Findings

The Frey curve has its rational two-torsion point at \(e=b-a\). Its projective mod-three action permutes the four roots of its three-division quartic. The companion note proves geometric nonisogeny of the curves from distinct unordered pairs on one twist. This is compatible with the projective representations of two such curves being isomorphic. [Kraus's Frey model](https://projecteuclid.org/journals/experimental-mathematics/volume-7/issue-1/Sur-l%C3%A9quation-asp-3bsp-3csp-p/em/1047674269.full) · [Frey curves on one cubic twist](../../notes/Frey%20curves%20on%20one%20cubic%20twist.md)

### Inferences

**Identification of the four points.** Assume \(ab\ne0\) and \(s=a+b\ne0\). Translate the Frey model by \(x=e+v\) and put \(A=3e,\ B=3(a^2-ab+b^2)\). Its equation is \(y^2=v(v^2+Av+B)\). The four lines have shifted abscissas satisfying
\[
             3v^4+4Av^3+6Bv^2-B^2=0.                       \tag{1}
\]
For a geometric point \(R=[u:t:w]\) with \(-[2]R=P\), set \(z=(u+t)/(u-t)\). The tangent construction gives
\[
 [2]R=[-t(2u^3+t^3):u(u^3+2t^3):(u^3-t^3)w].
\]
Thus \(e/s=(1-6z^2-3z^4)/(8z)\). Substitution, using \(4B-A^2=3s^2\), gives a root of (1) with
\[
 v=\frac{s(1+3z^2)^2}{16z},\qquad
 k=\frac{B}{v^2}=\frac{9+3z^2}{1+3z^2},\qquad
 z=\frac{4s}{v(k-1)^2}.                                    \tag{2}
\]
All denominators here are nonzero. A half with \(u=t\) doubles to \(O\), a half with \(u=-t\) is an infinity point, and \(1+3z^2=0\) means \(u^2+ut+t^2=0\), which doubles to infinity. For fixed \(P\) the ratio \(u:t\) determines \(R\) because the nonzero third coordinate in the duplication formula fixes \(w\) after choosing a scale for \(u,t\). Hence (2) is injective on four points. It is Galois-equivariant and therefore bijective. Negation identifies \([-2]^{-1}P\) with \([2]^{-1}P\).

The Weierstrass form \(Y^2=X^3-432d^2\) of \(F_d\) shows that its two-torsion field is \(L=\mathbb Q(\omega,\sqrt[3]{4d})\), since \(432d^2=27(4d)^2\). The same cubic occurs in the Ferrari resolvent \((v_0+4ab)^3=(4d)^2q^6\). For \(d\ne2\) cube-free, the cubic defining \(L\) is irreducible, so its Galois group is \(S_3\). The image on the four halves is a subgroup of \(V\rtimes S_3=S_4\), \(V=F_d[2]\), with full linear image. Its kernel in \(V\) is trivial or all of \(V\) by irreducibility. In the former case the image has order six and fixes one point: its normal subgroup of order three has a unique fixed letter. In the latter case the image is all of \(S_4\). Thus existence of a rational cyclic Frey three-isogeny is equivalent to \(P\in2G\). A projective \(S_4\) image has full linear image \(\mathrm{GL}_2(\mathbb F_3)\). A lift of order two of a double transposition would be necessary for an isomorphic \(S_4\) subgroup. Both lifts of the projective class of \(\left(\begin{smallmatrix}0&1\\-1&0\end{smallmatrix}\right)\) square to \(-I\), and its projective action is such a double transposition.

**A positive exception.** On \(F_{26}\), \(R=[3:-1:1]\) gives \(-[2]R=[75:53:28]\). The sum is \(570752=26\cdot28^3\). Here \(z=1/2\), \(v=49\), and \(x=27\) is a root of the Frey three-division quartic. The irreducible cubic resolvent generates the splitting field \(\mathbb Q(\omega,\sqrt[3]{13})\).

The Frey-root calculation also admits an integral check. If \(P=-2[u:t:w]\), orient \(w>0\), put \(g=\gcd(u(u^3+2t^3),t(2u^3+t^3))\), and let \(\epsilon=\operatorname{sign}(u-t)\). In primitive coordinates \(s=\epsilon(u-t)^3(u+t)/g\). Equation (2) then gives the Frey root \(x=b-a+\epsilon(u^2+ut+t^2)^2/g\). The companion verifier checks it at 180 primitive signed half-pairs. [Exact BigInt checks](../../code/check_nonlocal_estimate_b_closure.mjs)

**Several denominators on one twist.** The projective splitting fields for \(P_1,P_2\) coincide exactly when their classes in \(G/2G\) coincide, for \(d\ne2\). Indeed the Kummer cocycle restricts over \(L\) to an \(S_3\)-equivariant homomorphism \(G_L\to V\). Restriction on Kummer classes is injective because \(H^1(S_3,V)=0\): restriction to the normal subgroup \(C_3\) has zero target and \(V^{C_3}=0\). A nonzero such homomorphism is onto. Two surjections with equal kernel differ by an \(S_3\)-equivariant automorphism of \(V\), necessarily the identity. Equal global classes give the same field by translation of halves by a rational point. For \(t\) independent classes the joint image over \(L\) is \(V^t\). Indeed a proper \(S_3\)-submodule of the semisimple module \(V^t\) is annihilated by a nonzero linear combination of the coordinate maps \(V^t\to V\), since \(\operatorname{End}_{S_3}(V)=\mathbb F_2\). This would give a relation among the restricted classes.

**A ray class bound for exact denominators.** If a set of points has denominators divisible by \(g\), let \(t\) be the dimension of their span in \(G/2G\). Let \(b(d,g)\) be the dimension over \(\mathbb F_2\) of the ray class group of \(L\) modulo \(24\mathcal O_L\), divided by its squares and the classes of all prime ideals over rational \(p\ge5\) dividing \(dg\). Then \(2t\le b(d,g)\). Indeed, at \(p\ge5\) dividing \(d\), the cubic \(X^3-432d^2\) has no rational \(p\)-adic root by valuation. Thus \(F_d(\mathbb Q_p)[2]=0\). The compact local group has an open pro-\(p\) subgroup, so multiplication by two is bijective on it. At \(p\ge5,\ p\mid g,\ p\nmid d\) each point reduces to an infinity flex of order dividing three, so it has a half over \(\mathbb Q_p\) by good reduction. At either kind of prime every prime of \(L\) splits completely in the joint half-field because \(L\) already contains the entire two-torsion. At every remaining \(p\ge5\) the half-field is unramified by good reduction. Over \(L\) this extension provides \(2t\) independent quadratic characters. Their conductors divide \(24\mathcal O_L\), since every local unit in \(1+8\mathcal O_v\) above two and \(1+3\mathcal O_v\) above three is a square by Hensel's lemma. The field \(L\) is totally imaginary. Artin reciprocity gives the bound. [Milne, elliptic curves, IV.3.2 and IV.3.5](https://www.pdmi.ras.ru/~lowdimma/BSD/Milne-Ell_curves-2006.pdf#page=119) · [Milne, class field theory, reciprocity and ray class fields](https://www.jmilne.org/math/CourseNotes/CFT.pdf)

For \(d\notin\{1,2,4\}\), let \(P_d(q)\) count unordered positive primitive pairs of exact denominator \(q\). Write \(r_p=\dim_{\mathbb F_2}F_d(\mathbb Q_p)[2]\). The same bound gives
\[
 P_d(q)\ \ll\ 2^{\,b(d,q)/2+\sum_{p\mid q,\ p\nmid6d}r_p}.             \tag{7}
\]
The secant inequality injects unordered exact-denominator pairs into \(G_q/2G_q\), where \(G_q\) consists of the origin and affine points whose denominator is divisible by \(q\). The image of this set in \(G/2G\) lies in a subspace of dimension at most \(b(d,q)/2\). The kernel of \(G_q/2G_q\to G/2G\) is an image of \((G/G_q)[2]\). The group \(G/G_q\) embeds into the product, at \(p\mid q\), of the local quotients of the three-isogenous Mordell curve by its formal subgroups of depth \(v_p(q)\), as in the secant proof. At an odd \(p\) each such subgroup is two-divisible. The local quotient consequently has at most \(2^{r_p}\) points of order dividing two, because the three-isogeny induces an isomorphism on two-torsion. At two the cost is bounded by \(2^3\), since the local elliptic group has an open copy of \(\mathbb Z_2\) and rational two-torsion dimension at most two. At three the cost is at most four. The good values of \(r_p\) are \(0,1,2\) for a three-cycle, transposition, and identity in \(\mathrm{Gal}(L/\mathbb Q)\), respectively. For \(q=1\) the local factor disappears and distinct positive primitive pairs give different nonzero global classes. The earlier ordinary class-group bound uses the nonnormal cubic subfield and pays no explicit local factor. Formula (7) records the extra splitting constraints of a prescribed denominator. [Secant injection and ordinary class-group bound](../../notes/secants.md)

### Gaps

Even a single projective Frey class retains an entire coset of \(2G\). A bound on the number of classes leaves the number of denominators inside each occupied class to be bounded.

## Which multiplier primes survive simultaneous binary and cubic division?

### Takeaway

Write \(\mathcal O=\mathbb Z[\omega]\), \(k=\mathbb Q(\omega)\), \(\lambda=1-\omega\), and fix \(n\ge2\). In \(nG\) a single exponential bound depends only on the primes of \(m\) splitting completely in \(L_{d,n}=k(F_d[n\lambda])\). In particular \(n=6\) imposes both full two-torsion and full \(\lambda^3\)-torsion rationality at the *same* primes. The constants below can depend on \(n\).

### Cited Findings

Beukers and Schlickewei bound the number of solutions \(f+h=1\) in a subgroup of \((\mathbb C^\times)^2\) of rank \(r\) by \(2^{8r+8}\). The earlier division-by-three argument imposes full \(\lambda^{2a+1}\)-torsion at prime factors of the norm of a \(3^a\)-multiple. Its constants are uniform in \(a\). It also proves a bound using all split multiplier primes on each coset of \(3G\). [Beukers–Schlickewei, Theorem 1.1](https://webspace.science.uu.nl/~beuke106/s-units.pdf#page=1) · [Split primes of the multiplier and division by three](../../notes/Split%20primes%20of%20the%20multiplier%20and%20division%20by%20three.md)

### Inferences

**Theorem.** Let \(s_n(d,m)\) count primes \(p\mid m\), \(p\nmid6nd\), splitting completely in \(L_{d,n}\). There is \(C_n\), independent of the rank, \(d\) and \(m\), such that
\[
 \#\{P\in nG:\ a,b>0,\ q(P)\mid m\}\le C_n^{1+s_n(d,m)}.       \tag{3}
\]
For \(n=2\) the counted primes are precisely \(p\mid m\), \(p\nmid6d\), with \(p\equiv1\bmod3\) and \(4d\) a cube modulo \(p\). For \(n=6\) the field is the compositum of \(k(F_d[2])\) and \(k(F_d[\lambda^3])\), by the Chinese remainder theorem in \(\mathcal O\).

*Proof.* On \(E=F_1\) the CM action of \(\omega\) is \([U:V:W]\mapsto[\omega U:\omega V:W]\), so \(E[\lambda]\) consists of the three infinity flexes. Complex uniformization and the Euclidean property of \(\mathcal O\) identify \(E[n\lambda]\) with the free module of rank one over \(\mathcal O/(n\lambda)\). There are at least three distinct negation-pairs of module generators. Indeed \(\#(\mathcal O/(n\lambda))^\times\ge 6\): the six units already have distinct images, since every nonzero difference between units has norm at most \(4<3n^2\). Choose one representative from each of three such pairs. Each chosen point \(U_i\) maps under \([n]\) to a nonidentity infinity flex. The integer \(3n\) kills all selected points. [CM and the lattice description](https://www.jmilne.org/math/CourseNotes/CM.pdf)

Scale \(F_d\) to \(E\) by \(\phi[U:V:W]=[U:V:\sqrt[3]d\,W]\), which preserves \(O\) and commutes with CM. Use the negation quotient \(x=W/(U+V)\) on \(E\), of degree two. This is a Weierstrass abscissa up to a unit away from 2 and 3: \(X=12W/(U+V)\), \(Y=36(U-V)/(U+V)\) give \(Y^2=X^3-432\). The numbers \(e_i=x(U_i)\) are finite and distinct, and at every prime \(p\nmid6n\) they remain integral and distinct. In fact prime-to-\(p\) torsion reduces injectively, and the abscissa separates negation-pairs on the smooth reduction. Work in \(K=k(\sqrt[3]d,E[n\lambda])\), which has degree bounded solely in terms of \(n\).

Take \(P=nR\) with \(R\in G\), and let \(y=x(\phi R)\). If \(y\) meets \(e_i\) in the residue projective line at a place above \(p\nmid6n\), then \(\phi R\) reduces to \(\pm U_i\) and \(\phi P\) to a nonzero infinity flex. No prime \(p\mid d\) can occur: for every rational \(R\) the scaled primitive coordinates give \(\phi R\) reducing to an infinity flex at such \(p\), whereas \(U_i\) has annihilator \(n\lambda\) under reduction. Otherwise \(p\mid q(P)\), and the nontrivial infinity slope of \(P\) implies \(p\equiv1\bmod3\). Over \(\mathbb F_p\), the reduction of \(R\) on the *original* twist is rational, has annihilator \(n\lambda\), and generates \(F_d[n\lambda]\). All CM endomorphisms commute with Frobenius at this split prime, hence the entire module is rational over \(\mathbb F_p\). The division extension is unramified here by good reduction, and \(p\) splits completely in \(L_{d,n}\). [Prime-to-residue-characteristic torsion and unramified descent](https://www.pdmi.ras.ru/~lowdimma/BSD/Milne-Ell_curves-2006.pdf#page=120)

Let \(S\) contain the infinite places and the places of \(K\) over \(6n\) and these \(s_n(d,m)\) primes. Outside \(S\) the three valuations of \(y-e_i\) are equal. They are zero at integral \(y\) and are all \(v(y)\) at a pole. Define
\[
 b=\frac{e_3-e_2}{e_3-e_1},\qquad
 f=b\,\frac{y-e_1}{y-e_2},\qquad 1-f=(1-b)\frac{y-e_3}{y-e_2}.       \tag{4}
\]
Both entries are \(S\)-units. The group of pairs of \(S\)-units has rank \(O_n(1+s_n(d,m))\) by Dirichlet's theorem. The unit-equation bound and the degree-two quotient prove (3). Global coincidences with a puncture give \(P\) at infinity and are already excluded; a pole of \(x\) also maps to \(O\).

**Explicit binary support.** At \(n=2\) one can see the restriction without computing a torsion field. For \(R=[u:v:w]\) primitive, the factor \(B=u^2+uv+v^2\) divides the denominator of its double away from 3 by the duplication formula. No prime \(p\ge5\) dividing \(B\) divides a doubling numerator because \(u^3=v^3\not\equiv0\pmod p\). At this prime \(u/v\) has order three, \(dw^3\equiv2u^3\not\equiv0\), and \(4d\equiv(2u/w)^3\). Also
\[
   \left(\frac{\sqrt[3]d\,w}{u+v}\right)^3+2
                 =\frac{3B}{(u+v)^2}.
\]
The three roots of the left-hand cubic give exactly the three puncture abscissas in (4) at this level.

In particular, if no such good prime divides \(q(P)\), then a positive double on \(d\notin\{1,2,4\}\) is necessarily \([4:5:3]\) on \(F_7\), up to interchange. Indeed \(B\) is odd by primitivity and \(v_3(B)\le1\), since \(B=(u-v)^2+3uv\). Hence \(B=1\) or \(3\). Enumerating \(u^2+uv+v^2\le3\) using \((2u+v)^2+3v^2\le12\) leaves axial, infinity, or diagonal points, and \((2,-1)\) up to swaps and simultaneous sign. The last point doubles to \([5:4:3]\), and the first possibilities yield no positive pair on the indicated twists. In particular every positive primitive integral point on those twists has full linear Frey mod-three image.

**Absolute constants at mixed depths.** If \(n=2^b3^a\) with \(b\ge1,\ a\ge0\), the constant in (3) is absolute, independent of both \(a\) and \(b\). Apply (4) at the fixed level two, writing \(P=2R\) with \(R=(n/2)T\). If \(R\) meets a chosen puncture, its reduction has annihilator \((2\lambda)\). The annihilator of the reduction of \(T\) then equals \((n\lambda)\). In detail \(n\lambda T=0\), and at each prime ideal over \(2,3\) the valuation of the annihilator of \(T\) is that of \(n/2\) plus that of \(2\lambda\), since the latter valuation is positive at both primes. Frobenius again fixes \(F_d[n\lambda]\), while the field and three abscissas used in (4) are those of the level-two proof. Every eligible prime satisfies \(3n^2\mid\#F_d(\mathbb F_p)\) and \(p\ge(\sqrt3\,n-1)^2\) by Hasse's bound.

At \(n=6\) the eligible good primes have an elementary description: \(p\equiv1\bmod9\) and both \(2\) and \(d\) are cubes modulo \(p\). Full \(F_d[\lambda^3]\) implies full \(F_d[3]\), hence the axial flexes show that \(d\) is a cube. On \(F_1\), at a prime split in \(k\) all flexes are rational, so its Eisenstein Frobenius is \(\pi=1+3t\). Since \(p=N(\pi)=1+3\operatorname{Tr}(t)+9N(t)\), \(p\equiv1\bmod9\) is equivalent to \(\lambda\mid t\) and hence to rationality of \(F_1[\lambda^3]\). The remaining \(F_d[2]\) condition is that \(4d\) be a cube, which reduces to the cubic residuacity of \(2\) here. [CM Frobenius on the cubic at split primes](../../notes/Split%20primes%20of%20the%20multiplier%20and%20division%20by%20three.md)

For example \(G_0=[2:-1:1]\) on \(F_7\) has \(2G_0=[5:4:3]\) and \(3G_0=[-17:73:38]\) by the line \(7U+V=13W\). The denominator of \(6G_0\) is \(2^2 3^2\cdot5\cdot19\cdot1459\). Both \(19,1459\) equal one modulo nine and see \(7\) as a cube. Only \(1459\) sees \(2\) as a cube, and it is the sole good factor of the binary norm \(17^2-17\cdot73+73^2=3\cdot1459\). [Exact cubic-residue checks](../../code/check_nonlocal_estimate_b_closure.mjs)

The repository's primitive-prime theorem gives a lower bound on the number of these primes. Suppose \(P=jG_0\) is nontorsion on a saturated rational line, \(j>0\), \(n=2^b3^a\mid j\) with \(b\ge1\), and \(q(P)\mid m\). Then
\[
              s_n(d,m)\ \ge\ \tau(j/n)-\mathbf 1_{n=2}.
\]
For each \(h\mid j\) divisible by \(n\) with \(h\ge3\), choose the good split prime that first appears at \(h\) and takes \(hG_0\) to a nonidentity infinity flex. The point \((h/2)G_0\) reduces to a point killed by \(2\lambda\). It has nonzero \(\lambda\)-part, since its double is a nonzero flex, and nonzero two-part, since \(p\) misses the earlier denominator. Hence its annihilator is exactly \((2\lambda)\). Apply the mixed-depth argument to \((h/n)G_0\) to obtain complete splitting in \(L_{d,n}\). Also \(jG_0\) reduces to an infinity flex because \(h\mid j\), so the prime divides \(m\). Distinct first indices give distinct primes. In particular \(s_n(d,m)=0\) excludes every nontorsion \(n\)-multiple at all mixed depths \(n>2\). [The size of primes new on a rational line, sharp exceptional index](../../notes/The%20size%20of%20primes%20new%20on%20a%20rational%20line.md#the-sharp-exceptional-index-on-every-rational-line)

### Gaps

Equation (3) admits exponentially many solutions if \(m\) contains many completely split primes. A multiplier can consist entirely of such primes, irrespective of their natural density.

## What survives on every coset?

### Takeaway

For a represented coset \(c\) of \(3nG\), a single Frobenius test in the joint division field controls the exceptional good primes. At shared core and multiplier primes, only the split primes at which the represented coset reduces to a nonidentity infinity flex need be counted.

### Cited Findings

The earlier \(3G\)-coset proof fixes valuations above \(p\mid d,\ p\nmid m\) by transporting to \(F_1\) and taking quotients with a base solution. The earlier core-class estimate also takes the minimum of the allowed trace-side and norm-side supports in a Thue–Mahler count. Counting all split primes of \(dm\) via an Eisenstein factorization alone is already covered by those results. [Division by three on a coset](../../notes/Split%20primes%20of%20the%20multiplier%20and%20division%20by%20three.md) · [Neutral-side Thue–Mahler bound](../../notes/neutral-thue-mahler.md)

### Inferences

**Theorem.** Fix a positive represented \(P_0\) with \(q(P_0)\mid m\) in \(c=P_0+3nG\), choose \(nR_0=P_0\), and choose three punctures \(D_i=\phi^{-1}U_i\) as above on \(F_d\). Set
\[
 H=\mathbb Q(\omega,F_d[n\lambda],R_0).
\]
This is Galois over \(\mathbb Q\): the torsion module is conjugation-stable and all conjugates of \(R_0\) differ from it by \(n\)-torsion. Its degree is bounded in terms of \(n\). Let \(s(c,m)\) count the following rational primes.

- Count \(p\mid m,\ p\nmid6nd,\ p\equiv1\bmod3\) if some Frobenius representative \(\sigma\in\mathrm{Gal}(H/\mathbb Q)\) and some \(D\in\{\pm D_1,\pm D_2,\pm D_3\}\) satisfy
  \[
                    \sigma R_0-R_0=(\sigma-1)D.                \tag{5}
  \]
- Count \(p\mid\gcd(d,m),\ p\nmid6n,\ p\equiv1\bmod3\) if \(\phi P_0\) reduces to a nonidentity infinity flex at a place above \(p\).

Then
\[
        \#\{P\in c:\ a,b>0,\ q(P)\mid m\}\le C_n^{1+s(c,m)}.   \tag{6}
\]
In (5) both sides take values in \(F_d[n]\), because \(nD\) is a \(k\)-rational infinity flex and \(\sigma|_k=1\). At \(n=6\) equality tests both its \(2\)-primary and its \(3\)-primary components using the same representative \(\sigma\) and the same \(D\).

*Proof.* For \(P=P_0+3nT\) use \(R=R_0+3T\), and form (4) on \(E\) in the bounded-degree field \(K=H(\sqrt[3]d)\). At any good \(p\nmid6nd\), contact with the puncture \(D\) implies \(p\mid q(P)\) and \(p\equiv1\bmod3\) as above. Apply arithmetic Frobenius at the place of \(H\) to the equality of reductions \(R\equiv D\). The difference of \(\sigma R-R\) and \(\sigma D-D\) is \(n\)-torsion reducing to zero. It vanishes, since \(p\nmid n\); also \(\sigma R-R=\sigma R_0-R_0\). The field \(H\) is unramified here: the division points of \(P_0\) form the fiber of the finite étale map \([n]\) over its section in the good local abelian scheme. Thus failure of (5) makes both entries of (4) units.

At \(p\mid d,\ p\nmid6n\), the reduction of \(\phi T\) is always an infinity flex, so \(\phi R=\phi R_0+3\phi T\) has fixed reduction. It follows that \(\phi P\) has fixed reduction as well. If \(p\equiv2\bmod3\), the primitive rational slope forces this latter reduction to be \(O\). If it is \(O\) at any place, then none of the chosen punctures can be met at that place. When \(p\nmid m\), suppose that \(\phi R\) meets a puncture \(\pm U_i\). Both \([n]\) at that point and the quotient \(x\) there are étale, the latter because \(U_i\) has order greater than two. On \(E\) the parameter \(W/V\) is a uniformizer along the section \(n(\pm U_i)\), a nonidentity infinity flex, at \(p\nmid3\). For \(\phi P=[a:b:\sqrt[3]d\,q]\) its valuation is \(v(\sqrt[3]d)\), because \(p\nmid bq\). Consequently \(v(y-e_i)=v(\sqrt[3]d)\) throughout this coset, and all other differences \(y-e_j\) are units there. This conclusion uses the fact that étale local parameters at the two sections differ by a unit in the completed good model. If no puncture is met, both entries of (4) are units. The same argument explains why the second bullet suffices for primes dividing both \(d\) and \(m\).

Writing \(f_0\) for (4) at \(R_0\), both \(f/f_0\) and \((1-f)/(1-f_0)\) are therefore units outside the primes in the two bullets and the primes over \(6n\). Adjoining \((f_0,1-f_0)\) to the group of pairs of these units raises its rank by at most one. Applying the unit-equation bound again proves (6).

### Gaps

To sum (6) one needs to control the number of occupied classes together with their Frobenius supports. Bounding the first by \(\#(G/3nG)\) retains exponential dependence on the rank. At \(q=m=1\), (6) gives uniform boundedness in each \(3nG\)-coset, consistent with the previous \(3G\)-coset theorem. It does not settle the unrestricted primitive estimate at a fixed sum.
