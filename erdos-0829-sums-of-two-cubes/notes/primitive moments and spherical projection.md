# Primitive counts, prime factors and elliptic heights

Let \(P(N)\) count unordered pairs \(0<a\le b\) with \(a^3+b^3=N\) and \((a,b)=1\). Put \(s=a+b\), \(Q=a^2-ab+b^2\), and let \(\omega_+(d)\) count the distinct prime divisors \(p\equiv1\bmod3\) of \(d\). The identity \(\gcd(s,Q)\mid3\) makes \(\omega_+(N)=\omega_+(s)+\omega_+(Q)\). All logarithms below are natural.

## Prescribed split primes can be numerous in both factors

**Theorem.** Fix \(0<u,v<1/3\) and put \(T=\log X/\log\log X\). There are disjoint square-free products \(S,X_0\) of split primes with

$$
 S=X^{u+o(1)},\quad X_0=X^{v+o(1)},\quad
 \omega(S)=(u+o(1))T,\quad\omega(X_0)=(v+o(1))T.
$$

For **every** prescription of either root of \(3z^2-3z+1=0\bmod p\) at each \(p\mid X_0\), at least \(X^{2/3-u-v-o(1)}\) distinct \(N\asymp X\), \(N\le X\), possess a positive primitive representation with \(S\mid s\), \(X_0\mid Q\), and \(a/s\) equal to the prescribed root at every \(p\mid X_0\). The implicit constants in \(N\asymp X\) are absolute.

Take for \(S\) the split primes up to \(2u\log X\) and for \(X_0\) the split primes from there to \(2(u+v)\log X\). The fixed-modulus prime number theorem gives the four displayed asymptotics. Write \(H=X^{1/3}\). For each prime \(\ell\in[H/(4S),H/(2S)]\), set \(s=S\ell\). All these primes exceed the largest prime of \(S X_0\) when \(X\) is sufficiently large. The Chinese remainder theorem combines the chosen roots to a class \(z\bmod X_0\). The roots exist and are simple because their discriminant is \(-3\).

Take \(s/4<a<s/3\), \(a\equiv sz\bmod X_0\), \(b=s-a\). We have \(Q=3a^2-3sa+s^2\), so \(X_0\mid Q\). Also \(s^3/4\le N\le s^3\) by positivity. The number of such \(a\) coprime to \(s\) is

$$
 \frac{s}{12X_0}\frac{\varphi(s)}s+O(2^{\omega(s)}).
$$

Indeed, for each divisor \(d\mid s\), the extra condition \(d\mid a\) gives a single residue modulo \(dX_0\). Sum the interval count with coefficient \(\mu(d)\). The error is \(X^{o(1)}\), and \(\varphi(s)/s\ge 2^{-\omega(s)}=X^{-o(1)}\), so the main term is \(X^{1/3-v-o(1)}\). There are \(X^{1/3-u+o(1)}\) choices of \(\ell\). At a fixed \(N\), each \(s\mid N\) determines the unordered pair since \(3sab=s^3-N\). The elementary divisor bound \(\tau(N)=X^{o(1)}\) proves the distinct-value count. This construction permits \(u,v\) simultaneously as close to \(1/3\) as desired.

For every fixed \(B>1\) and \(k=\lfloor c\log\log X\rfloor\), \(c\ge0\), it follows that

$$
 \sum_{\substack{N\le X\\P(N)>0}} B^{k\omega_+(N)}
 \ \ge\ X^{(2/3)\max(1,c\log B)-o(1)}.                    \tag{1}
$$

