# A power saving for the four-term square equation near the diagonal

## How many earlier indices can have a partner inside a growing band?

### Takeaway

Write \(\gamma=3+\sqrt8\), \(\gamma^j=U_j+V_j\sqrt8\), and \(T_r\) for the Chebyshev polynomial of the first kind. Call positive integers \(j,r\) marked if \(5+4T_r(V_j)\) is an integer square. On the fundamental even branch of the four-term block problem this is the necessary square condition. [Pell reduction](evenindex.md)

**Theorem.** Fix \(C>0\). In any interval \(I\) of \(J\ge2\) consecutive positive integers, uniformly over the indicated slopes, every real intercept \(b\), and \(H\ge0\), one has
\[
\#\{j\in I:\ \exists r\ge1\text{ marked with } |r-\alpha j-b|\le H\}
\ll_C (1+H)
\begin{cases}
 J^{7/8}, & \alpha\in\mathbb Z,\ 1\le|\alpha|\le J^C,\\
 J^{15/16}, & \alpha\in\mathbb R,\ 2/\sqrt J\le|\alpha|\le J^C .
\end{cases}                                                   \tag{1}
\]
The exponent \(7/8\) also holds for each fixed nonzero rational slope, with a constant allowed to depend on its denominator. In particular, for every \(\varepsilon>0\), only \(O_\varepsilon(J^{1-\varepsilon})\) indices in \([J,2J)\) admit a mark with \(|r-j|\le J^{1/8-\varepsilon}\) when \(0<\varepsilon<1/8\). This has relative density zero even among prime \(j=q\), allowing every prime \(r=p\) throughout that band. The individual diagonal \(j=r\) contributes \(O(J^{7/8})\). The real-slope result gives the same zero-density assertion for bands of width \(J^{1/16-\varepsilon}\).

### Cited findings

The earlier diagonal bound gives \(o(Q/\log Q)\) for a fixed prime-parameter profile and its fixed-coefficient powers, uniformly in additive offsets. Its finite-field argument supplies the two character sums used here. The known unconditional count with unrestricted balancing index and partner exponent at most \(J^{1/10}\) covers a different range of exponents. [Prime-parameter diagonal sieve](diagonal-prime-indices.md) · [Count for small partner exponent](mixed-square-large-sieve.md)

### Inferences

Two large prime factors of \(\ell-1,\ell+1\), at the same auxiliary prime \(\ell\), give independent residue coordinates for the two indices along an integer affine parametrization. Centering each local test conditional on the two small cofactors removes the Fourier frequencies shared with other tests. The classical large sieve then gives the power saving, and the same argument gives exactly zero covariance over a full joint period.

### Gaps

The estimates allow an infinite sparse set of marked diagonal indices. When the earlier index alone is specified, partner exponents outside the bands in (1) remain possible.

## Which primes provide two independent coordinates?

### Takeaway

There are absolute \(\delta,c>0\) such that for every sufficiently large \(X\), at least \(cX/\log X\) primes \(X<\ell\le2X,\ \ell\equiv7\bmod8\) have primes
\[
       P_\ell\mid\ell-1,\qquad R_\ell\mid\ell+1,\qquad
       \min(P_\ell,R_\ell)>X^{1/2+\delta},\qquad
       P_\ell\mid\operatorname{ord}_{\ell}(\gamma).
                                                               \tag{2}
\]
Here \(\sqrt8\) is evaluated in \(\mathbb F_\ell\). Its two choices give inverse values of \(\gamma\) and the same order. One can retain \(\gg X^{1/2+\delta}/\log X\) of these \(\ell\) with **all** the primes \(P_\ell,R_\ell\) pairwise distinct.

### Cited findings

