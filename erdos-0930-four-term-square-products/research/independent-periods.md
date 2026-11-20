# Independent indices in the four-term square equation

Let \(\beta=3+\sqrt8\), let \(\beta^j=U_j+V_j\sqrt8\), and let \(T_r\) be the Chebyshev polynomial of the first kind. The square condition is \(5+4T_r(V_j)=y^2\). Outside finitely many pairs this is the necessary equation for the earlier four-term block, with unrestricted positive odd partner exponent \(r\). Fixing a finite set of rational primes, all but finitely many marked \(j\ge2\) have \(r\) coprime to that set. Indeed, for an odd prime \(p\mid r\), the integer \(x=T_{r/p}(V_j)\ge V_j\) lies on \(y^2=5+4T_p(x)\). The polynomial has odd degree at least three and simple roots, since the critical values of \(T_p\) are \(1,-1\). Siegel's theorem gives finitely many such \(x\). [Pell reduction](evenindex.md) · [Existing unconditional density certificate, including Siegel's argument](earlier-density-certificate.md)

## Which congruence tests can a freely chosen prime exponent satisfy simultaneously?

### Takeaway

When each of the two relevant multiplicative orders has a distinct large prime factor reserved for a single auxiliary field, every test of generic order can be satisfied simultaneously by arbitrarily large prime exponents. An exact criterion for the projected set of earlier indices involves only the exceptional, small-order traces.

### Cited findings