When \(c\log B>1\), apply the theorem and then take \(u,v\uparrow1/3\). When \(c\log B\le1\), a fixed positive box of sidelength comparable to \(H\) contains \(\gg H^2\) coprime pairs, representing \(X^{2/3-o(1)}\) different integers by the same divisor bound. Thus using \(B^{\omega_+(N)}\) as a pointwise majorant already prevents a moment bound of size \(X^{2/3+o(1)}\) for \(c>1/\log B\), even over genuine primitive fibers. The [congruence-lattice upper estimate](moments.md#counting-primitive-vectors-extends-the-moment-range-by-a-factor-of-four-thirds) gives this moment bound when \(c<2/(3\log B)\). For arbitrary \(B>1\) one can rescale the moment order to a base between \(1\) and \(4^{1/3}\). The transition in the intervening range remains undetermined for this primitive majorant.

**Square-free, uniquely represented refinement.** Suppose in addition that \(v<1/6\) and \(u+v<2/9\). At least \(X^{2/3-u-v-o(1)}\) of the distinct \(N\) in the theorem can be required to be square-free, to have exclusively split prime factors, and to satisfy \(P(N)=1\). These assertions hold for every choice of the prescribed norm roots.

Use only \(\ell\equiv1\bmod3\), retaining the same exponent in their count. Then \(s=S\ell\) is square-free, coprime to \(X_0\) and to three. Write \(a=sz+X_0 j\) and restrict \(j\) to the original interval of length \(L=s/(12X_0)\). For every \(p\mid s\), forbid the single class giving \(p\mid a\). For \(p\mid X_0\), forbid the single class of \(j\bmod p\) giving \(p^2\mid Q\). The simplicity of the prescribed root proves uniqueness of the forbidden class. For a prime \(p\le\log H\) coprime to \(sX_0\) exclude \(p^2\mid Q\), which forbids at most two classes modulo \(p^2\). This follows from the discriminant \(-3s^2\), and \(2,3\) never divide \(Q\) here. Inclusion-exclusion and the Chinese remainder theorem give \(L\) times the product of the local proportions, with error \(H^{o(1)}\): the number of terms is at most \(2^{\omega(sX_0)}3^{\pi(\log H)}\). The product from the square conditions at \(p\nmid sX_0\) is bounded below by an absolute constant, and \(\prod_{p\mid sX_0}(1-1/p)\gg1/\log\log H\) by Mertens, since all primes involved except \(\ell\) are \(O(\log H)\). Thus the initial count is \(\gg L/\log\log H\).

Choose \(Y=H^{1/2+\epsilon}\) with \(0<\epsilon<1/2-3v\). For \(\log H<p\le Y,\ p\nmid sX_0\), the square-divisibility loss is \(O(L/\log H+Y)\), which is \(o(L/\log\log H)\). If \(p>Y\) and \(p^2\mid Q\), write \(Q=j_0p^2\). Then \(j_0\ll H^2/Y^2\), and \(X_0\mid j_0\) since \(p\nmid X_0\). For each positive \(j_0\) the equation

$$
  4j_0p^2-3(2a-s)^2=s^2
$$

has \(H^{o(1)}\) solutions in the permitted ranges, uniformly in \(s,j_0\). For nonsquare \(3j_0\), the algebraic integer \(2j_0p+(2a-s)\sqrt{3j_0}\) has norm \(j_0s^2\). There are at most \(\tau(j_0s^2)\) ideals of that norm. Both embeddings are positive and bounded above and below by fixed powers of \(H\). The totally positive units in any real quadratic field have consecutive ratio at least \((3+\sqrt5)/2\), by the integer trace of a positive norm-one unit. Thus each ideal supplies \(O(\log H)\) possible generators. When \(3j_0\) is square, use the two integer factors of \(j_0s^2\). The remaining loss is \(O(H^{2+o(1)}/(Y^2X_0))=o(L/\log\log H)\). This gives square-free \(Q\). Coprimality gives \((s,Q)=1\) because \(3\nmid s\), and every prime divisor of \(Q\) is split, since an inert prime dividing a primitive Eisenstein norm would divide both coordinates. [Quadratic norm tail](represented-large-selmer.md)

The total number of \(N\le X\) having two unequal unordered positive representations is \(O_\eta(X^{4/9+\eta})\) by Heath-Brown's bound for the nontrivial four-cube surface. It is negligible in the range \(u+v<2/9\). In particular for \(c>1/\log B\), the sum of \(B^{k\omega_+(N)}\) **over square-free all-split \(N\) with exactly one positive pair** is at least

$$
 X^{\,2/3+(u+v)(c\log B-1)-o(1)} .
$$

Both prime-rich factors and all the prescribed roots occur on these actual unique fibers. No lower estimate on their true representation multiplicity is needed. [Heath-Brown, *The density of rational points on cubic surfaces*, Theorem 1 and corollary](https://matwbn.icm.edu.pl/ksiazki/aa/aa79/aa7913.pdf)

For a small check take \(S=7,\ X_0=13,\ \ell=19,\ s=133\). The two prescribed roots \(a/s\bmod13\) are \(6,8\). They give, respectively, \(44^3+89^3=790153=7\cdot13\cdot19\cdot457\) and \(37^3+96^3=935389=7\cdot13\cdot19\cdot541\). Both integers have just the displayed unordered representation, as direct enumeration of \(1\le a\le (N/2)^{1/3}\) verifies.

The two **separate** factors have exact moment exponents. With \(\sum^*\) over primitive positive unordered pairs with cube sum at most \(X\),

$$
 \sum\nolimits^* B^{k\omega_+(Q)}=X^{\frac23\max(1,c\log B)+o(1)},
 \qquad
 \sum\nolimits^* B^{k\omega_+(s)}=X^{\frac13(1+\max(1,c\log B))+o(1)}. \tag{2}
$$

For the upper bounds, \(s\ll H\) occurs for \(O(H)\) pairs. Each \(Q\ll H^2\) occurs for at most \(6\tau(Q)\) ordered pairs by unique factorization and the six units in the Eisenstein integers. For \(w=B^k\), the square-free divisor expansion gives \(\sum_{n\le Y}w^{\omega(n)}\le Y\prod_{p\le Y}(1+(w-1)/p)\). If \(c\log B<1\), its Euler-product factor is \(X^{o(1)}\) by \(\sum_{p\le Y}1/p=O(\log\log Y)\). For \(Y\asymp X^\delta\), \(\max_{n\le Y}\omega(n)\le(\delta+o(1))T\) by comparison with the product of the first primes. Multiply the estimate just below \(c=1/\log B\) by the appropriate maximum of the additional weight and let the initial order approach the threshold. This gives the exponents on the right of (2) for all \(c\). [Eisenstein norms and prime factorization, Marmon, §§2–3](https://people.kth.se/~kurlberg/eprints/marmon.pdf)

For the lower bounds the coprime box suffices below the threshold. Above it take for \(Q\) the largest successive product of split primes at most \((X/2)^{2/3}\). Its logarithm is \((2/3+o(1))\log X\) and \(\omega(Q)=(2/3+o(1))T\). A generator of norm \(Q\) can be rotated by a unit into \(0<\arg(a+\omega b)<\pi/3\), where \(a>b>0\). The boundary would give a square norm. Square-freeness gives primitivity, and \(a+b\le2\sqrt Q\) gives \(N\le X\). For the second sum take \(s\) the largest successive product of split primes at most \(H\). There are \(X^{1/3-o(1)}\) integers coprime to \(s\) between \(s/4\) and \(s/3\), with \(b=s-a\) and \(N\le s^3\). This proves (2). [Hexagonal sectors for the positive cube bases](angles%20of%20primitive%20represented%20multiples.md)

## A spherical projection sharpens a pointwise bound

Write \(N=dm^3\) with \(d\) cube-free, \(r_d=\operatorname{rank}(x^3+y^3=d)(\mathbb Q)\) and \(h=\omega_+(N)\). The following independent certificate uses the ordinary weighted ternary test. Define \(H(x)=-x\log x-(1-x)\log(1-x)\), \(S(x)=(1+x)\log(1+x)-x\log x\), and set

$$
 \beta=1/26,\qquad a=114734/10^7,\qquad b=1/10^4,\qquad
 A=S(a)-S(b),\qquad B_0=H(\beta)+\beta\log2.
$$

For every \(\epsilon>0\),

$$
 P(N)\ll_\epsilon\exp\big((A+\epsilon)r_d+(B_0+\epsilon)h\big),
 \qquad
 \limsup_{N\to\infty}
 \frac{\log\max(1,P(N))\,\log\log N}{\log N}
 \le 2A+B_0<0.313239.                                         \tag{3}
$$

Here is the kernel verification. Each primitive pair gives a spherical height vector and a ternary word. For different pairs their scalar product \(y\) and weighted ternary cosine \(V(z)=\sum\nu_j\cos(2\pi z_j/3)\) satisfy \(y+\theta V(z)\le\sigma=\theta-1/2+O(1/\log N)\), where \(0\le\theta\le1\) and \(\sum\nu_j=1\). The spherical construction in Chapter 2, Proposition 4.1 and equation (11), supplies a rotation-invariant nonnegative positive-definite kernel \(K_s(y)=\operatorname{tr}(P_xP_{x'})\). The residual \((y-\Lambda_s)K_s\) is positive definite by its Hilbert–Schmidt Gram identity (53). The diagonal-to-mean ratio is at most the ambient dimension divided by the projection rank, namely \(\exp((A+o(1))r_d)\). The limiting lower bound for \(\Lambda_s\) is \(2(a-b)(1+a+b)/[(1+2a)\sqrt{a(1+a)}]\). On the Hamming ball take the square \(K_q=g^2\) of the real character polynomial from its top nonnegative eigenvector. The residual \((V-\Lambda_q)K_q\) is positive definite, its diagonal-to-mean ratio is at most \(\exp((B_0+o(1))h)\), and \(\liminf\Lambda_q\ge\beta/2+\sqrt{2\beta(1-\beta)}\) for arbitrary nonnegative weights. [Arithmetic height inequality and ternary test](height-root-spherical-code.md) · [*Ten Advances in Mathematics and Theoretical Computer Science*, Chapter 2, equations (11) and (53)](https://cdn.openai.com/pdf/ten-proofs-oai.pdf#page=51)

The product kernel \((y+\theta V-\sigma)K_sK_q\) is the sum of the two residual kernels multiplied by the other factor (and by \(\theta\) for the ternary residual), plus \((\Lambda_s+\theta\Lambda_q-\sigma)K_sK_q\). This last coefficient is uniformly positive for all sufficiently large dimensions and \(N\), since the two limiting lower bounds sum to a number strictly above \(1/2\), and \(\Lambda_q\le1\). One may pad either space by unused dimensions. Off the diagonal the kernel is nonpositive. Summing it over the points bounds their number by the product of the two diagonal-to-mean ratios times an absolute constant. The descent bound \(r_d\le2h_d+i_d+2\), with \(h_d,i_d\) the split and inert primes of \(d\), and the elementary maximal order of \(\omega\) give (3). [Descent proof](height-root-spherical-code.md#removing-the-rank-and-the-common-gcd)

Exact rational enclosures for the sum of the two limiting lower bounds and for \(2A+B_0\) are respectively \((0.5000001405500,0.5000001405501)\) and \((0.3132389650023,0.3132389650024)\). To reproduce them, bound each square root by consecutive multiples of \(10^{-30}\) using integer squares. Reduce each logarithm to \([1,2]\) by powers of two. For \(z=(x-1)/(x+1)\), use \(2\sum_{j=0}^{25}z^{2j+1}/(2j+1)\), with remainder between zero and \(2z^{53}/[53(1-z^2)]\).

Under **GRH for the twist \(L\)-functions and the inequality of algebraic rank with analytic rank**, a different test gives a primitive limsup at most \(0.214709\). The analytic conductor \(C_d\ll\operatorname{rad}(d)^2\). Indeed \(p\ge5\) is good outside \(d\) and has conductor exponent at most two otherwise, while the finitely many local cubic twist classes at \(2,3\) give bounded exponents there. The weight is two in the entire family. Carneiro–Chandee–Milinovich, Theorem 5, equation (4.5), and Ramanujan for holomorphic forms give \(r_{\rm an}\le(1/2+o(1))\log C_d/\log\log C_d\). Thus \(r_d\le(1+o(1))\log N/\log\log N\), covering bounded conductors separately. Use the classical spherical kernel from the height proof with \(\beta=1/92\), \(t=1/2-\beta/2-\sqrt{2\beta(1-\beta)}\) and \(a_t=(1/\sqrt{1-t^2}-1)/2\). The resulting sum \(S(a_t)+H(\beta)+\beta\log2\) is \(0.2147080012\ldots\). The rank condition follows from the rank part of BSD. [Carneiro, Chandee and Milinovich, Theorem 5](https://arxiv.org/pdf/1503.00955#page=7) · [Tate, conductor and reduction types](https://wstein.org/Tables/antwerp/tate/tate.pdf)

## What growing moments could establish

An absolute logarithmic power for \(P(N)\) is equivalent to \(\sum_{N\le X}P(N)^{\lfloor c\log X/\log\log X\rfloor}\ll X^C\) for some fixed \(c,C>0\), by taking a root in one direction and summing the pointwise estimate in the other. Subcritical moments alone can hide large values even if we specify square-free support and the first cubic Selmer invariant.

Indeed choose increasingly lacunary square-free \(N_j\) having only split prime factors, \(P(N_j)=1\), and cubic-isogeny Selmer dimension \(\nu(N_j)\gg\sqrt{\log N_j}\). Such integers exist in each of the two residue classes \(1,7\bmod9\); fix either class. A sequence can be chosen with \(N_{j+1}>4N_j\). For every prescribed nondecreasing positive \(K(X)=o(\log X/\log\log X)\), replace \(1\) at \(N_j\) by \(\lceil\exp(L_j\log\log N_j)\rceil\), where \(L_j\to\infty\) slowly enough that \(L_j\log\log N_j=o(\sqrt{\log N_j})\) and \(K(N_j)L_j\log\log N_j=o(\log N_j)\). Keep all other actual primitive counts. Every interval within \([X,2X]\) contains at most one altered input. Hence every weighted \(k\)th moment there changes by at most \(X^{o(1)}\), uniformly for absolute weights at most one and \(1\le k\le K(X)\). The inserted value still lies below \(\exp(\epsilon\min(\omega_+(N_j),\nu(N_j)))\) for each fixed \(\epsilon>0\) eventually, since the Selmer matrix has \(\omega_+(N_j)\) columns. It exceeds every fixed power of \(\log N_j\). This is an example about what the listed distributional information can distinguish. The actual arithmetic counts on the chosen sequence all equal one. [Square-free unique fibers of large Selmer nullity](represented-large-selmer.md) · [Growing moments of the actual counts](moments.md)