The analytic inputs are Bombieri–Vinogradov, Brun–Titchmarsh, the upper-bound sieve in dimension two and the prime number theorem in a fixed arithmetic progression. Xi proved the unrestricted-prime version of the simultaneous large-factor assertion in 2017, with the explicit exponent \(1/2+1/36\). Here the specified progression, the order of \(\gamma\) and the square-equation sieve enter the application. Zhao also studies the largest factors of the two distinct shifts of a prime and their relative sizes. [Bombieri, *On the large sieve*](https://doi.org/10.1112/S0025579300005313) · [Montgomery–Vaughan, Theorem 2](https://personal.science.psu.edu/rcv4/personal/Publications/large_sieve.pdf) · [Ford, upper-bound sieves for prime tuples](https://ford126.web.illinois.edu/sieve2023.pdf) · [Xi, *How strong can primes be*](https://www.impan.pl/en/publishing-house/journals-and-series/acta-arithmetica/all/179/4/92216/how-strong-can-primes-be) · [Zhao, Sections 2–3](https://arxiv.org/html/2609.35610v1)

### Inferences

Let \(N_X\) count the primes in this interval and class, so \(N_X\sim X/(4\log X)\). Fix a sign \(\sigma=\pm1\). The sum of \(\log(\ell+\sigma)\) over these primes is \((1+o(1))N_X\log X\). Write each as \(\sum_{d\mid\ell+\sigma}\Lambda(d)\). For \(0<\delta<1/100\), the part with \(d\le X^{1/2-\delta}\) is
\[
                 (1/2-\delta+o(1))N_X\log X .
\]
For odd \(d\), CRT gives one reduced class modulo \(8d\). Apply Bombieri–Vinogradov to the distinct moduli \(8d\) with a logarithmic saving absorbing the factor \(\Lambda(d)\), and use \(\sum_{d\le y,\ 2\nmid d}\Lambda(d)/\varphi(d)=\log y+O(1)\). The powers of 2 contribute \(o(X)\) by Brun–Titchmarsh through \(\sqrt X\) and by counting integers for the tail. For every order at least two, all prime powers \(s^v>X^{1/2-\delta}\) together contribute \(o(X)\). Indeed use \((X/s^v+1)\log s\), convergence of \(\sum_{s,v\ge2}\log s/s^v\), and the \(O(\sqrt X\log^2 X)\) sum of the \(+1\) terms.

In the intermediate range \(X^{1/2-\delta}<s\le X^{1/2+\delta}\), the primes \(s\) contribute at most \((9\delta+o(1))N_X\log X\). Brun–Titchmarsh on the interval in the reduced class modulo \(8s\) gives \(2X/[4(s-1)\log(X/(8s))]\) for each. The logarithm is at least \(0.48\log X\) for large \(X\), and \(\sum_s\log s/(s-1)=(2\delta+o(1))\log X\) in this range. Consequently, with \(B_\sigma=\{\ell:P^+(\ell+\sigma)>X^{1/2+\delta}\}\),
\[
          \sum_{\ell\in B_\sigma}\log P^+(\ell+\sigma)
             \ \ge\ (1/2-10\delta-o(1))N_X\log X.               \tag{3}
\]
There is at most one such large prime factor in each shift and it has exponent one.

For \(0<\epsilon<1/8\), the very large factors \(P^+(\ell+\sigma)>X^{1-\epsilon}\) occur on at most \((C_0\epsilon+o(1))N_X\) primes for an absolute \(C_0\). To check the uniform constant, write \(\ell+\sigma=ds\), where both \(s,ds-\sigma\) are prime and \(d\le3X^\epsilon\). Ignore the progression restriction. On an interval of length \(Y=X/d\), the two linear forms give at most
\[
             \ll \frac{Y}{\log^2Y}
                       \left(\frac{d}{\varphi(d)}\right)^2
\]
choices. Here are details of the upper sieve. At odd \(s'\) the count of excluded classes \(\nu(s')\) is 2 if \(s'\nmid d\) and 1 otherwise. At squarefree \(h\) the counting remainder is at most \(\nu(h)=\prod_{s'\mid h}\nu(s')\). Use Selberg's upper bound with weights through \(Y^{1/4}\) and primes through \(Y^{1/100}\). The total remainder is \(O(Y^{1/2}\log^{O(1)}Y)\), since for each pair of weights the CRT remainder is bounded by \(2^{\omega(\mathrm{lcm})}\), and standard Selberg weights can be taken of absolute value at most one. The main term is \(O(Y\prod_{3\le s'\le Y^{1/100}}(1-\nu(s')/s'))\). In the usual sieve denominator the untruncated Euler sum has weights \(\nu(h)/\prod_{s'\mid h}(s'-\nu(s'))\). With these weights normalized to a probability measure, \(\mathbb E(\log h)=\sum_{s'\le Y^{1/100}}\nu(s')\log s'/s'\le(2+o(1))\log(Y^{1/100})\). At least half the mass has \(h\le Y^{1/4}\). The local correction at primes dividing \(d\) is bounded by \((d/\varphi(d))^2\). This proves the claimed upper bound, with absolute constants. Both prime forms counted exceed the sifting threshold. Finally \(\sum_{d\le D}(d/\varphi(d))^2/d\ll1+\log D\), by expanding the multiplicative factor as \(\sum_{h\mid d}g(h)\) with \(g\) squarefree-supported and \(g(s')=O(1/s')\). As \(\log Y\ge(1-2\epsilon)\log X\), summation gives the stated bound.

