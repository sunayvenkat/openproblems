# Exceptional Pell primes required by a nonfundamental even block

Let \(\beta=3+\sqrt8\), \(\beta^n=U_n+V_n\sqrt8\), with \(V_0=0,V_1=1\) and \(V_{n+2}=6V_{n+1}-V_n\). For an odd prime \(\ell\), put \(N_\ell=\ell-(2/\ell)\). Call \(\ell\) a balancing Wieferich prime if \(\ell^2\mid V_{N_\ell}\). Write \(\mathcal P_0=\{13,31,1546463\}\). In their paper on the period of the balancing numbers, Panda and Rout conjectured that these are all the primes at which the period modulo \(\ell^2\) equals the period modulo \(\ell\). The two definitions agree, as shown below. [Panda and Rout, §6, DOI](https://doi.org/10.1007/s10474-014-0427-z) · [Authors' full text, §6](https://www.academia.edu/75189719/Periodicity_of_Balancing_Numbers) · [Independent statement of the conjecture](https://math.ubbcluj.ro/~mathjour/fulltext/2018-1/dutta-patel-ray.pdf#page=2)

## Can the published three-prime conjecture remove every nonfundamental balancing trace?

### Takeaway

**Under the Panda–Rout conjecture, there is no solution of \(V_j=T_h(t)\) in integers \(j\ge1,\ h,t\ge2\).** In particular the entire nonfundamental even-index branch of the four-term square-product question disappears. The proof for this greater generality uses a rank-of-apparition identity and 1,528 exact root checks at \(j<50\). It uses neither a height bound for \(h\) nor a previous exclusion of marked indices.

### Cited findings

Elsenhans and Jahnel's complete table of exceptional primes below \(10^9\) for \(\mathbb Q(\sqrt2)\) gives precisely \(\mathcal P_0\). There are reports of searches to higher cutoffs. The numerical lower threshold used here is \(10^9\), from the original published table. Pollack and coauthors discuss a different heuristic which allows infinitely many such primes. The three-prime assumption is an independent conjecture, and current computations do not decide it. [Elsenhans and Jahnel, Remark 2.2.8 and table](https://wwwuser.gwdguser.de/~jjahnel/Preprints/Fibams4.pdf#page=5) · [Pollack and coauthors, §4](https://pollack.uga.edu/maximallyelastic.pdf#page=15)

### Inferences

For \(\ell\ge3\), let \(z_\ell\) be the least positive \(n\) with \(\ell\mid V_n\) and \(w_\ell=v_\ell(V_{z_\ell})\). The condition is \(\beta^{2n}=1\) over the residue field, so \(z_\ell\mid N_\ell\), and \(z_\ell\mid n\) is equivalent to \(\ell\mid V_n\). For these multiples,
\[
              v_\ell(V_n)=w_\ell+v_\ell(n).                 \tag{1}
\]
For instance \(\beta^{2z_\ell}-1=2\sqrt8\,\beta^{z_\ell} V_{z_\ell}\) in the fixed quadratic ring, unramified at \(\ell\), and binomial expansion raises the valuation by exactly one upon taking an \(\ell\)-th power. An exponent prime to \(\ell\) preserves it. Thus \(w_\ell=v_\ell(V_{N_\ell})\). Also \(v_2(V_n)=v_2(n)\), since \(V_n\equiv n\bmod2\), \(V_{2a}=2U_aV_a\), and \(U_a\) is odd. At 3 we have \(z_3=2,w_3=1\). [Rank lifting in the balancing sequence](imprimitive-even.md)

The period modulo \(\ell^k\) is the order of \(\beta\) in the corresponding quadratic ring. Indeed \(V_n=0,V_{n+1}=1\bmod\ell^k\) is equivalent to \(V_n=0,U_n=1\bmod\ell^k\), since \(V_{n+1}=U_n+3V_n\). The period modulo \(\ell\) is prime to \(\ell\) and divides \(N_\ell\). The period stays fixed modulo \(\ell^2\) exactly when \(\beta^{N_\ell}=1\bmod\ell^2\). By \(U_{N_\ell}^2-8V_{N_\ell}^2=1\) and \(U_{N_\ell}\equiv1\bmod\ell\), this is equivalent to \(w_\ell\ge2\). For Elsenhans and Jahnel's fundamental unit \(1+\sqrt2\), passing to its square \(\beta\) gives the same condition at odd \(\ell\). At split primes \(1+\sqrt2\) already has \((\ell-1)\)-st power 1 modulo \(\ell\), so squaring loses no information at the lift. At inert primes their exponent is \(2(\ell+1)\).

For \(j\ge2\) let \(S_j\) be the positive integer for which \(V_j^2-1=\operatorname{sf}(V_j^2-1)S_j^2\), with \(\operatorname{sf}\) denoting the squarefree part. Cassini's identity gives \(V_j^2-1=V_{j-1}V_{j+1}\). A prime \(\ell>3\) cannot divide both factors, since \(z_\ell\) would divide 2 and \(V_2=6\). At such a prime (1) shows that
\[
 v_\ell(S_j)\le
 \begin{cases}
 v_\ell(j^2-1), &w_\ell=1,\\
 v_\ell(j^2-1)+\lfloor w_\ell/2\rfloor,&w_\ell\ge2 .
 \end{cases}
\]
The valuation at 2 is at most \(v_2(j^2-1)\); that at 3 is at most \(1+v_3(j^2-1)\), because both neighbors may contribute the initial valuation at 3. The residues of \(V_{N_\ell}/\ell^2\bmod\ell\) are respectively \(3,2,486828\) at the three listed primes. Consequently at every prime outside the set of additional exceptional primes the prime-power part of \(S_j\) divides
\[
             M_j=3\cdot13\cdot31\cdot1546463\,(j^2-1)
                    <2\cdot10^9j^2.                         \tag{2}
\]
The divisibility statement about these individual prime components is unconditional. [Exact modular checks](imprimitive-wieferich.py)

If \(V_j=T_h(t)\) with \(h,t\ge2\), the integer \(L_h(t)\) defined by
\[
 (t+\sqrt{t^2-1})^h=T_h(t)+L_h(t)\sqrt{t^2-1}
\]
divides \(S_j\). Since \(V_j\ge T_2(t)=2t^2-1>t^2\), it satisfies \(L_h(t)^2=(V_j^2-1)/(t^2-1)>V_j\). Under the conjecture \(S_j\mid M_j\). The recurrence gives \(V_j\ge5^{j-1}\). For \(j\ge50\) we have \(5^{j-1}>(2\cdot10^9j^2)^2\), first by integer comparison at 50 and then by the ratio of consecutive terms. This contradicts \(M_j\ge L_h(t)\). For \(2\le j<50\), enumerate precisely the exponents with \(T_h(2)\le V_j\) and use integer bisection in the increasing polynomial \(T_h(t)\) on \(2\le t\le V_j\). None of the 1,528 tests gives equality. At \(j=1\) the value is 1. [Standard-library certificate](imprimitive-wieferich.py)

### Gaps

This proves a conditional classification of the balancing traces. The branch \(h=1\) satisfies \(V_j=T_1(V_j)\) identically. The result alone gives no contradiction for a second four-term pair on that branch.

## How many additional exceptional primes would an actual imprimitive pair require?

### Takeaway

**Unconditionally, a second four-term pair with even half-index \(h>1\) would produce at least thirteen distinct balancing Wieferich primes exceeding \(10^9\).** For each of them the order of \(\alpha=t+\sqrt{t^2-1}\) in its residue field exceeds 2 and divides \(2h\). At least four have odd order dividing \(h\), and at least four have even order twice a divisor of \(h\). When \(h=p\) is prime these are the exact orders \(p\) and \(2p\). Thus even twelve exceptions to the Panda–Rout list would be insufficient for this branch of the block problem.

### Cited findings

For an actual second pair one has \(j>10^8\), \(\gcd(j,6)=1\), \(h<2.7\cdot10^{13}\), and all primes of \(h>1\) are at least 41. The thirteen-factor construction for \(V_{j-1}V_{j+1}\) supplies factorizations pairwise coprime outside 2 and 3. We adjust one split to keep every individual factor large. [All-partner certificate](mixed-search.md) · [Half-index bound](common-pell-exponents.md) · [Primes through 31](prime-indices.md) · [Index 37](class37.md) · [Prior factorization and gcd proof](mixed-obstructions.md)

### Inferences

Write \((1+\sqrt2)^l=C_l+P_l\sqrt2\), so \(V_l=C_lP_l\). If \(j=2a+1\), the identities
\[
 V_j-1=2U_{a+1}V_a,\qquad V_j+1=2U_aV_{a+1}
\]
partition the halves of \(V_{j-1}=2U_aV_a,\ V_{j+1}=2U_{a+1}V_{a+1}\) between the two signs. For each neighbor \(N\) of \(j\), write \(N=kl\), using the largest \(k\in\{2,4,6,12\}\) which divides \(N\). The pair of chosen values is \(\{4,6\}\) or \(\{2,12\}\). Up to positive powers of 2 the initial two groups, assigned to \(V_{N/2}\) and \(U_{N/2}\), are as follows. Each comma separates individual factors.

| \(k\) | \(V_{N/2}\) factors | \(U_{N/2}\) factors |
|---:|---|---|
| 2 | \(C_l,P_l\) | \(U_l\) |
| 4 | \(C_l,P_l,U_l\) | \(U_{2l}\) |
| 6 | \(C_l,P_l,2U_l-1,2U_l+1\) | \(U_l,2U_{2l}-1\) |
| 12 | \(C_l,P_l,U_l,2U_l-1,2U_l+1,2U_{2l}-1\) | \(U_{2l},4U_{2l}^2-3\) |

For \(k\in\{2,4,6\}\) split \(P_l=2C_{l/2}P_{l/2}\) if \(l\) is even, and split \(U_l=(2P_l-1)(2P_l+1)\) if \(l\) is odd. For \(k\in\{6,12\}\) also split \(2U_l+1=(2C_l-1)(2C_l+1)\) when \(l\) is even; for odd \(l\) split
\[
       2U_{2l}-1=(8P_l^2-4P_l-1)(8P_l^2+4P_l-1).
\]
The \(k=12\) row uses \(U_{6l}=U_{2l}(4U_{2l}^2-3)\). Its two factors have gcd dividing 3, and both are coprime to \(V_{6l}\). Outside 2 and 3 all the other pairwise gcds are 1 by the cited factorization proof. In this form no split of \(P_l\) is needed at \(k=12\). There are \(4,5,8,9\) individual factors in the four rows respectively; hence either pair of rows supplies thirteen. After recombining the two halves according to the signs, each sign has at least four factors. For \(\{4,6\}\) the row counts \((\#V,\#U)\) are \((4,1)\) and either \((6,2)\) or \((4,4)\). For \(\{2,12\}\) they are \((2,2)\) and \((7,2)\), since \(N/2\) is odd on the \(k=2\) side.

Every resulting factor \(G\) satisfies
\[
                       G>\beta^{(j-1)/24}/10.                 \tag{3}
\]
Indeed the smallest possible subscript in a \(C_m\) or \(P_m\) after splitting is \(m\ge(j-1)/12\). For \(m\ge2\), both numbers exceed \((1+\sqrt2)^m/4\) by their power formulas. The factors \(2P_m\pm1,2C_m\pm1\) and the two quadratic factors in \(P_m\) satisfy the same lower bound at the subscripts used, and \(U_m=C_{2m}\). [Exact integer checks of the products, gcds, signs and lower bound](imprimitive-wieferich.py)

Fix a factor \(G\) belonging to \(V_j-\sigma\), with \(\sigma=\pm1\). For odd \(h\), factorization of \(\alpha^h-\sigma\) gives
\[
                V_j-\sigma=(t-\sigma)A_\sigma^2,\qquad
                A_+A_-=L_h(t).
\]
At a prime \(\ell\ge5\) dividing \(t^2-1\), one has \(v_\ell(L_h(t))=v_\ell(h)\). In the quadratic field of \(\alpha\), the reduction of \(\alpha^2\) is 1 at a prime above \(\ell\). Write \(L_h(t)=\alpha^{1-h}(\alpha^{2h}-1)/(\alpha^2-1)\). The local ramification index is at most 2, strictly below \(\ell-1\). For \(x=1+u\) with positive valuation of \(u\), the sum \(1+x+\cdots+x^{\ell-1}\) has valuation exactly that of \(\ell\), by binomial expansion; exponents prime to \(\ell\) give a unit quotient. At 2 and 3, if they divide \(t^2-1\), \(L_h(t)\equiv h(\pm1)^{h-1}\) is a unit since \((h,6)=1\). Therefore the part of \(V_j-\sigma\) supported on primes dividing \(t^2-1\) is at most \((t+1)h^2\).

Every other prime in \(V_j-\sigma\) divides \(A_\sigma^2\), and \(A_\sigma\mid S_j\). If \(G\) contained no additional exceptional prime outside \(t^2-1\), (2) would imply
\[
                 G\le(t+1)h^2M_j^2
                    <10^{47}j^4\beta^{j/41}.                 \tag{4}
\]
Here \(t^h\le T_h(t)=V_j<\beta^j\). For \(j>10^8\) the right side of (4) is strictly smaller than (3): \(1/24-1/41=17/984\), \(\log\beta>1\), and \(4\log j+49\log10<j/1000\) in this range. Each \(G\) therefore contains an additional exceptional prime \(\ell\nmid t^2-1\). Pairwise coprimality outside 2 and 3 makes the thirteen primes distinct. The published table makes them all larger than \(10^9\).

Modulo such a prime, \(\alpha^h+\alpha^{-h}=2\sigma\), so \(\alpha^h=\sigma\). The order of \(\alpha\) exceeds 2 because \(\ell\nmid t^2-1\). It is an odd divisor of \(h\) for \(\sigma=1\), and twice a divisor of \(h\) for \(\sigma=-1\). Conjugating \(\alpha\) takes its inverse and therefore preserves the order. This proves the sign and order assertions.

### Gaps

The thirteen primes are necessary for a nonfundamental pair. Existing searches and prime-distribution theorems allow further balancing Wieferich primes at unrestricted sizes.

## Can every divisor of the moving half-index be detected separately?

### Takeaway

For any solution \(V_j=T_h(t)\), \(t,h\ge2\), and each \(d>1\) dividing \(h\), two additional balancing Wieferich primes exceed \(10^9\), at which \(\alpha\) has orders **exactly \(d\) and \(2d\)**. This conclusion requires only the even block. Distinct orders give distinct primes. In an actual two-block pair the two arguments together force at least \(\max(13,\,2(\tau(h)-1))\) additional primes, where \(\tau(h)\) counts positive divisors.

### Cited findings

The direct theorem for all original bases gives \(t>10^{12}\) whenever \(V_j=T_h(t)\), \(t,h\ge2\). This applies before any division of a composite \(h\). In addition, \(4T_{2h}(t)+5=8V_j^2+1=U_j^2\) by the double-angle identity. The index exclusions at 4 and at every odd prime through 37 therefore force \(h\) to be odd with all prime factors at least 41, even if no second block is assumed. The uniform upper bound for \(h\) applies to the same single equation. [All-base certificate](imprimitive-even.md) · [Excluded indices](prime-indices.md) · [Degree 37](class37.md) · [Half-index bound](common-pell-exponents.md)

### Inferences

For \(m=d\) or \(2d\) put \(\Gamma_m=\alpha^{-\varphi(m)/2}\Phi_m(\alpha)\). Inverse primitive roots pair to give factors \(2t-2\cos(2\pi a/m)\); hence \(\Gamma_m\) is a positive rational algebraic integer and \(\Gamma_m>t^{\varphi(m)/2}\ge t^{20}\). Here \(d>1\) has no prime factor below 41. Factoring \(\alpha^h-1\) and \(\alpha^h+1\) separately gives
\[
  V_j-1=(t-1)\prod_{d\mid h,\ d>1}\Gamma_d^2,\qquad
  V_j+1=(t+1)\prod_{d\mid h,\ d>1}\Gamma_{2d}^2.
\]
In particular \(\Gamma_m\mid S_j\). For \(\ell\mid\Gamma_m\) with \(\ell\nmid m\), the order of \(\alpha\bmod\ell\) is exactly \(m\) in the residue field, by separability of \(X^m-1\). This also gives \(\ell\equiv\pm1\bmod m\) since Frobenius takes \(\alpha\) to itself or its inverse.

The part of \(\Gamma_m\) on primes dividing \(m\) divides \(\operatorname{rad}(m)\). At 2 the residue of \(\alpha\) is 1, since \(X^2-2tX+1=(X-1)^2\bmod2\), and \(\Phi_d(1),\Phi_{2d}(1)\) are odd for the specified \(d\). For an odd \(\ell\mid m\) we have \(\ell\ge41\). At a prime above \(\ell\) dividing \(\Phi_m(\alpha)\), the residue \(\alpha^{m/\ell}\) equals 1. The polynomial \(\Phi_m(X)\) divides \(\Phi_\ell(X^{m/\ell})\), so the same binomial computation as above gives \(v_\ell(\Gamma_m)\le1\). If there were no additional exceptional prime of exact order \(m\), (2) would imply \(\Gamma_m\le mM_j\). Yet \(\beta^j=U_j+\sqrt8 V_j<7V_j\le7(2t)^h\), so \(j<2h\log(2t)\). Thus
\[
                mM_j < 5\cdot10^{50}\log^2(2t)<t^{20}.
\]
This contradicts the lower bound and proves the assertion for both orders at every divisor.

### Gaps

The two collections of forced primes can overlap. The maximum is the justified combined lower bound. The results use valuations in the fixed field \(\mathbb Q(\sqrt2)\); the unrelated base-2 Wieferich conditions for primes dividing the odd marked index do not enter here. A second pair on the fundamental even branch remains possible under the Panda–Rout conjecture.
