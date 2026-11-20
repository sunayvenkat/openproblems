# Removing power-basis denominators at a Wieferich prime

## What is the statement for a global field square?

### Takeaway

For every fixed \(s>0\), all sufficiently large primes \(p\) have the following property. No odd integer \(3\le v\le p^s\) makes \(f(\theta)=1+2v\theta+\theta^2\) a square in \(K_p=\mathbb Q(2^{1/p})\), where \(\theta=2^{1/p}\). Thus the separate upper bound for a prime marked exponent implies that only finitely many prime exponents can give a global field square. This extension includes Wieferich primes even when an integral square root has fractional power-basis coordinates. [Power-basis interpolation proof and notation](fourier-interpolation.md) · [Marked equation upper bound](mixed-diophantine.md)

### Cited findings

- The discriminant of \(X^p-2\) and its Eisenstein property at 2 show that an algebraic-integer square root is locally in the power basis away from \(p\). If \(p^2\nmid2^{p-1}-1\), shifting the polynomial by 2 is Eisenstein at \(p\) and the earlier theorem already covers it. [Pure-field arithmetic](prime-indices.md) · [Eisenstein generators and local rings](https://www.jmilne.org/math/CourseNotes/ANT.pdf)

### Inferences

Assume \(p^2\mid2^{p-1}-1\). There exists \(\alpha\equiv2\pmod p\) in \(\mathbb Z_p\) with \(\alpha^p=2\). Indeed the polynomial \(((1+pt)^p-2^{1-p})/p^2\) has integral coefficients and derivative \((1+pt)^{p-1}\equiv1\bmod p\); lift its unique root and take \(\alpha=2(1+pt)\). Consequently the local algebra is \(\mathbb Q_p\times\mathbb Q_p(\zeta_p)\), evaluated at \(\alpha,\alpha\zeta_p\), since \(\Phi_p(1+Y)\) is Eisenstein. If \(f(2)=5+4v\equiv0\pmod p\), then \(f'(2)\equiv3/2\pmod p\). In the cyclotomic component \(\alpha\zeta_p-2\) has normalized valuation one and \(f(2)\) has valuation at least \(p-1\); hence \(f(\alpha\zeta_p)\) has valuation one. This excludes a square in this case.

Otherwise \(f(\alpha)\) is a unit square under the global-root hypothesis. The complete ring \(\mathcal R=\mathbb Z_p[X]/(X^p-2)\) is local, with residue field \(\mathbb F_p\) at \(X=2\). A square root of \(f(2)\) in that field lifts to \(w\in\mathcal R\) with \(w^2=f\), since \(p\) is odd and the derivative of the square map at the root is invertible. This use of Hensel's lemma can also be obtained by first lifting across the nilpotent ideal \((X-2)\) in \(\mathcal R/p\), then lifting successively across each power of \(p\).

Let \(B\in K_p\) be a global root, and choose the sign of \(w\) to agree with \(B\) in the cyclotomic component. The idempotent for the rational component is \(e(X)=p^{-1}\sum_{i=0}^{p-1}\alpha^{-i}X^i\). It takes the values 1 and 0 in the two components. Thus \(B=w+b e\) locally, with \(b=B(\alpha)-w(\alpha)\) either zero or a \(p\)-adic unit. In particular \(pB\in\mathbb Z[\theta]\) globally. Write \(\widetilde b_i\in\mathbb Z\) for its coefficients. With \(m=(p+1)/2\) and \(b'=b\alpha^{-m}\), one obtains for all central \(k\)
\[
 \widetilde b_{m-k}=p w_{m-k}+b'\alpha^k,\qquad
 \widetilde b_{m+k}=p w_{m+k}+b'\alpha^{-k}.             \tag{1}
\]
If \(b=0\) the global power-basis theorem already applies. We include it in the generic argument below.

## How does a finite-difference operator restore integral interpolation?

### Takeaway

The fractional coefficients are a geometric sequence at \(p\). A fixed finite-difference operator removes its contributions modulo \(p^3\). The archimedean determinant then has the same saving in powers of \(p\) as for an integral power-basis square root. [Archimedean inequalities and determinant](fourier-interpolation.md)

### Inferences

Suppose \(v^2\not\equiv1\pmod p\). Take the fixed degrees \(n,A\) and the central range \(K=\lfloor\log p\rfloor\) of the previous proof. Let \(E\) denote forward translation \(k\mapsto k+1\), choose a fixed \(J>2A+3\), and put \(M=(E-2)^J(2E-1)^J\). The operator annihilates both \(2^kP(k)\) and \(2^{-k}P(k)\) for all polynomials \(P\) of degree less than \(J\).

Write \(D_k=\widetilde b_{m-k}-\widetilde b_{m+k}\), \(N_k=\widetilde b_{m-k}+\widetilde b_{m+k}\), \(a_k=w_{m+k}\bmod p\), and \(d_k=(w_{m-k}-w_{m+k})/p\bmod p\). All power-basis congruences proved previously apply to this local root over \(\mathbb Z_p\), so \(La=0\), \(Ld=2\kappa J_0a\), where \(J_0\) is the second three-term operator in the companion proof. Set \(x_k=k^2\). Use the following integer columns:
\[
     D_j^*(k)=p^{-2}M(x_k^j D_k),\quad 0\le j\le A,
 \qquad N_j^*(k)=p^{-1}M(k x_k^j N_k),\quad 0\le j\le A-n .              \tag{2}
\]
Indeed \(\delta=\alpha/2-1\in p\mathbb Z_p\) and, for either sign,
\[
 \alpha^{\pm k}\equiv2^{\pm k}[1\pm k\delta+\tbinom{\pm k}{2}\delta^2]\pmod{p^3}.
\]
All the three geometric contributions, even after multiplication by the powers of \(k\) in (2), are annihilated by \(M\) modulo \(p^3\). The integrality then follows from (1), and the residues in (2) are \(M(x^j d)\) and \(2M(k x^j a)\), respectively.

For rows \(1\le k\le K-2J\), all the shifted terms stay in the central interval. The original archimedean reflection inequality applies to the real coefficients of \(B\), including rational coefficients with a denominator. In the notation of (1)–(2) of the companion note we have
\[
     |D_k/p^2|\ll K\sqrt v/p^2,\qquad
     |kN_k/p-(D_k/p^2)F(k^2)|\ll_s p^{o(1)}/\sqrt v.
\]
The first assertion also uses \(v\ge3\) and \(k\ge1\) to absorb the additive Fourier error. Applying \(M\) increases the bounds by a fixed factor depending on \(s\). Column subtraction and the same determinant calculation therefore give a primitive joint pair \(P,Q\) as before. In view of the residues in (2), the sequence
\[
                u_k=P(k^2)d_k+2k Q(k^2)a_k
\]
obeys \(M u=0\pmod p\) on the interval in question. The order of \(M\) is \(2J\). Its kernel on this interval consists of the sequences \(2^k S(k)+2^{-k}T(k)\) with \(\deg S,\deg T<J\). To verify this in characteristic \(p>2J+3\), each of the two spaces has dimension \(J\) by the Vandermonde determinant at consecutive integers and satisfies the corresponding repeated-root operator. They have trivial intersection since the two annihilating polynomials are coprime. The recurrence determines the entire sequence from its first \(2J\) values. Thus
\[
 P(k^2)d_k+2k Q(k^2)a_k=2^k S(k)+2^{-k}T(k).             \tag{3}
\]

### Why the two extra sequences cannot resolve the recurrence

Write \(\mathcal V\) for the sequences \(2^k S_1(k)+2^{-k}T_1(k)\), allowing rational functions of uniformly bounded degree and a uniformly bounded exceptional set in the growing interval. This collection is stable under shifts and multiplication by bounded-degree rational functions. Its two summands are independent: if there were a relation with both coefficients nonzero, divide the equation at \(k+1\) by the equation at \(k\). One obtains a rational function with value \(4\) identically, yet that rational function is the ratio of a nonzero rational function at consecutive arguments and tends to 1 at infinity. The rational identity follows from the bounded degree and the growing number of evaluations. The same reasoning works with step 2, where the quotient is 16 and \(p>5\).

For \(v^2\not\equiv1\pmod p\) one has \(a\notin\mathcal V\). Indeed it has no two consecutive zeros. Applying \(L\) to a putative representation in \(\mathcal V\) forces \(L\) to annihilate each nonzero summand separately by the independence just proved. Each such summand would give a bounded rational solution to the Riccati equation (6) in the companion note, by taking its ratio at consecutive arguments. That equation has no such solution for these residues, including \(v\equiv0\). [Riccati obstruction](fourier-interpolation.md)

If \(P\) vanished identically modulo \(p\), the primitivity of \(P,Q\) and (3) would imply \(a\in\mathcal V\). Hence \(P\ne0\), and (3) says \(d_k=R(k)a_k+e_k\) for some bounded rational \(R\) and \(e\in\mathcal V\). Substituting into \(Ld=2\kappa J_0a\) gives
\[
             U(k)a_{k+1}+V(k)a_{k-1}\in\mathcal V ,
\]
with precisely the functions \(U,V\) of the companion proof. They cannot both vanish. Suppose \(v\ne0\bmod p\). If \(A_kV-C_kU=0\) identically, the last relation and \(La=0\) give \(a\in\mathcal V\). In the other case solving the two equations gives \(a_{k+1}=H(k)a_k+e'_k\), \(e'\in\mathcal V\). A zero \(H\) would again give \(a\in\mathcal V\). Otherwise substitute this equation and its backwards shift in \(La=0\). The result is
\[
       [A_kH(k)+2vk+C_k/H(k-1)]a_k\in\mathcal V.
\]
If the bracket is nonzero, this puts \(a\) in \(\mathcal V\). If it is zero, the Riccati obstruction applies.

For \(v=0\bmod p\), restrict to the parity of \(k\) on which \(a_{k+1}\ne0\). There \(a_{k-1}=-A_k a_{k+1}/C_k\). If \(U-A_kV/C_k\) vanishes, the earlier pole-run obstruction (7) applies. Otherwise \(a_{k+1}\) equals \(F(k)2^k+G(k)2^{-k}\) on this parity outside bounded exceptions. Its ratio under \(k\mapsto k+2\) equals \(-C_{k+2}/A_{k+2}\), which tends to \(-1\) at infinity. By the step-two independence, each nonzero rational-exponential component has the same ratio. At infinity its ratio is 4 or \(1/4\), both distinct from \(-1\) for \(p>5\). This completes all generic cases.

## What happens for the two singular residues of the quadratic polynomial?

### Takeaway

For \(v\equiv\epsilon\pmod p\), \(\epsilon=\pm1\), the nonintegral branch would require an integer geometric progression of length comparable to \(p\) and polynomially bounded height, whose ratio reduces to \(1/2\pmod p\). These requirements are incompatible.

### Inferences

If \(b=0\), apply the previous binomial argument directly. Otherwise \(b\) is a unit. Put \(W=1+\epsilon X\) and choose a fixed integer \(t>s+2\). The truncated binomial identity for the local power-basis branch \(w\) shows that the reduced representative of \(pW^{2t-1}w\) has coefficients above degree \(2t\) divisible by \(p^{t+2}\). Let \(c_i\) be the integer coefficients of the global power-basis element \(pW^{2t-1}B\) in degree less than \(p\). Since \(W e=W(\alpha)e\), for \(2t<i<p\) we have
\[
            c_i\equiv bW(\alpha)^{2t-1}\alpha^{-i}
                      \pmod{p^{t+2}}.
\]
The common prefactor is a unit. Thus every such \(c_i\) is nonzero and \(c_i c_{i+2}-c_{i+1}^2\equiv0\pmod{p^{t+2}}\) whenever all three indices lie in the range. The archimedean bounds on the global coefficients give \(\lvert c_i\rvert\ll_t p\sqrt v\), so all these integer determinants are zero for sufficiently large \(p\). We obtain a geometric progression of length \(p-2t-1\) with initial and final terms of absolute value \(O_t(p^{1+s/2})\). If its common ratio is \(u/w_0\) in lowest terms, then \(|u|^{p-2t-2}\) divides the absolute final term and \(|w_0|^{p-2t-2}\) divides the absolute initial term. Thus \(u/w_0=\pm1\) for large \(p\). But the quotient reduces to \(\alpha^{-1}=1/2\bmod p\), which is impossible. This completes the global-field-square theorem.

### Gaps

An everywhere locally unramified obstruction can still prevent the square norm in the marked equation from giving a square in \(K_p\). The theorem here starts from a global square root; it removes the additional power-basis requirement. [Class-group obstruction](mixed-diophantine.md)

## Explicit cutoff and consequence for all odd prime divisors on the fundamental mixed branch

If \(p\ge19\), \(v\ge3\) is odd, \(4T_p(v)+5=y^2\), and \(f(\theta)\) is a square in \(K_p\), then
\[
                      p<10^{100000},\qquad v<10^{1600120}.          \tag{4}
\]
The non-Wieferich case is proved with these same constants in the power-basis note. For the Wieferich case suppose \(p\ge10^{100000}\). The upper bound \(v<10^{120}p^{16}\le p^{17}\) applies to any global field square. Fix \(K=10^{50},\ n=9,\ A=45,\ J=96\). All shifted central indices in rows \(1\le k\le K-192\) lie in the ordinary central coefficient range.

For the archimedean estimate write \(u=k\log(2)/p\). The bound on the error in replacing \(pk\coth u\) by its degree-9 polynomial in \(k^2\) is \(5K^{20}p^{-18}\). Also \(|D_k/p^2|\le10K\sqrt v/p^2\), since the Fourier energy argument holds for the global real coefficients \(\widetilde b_i/p\). The product of these bounds is at most \(1/\sqrt v\), since \(50K^{21}v/p^{20}\le50\cdot10^{1050}/p^3<1\). Including the initial Fourier error gives \(3/\sqrt v\) as in the power-basis proof. The sum of absolute coefficients of \(M\) is at most \(9^{96}\). Thus after column subtraction each integer determinant of full size has absolute value at most
\[
 83!\,[10\cdot9^{96}(2K)^{91}]^{83}p^{-92}v^{9/2}
  \le 10^{400000}p^{-31/2}<1 .
\]
Here the determinant itself is integral before subtraction, and each of the 46 and 37 columns after subtraction has respectively the factor \(\sqrt v/p^2\) and \(1/\sqrt v\). To check the decimal allowance use \(83!<10^{160}\), \(9^{96}<10^{96}\) and \(2K<10^{50.31}\). This proves (3) modulo \(p\) at the fixed cutoff. [Taylor remainder and raw Fourier estimates](fourier-interpolation.md)

We give quantitative degree allowances for the identities used above. The degree of a rational function is the maximum of its numerator and denominator degrees after reduction. A shift preserves this degree, and multiplication, division by a nonzero function or addition of two such functions costs at most the sum of their degrees. In (3) the two coefficients in \(e\) have degrees at most 95. Each coefficient in the resulting forcing \(F=-Le\) has degree at most \(3(95+1)\le291\). The other quantities admit the following upper bounds, with \(D=C_kU-A_kV\) and \(Z=A_k H+2vk+C_k/H(k-1)\).

| Expression | Maximum degree |
|---|---:|
| \(P(k^2),R\) | 90 |
| \(U,V\) | 182 |
| \(D\) | 366 |
| \(H=2vkV/D\), up to the sign used for \(D\) | 549 |
| Each coefficient in \(e'\), up to sign \(C_kF/D\) | 658 |
| \(Z\) | 1101 |
| Each coefficient of the forced representation of \(a\), if \(Z\ne0\) | 3000 |

For the last entry, the numerator before division by \(Z\) is a sum of a multiple of \(A_ke'(k)\) and a multiple of \(C_ke'(k-1)/H(k-1)\). Its degree is at most \(659+(1+658+549)=1867\), yielding \(1867+1101<3000\). The cases \(P=0\), \(D=0\), \(H=0\) or the active parity for \(v=0\) need only smaller bounds: division by the combination \(U-A_k V/C_k\) costs at most 366. Applying \(L\) to a member of \(\mathcal V\) of coefficient degree at most 3000 gives coefficient degrees at most \(3(3000+1)=9003\). Separating the two modes at consecutive arguments (or consecutive arguments of the relevant parity) then uses a cleared polynomial of degree at most \(4\cdot9003=36012\). The ratio of a surviving rational-exponential summand in the Riccati argument has degree at most 6000. Thus the conditions at infinity and the pole-run inspection apply for this \(p\).

For an explicit count of omitted evaluation points, the functions used in each branch are drawn from \(P,Q,S,T,R,U,V,D,H,Z,k,A_k,C_k\), the two coefficients in each of \(e,F,e'\), the two coefficients of the possible representation of \(a\), the two coefficients after applying \(L\) (or the step-two recurrence), their ratios and their cross-products for separation. Including every numerator, denominator and cleared identity separately gives fewer than 100 functions of degree below 50000. Exclude zeros and poles of the nonzero functions and all their shifts by at most five places. This removes at most \(100\cdot 2\cdot50000\cdot11<2\cdot10^8\) positions, plus the endpoints. Both a fixed parity and the set where \(a_k\ne0\) contain at least \(\lfloor(K-192)/2\rfloor\) positions; where the active parity is used these sets coincide up to a shift. The remaining evaluations suffice for every listed polynomial identity, with all indices distinct modulo \(p\).

For \(v\equiv\pm1\pmod p\) and \(b\ne0\), take \(t=20\). The high coefficients in the final geometric-tail argument satisfy \(|c_i|<2^{41}p\sqrt v\). Each determinant has absolute value less than \(2^{83}p^2 v\le2^{83}p^{19}<p^{22}\) and is divisible by \(p^{22}\), so it vanishes. Also \(2^{p-42}>2^{41}p\sqrt v\), since \(p-83>10\log_2 p\) for \(p\ge1024\). This gives the contradiction to \(\alpha^{-1}\bmod p\). When \(b=0\) the integral-power-basis bound applies directly. These numerical estimates prove (4).

On the mixed branch with even half-index \(h=1\), a second pair has \(j>10^8\) and \(t=V_j>5^{j-1}>10^{1600120}\). For each prime \(p\) dividing its odd index \(r\), put \(v=T_{r/p}(t)\ge t\). The previously excluded primes are at most 17, so (4) rules out \(f(\theta)\) being a square in \(K_p\) for every prime divisor. Write \(y^2=4T_r(t)+5\) for the same marked coordinate for all these primes. If \(p\nmid y\), the nonsquare gives an everywhere-unramified quadratic extension of \(K_p\) with split real place, and the ordinary class group of \(\mathbb Q(2^{1/p},\zeta_p)\) has 2-rank at least \(p-1\). This covers every non-Wieferich \(p\): the earlier congruence proves that \(p\mid y\) forces \(p^2\mid 2^{p-1}-1\). Hence the only alternative left to this high 2-rank conclusion is a base-2 Wieferich prime that actually divides \(y\). The imprimitive even branch \(h>1\) is a separate effectively finite problem. [All-partner computation](mixed-search.md) · [Class-group and Wieferich deductions](mixed-diophantine.md) · [Even-index finiteness](evenindex.md)