For every sufficiently large \(X\) one can select \(\gg X^{1/2+\delta}/\log X\) primes \(X<\ell\le2X,\ \ell\equiv7\bmod8\), for some absolute \(\delta>0\), with
\[
 \ell-1=u_\ell P_\ell,\qquad \ell+1=v_\ell R_\ell,\qquad
 \min(P_\ell,R_\ell)>X^{1/2+\delta},\qquad
 P_\ell\mid\operatorname{ord}_\ell(\beta).
\]
All \(P_\ell,R_\ell\) in the selection are distinct primes and exceed every \(u_\ell,v_\ell\). On either torus, each subgroup coset has quadratic-character sum \(O(\sqrt\ell)\) for \(g(Z)=5+2(Z+Z^{-1})\), uniformly in the subgroup. Pulling the coset back by the power map of its index \(s\) gives a double cover with \(2s\) simple geometric zeros above \(-2,-1/2\) and genus \(O(s)\). The point-count error divided by \(s\) gives the stated estimate. [Proofs for the shifted factors and cosets](affine-band-sieve.md) · [Hasse–Weil, Corollary 7.2.1](https://math.mit.edu/~poonen/papers/Qpoints.pdf)

### Inferences

For any subfamily \(\mathcal L\) of these fields set \(D=\operatorname{lcm}_{\ell\in\mathcal L}(u_\ell,v_\ell)\). Fix an earlier index \(j\). For each \(\ell\), put \(t=V_j\bmod\ell\). The cases \(t=\pm1\) give \(5+4T_r(t)=9,1\), respectively, for odd \(r\). For other \(t\), take either root \(z\) of \(z+z^{-1}=2t\). Its group has order \(G=\ell-1\) for split \(z\) and \(G=\ell+1\) for nonsplit \(z\). Write \(G=dH\) with \(H=P_\ell\) or \(R_\ell\), respectively, and \(d=u_\ell\) or \(v_\ell\). Call this field exceptional at \(j\) when \(H\nmid\operatorname{ord}(z)\). Then \(\operatorname{ord}(z)\mid d\).

**Projection criterion.** Arbitrarily large primes \(r\) make \(5+4T_r(V_j)\) a square or zero modulo every \(\ell\in\mathcal L\) if and only if there exists a unit \(c\bmod D\) passing the tests at the exceptional fields. The criterion also holds with any prescribed reduced exponent class modulo an additional fixed \(D_0\) coprime to all the large prime vertices, by replacing \(D\) with \(\operatorname{lcm}(D,D_0)\) and restricting \(c\).

The forward direction follows by choosing a prime exponent exceeding all the moduli. Conversely, fix a passing unit class \(c\). At every nonexceptional nondegenerate field, fixing \(r\bmod d\) and varying \(r\bmod H\) makes \(z^r\) run through an entire coset of the order-\(H\) subgroup. The number of points where \(g\) has nonzero square value is \(H/2+O(\sqrt\ell+1)>1\). Omitting the single residue \(r=0\bmod H\) still leaves a passing unit class. All used \(H\)'s are distinct and coprime to the cofactor modulus, so CRT joins the choices in one reduced class. Dirichlet's theorem gives the prime exponents. The identity \(g(z^r)=5+4T_r(t)\) proves that these are the original full local tests.

As a small exact check take \((\ell,P_\ell,R_\ell)=(103,17,13),(367,61,23)\). The periods of \((U_j,V_j)\) are \(17,183\). In the first period the split and nonsplit nonexceptional counts are \(6,8\), with exceptional counts \(0,1\). In the second they are \(92,86\), with exceptional counts \(0,3\). Each period also includes two degenerate inputs. For every generic input and every unit cofactor residue \(c\bmod d\), count the \(r\bmod G\) coprime to \(G\) that equal \(c\bmod d\) and give a nonzero square. The minima over inputs and cofactor residues are \(6,2\) in the two tori at 103, and \(25,6\) at 367. These counts use \((U,V)\mapsto(3U+8V,U+3V)\) from \((1,0)\), and \(T_0=1,T_1=t,T_{n+1}=2tT_n-T_{n-1}\bmod\ell\). For \(t\ne\pm1\), exceptionality is equivalent to \(T_d(t)=1\).

For each residue of \(j\bmod u_\ell\), the input \(w=\beta^j\) varies uniformly on a coset of order \(P_\ell\) as \(j\bmod P_\ell\) varies. Each of the at most \(u_\ell+v_\ell\) possible exceptional eigenvalues determines \(t\) and then at most two \(w\)'s via \(w-w^{-1}=2\sqrt8t\). The exceptional fraction is therefore \(O(X^{-2\delta})\), uniformly in the input cofactor class, also among \(j\not\equiv0\bmod P_\ell\). A collection of \(n=o(X^{2\delta})\) of these tests admits unrestricted prime exponents for a proportion \(1-O(nX^{-2\delta})\) of all \(j\) and of prime \(j\), in complete periods and in the respective limiting densities. For prime \(j\), use equidistribution on reduced classes for each fixed modulus.

More strongly, fix any \(\varepsilon>0\) and any fixed input and exponent progressions, with exponent progression reduced. Choose one field at successive increasing scales, requiring both of its large primes to exceed the lcm of the old field periods and the prescribed periods, and make the sum of the individual exceptional bounds less than \(\varepsilon\). At each finite stage at least a relative \(1-\varepsilon\) of the earlier indices in the prescribed input progression avoid all exceptional cases. This also holds among prime earlier indices if their progression is reduced. For those indices lift a passing reduced exponent progression one field at a time. The old residue extends to a unit class modulo the lcm with the new small cofactor, and the new large prime can then be chosen freely as above. Every finite prefix therefore has arbitrarily large passing prime exponents for at least the stated proportion. For Haar-distributed profinite earlier indices the nested event has measure at least \(1-\varepsilon\), and compactness supplies a compatible profinite unit exponent. Finite-prefix natural densities by themselves give no lower bound on the ordinary density of an infinite intersection.

### Gaps

Exceptional small-order eigenvalues can matter in dense collections of fields. The criterion concerns local conditions and supplies no second integer square. It explains why the independent large-prime coordinates giving the two-variable large-sieve bound fail to give a projected saving merely by adding independent fields.

## Can the partner period be made small compared with the number of input periods?

### Takeaway

Unconditionally there are arbitrarily large dyadic scales with \(n\) distinct large prime periods of the earlier index such that the logarithm of the common period needed for all nonsplit partner exponents is \(o(n)\). This leaves a character-distribution question on finite fields in the unrestricted-partner argument.

### Cited findings

The two shifted large-factor result in the prescribed progression is proved in the companion sieve note. Xi's published theorem gives the simultaneous large factors without the progression restriction, with exponent \(1/2+1/36\). Zhao's Propositions 3.5 and 3.6 bound both orderings when the two largest factors exceed \(x^\theta\), \(\theta>1/2\), and their ratio is at most \(x^\eta\), by \(O_\theta(\eta x/\log x+x/\log^2x)\). This last upper bound for all primes applies to any subset of the primes. [Dyadic progression and order lemma](affine-band-sieve.md) · [Xi, *How strong can primes be*](https://www.impan.pl/en/publishing-house/journals-and-series/acta-arithmetica/all/179/4/92216/how-strong-can-primes-be) · [Zhao, Propositions 3.5–3.6](https://arxiv.org/html/2609.35610v1#S3.SS3)

### Inferences

There are constants \(1/2<a<1,\ b<a\), and arbitrarily large \(X\) with a family \(\mathcal S_X\) of \(n\gg X^a/\log X\) primes \(X<\ell\le2X,\ \ell\equiv7\bmod8\), for which
\[
 P_\ell=P^+(\ell-1)>X^a,\quad P^+(\ell+1)\le X^b,\quad
 P_\ell\mid\operatorname{ord}_\ell(\beta),
\]
and the \(P_\ell\) are distinct. Here \(P^+(m)\) denotes the greatest prime factor of \(m\).

For the proof let \(N_X\sim X/(4\log X)\) count all primes in the dyadic interval and progression. For \(\sigma=\pm1\) put \(L_\sigma(\ell)=\log P^+(\ell+\sigma)\) when \(P^+(\ell+\sigma)>\sqrt{2X+1}\), and put \(L_\sigma(\ell)=0\) otherwise. The weighted shift sums satisfy
\[
       \sum_\ell L_-(\ell)-\sum_\ell L_+(\ell)=o(N_X\log X).
\]
Indeed the total logs of the shifts agree to this precision. For each sign expand \(\log(\ell+\sigma)=\sum_{d\mid\ell+\sigma}\Lambda(d)\). Bombieri–Vinogradov for the odd \(d\le\sqrt X/(\log X)^B\), with the fixed modulus 8 adjoined by CRT, gives the same weighted main term for the two signs and an \(o(X)\) error, choosing \(B\) for this logarithmic weight. The intermediate prime divisors through \(\sqrt{2X+1}\) give \(O(N_X\log\log X)=o(X)\) by Brun–Titchmarsh and the prime harmonic estimate with weight \(\log p/(p-1)\). The powers of 2 in the entire expansion are \(o(X)\) by Brun–Titchmarsh through \(\sqrt X\), then by counting integers. Higher prime-power terms above the splitting cutoff are \(o(X)\), using \(O((X/d+1)\log d)\) and convergence of \(\sum_{p,k\ge2}(\log p^k)/p^k\). A shifted integer has at most one prime factor exceeding \(\sqrt{2X+1}\). This proves the balance. [Bombieri, *On the large sieve*](https://doi.org/10.1112/S0025579300005313) · [Montgomery–Vaughan, Brun–Titchmarsh inequality](https://personal.science.psu.edu/rcv4/personal/Publications/large_sieve.pdf)

For a positive proportion of the \(\ell\), both largest factors exceed \(X^{1/2+\delta}\). Apply the two thin-strip estimates with \(x=2X\), \(\theta=1/2+\delta/2\), and sufficiently small fixed \(\eta>0\). Their union costs less than half that proportion. On the rest, \(|L_--L_+|\ge\eta\log X\). Therefore \(\sum_\ell |L_--L_+|\gg N_X\log X\). The balance identity implies a bound of the same order on the sum of the positive parts of \(L_--L_+\). Since each summand is \(\ll\log X\), for some fixed \(\eta_1>0\) a positive proportion have \(L_--L_+>\eta_1\log X\).

For each such \(\ell\), \(P=P^+(\ell-1)>\sqrt{2X+1}\). The number with \(P\le X^{1/2+\epsilon}\) is \(O(\epsilon N_X)+o(N_X)\), uniformly for \(0<\epsilon<1/100\) fixed. Sum Brun–Titchmarsh over \(\sqrt{2X+1}<P\le X^{1/2+\epsilon}\), using \(\sum 1/(P-1)=O(\epsilon)+o(1)\) on this prime interval. Removing these for a sufficiently small fixed \(\epsilon\) preserves positive proportion. On the remaining primes \(P>X^{1/2+\epsilon}\), and \(\log(P/P^+(\ell+1))>c\log X\) for some fixed \(c>0\). For \(P^+(\ell+1)>\sqrt{2X+1}\) this follows from the preceding signed inequality, and otherwise it follows from \(P>X^{1/2+\epsilon}\).

Partition \(\log P/\log X\) into fixed-width intervals of width \(<\min(c,\epsilon)/4\). One interval has positive proportion along arbitrarily large dyadic scales with a fixed lower endpoint \(a>1/2\). We can ensure \(a<1\) since \(P\le(\ell-1)/2<X\). Slightly lowering the first usable endpoint or using intervals open on the left gives \(P>X^a\) and \(P^+(\ell+1)\le X^b\) with fixed \(b<a\). If \(P\nmid\operatorname{ord}(\beta)\), this order divides \(u_\ell=(\ell-1)/P\le2X^{1-a}\). All such \(\ell\) divide the nonzero product of \(\lvert N_{\mathbb Q(\sqrt2)/\mathbb Q}(\beta^i-1)\rvert\) for \(1\le i\le2X^{1-a}\). Its logarithm is \(O(X^{2-2a})=o(X)\). The remaining \(\gg X/\log X\) fields have each \(P\) repeated at most \(X/P+1\ll X^{1-a}\) times. Keeping one occurrence of each proves the asserted count.

Set \(M=\operatorname{lcm}_{\ell\in\mathcal S_X}(\ell+1)\) and \(D=\operatorname{lcm}_{\ell\in\mathcal S_X}u_\ell\). One has
\[
       \log M\ll X^b+\sqrt X\log X=o(n),\qquad
       \log D\ll X^{1-a}=o(n).
\]
The first bound counts the first power of each prime through \(X^b\) and all higher prime powers through \(2X+1\). The second follows from the lcm of the integers through \(2X^{1-a}\). Every private \(P_\ell\) is coprime to \(DM\).

### Gaps

The construction bounds the cost of taking the union over every possible exponent. Its inputs \(\beta^j\) can fill one proper coset after fixing \(j\bmod D\). At a Sophie Germain prime with \(\ell=2P+1\) the full subgroup of squares is reached and the sign-pairing argument gives a lower bound for every unit exponent. That full-subgroup proof does not transfer to arbitrary cosets of cardinality \(P_\ell\). [Full-subgroup comparison](earlier-starts-sophie-primes.md)

## Which finite-field average follows, and which uniform bound would finish the density proof?

### Takeaway

On the preceding unconditional fields the mean fraction of failed classes is \(1/4+o(1)\), uniformly in the earlier cofactor class, when the exponent ranges over units of the common period. Zero upper density follows if the least aggregate failure over those units exceeds the logarithm of their number by a quantity tending to infinity.

### Cited findings

The coset estimates for the input test \(t^2-1\) and the output test \(5+2(z+z^{-1})\) hold uniformly with error \(O(\sqrt\ell)\). The first follows from the four simple zeros of \(w^4-34w^2+1\) in odd characteristic different from 3, and the second from the two simple roots of \(g\). [Uniform local estimates](affine-band-sieve.md) · [Poonen, Hasse–Weil](https://math.mit.edu/~poonen/papers/Qpoints.pdf)

### Inferences

For \(c\bmod D,\ e\in(\mathbb Z/M\mathbb Z)^\times\), write \(f_\ell(c,e)\) for the fraction of the \(P_\ell\) choices of \(j\bmod P_\ell\), with \(j\equiv c\bmod u_\ell\), such that \(t=V_j\bmod\ell\) satisfies \(\chi(t^2-1)=-1\) and \(\chi(5+4T_e(t))=-1\). Here \(\chi\) denotes the quadratic character of the field in question. Only nonsplit \(t\)'s enter, so the test depends on \(e\bmod(\ell+1)\).

Uniformly in \(\ell,c\) in the family as \(X\longrightarrow\infty\),
\[
       \frac{1}{\varphi(M)}
         \sum_{e\in(\mathbb Z/M\mathbb Z)^\times} f_\ell(c,e)
                    =\frac14+o(1).
\]
The input coset estimate gives nonsplit fraction \(1/2+O(\sqrt\ell/P_\ell)\). Put \(L=X^{1/2+(a-1/2)/2}\). At most \(2L\tau(\ell+1)\) of the input classes give a nonsplit eigenvalue \(z\) of order at most \(L\), because the possible orders divide \(\ell+1\), each contributes at most \(L\) group elements, and a half-trace has at most two \(w\) preimages. This fraction is \(o(1)\), using \(\tau(k)=k^{o(1)}\). For each higher order \(h\), the reduction of a uniformly distributed unit \(e\bmod M\) modulo \(h\mid M\) is uniform in its units. Hence \(z^e\) is uniform among generators of the order-\(h\) subgroup. By Möbius inversion their character sum is \(O(\tau(h)\sqrt\ell)\), as each subgroup has the uniform coset estimate. There are at most two zeros of \(g\), and \(\varphi(h)=h^{1-o(1)}\). For \(h>L\) the nonsquare fraction is therefore \(1/2+o(1)\), proving the mean. Restricting the input choices to \(j\not\equiv0\bmod P_\ell\) changes the mean by \(O(1/P_\ell)\).

For fixed \(c,e\) CRT makes the private \(P_\ell\) independent. The locally passing density in that cofactor class is at most \(\prod_\ell(1-f_\ell(c,e))\le\exp(-\sum_\ell f_\ell(c,e))\). Outside finitely many exceptions for this fixed \(X\), each globally marked index has an exponent giving some unit \(e\bmod M\). Thus the sufficient condition
\[
 \inf_{\substack{c\bmod D\\ e\in(\mathbb Z/M\mathbb Z)^\times}}
            \sum_{\ell\in\mathcal S_X} f_\ell(c,e)
                 -\log\varphi(M)\ \longrightarrow\ +\infty
\]
along these dyadic scales implies zero upper density of the earlier indices, among all integers and relative to primes. For prime indices the conditional failure fraction loses at most \(1/(P_\ell-1)\) per field. Their sum is \(O(1)\), since the distinct \(P_\ell\) lie between \(X^a\) and \(X\) and \(\sum_{X^a<P\le X}1/P=O_a(1)\). Equidistribution on reduced classes for each fixed modulus then gives the assertion for primes. For both conclusions the index-counting interval tends to infinity first, before taking the unbounded sequence of scales.

### Gaps

The mean over units places no bound on the worst unit. Fixed small-prime exclusions justify the union over units but leave every unit residue available to an arbitrarily large prime exponent. I have no unconditional proof of the last displayed condition or of zero upper density for arbitrary partners. In the related problem of prime factors of shifted exponentials, Järviniemi and Teräväinen likewise distinguish average local counts from the correlations needed for almost-everywhere conclusions. Their conditional theorem concerns a different sequence. [Järviniemi and Teräväinen, *Composite values of shifted exponentials*](https://arxiv.org/abs/2010.01789)