Choose \(\epsilon\) such that \(C_0\epsilon<1/10\), and then \(0<\delta<\epsilon/200\). For large \(X\) at most \(N_X/8\) shifts have a very large prime factor, so the left side of (3), divided by \(N_X\log X\), is at most
\[
                  (1-\epsilon)|B_\sigma|/N_X+\epsilon/8+o(1).
\]
This and (3) give \(|B_\sigma|>(1/2+\epsilon/5)N_X\) for both signs at large \(X\). Their intersection therefore has size \(\gg X/\log X\). This use of the upper tail is what makes both large factors available together.

For \(\ell\) in the intersection, set \(u=(\ell-1)/P_\ell\). If \(P_\ell\) misses the order of \(\gamma\), that order divides \(u\le 3X^{1/2-\delta}\). All such primes divide the product of the nonzero \(\lvert N_{\mathbb Q(\sqrt2)/\mathbb Q}(\gamma^k-1)\rvert\) for \(1\le k\le3X^{1/2-\delta}\). Its logarithm is \(O(X^{1-2\delta})\), giving \(o(X/\log X)\) exceptions. Finally put an edge between \(P_\ell,R_\ell\) for each remaining \(\ell\), using one common vertex set for the two signs. A prime vertex \(s\) occurs in at most \(2(X/s+1)\ll X^{1/2-\delta}\) edges by counting \(\ell\equiv\pm1\bmod s\). Greedily accepting an edge and deleting the edges at its endpoints proves the matching bound in (2).

### Gaps

The positive constant \(\delta\) can be small. For (1) only the eventual inequality \(X^{1/2+\delta}/\log X>2\sqrt X\) is needed.

## How do the local tests give a power saving?

### Takeaway

