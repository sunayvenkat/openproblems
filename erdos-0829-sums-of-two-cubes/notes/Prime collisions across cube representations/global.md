# One conductor and the discriminant class of a cube sum

## Can every representation be put at one exact modular level?

### Takeaway

Yes. For \(n=dm^3\), \(d>0\) cube-free, let \(T=\prod_{q\ge5,\ q\mid n}q\). All unordered positive off-diagonal representations determine distinct rational \(j\)-invariants at the **single conductor \(576T^2\)**. Among rational \(j\) in \((0,1728)\), the complete 2-division field, the sixth-power class of the discriminant and one elementary denominator divisibility characterize the fiber exactly.

### Cited Findings

- The normalized Kraus–Frey curve \(E_{a,b}:Y^2=X^3+3abX+a^3-b^3\), for coprime positive \(a,b\) and \(N=a^3+b^3\), has discriminant \(-432N^2\). An orientation can be chosen with conductor exponents \(4+\mathbf1_{v_2(N)=1}\) at 2 and 2 at 3. At \(q\ge5\) it has multiplicative reduction for \(q\mid N\), good reduction otherwise. The prior project also proves geometric nonisogeny on each fixed cube core. [Prior proof, Theorems 1 and 2](../Frey%20curves%20on%20one%20cubic%20twist.md), [Kraus's attachment](https://projecteuclid.org/journals/experimental-mathematics/volume-7/issue-1/Sur-l%C3%A9quation-asp-3bsp-3csp-p/em/1047674269.full).
- The Artin conductor is the integral of invariant codimensions over the upper ramification filtration, including the tame term. The wild image of an elliptic \(\ell\)-adic representation is finite at a different residue characteristic. [Ulmer, §9, Theorem 1 and formula (9.1)](https://www.ams.org/proc/2016-144-06/S0002-9939-2015-12880-8/S0002-9939-2015-12880-8.pdf), [Silverman, local reduction](https://doi.org/10.1007/978-0-387-09494-6).

### Inferences

For \(A^3+B^3=n\), put \(g=\gcd(A,B)\), \(a=A/g,\ b=B/g,\ W=m/g\). Then \(N=a^3+b^3=dW^3\). The orientation required by the prior local Tate calculation is \(a^3-b^3\equiv3\bmod4\) when \(v_2(N)=0\), either orientation when \(v_2(N)=1\), and \(a\equiv1\bmod4\) when \(v_2(N)\ge2\). Twist every oriented \(E_{a,b}\) by the same squarefree integer \(2T\), so the short coefficients \(A_4,A_6\) become \((2T)^2 A_4,(2T)^3 A_6\). At each \(q\mid T\), good or multiplicative inertia is unipotent. The ramified quadratic twist gives zero invariants and zero Swan conductor, hence conductor exponent two. At 3 the twist is unramified. At 2 the original conductor \(f=4\) or \(5\) forces nontrivial wild inertia. On any positive upper ramification subgroup the representation of the finite wild image is semisimple in characteristic zero and has determinant one. If it fixes a vector, both one-dimensional constituents are trivial. Thus it has a single wild break \(b_2=(f-2)/2\le3/2\). The quadratic character of \(2T\) has local discriminant exponent three and upper break two. On the upper groups between \(b_2\) and 2 the twist is a nontrivial scalar, so it has no invariants on any upper group through 2, and is trivial above 2. The new conductor exponent is \(2+2\cdot2=6\). This proves the level \(2^6 3^2T^2\). The proof also works for any squarefree \(T\) prime to six **containing** all large primes of \(N\). The numerical exponents at two and three use the prior Tate calculation. The following characterization by \(j\) requires no local reduction tables. [Local Tate table and sign convention](../Frey%20curves%20on%20one%20cubic%20twist.md), [conductor integral](https://www.ams.org/proc/2016-144-06/S0002-9939-2015-12880-8/S0002-9939-2015-12880-8.pdf).

Write \(K=\mathbb Q(\sqrt{-3})\). For generic \(j\), all its rational models are quadratic twists, so the field of 2-torsion and \([\Delta]\in\mathbb Q^\times/\mathbb Q^{\times6}\) depend only on \(j\). The short cubic for a curve with 2-field \(K\) has roots \(r,(-r\pm s\sqrt{-3})/2\) with rational \(s>0,r\). Put \(a_0=(s-r)/2,\ b_0=(s+r)/2\). Its coefficients are exactly \(3a_0b_0,a_0^3-b_0^3\). When \(0<j<1728\) we have \(a_0b_0>0\) and both coordinates are positive. The identities
\[
  \Delta=-432(a_0^3+b_0^3)^2,\qquad
   \frac{j}{6912}=\frac{(a_0b_0)^3}{(a_0^3+b_0^3)^2}
\]
give the converse. If \([\Delta]=[-432d^2]\), the positive rational \((a_0^3+b_0^3)/d\) is a rational cube. Divide the coordinates by its cube root to get a pair on \(F_d\). Its unordered ratio is unique because \(z^3/(1+z^3)^2\) is strictly increasing for \(0<z<1\). In primitive coordinates \((a/W,b/W)\), \(\gcd(ab,dW^3)=1\). Consequently
\[
          \operatorname{den}(j/6912)=(dW^3)^2,\qquad
          \operatorname{den}(j/6912)\mid n^2\quad\Longleftrightarrow\quad W\mid m .
\]
Thus the conditions \(0<j<1728\), 2-field \(K\), \([\Delta]=[-432d^2]\) and \(\operatorname{den}(j/6912)\mid n^2\) give a literal bijection to the off-diagonal unordered positive integer representations. Every such \(j\) occurs at the above conductor. A diagonal and zero coordinates contribute \(O(1)\) to the ordered problem. This derivation of the converse uses only the roots of the cubic. [Kraus–Frey invariants](../Frey%20curves%20on%20one%20cubic%20twist.md).

For a small mixed example \(39312=2^3+34^3=15^3+33^3=182\cdot6^3\). The normalized pairs are \((1,17)/3\) and \((5,11)/2\). Their primitive sums \(4914,1456\) have 2-adic valuations one and four, so their original conductor exponents at two differ. After the common twist by \(182\) both curves have conductor \(576\cdot91^2=4\,769\,856\). This computation uses the local proof above.

### Gaps

Brumer–Silverman's actual Conjecture 3 bounds the number of rational isogeny classes of conductor \(L\) by \(O_\varepsilon(L^\varepsilon)\) for every fixed \(\varepsilon>0\). At \(L=576T^2\), this does not supply a fixed power of \(\log n\). The pointwise class-group torsion and discriminant-multiplicity conjectures in their usual forms also give discriminant to a fixed \(\varepsilon\), with no logarithmic bound. [Pierce–Turnage-Butterbaugh–Wood, Conjecture 1.11 and §4](https://intlpress.com/api/bgcloud-front/resource/pdf/volume/1806602059564609537-1806602059564609537-a7e2857afffceca2870bdc845b7b49c7.pdf#page=7), [Ellenberg–Venkatesh](https://math.stanford.edu/~akshay/research/sch.pdf).

## Can one discard the discriminant class while keeping the exact conductor and denominator divisor?

### Takeaway

No. There are genuinely represented inputs \(n_*\) of fixed cube core 1729 for which \(\exp(c\sqrt{\log n_*}/\log\log n_*)\) pairwise geometrically nonisogenous positive Kraus–Frey curves pass the same exact-level, 2-field, real-interval and scaled-\(j\)-denominator tests. The square classes of the discriminants all equal \([-3]\). Their sixth-power classes are pairwise distinct.

### Cited Findings

- The prior common-trace construction gives many Eisenstein integers of squarefree split norm at a prescribed trace, in a positive angular sector. [Earlier construction and its elementary count](<../../reports/Divisor constraints for cube sums.md>).
- Potentially good reduction of an elliptic curve is characterized by integrality of \(j\), and potential good reduction is invariant under isogeny. [Silverman, Chapter VII](https://doi.org/10.1007/978-0-387-09494-6).

### Inferences

Let \(h\sim X/(2\log X)\) count primes \(q\le X\) congruent to one modulo three. Take \(k=\lfloor\sqrt X/(10\log X)\rfloor\). For each \(k\)-subset of the \(h\) primes choose one of its \(2^k\) products of conjugate prime ideals in \(\mathbb Z[\omega]\). Pick a generator of each ideal in the sector \(|\arg\alpha|\le\pi/6\). These have modulus at most \(X^{k/2}\). Some positive integral trace \(t\le2X^{k/2}\) occurs for \(\gg(2h/(k\sqrt X))^k\ge e^{ck}\) generators. At most two with that trace have any one norm \(v\). Write \(\alpha=(t+b\sqrt{-3})/2\). The numbers \(x=(t+|b|)/2,\ y=(t-|b|)/2\) are positive integers with \(x\ne y\), \(x+y=t\), \(x^2-xy+y^2=v\) and \(x^3+y^3=tv\). Since \(v\) is squarefree, \(\gcd(x,y)=1\). Also \(\gcd(t,v)=1\), since a prime common to both divides \(3x^2\) and every prime in \(v\) is at least seven. [Prime number theorem for progressions](https://doi.org/10.4153/CJM-1950-007-5), [Eisenstein count](<../../reports/Divisor constraints for cube sums.md>).

Set \(m_*=t\prod_{q\le X,\ q\equiv1(3)}q\) and \(n_*=1729m_*^3\). Then \(\log n_*\asymp X\), \(n_*\) is represented, and \(tv\mid m_*\) for each of these \(v\). Their scaled \(j\)-denominators \((tv)^2\) all divide \(n_*^2\). They give curves at the one conductor \(576\,\operatorname{rad}_{\ge5}(n_*)^2\) by the preceding proof. Two distinct norms have a prime in their symmetric difference. This prime divides just one of their primitive cube sums, because neither shares any factor with \(t\). The first curve has \(j\)-valuation \(-2\) there, the second integral \(j\). Their differing potential reduction types prove geometric nonisogeny, including after the common twist. Each curve has 2-field \(K\) and \(0<j<1728\). For two different \(v,v'\), \(v/v'\) is not a rational cube. Their discriminants \(-432t^2v^2\) consequently occupy distinct classes modulo sixth powers, and at most one is the class required by \(n_*\). The actual count at \(n_*\) is polynomial in \(\log n_*\) unconditionally by height packing on the fixed rational Mordell–Weil group of \(F_{1729}\). [Fixed-twist packing](<../../reports/Two cube representation bounds.md>).

### Gaps

The lower construction varies the discriminant sixth-power class. It disproves a polylogarithmic count on the displayed larger modular family, not on a single actual cube-sum fiber. In particular prescribing only the **quadratic** discriminant class or the full 2-division field still permits the displayed superpolynomial population.

## Could a fixed mod-six representation give the missing bound on a genuine fiber?

### Takeaway

It cannot give a constant bound. There are inputs \(n_J\) of cube core nine whose actual pairs yield \(\gg(\log n_J)^{1/3}\) mutually geometrically nonisogenous elliptic curves of the same conductor, discriminant sixth-power class, and full mod-six Galois representation. The precise outstanding question is a polynomial bound on the number of admissible invariants with the discriminant class retained.

### Cited Findings

- \(F_9(\mathbb Q)=\mathbb ZG\), with \(G=(2,1)\) as one orientation. Each denominator \(W(kG)\), \(k>1\), has a prime absent from the preceding nonzero-index terms. [Rank-one model](https://www.lmfdb.org/EllipticCurve/Q/243/a/1), [Everest–Ingram–Stevens, Theorem 1.1](https://arxiv.org/pdf/math/0703553#page=1), [complete cleared fibers](<../../reports/Prime divisors of elliptic chords.md>).
- The projective 3-division polynomial and the halving interpretation for the Frey family appear in the earlier modular descent. The rational-double specialization below also follows by direct substitution. [Frey 3-division polynomial and resolvent](../Non-local%20arithmetic%20control%20and%20full%20closure%20of%20Estimate%20B.md).

### Inferences

Let \(m_J=\operatorname{lcm}_{1\le k\le J}W(kG)\), \(n_J=9m_J^3\). No \(|k|>J\) occurs in the positive fiber by the primitive divisor theorem. A positive proportion of the even indices \(1\le k\le J\) give positive points, by irrational rotation on the connected real elliptic circle. Select only those, one orientation for each. Since \(\log W(kG)\ll k^2\), the selected count is \(\gg J\gg (\log n_J)^{1/3}\). Their \(j\)-invariants are distinct by monotonicity, and their geometric isogeny classes are distinct by the project's fixed-core theorem above. Independently, losing at most an absolute factor also follows because a non-CM geometric isogeny between two rational curves descends after a quadratic twist of the target (Galois acts by signs on its rank-one homomorphism lattice), and a rational isogeny class has at most eight rational \(j\)-invariants. The set of rational CM invariants is finite. [Kenku, isogeny-class bound](https://www.sciencedirect.com/science/article/pii/0022314X82900257).

For a rational double its numerators are proportional, up to coordinate interchange, to \(a=u(u^3+2v^3), b=-v(2u^3+v^3)\), by the tangent formula. Substitution of \(Z=3u^2v^2\) zeros the projective 3-division quartic
\[
     Z^4+6abZ^2+4(a^3-b^3)Z-3a^2b^2 .
\]
Rescaling \(a,b\) rescales \(Z\), and interchange negates \(Z\). Its cubic resolvent is \((Y+4ab)^3-16(a^3+b^3)^2\). Since \(a^3+b^3=9W^3\), the resolvent always has splitting field \(L=\mathbb Q(\omega,\sqrt[3]6)\) of degree six. The rational quartic root puts the projective permutation group inside an \(S_3\) point stabilizer. Its action on the three pair partitions is faithful, so \(L\) is already the full projective field. The resulting projective representations are conjugate since the point stabilizers are conjugate in \(S_4=\mathrm{PGL}_2(\mathbb F_3)\) and every automorphism of \(S_3\) is inner. The quartic is separable for these nonsingular curves. [Projective Frey descent](../Direct%20projective%20Frey%20coset%20bounds,%20rational-double%20splitting,%20and%20Kummer%20independence.md).

Once two projective representations are conjugated to agree, their full lifts to \(\mathrm{GL}_2(\mathbb F_3)\) differ by a scalar quadratic character. At every \(q\ge5\) the untwisted Frey curves are semistable, so inertia acts with trace two on their 3-torsion. A character ramified there would change that trace to \(-2\ne2\bmod3\). Thus at most eight square classes, generated by \(-1,2,3\), can distinguish the lifts. Keep the largest of the at most eight groups. Its members have isomorphic full 3-torsion, and their full 2-torsion representations are the same transposition action of \(\operatorname{Gal}(K/\mathbb Q)\). Chinese remaindering gives isomorphic full mod-six representations. Applying the same twist \(2T\) to all preserves this equality within each fiber. [Tate curve and semistable inertia](https://doi.org/10.1007/978-0-387-09494-6).

### Gaps

No checked standard hypothesis allowing unbounded twist ranks gave a full upper bound in this search. The von Känel–Matschke conjecture bounds the number of rational \(S\)-integral points on a **fixed** rational Mordell equation, with a coefficient-dependent exponent. The Fermat coefficient here varies with \(d\), and making the curve fixed passes to varying cubic fields. Hall's conjectural upper bound on the height of an integral Mordell point does not control their number in this height interval. Pasten's degree-three logarithmic-error conjecture remains a sufficient all-input hypothesis via bounded ranks. [von Känel–Matschke, precise fixed-coefficient conjecture](https://bmatschke.github.io/solving-classical-diophantine-equations/), [Hall height conjecture](https://projecteuclid.org/journals/kodai-mathematical-journal/volume-41/issue-1/A-lower-bound-for-the-number-of-integral-solutions-of/10.2996/kmj/1521424830.pdf#page=1), [Pasten, Theorem 3.3](https://arxiv.org/html/1805.11205v2#S3).
