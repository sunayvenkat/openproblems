# Primitive representations of a sum of two cubes

## What do high-order characters count?

### Takeaway

For each sufficiently large integer \(N\), the ordered positive primitive count equals the nearest integer to a character sum restricted simultaneously to order greater than \((\log N)^{1-\delta}\) and conductor greater than \(N^{1/3-\epsilon}\), for fixed \(0<\delta<1\) and \(0<\epsilon<1/3\).

### Cited findings

- The project uses Eisenstein unit equations and characters at individual prime divisors. [Prior one-prime calculation](../prime-factor-congruences.md)
- The published problem includes imprimitive pairs. [Erdős Problems 829](https://www.erdosproblems.com/829)

### Inferences

**Exact formula.** Write \(\mathcal O=\mathbb Z[\omega]\), \(\omega^2+\omega+1=0\), \(\vartheta=1+2\omega=\sqrt{-3}\). A primitive pair \(a,b>0\) gives \(s=a+b\), \(Q=N/s\), and \(\alpha=a+\omega b\). Then \(\mathrm N\alpha=Q\) and \(\operatorname{Tr}(\omega\alpha)=-s\). Take \(N>216\).

Sum over \(s\mid N\) with \(N<s^3<4N\). Put \(e=\mathbf1_{3\mid N}\). Require \(3^e\mid s\), \(v_3(Q)=e\), and \(Q'=Q/3^e\) supported entirely on split primes \(p\equiv1\bmod3\) and coprime to \(s\). Necessity follows from \(\gcd(s,Q)\mid3\), the absence of inert primes in a primitive Eisenstein norm, and \(v_3(Q)=1\) whenever \(3\mid s\). Set \(m=s/3^e>1\) and

\[
 G_m=(\mathcal O/m\mathcal O)^\times
       \big/\big((\mathbb Z/m\mathbb Z)^\times\operatorname{im}(\mu_6)\big),
 \qquad
 c_m=\begin{cases}[\vartheta]&e=0,\\1&e=1.\end{cases}
\]

For each \(p^v\parallel Q'\), set \(t_p=[\pi_p^v]\) with \(\pi_p\bar\pi_p=p\). The contribution of \(s\) to the **ordered** primitive count is exactly

\[
 \frac{1}{|G_m|}\sum_{\chi\in\widehat G_m}\overline{\chi(c_m)}
       \prod_{p\mid Q'}\bigl(\chi(t_p)+\overline{\chi(t_p)}\bigr).
 \tag{1}
\]

Unique factorization gives the candidate generators of norm \(Q\) as unit multiples of \(\vartheta^e\gamma\), with \(\gamma\) selecting one of \(\pi_p^v,\bar\pi_p^v\) at each prime. Their residues are inverse classes in \(G_m\). When \(e=0\), trace zero of \(A+B\omega\) modulo \(s\) means \(B=2A\bmod s\), so the element is a scalar multiple of \(\vartheta\). This works also at even \(s\). When \(e=1\), \(\operatorname{Tr}(\vartheta(A+B\omega))=-3B\), so divisibility of the trace by \(s\) means \(A+B\omega\) is scalar modulo \(m\). The scalars are units since \((Q',s)=1\). In both cases allowing the six unit rotations gives precisely \([\gamma]=c_m\).

The image of \(\mu_6\) modulo scalar units has order three since \(m>1\). A successful orientation hence specifies the rotation up to sign. The trace cannot vanish in \(\mathbb Z\). For \(e=0\) vanishing requires norm \(3t^2\); for \(e=1\) it requires \(\gamma\) rational up to a unit, precluded by \(Q'>1\) and the chosen ideal orientations. Since \(2\sqrt Q<2s\), the trace is \(\pm s\). Fix the sign to obtain \(\operatorname{Tr}(\omega\alpha)=-s\). The coefficients of \(\alpha\) have \(a+b=s>0\) and \(ab=(s^2-Q)/3>0\). They are coprime from the ideal orientations, including exponent at most one at \(\vartheta\). This bijection and finite character orthogonality prove (1).

**Discarded terms.** The local group orders before taking the global unit quotient are \(p^{v-1}(p-\chi_{-3}(p))\) at \(p^v\). Hence

\[
 |G_m|=\frac m3\prod_{p\mid m}(1-\chi_{-3}(p)/p)
      \gg \frac{m}{\log\log(3m)},\qquad m\asymp N^{1/3}.
\]

Define the conductor of a character as the least \(f\mid m\) through whose residue group it factors. The number of characters at a given \(f\) is at most \(f\prod_{p\mid f}(1+1/p)\). Each \(s\) has \(N^{o(1)}\) conductor divisors, the number of \(s\) is \(N^{o(1)}\), and every character product is at most \(2^{\omega(Q')}=N^{o(1)}\). All terms with \(f\le N^{1/3-\epsilon}\) therefore have total absolute mass \(N^{-\epsilon+o(1)}\).

The local torus at \(p\ge5\) is cyclic. At split primes it is the ordinary cyclic unit group. At inert primes its prime-to-\(p\) part has order \(p+1\), and the logarithm identifies the principal-unit quotient with \(p\mathcal O_p/(p\mathbb Z_p+p^v\mathcal O_p)\), cyclic of order \(p^{v-1}\). The exceptional local factors at \(2,3\) have bounded generator rank independently of \(v\), by logarithms on \(1+p^2\mathcal O_p\). Summing over possible orders, there are \(\ll K^{\omega(m)+O(1)}\) characters of order at most \(K\). The factorial bound gives \(\omega(m)\le(1/3+o(1))\log N/\log\log N\). For \(K=(\log N)^{1-\delta}\), the total absolute mass of the corresponding terms is at most \(N^{-\delta/3+o(1)}\). Summing the two error bounds proves the stated rounding result. The retained sum is real by conjugation.

### Gaps

A uniform logarithmic bound on the retained correlations is missing. For \(n=dt^3\) with \(d\) cube-free one must add primitive counts at \(dq^3\) over \(q\mid t\). Rounding is justified per \(dq^3\); summing individually small errors without counting the divisors would be unsound.

### Sharpening the two cutoffs

**Order.** Put \(H=\log N\) and fix \(0<\theta<1/\log 2\). From the exact primitive sum one may discard every character of order
\[
 k\le K=\exp(\theta\log H\log\log H)
\]
with total absolute error at most \(\exp(-c_\theta H/\log\log H)\). This includes all fixed powers of \(\log N\). The number \(1/\log2\) enters in the same way as in a classical lower bound for the minimal order of Carmichael's exponent. [Erdős, Pomerance and Schmutz, Theorem 1](https://math.dartmouth.edu/~carlp/PDF/lambda.pdf)

To prove the estimate, before dividing by global units consider the fraction of characters whose order divides a fixed \(k\le K\). It is the product of its local fractions, by CRT. Passing to global-unit-trivial characters inflates the bound by at most three. Put \(B=6+4\theta\log\log H\), and choose \(0<a<(1-\theta\log2)/2\). For \(p^v\parallel m\) larger than \(H^B\) its local fraction is \(\ll k^2/p^v\ll(p^v)^{-1/3}\), including \(p=2,3\). For these exceptional primes use the bounded-index rank-at-most-two subgroup described above. Among powers \(p^v\le H^B\), the primes dividing \(6k\) account for at most \(O(B\log H\log(2k))=o(H)\) of the logarithmic weight. At the other prime powers with \(v\ge2\), since \(p\nmid k\) the local fraction is at most \(p^{1-v}\le(p^v)^{-1/2}\).

At a remaining \(p\) of exponent one put \(d_p=\gcd(k,p-\chi_{-3}(p))\). If \(d_p>p^{1-a/B}\), then \(p=d_pt+\chi_{-3}(p)\) for \(t\ll H^a\). Hence at most \(O(\tau(k)H^a)\) primes are exceptional. Wigert's divisor bound uniformly for \(k\le K\) gives \(\tau(k)\le H^{\theta\log2+o(1)}\). Their total weight \(O(\tau(k)H^a B\log H)\) is \(o(H)\). Every other such prime has local fraction \(d_p/(p-\chi_{-3}(p))\le p^{-a/B}\,p/(p-\chi_{-3}(p))\). The product of the correction factors over all these primes is at most \(O(\log\log(3m))\). Since \(\log m=H/3+O(1)\), the product fraction is \(\ll\exp(-c H/\log\log H)\). There are at most \(K\) possible \(k\). Over all \(s\), the character products together cost at most \(3^{\omega(N)}=\exp(O(H/\log H))\) using the three labels. Both costs are absorbed by reducing \(c\).

**Conductor across all layers.** For the full integer \(n\) let \(H=\log n\), choose any \(B>\log3\), and put \(D=\exp(BH/\log H)\). Discard in each primitive layer the characters of conductor \(f\le m/D\), where \(m\) belongs to that layer and divisor \(s\). Keep small primitive inputs exact. The combined error over every divisor layer is \(o(1)\), so here rounding may be performed once at the end. In fact, for fixed \(0<\eta<1\), the discarded fraction is at most
\[
 (\log H)^{O(1)}\sum_{\substack{d\mid m\\d\ge D}}\frac1d
 \le D^{-1+\eta}\exp(o(H/\log H)).
\]
The last estimate bounds the sum of \(d^{-\eta}\) by \(\prod_{p\mid n}(1-p^{-\eta})^{-1}\). Its logarithm is \(O_\eta(1+\omega(n)^{1-\eta})\), by bounding the \(j\)th prime below by \(j+1\). The same reasoning works with primes of \(m\), since \(m\mid n\). Adding orientations and primitive layers costs at most \(\tau(n)^{\log_2 3}\). Indeed at a prime of exponent \(e\ge1\) there are at most three labels per positive residual exponent \(e-3j\), and a single option at zero. This count is 3 at \(e=1,2\), and at most \(e+3\le(e+1)^{\log_2 3}\) for \(e\ge3\). Wigert bounds the product by \(\exp((\log3+o(1))H/\log H)\). Choose \(\eta\) with \((1-\eta)B>\log3\).

## What can one prime distinguish without high powers of three?

### Takeaway

There is a full-order residue criterion at a split prime, including when \(v_3(P-1)=1\). Designing two independent positions in an ordinary positional numeral system simultaneously decodes labels and relevant variable exponents.

### Cited findings

- The three rows used below are implied by the elementary three-term Eisenstein relation, recorded in the prior project. [Source for the three rows](../prime-factor-congruences.md)

### Inferences

Reduce at \(\pi_0\mid P\), take discrete logarithms in \(\mathbb F_P^\times\), and reduce modulo \(L=(P-1)/6\), which kills the six units. Write \(X_j,Y_j\) for the logarithms of \(\pi_j,\bar\pi_j\), where \(p_j=\pi_j\bar\pi_j\). Each primitive pair gives \(s+\omega\alpha+\bar\omega\bar\alpha=0\). At \(\pi_0\), one term vanishes. For exponent \(E=v_{p_j}(N)\) of the primitive input, the contributions of \(p_j\) to the logarithm of the ratio of the two surviving terms are

| Label at \(P\) | Label \(0\) at \(p_j\) | Label \(+\) | Label \(-\) |
|---|---|---|---|
| \(0\) | \(0\) | \(E(X_j-Y_j)\) | \(E(Y_j-X_j)\) |
| \(+\) | \(E(X_j+Y_j)\) | \(-EY_j\) | \(-EX_j\) |
| \(-\) | \(E(X_j+Y_j)\) | \(-EX_j\) | \(-EY_j\) |

Indeed the three ratios, up to units, are \(\alpha/\bar\alpha,s/\bar\alpha,s/\alpha\). The omitted \(P\) contribution is fixed in a given row when the exponent at \(P\) is one. Every row equals a fixed target.

For square-free \(N=P\prod_{j=1}^h p_j\), if all \(3^h\) totals are different in each row, there is at most one unordered pair. The neutral row accepts only all-neutral (its total is zero), giving the impossible sum \(s=N\). Conjugating swaps the two remaining rows and preserves the neutral support. For example \(X_j=3^{j-1},Y_j=0,L>3^h-1\) suffices by ordinary balanced ternary. No divisibility of \(L\) by three is required.

At \(N=1{,}377{,}361=108^3+49^3=31\cdot157\cdot283\) take generator 3 modulo 283, \(\omega\mapsto238\), and \(L=47\). With \(6+\omega,13+\omega\) over 31 and 157 the log pairs are \((20,14),(43,20)\) modulo 47. Sums of the two three-element columns are distinct in every row. The example has exactly one unordered positive pair. All three primes have \(v_3(p-1)=1\).

**The version for variable common divisors.** Suppose a designed prime \(p_j\) occurs in the full input to exponent \(1+3t_j\), \(0\le t_j\le T\), with \(T\) fixed. After division by the cube of any common factor, its primitive exponent is in \(\{1,4,\ldots,1+3T\}\). Write \(E_*=1+3T\), choose an integer \(b>2E_*+1\), and assign \(X_j=b^{2j-2},Y_j=b^{2j-1}\). Take \(L>2E_*(b^{2h}-1)/(b-1)\). A row total determines every signed coefficient on these positions, since differences are bounded by \(2E_*<b-1\) and the total difference is smaller than \(L\).

In the two nonneutral rows the coefficient pair determines both \(E\) and the label. In the neutral row the only ambiguity is \(E\) at neutral primes; these primes make no contribution to \(\alpha\). Thus fixing the exponent/label data at all exceptional split primes determines \(\alpha\) up to six units in every row. Each \(\alpha\) determines \((a,b)\), and the full input \(n\) determines the gcd by cubing. If the exceptional primes have total valuation at most \(K\), this yields at most \(18\cdot6^K\) ordered pairs by a crude count. Extra inert primes \(\ell\equiv1\bmod P\) produce no additional label or logarithm, no matter what exponents they have. Their common-coordinate contributions are recovered from the primitive pair and \(n\). Such primes exclude 2,3 for large \(P\).

### Gaps

If every tester \(p\) has \(p\le(\log n)^C\), then \(k\) residue ratios have at most \((\log n)^{Ck}\) values. Injectivity on all \(3^h\) words needs \(k\ge h\log3/(C\log\log n)\). Arbitrary inputs need not have one prime admitting the displayed decoding property.

## Does decoding reach a represented family with shared primes in the core and multiplier?

### Takeaway

There are infinitely many genuinely represented \(n=dm^3\) with \(\omega(n)\asymp\sqrt{\log n}\), \(\omega(\gcd(d,m))\asymp\sqrt{\log n}\), and only \(O(1)\) ordered positive representations. The \(k\) largest full prime powers of these \(n\) have product at most \(n^{1/3+o(1)}\) for each fixed \(k\). There are at least \(2^h\) candidate cube divisors, with \(h\asymp\sqrt{\log n}\).

### Cited findings

- For fixed \(K\), the abelian ray class case of the least-prime theorem supplies a prime ideal of norm polynomial in the norm of the ray modulus in every class. The conductor norms of all characters divide its norm. [Thorner and Zaman, Theorem 1.1](https://arxiv.org/abs/1604.01750)
- The dimension-one lower-bound sieve has positive main term when \(\log D/\log z>2\). [Iwaniec's linear sieve](https://mathweb.tifr.res.in/Documents/Publications/Lectures/tifr72.pdf)

### Inferences

Take \(T=1\) in the preceding criterion, so \(E_*=4\). For a fixed \(b>9\) choose \(P\equiv13\bmod72\) of size \(\asymp b^{2h}\) with constants making \(L\) exceed the stated threshold. The prime number theorem in the fixed progression gives such \(P\) for all large \(h\). Choose a generator \(g\) of \(\mathbb F_P^\times\) and orient \(P=\pi_0\bar\pi_0\). For each \(j\) prescribe \(\pi_j\equiv g^{X_j}\) at \(\pi_0\) and \(\pi_j\equiv g^{Y_j}\) at \(\bar\pi_0\) using rational residues. Prescribe \(\pi_j\equiv7\bmod9\mathcal O\) and \(\pi_j\equiv1\bmod4\mathcal O\). For a lower bound on the norm, take \(J=5^t\in[P,5P)\), choose \(c\in[J/3,J/2]\) coprime to five, and prescribe \(\pi_j\equiv c\bmod J\mathcal O\).

CRT gives an invertible residue class. Its principal ideal represents a ray class containing a prime ideal of norm at most \(P^C\) by Thorner–Zaman; the ray relation gives a generator in the prescribed Eisenstein residue class. No inert ideal works, as generators of inert prime ideals have conjugate logs equal modulo \(L\) up to units. The only ramified prime is excluded by the modulus. Distinct \(j\)'s give distinct rational primes since their ordered log pairs do not agree even after swapping. Each \(p_j=\mathrm N\pi_j\) satisfies \(p_j\equiv4\bmod9\) and \(p_j\equiv1\bmod4\). Moreover \(p_j\gg P^2\), since the distance of \([1/3,1/2]\subset\mathbb R\) from the complex Eisenstein lattice is at least \(1/3\). Consequently \(\log p_j\asymp h\) and \(\log s\asymp h^2\) for \(s=P\prod p_j\).

Use the integer quadratic \(Q(x)=3x^2-3sx+s^2\) on \(s/4\le x\le s/3\). There are no roots modulo 2,3. A prime of \(s\) gives one double root. Every other \(p>3\) gives \(1+\chi_{-3}(p)\) roots by the discriminant. Thus the root counts \(\rho(p)\le1+\chi_{-3}(p)\) give the uniform dimension-one product bound by the prime number theorem in the two fixed classes modulo three. For square-free \(d\) the remainder in the root count is \(O(\rho(d))\); summing to \(D=s^{1/2}\) costs \(O(D\log D)\). At \(z=s^{1/8}\) the linear sieve leaves \(\gg s/\log s\) values whose \(Q\) has no prime below \(z\). Each designed prime and \(P\) is below \(z\) for large \(h\), so \((s,Q)=1\). In particular \((x,s)=1\). Since \(Q<s^2\), all surviving \(Q\) have \(\Omega(Q)\le16\), counting multiplicities. Every prime of \(Q\) splits by the primitiveness of \(x,s-x\).

Put \(V=\prod p_j\) and \(n=V^3 sQ\). The pair \(Vx,V(s-x)\) represents \(n\). The exponent on every \(p_j\) is exactly four and at \(P\) is exactly one. The only extra primes belong to \(Q\) and their total multiplicity is bounded by sixteen, so the residue criterion gives \(O(1)\) representations of \(n\), including all common divisors. The cube-free part \(d\) and multiplier \(m\) each contain every \(p_j\), and all \(2^h\) square-free divisors of \(V\) have their cubes dividing \(n\). Finally \(\log n=6\log s+O(h)\), \(Q\ll s^2\), and the designed full prime powers are at most \(\exp(O(h))\). Thus the \(k\) largest full prime powers have product at most \(Q\exp(O(kh))=n^{1/3+o(1)}\). This proof of the shared-prime family incorporates the parent researcher's two-position decoder and the all-neutral scaling construction.

### Gaps

The prime data in this family are prescribed. Their behavior on arbitrary represented inputs and the high-order correlation in (1) remain unproved.

### Denser shared support by choosing the tester last

The parent researcher found a way to avoid prescribing the prime generators in ray classes. Choose the first \(h\) primes \(p_j\equiv13\bmod36\), take any generators \(\pi_j\) over them, and put \(V=\prod p_j\). Then \(\log V=(1+o(1))h\log h\). Set \(E_*=1+3T\). Form all integral Eisenstein monomials with exponents in \([0,2E_*]\) on the \(2h\) bases \(\pi_j,\bar\pi_j\). Their count is \(M=(2E_*+1)^{2h}\). Distinct monomials \(A,B\) have \(A^6\ne B^6\) by prime-ideal valuations. Their norms of differences satisfy
\[
 \log|\mathrm N(A^6-B^6)|\ll 1+E_*\log V .
\]
The product over distinct pairs consequently has logarithm \(O(M^2(1+E_*\log V))\), and at most that order of distinct prime divisors. The prime number theorem in the fixed progression \(13\bmod72\) supplies a prime \(P\) outside all these divisors and distinct from the \(p_j\), with \(\log P\ll h\log(2E_*+1)\). For instance search an interval \([Z,2Z]\) with \(Z=(2E_*+1)^{8h}\) for all sufficiently large \(h\). At any choice of \(\pi_0\mid P\), the image of the monomial box in \(\mathbb F_P^\times/\mu_6\) is injective. The same holds for exponents in \([-E_*,E_*]\) after multiplying by one common monomial. This supplies the injectivity used by the preceding decoder without any positional prescription. In particular the argument works with \(v_3(p-1)=1\) at every designed prime.

Use the same sieve with \(s=PV\) and the same \(x,Q\). Suppose \(T=T(h)\ge1\) has \(\log(2T+1)=o(\log h)\); fixed \(T\) is included. Then \(\log P=o(\log V)\), so every designed prime is smaller than \(s^{1/8}\), as required. At
\[
 n=V^{3T}sQ
\]
the product of the \(k\) largest full prime powers is at most \(Q P(\max_j p_j)^{(1+3T)k}\), by bounding the whole residual contribution by \(Q\). The number of all ordered representations is at most \(18\cdot6^{16}\), independent of \(h,T\). There are \((T+1)^h\) possible cube divisors supported on the \(p_j\). Every \(p_j\) divides both the cube-free part and the multiplier. For fixed \(T\), \(\log n=(3T+3+o(1))h\log h\) and the largest fixed number of full prime powers has product at most \(n^{2/(3T+3)+o(1)}\). For \(T\) tending to infinity with \(\log T=o(\log h)\), the same product is \(n^{o(1)}\), and \(h\sim\log n/((3T+3)\log\log n)\). Thus all prime powers can have vanishing relative logarithmic size, including a bounded number of the largest taken together, at a support size arbitrarily close to the maximal-order scale up to a factor tending to infinity as slowly as desired.

### Simultaneously forcing large cubic Selmer groups

The represented family can have an unbounded actual isogeny Selmer dimension. This is a statement about local solubility of coverings. It does not assert unbounded rational Mordell–Weil rank.

Let \(d\) denote the cube-free part of \(n\), and use the 3-isogeny \(\psi:E_{-432d^2}\to E_{16d^2}\) with \(E_A:y^2=x^3+A\). Its rational Kummer classes \(b\in\mathbb Q^\times/\mathbb Q^{\times3}\) have diagonal coverings
\[
 bX^3+b^{-1}Y^3=d Z^3.
\]
The Selmer group consists of the classes soluble at every place. At a split prime \(p_i\) with \(v_{p_i}(d)=1\), write \(v_i=v_{p_i}(b)\in\{0,1,-1\}\), \(b_i=b/p_i^{v_i}\), \(d_i=d/p_i\), and \(c_i\) for a logarithmic cubic character on rational residue units. The local condition is \(c_i(b_i)=v_i c_i(d_i)\). Indeed for \(v_i=0\) take \(Z=0\), requiring \(b_i^2\) to be a cube. For \(v_i=1\) take \(Y=0\) and require \(d_i/b_i\) to be a cube. For \(v_i=-1\) take \(X=0\) and require \(b_i d_i\) to be a cube. The simple unit roots lift. These sufficient tests are all the construction needs. At a place where \(b\) is a local cube take the point with \(Z=0\); away from \(3bd\) Hasse's bound gives a point on smooth reduction and Hensel lifts it. [Cohen and Pazuki, Theorem 3.1 and Section 5](https://arxiv.org/abs/0903.4963) and [the project's specialized local descent](../cubic-residue-matrix.md)

**Dense support with unbounded Selmer dimension.** First choose \(r\) distinct primes \(p_i\equiv13\bmod36\) such that each is a cube modulo every other. The choice can be made recursively: a new primary generator \(\pi\) is chosen congruent to 1 modulo the product of *rational* earlier primes, to 1 modulo 4 and to 7 modulo 9. CRT and the ray class prime ideal theorem produce degree-one ideals with such generators. Its norm equals one modulo earlier primes. Conversely cubic reciprocity with \(\pi_i,\bar\pi_i\), both primary, makes \(p_i=\pi_i\bar\pi_i\) a cubic residue at the new prime. Use the same ray conditions modulo all \(r\) primes to choose \(h-r\) more split primes \(q\). At each \(q\), all \(p_i\) are cubes. For fixed \(r\) these additional primes have positive density, by the ray class prime ideal theorem. Taking \(h\) arbitrarily large relative to \(r\) ensures \(\log V=(1+o(1))h\log h\), all primes of \(V\) are \(\le h^{1+o(1)}\), and \(M=\prod_{i=1}^r p_i=s^{o(1)}\) along a diagonal sequence \(r\to\infty\). Distinct rational primes can be selected since a split rational prime has only two ideals above it.

Choose the norm-difference tester \(P\) after fixing \(V\). Prescribe a nonzero residue of \(x\) modulo each \(p_i\) so that
\[
 c_i\big((s/p_i)3x^2\big)=0.
\]
Every value is attainable since 2 is invertible modulo 3. The combined choice is one CRT progression modulo \(M\). On that progression \(Q(x)\) is a unit at all \(p_i\); every other local root density for the sieve is unchanged, since its modulus is coprime to \(M\). On the interval of length \(Y\asymp s/M=s^{1-o(1)}\) use the linear sieve at \(D=Y^{1/2}\) and \(z=Y^{1/8}\). Then \(\Omega(Q)\le17\) for large \(h\), and all primes of \(s\) are smaller than \(z\). The represented count remains bounded by an absolute constant.

Every vector \(v\in\mathbb F_3^r\) now yields a candidate Kummer class \(b=\prod p_i^{v_i}\). Since \(d/p_i\) differs from \((s/p_i)Q(x)\) by a rational cube unit at \(p_i\), its character is \(\smash{c_i((s/p_i)3x^2)=0}\). All the unit parts \(b_i\) are cubes at \(p_i\), by mutual cubic residuosity. Thus all \(r\) conditions are met. At each additional designed \(q\), \(b\) is already a cube. Requiring \(b\) to be a local cube at \(P\), at the primes of \(d\) in \(Q\), and at three costs at most \(19\) homogeneous linear conditions in total: for split \(p\ne3\) the unit quotient modulo cubes has dimension one, as it does for rational units at three. The classes are independent globally before imposing these conditions, by their prime valuations. We conclude \(\dim\operatorname{Sel}^\psi\ge r-19\), while preserving the denser support and prime-power estimates of the preceding subsection. This argument gives no rate for \(r\) as a function of \(h\).

**A separate quantitative variant.** For fixed \(T\) one can instead force the Selmer dimension to be \(\gg\sqrt{\log n}\) at support size \(h\asymp\sqrt{\log n}\). For even \(h\), use the primes \(p\equiv13\bmod36\) in \([e^{Ch},2e^{Ch}]\), listed in increasing order, choosing one cubic character \(c_i\) per prime. Color the edge \(i<j\) by \((c_i(p_j),c_j(p_i))\), one of nine colors. The elementary multicolor Ramsey bound \(R_9(h)\le9^{9h}\), proved by the standard iterated pigeonhole argument or the usual multinomial recursion, supplies an \(h\)-element set with one common pair \((u,v)\), for a fixed sufficiently large \(C\). Then every upper triangular character is \(u\) and every lower triangular one is \(v\). Write \(V=\prod p_i\), choose \(P\) by the norm-difference argument, and set \(s=PV\), as above. Now \(\log V\asymp h^2\) and \(\log P=O_T(h)\).

Require the character \(c_i((s/p_i)3x^2)\) to equal \(-u\) for odd \(i\) and \(-v\) for even \(i\), freely feasible by a nonzero cubic coset at each \(p_i\). To sieve without losing the entire interval to a single residue class, expand the product of the coset indicators into Dirichlet characters modulo \(V\). Each coefficient has absolute value \(3^{-h}\), and there are \(3^h\) coefficients. The principal term accounts for density \(\phi(V)/(V3^h)\). For square-free \(k\) coprime to \(V\), compare the count with \(k\mid Q(x)\) to its density times the original interval length. In each root class modulo \(k\), any nonprincipal character has sum \(O(\tau(V)\sqrt V\log(2V))\), uniformly in the endpoints and \(k\), by Pólya–Vinogradov on the inducing primitive character and removal of the excluded prime factors by inclusion-exclusion. The interval is mapped to a consecutive interval for its character by inverting \(k\bmod V\). The principal character's error is \(O(\tau(V))\) in each root class. The normalized sum of absolute coefficients is one. For \(p\mid V\) the chosen cosets automatically exclude the only root of \(Q\), so those primes are unnecessary in the sieve. The total remainder through \(D=s^{1/4}\) is \(O(D\log D\,\tau(V)\sqrt V\log(2V))=s^{3/4+o(1)}\). The sieve main term at \(z=s^{1/16}\) has size \(\gg s3^{-h}\phi(V)/(V\log s)=s^{1-o(1)}\), so there is a surviving \(x\) with \(\Omega(Q)\le32\). All primes of \(s\) are harmless, the selected \(p_i\) by their cosets and \(P\) by the sieve.

For \(b\) consider the \(h/2\) independent classes \(p_{2j-1}/p_{2j}\). Outside the two designated rows, the character of this ratio is zero at every selected prime \(p_i\), since both entries lie on the same side of the diagonal. At the two own rows its unit-part characters are \(-u,v\), respectively. The character values of \(d_i\) were prescribed as \(-u,-v\), so both local tests \(c_i(b_i)=v_i c_i(d_i)\) hold. Taking the span preserves these local linear conditions. As before, requiring \(b\) a local cube at \(P\), at primes in \(Q\), and at 3 costs at most \(34\) conditions. Thus \(\dim\operatorname{Sel}^\psi\ge h/2-34\) while \(U(n)\ll1\) and all \(p_i\) appear both in the core and the multiplier. This variant gives \(\dim\operatorname{Sel}^\psi/\log\log n\to\infty\); the denser-support variant gives no such rate.