For nonzero integers \(A,C'\), arbitrary integral \(B,D\), and an interval of \(T\) consecutive integers \(n\), the simultaneous square condition at
\[
                       j=An+B,\qquad r=C'n+D
\]
holds at most \(O_L((T+X^4)/\sqrt X)\) times when \(0<|A|,|C'|\le X^L\) and \(X\) is sufficiently large in terms of \(L\). The indices counted must be positive. The constants and lower threshold are uniform over \(B,D,T\).

### Cited findings

For either torus of order \(\ell-1,\ell+1\), the Hasse–Weil bound gives a uniform \(O(\sqrt\ell)\) character-sum bound on a coset of any subgroup for the rational functions below. The normalized quadratic covers provide this bound with constants independent of the subgroup index. [Poonen, Corollary 7.2.1](https://math.mit.edu/~poonen/papers/Qpoints.pdf) · [Full coset calculation](diagonal-prime-indices.md)

### Inferences

Take the matching in (2), discard its primes with \(P_\ell\mid A\) or \(R_\ell\mid C'\), and keep at least \(N\ge\sqrt X\) tests. The discard costs \(O_L(1)\) vertices, since each prime involved exceeds \(X^{1/2+\delta}\). Put \(u=(\ell-1)/P_\ell,\ v=(\ell+1)/R_\ell,\ m_\ell=\operatorname{lcm}(u,v)\), and \(M_\ell=\operatorname{lcm}(\ell-1,\ell+1)=m_\ell P_\ell R_\ell\). Every cofactor in the entire matching is \(<3X^{1/2-\delta}\), smaller than all the large prime vertices for large \(X\).

Fix \(n\bmod m_\ell\). Varying \(n\bmod P_\ell\) makes \(w=\gamma^{An+B}\) range uniformly over one coset of order \(P_\ell\) in \(\mathbb F_\ell^\times\). The corresponding half-coordinate is \(t=(w-w^{-1})/(2\sqrt8)\). Use the quadratic character \(\chi_\ell(0)=0\). The fraction with \(\chi_\ell(t^2-1)=-1\) is \(1/2+O(\sqrt\ell/P_\ell)\). For clarity, the function \(((w-w^{-1})/(2\sqrt8))^2-1\) has four simple geometric zeros, from \(w^4-34w^2+1\). A coset of index \(s\) is parametrized \(s\)-to-one by translation of the \(s\)-th power map. Pullback leaves \(4s\) simple zeros. The geometrically integral quadratic cover has genus \(O(s)\) by Riemann–Hurwitz. Removing at most two geometric boundary points on the base and applying Hasse–Weil gives an \(O(\sqrt\ell)\) character sum after division by \(s\).

For such \(t\), \(z=t+\sqrt{t^2-1}\) belongs to the nonsplit norm-one group of order \(\ell+1\). If \(R_\ell\) misses \(\operatorname{ord}(z)\), then \(z^v=1\). There are at most \(v\) such elements, and each corresponding half-trace \(t\) has at most two possible \(w\). This discards at most \(2v/P_\ell=O(X^{-2\delta})\) of the original classes. Now keep this \(n\bmod P_\ell\) fixed and vary \(n\bmod R_\ell\). The value \(z^{C'n+D}\) traverses one coset of order \(R_\ell\). On that torus the function \(g(Z)=5+2(Z+Z^{-1})\) has simple geometric zeros at \(-2,-1/2\). The same cover proof bounds its coset character sums by \(O(\sqrt\ell)\). Thus the conditional fraction with \(\chi_\ell(g(z^{C'n+D}))=-1\) is \(1/2+O(\sqrt\ell/R_\ell)\). Here \(g(z^r)=5+4T_r(t)\).

Let \(I_\ell(n)\) be the indicator of these three tests together: nonsplit \(t\), order divisible by \(R_\ell\), and a negative last character. It has period \(M_\ell\). Its conditional mean \(a_\ell(n\bmod m_\ell)\), taken over \(P_\ell R_\ell\) classes, exceeds \(1/5\) for every base class once \(X\) is sufficiently large. Set \(Y_\ell(n)=I_\ell(n)-a_\ell(n\bmod m_\ell)\). For distinct members \(\ell,\ell'\) of the matching the mean of \(Y_\ell Y_{\ell'}\) over a complete joint period is exactly zero. Indeed first fix \(n\bmod\operatorname{lcm}(m_\ell,m_{\ell'})\). The four large primes are distinct and divide neither cofactor modulus, so the two remaining coordinate pairs are independent by CRT. Each centered test has conditional mean zero. A stronger interval estimate follows from the finite Fourier expansion of each centered test. A frequency of reduced denominator dividing \(m_\ell\) has coefficient zero, by averaging first over \(n\bmod m_\ell\). Every remaining frequency has reduced denominator divisible by \(P_\ell\) or \(R_\ell\). Consequently the nonzero-frequency supports for distinct tests are disjoint. Each denominator is at most \(M_\ell\ll X^2\), so any two distinct frequencies on the unit circle have spacing \(\gg X^{-4}\). With coefficients normalized by the period, Parseval gives \(\sum_a |\widehat Y_\ell(a)|^2\le1\). The dual form of the classical additive large sieve, applied to all these frequencies together, now gives on any interval \(\mathcal I\) of \(T\) consecutive integers
\[
         \sum_{n\in\mathcal I}\left|\sum_{\ell}Y_\ell(n)\right|^2
                  \ll (T+X^4)N.
\]
Every globally marked \(n\) has all \(I_\ell(n)=0\), whence the inner absolute value is at least \(N/5\). Division proves the bound stated at the start of this section. [Montgomery–Vaughan, Theorem 1 and duality](https://personal.science.psu.edu/rcv4/personal/Publications/large_sieve.pdf)

For an integral slope use \(n=j\) and \(X=J^{1/4}\). For each integer offset the bound is \(O_C(J^{7/8})\). Summing over \(O(1+H)\) offsets proves the first line of (1), since a real intercept may be absorbed into this choice. For a fixed rational slope with denominator \(a\), split \(j\) into the \(a\) residue classes modulo \(a\); on each the integer part of the affine expression is an integer affine function.

For the real slope choose \(Q=\lfloor\sqrt J\rfloor\) and \(1\le a\le Q\), \(b'\in\mathbb Z\) with \(|a\alpha-b'|\le1/Q\) by Dirichlet approximation. The stated lower bound on \(\lvert\alpha\rvert\) ensures \(b'\ne0\) for large \(J\). Write \(j=an+s\), \(0\le s<a\). Then
\[
 \lfloor\alpha j+b\rfloor
       =b'n+\lfloor\alpha s+b+(a\alpha-b')n\rfloor .
\]
The second term is constant on consecutive runs. Its total variation on one residue class of \(j\) is at most \((J/a+1)/Q+1\), so the total number of runs over all classes is \(O(a+J/Q)=O(\sqrt J)\). Both slopes \(a,b'\) are bounded by a fixed power of \(J\) depending on \(C\). Apply the interval bound on each run with \(X=J^{1/8}\). Their lengths sum to \(J\), and the interval bounds sum to \(O_C((J+\sqrt J X^4)/\sqrt X)\). The resulting \(O_C(J^{15/16})\) count is uniform after adding any integer to the proposed \(r\). Summing over the \(O(1+H)\) integer displacements from the floor proves (1).

#### Prime partners and nonlinear integer profiles

Let \(q_i\) denote the \(i\)-th prime and \(1\le K\le J^{1/8}\). Only
\[
                 O\!\left(J^{15/16}\sqrt K\right)                     \tag{4}
\]
primes \(q_i\in[J,2J)\) can have a prime partner \(r=q_{i+k}\) with \(|k|\le K\). Indeed the prime number theorem places every \(q_{i+K}\) below \(3J\) and ensures \(i>K\) here at large \(J\). Telescoping over the consecutive \(i\)'s bounds \(\sum_i(q_{i+K}-q_{i-K})\ll KJ\). At most \(O(KJ/H)\) of these spans exceed \(H\). For the others apply (1) with \(\alpha=1,b=0\), and take \(H=J^{1/16}\sqrt K\). Thus even the choice of any of the \(J^{1/8-\varepsilon}\) nearest primes on either side has relative density zero among the earlier prime indices.

The same \(O(J^{7/8})\) bound on the parameter \(n\) holds when \(j=F(n)\) and \(r=G(n)\), in each of the following cases. Each polynomial may independently be a translated power \(a(n+b)^d+c\) of any fixed degree \(d\ge1\), or any integral polynomial of degree at most three with nonzero leading coefficient. Here the implied constants may depend on the degrees and on \(L\) if the absolute leading coefficients are at most \(J^L\). All translations can vary. This yields the same polynomial-width bounds for offsets from such a proposed \(r\), including \(r=j^d\).

Here is the additional local ingredient. Let \(H=P_\ell\) or \(R_\ell\), let \(g\) have order \(H\) in its respective torus, and let \(c\) be any torus point. For either of the two rational functions \(f\) used in the coset bounds, put \(h(x)=\chi_\ell(f(cg^x))\). For every multiplicative character \(\psi\) on \(\mathbb F_H^\times\),
\[
                     \sum_{x\ne0}\psi(x)h(x)=o(H)                 \tag{5}
\]
uniformly in all these choices as \(X\to\infty\). To verify this, choose \(1\le a\le A=\lfloor X^{\delta/4}\rfloor\). All such multipliers permute the nonzero exponents. Average the substitutions \(x\mapsto ax\) in the sum and apply Cauchy–Schwarz in \(x\). The diagonal \(a=a'\) contributes at most \(1/A\) to the squared normalized bound. For distinct \(a,a'\), the correlation of \(h(ax)\) and \(h(a'x)\) is \(O((a+a')\sqrt\ell)\). Their product comes from \(f(cZ^a)f(cZ^{a'})\) on the cyclic subgroup of order \(H\). The two factors have unequal numbers of distinct simple zeros on the geometric torus, giving at least one simple zero of the product. The cover calculation above applies with genus \(O((a+a')s)\) on a torus pullback of index \(s\), and shared double zeros affect at most \(O((a+a')s)\) points before division by \(s\). Removing \(x=0\) costs at most one. Hence the squared normalized sum is \(O(1/A+A\sqrt\ell/H)=o(1)\). Character orthogonality on \(\mathbb F_H^\times\) now gives the same \(o(H)\) average for \(h(x^d)\) at any fixed \(d\), since the subgroup of \(d\)-th powers has index at most \(d\). Translation of \(x\) and an affine transformation of its power preserve this statement whenever the multiplier is nonzero modulo \(H\). [Multiplicative amplification on torus exponents](diagonal-prime-indices.md)

For a polynomial of degree two complete the square in \(\mathbb F_H\). For degree three translate the variable to get \(ax^3+bx+c\). If \(b=0\), (5) applies. If \(b\ne0\), the value set has size \(2H/3+O(1)\). Indeed the distinct ordered collisions lie on the smooth conic \(a(x^2+xx'+x'^2)=-b\) with the diagonal removed. It has \(H+O(1)\) such points because a smooth conic over a finite field has \(H+1\) projective points. Only the at most two critical fibers can have two distinct preimages, and each three-point fiber accounts for six ordered collisions. It follows that there are \(H/6+O(1)\) three-point fibers and \(2H/3+O(1)\) attained values. The negative-character exponents on a complete group coset number \(H/2+O(\sqrt\ell)\), so at least \((1/6-o(1))H\) such exponents belong to the cubic value set. There are at most three preimages of each base exponent. This last bound, or the analogous fixed degree bound for a translated power, also bounds the loss when the nonsplit eigenvalue misses \(R_\ell\).

After conditioning on \(n\bmod m_\ell\), CRT again makes the two large prime coordinates independent. Polynomial evaluation modulo a large prime controls the projection of the power into its prime-order subgroup, up to a fixed coset translation and a nonzero multiplier on exponents. Discard the bounded number of matching edges where either leading coefficient vanishes in its respective prime field. The preceding estimates give a uniformly positive local failure fraction in all remaining classes, with \(1/40\) a valid bound for large \(X\) even when both polynomials are general cubics. The period, Fourier support and large-sieve calculation are unchanged. Taking \(X=J^{1/4}\) proves the assertion.

For a real nonintegral example, fix \(2/3<d<2\). Then
\[
 \#\{J\le j<2J:\ \exists r\ge1\text{ marked},\ |r-j^d|\le H\}
           \ll_d (1+H)J^{1-(1-d/2)/16}.                           \tag{6}
\]
Split the interval into \(O(J/D)\) subintervals of comparable lengths \(D\asymp J^{1-d/2}\). Taylor's theorem approximates \(x^d\) on each by an affine function with error \(O_d(J^{d-2}D^2)=O_d(1)\). Its slope is comparable to \(J^{d-1}\), exceeds \(2/\sqrt D\) for large \(J\) because \(3d/4-1/2>0\), and is bounded by a fixed power of \(D\). The second line of (1) on each subinterval proves (6).

As a finite cross-check, on \(j=r=n\) use the primes 103 and 367. They give \((P,R,m_\ell,M_\ell,\operatorname{ord}(\gamma))=(17,13,24,5304,17)\) and \((61,23,48,67344,183)\). Compute \(w\) by powering; iterate \(c_0=1,c_1=t,\ c_{k+1}=2tc_k-c_{k-1}\bmod\ell\). The indicator is one exactly when \(t^2-1\) is a nonsquare, \(c_v\ne1\), and \(5+4c_r\) is a nonsquare. The complete periods contain respectively 984 and 15,008 failures. For each prime let \(b_\ell(s)\) count the failures with \(n\equiv s\bmod m_\ell\) and set \(Z_\ell=P_\ell R_\ell I_\ell-b_\ell(n\bmod m_\ell)\). Direct summation of \(Z_{103}Z_{367}\) over their joint period of 14,883,024 gives zero exactly. This check illustrates the covariance identity at small primes; the \(1/5\) lower bound uses sufficiently large auxiliary primes.

### Gaps

A set of \(O(J^{7/8})\) diagonal candidates may be unbounded. In the present proof an unrestricted independent choice of \(r\) has no affine parameter to which the interval estimate can be applied. The proof therefore establishes (1) and its zero-density consequences, while the unrestricted earlier-start problem remains open.
