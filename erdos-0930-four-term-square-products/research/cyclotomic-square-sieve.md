# A quadratic reciprocity test for the odd Pell index

Write \(T_r\) for the degree-\(r\) Chebyshev polynomial of the first kind, normalized by \(2T_r((u+u^{-1})/2)=u^r+u^{-r}\). Two four-term blocks with square joint product give positive odd \(t,h,r\), with \(5+4T_r(t)\) and \(5+4T_{2h}(t)\) both squares and \(T_h(t)=V_j\), where \((3+\sqrt8)^j=U_j+V_j\sqrt8\). Applying reciprocity to both squares rules out **every \(j\equiv7,15\bmod44\)**, with all indices and both block starts unrestricted. On the branch \(h=1\), two more tests exclude **198 of the 2,048 odd classes \(j\bmod4096\)**. [Pell reduction](evenindex.md) · [Exact verification](cyclotomic-square-sieve.py)

## The identity

Let \(d\ge3\), \(d\ne4\), and suppose \(M=\Phi_d(-2)\) is coprime to \(d\). Let \(r\) be any positive integer coprime to \(d\), and choose a positive odd \(b\) with \(br\equiv1\bmod d\). Such a representative exists also for even \(r\) when \(d\) is odd. Define the real cyclotomic polynomial \(\Psi_d\) by \(\Phi_d(Z)=Z^{\varphi(d)/2}\Psi_d(Z+Z^{-1})\). For positive odd \(t\), let \(D\) be the odd part of the positive integer \(\Psi_d(2t)\). Then
\[
 \boxed{\displaystyle
 \left(\frac{5+4T_r(t)}{D}\right)=
 \left(\frac{2^{2b}+2^{b+1}t+1}{M}\right).}                     \tag{1}
\]
Both sides are ordinary Jacobi symbols, with value 1 for denominator 1. A square on the left forces the symbol on the right to be 0 or 1. Its numerator is linear in \(t\), and its modulus depends only on \(d\). The inverse exponent \(b\) matters even when \(d\) is a power of two.

**Proof.** Take a primitive \(d\)-th root \(\zeta\). In \(K=\mathbb Q(z)\), \(z=\zeta+\zeta^{-1}\), put
\[
 A=2t-z,\qquad A_0=2s-z,\qquad
 E=(2+\zeta^r)(2+\zeta^{-r})=5+2(\zeta^r+\zeta^{-r}),
\]
where \(s\in\{1,-1\}\) satisfies \(t\equiv s\bmod4\). The norms of \(A\) and \(E\) down to \(\mathbb Q\) are \(\Psi_d(2t)\) and \(M\). For the second norm, take the product over primitive \(d\)-th roots, grouping each root with its inverse. At every real embedding \(E\) is positive. The absolute norm of \(A_0\) equals \(\lvert\Phi_d(s)\rvert\). Its prime factors all divide \(d\), since at primes prime to \(d\) the reductions of primitive roots still have exact order \(d>2\). At an odd prime of \(K\) dividing \(A_0\), the unit \(E\) reduces to \(5+4T_r(s)\), which is 1 or 9. It is a unit there because \((M,d)=1\). It is therefore a local square.

At places above 2 use \(v(2)=1\). When \(d=2^a\), 2 is totally ramified in \(K\) with ramification index \(2^{a-2}\). As \(\Phi_d(s)=2\), the norm calculation gives \(v(A_0)=1/2^{a-2}\le1/2\). For other \(d\), the reduction of \(\zeta\) has order equal to the odd part of \(d\), which exceeds one. Thus its sum with its inverse is nonzero in characteristic two and \(A_0\) is a dyadic unit. In either case \(A/A_0=1+2(t-s)/A_0\) differs from 1 by an element of valuation greater than 2, or equals 1. Hensel's lemma makes it a local square.

For an odd prime \(\ell\mid M\), the order of \(-2\bmod\ell\) is exactly \(d\), since \(X^d-1\) has simple roots in characteristic \(\ell\). Hence \(\ell\equiv1\bmod d\) and \(\ell\) splits completely. Exactly one prime of \(K\) above \(\ell\) divides \(E\). In the full cyclotomic field the two possibilities are \(\zeta^r=-2,-1/2\bmod\ell\), which are interchanged by inversion. They are distinct because \(d>2\). At their common prime of \(K\), \(v_{\mathfrak l}(E)=v_\ell(M)\), and \(b\) is odd, giving
\[
  \frac{A}{A_0}\equiv
  \frac{2^{2b}+2^{b+1}t+1}{(2^b+s)^2}\pmod{\mathfrak l}.            \tag{2}
\]
The denominator is a unit because \((-2)^b\) has order \(d\).

If a numerator on the right of (1) shares \(\ell\) with \(M\), equation (2) puts \(A,E\) in the same prime above \(\ell\). Modulo \(A\) one has \(E\equiv 5+4T_r(t)\). Thus \(\ell\) divides both \(\Psi_d(2t)\) and \(5+4T_r(t)\). Conversely, an odd prime dividing these last two integers gives a prime dividing \(A,E\), and then (2) makes the right symbol zero. This proves (1) in all common-factor cases.

Otherwise use the quadratic Hilbert symbol \((A/A_0,E)_v\). It equals 1 at real and dyadic places by the preceding calculations. At odd places the factor from \(A_0\) is trivial wherever \(A_0\) has nonzero valuation. At odd places dividing \(A\), the unit \(E\) has the residue of \(5+4T_r(t)\). Multiplying the factors from \(A\) there gives the left side of (1), since the valuation of the rational norm sums the ideal valuations with their residue degrees. At places dividing \(E\), the unit \(A/A_0\) has residue (2), so the product there gives the right side. At all remaining odd places both entries are units. Hilbert reciprocity makes the total product 1, proving (1). [Milne, *Class Field Theory*, local and global reciprocity](https://www.jmilne.org/math/CourseNotes/CFT.pdf)

## One prime rules out every half-index in two progressions

Take \(d=7\), giving \(M=\Phi_7(-2)=43\). Modulo 43, \((3+\sqrt8)^{22}=-1\), its forty-fourth power is 1, and \(V_7=V_{15}=14\bmod43\). Consider any \(j\equiv7,15\bmod44\). Write \(2t=u+u^{-1}\) in \(\mathbb F_{43^2}\). The order of \(u\) divides 42 or 44 because Frobenius fixes or inverts \(u\). The equation \(T_h(t)=14\bmod43\) means that \(u^h\) has order 14. Indeed its two possible values are 32 and 39, the roots of \(X^2-28X+1\bmod43\), and both have order 14. Therefore \(u\) has order 14 or 42. The cubic-index exclusion gives \(3\nmid h\), ruling out order 42. The seven-index exclusion gives \(7\nmid r\). [Cubic-index proof](indices.md) · [Seven-index proof](odd-jacobians.md)

The units modulo 14 up to sign are \(1,3,5\). The three possible half-traces \(t\) of a primitive element of order 14 and the corresponding \(h\) give the following table. The last column gives the right-hand numerator in (1) for the **even** index \(2h\), with an odd representative of its inverse modulo 7. Replacing \(h\) by \(-h\) scales the numerator by a nonzero square, so its quadratic character is fixed.

| \(t\bmod43\) | \(h\bmod14\), up to sign | Numerator modulo 43 | Square modulo 43 |
|---:|---:|---:|:---:|
| 12 | 5 | 30 | no |
| 14 | 1 | 24 | yes |
| 39 | 3 | 8 | no |

Only \(t=14\bmod43\) remains. At \(r=1,3,5\bmod14\), up to sign, the residues of \(5+4T_r(14)\) are \(18,10,32\), respectively. Only 10 is a square modulo 43. Thus \(r=\pm3\bmod14\). For the representative \(r=3\), equation (1) has \(b=5\) and numerator \(29\bmod43\), a nonresidue. This contradiction uses both required squares and proves the claimed exclusion for all \(h,r\).

## Exclusions on the balancing sequence

Use \(d=16,32\), with \(M=257,65537\), respectively. The pairs \((U_j,V_j)\) have periods 64 and 4,096 modulo these primes. Direct powering gives \((1,0)\) at the claimed periods and a different pair at their halves, proving exactness since the periods are powers of two. For each odd \(j\bmod4096\), retain an odd \(r\bmod32\) precisely when both symbols on the right of (1) are nonnegative. Signs of \(r\) can be identified, because replacing \(b\) by \(-b\) scales the numerator by the unit square \(2^{-2b}\) modulo the corresponding \(M\). This leaves eight candidate exponent classes up to sign.

| Number of surviving classes for \(r\) | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Number of odd classes for \(j\) | 198 | 536 | 652 | 404 | 158 | 56 | 20 | 16 | 8 |

The modulus 65537 by itself excludes \(637,1411,2685,3459\bmod4096\) for every odd \(r\). Both tests together exclude \(99/1024\) of the odd classes. Since only finitely many pairs can have an imprimitive even half-index \(h>1\), the exclusion holds on every one of the 198 classes for all sufficiently large balancing indices. Of those classes, 82 are 3 modulo 4. Combining the dyadic tests with the unrestricted progressions \(7,15\bmod44\) therefore excludes \(198\cdot10+2\cdot1024-2\cdot82=3864\) of the 20,480 reduced classes modulo \(11\cdot4096\) for all sufficiently large indices. The prime number theorem for arithmetic progressions gives relative density \(483/2560\) among primes for this union. [Exact computation](cyclotomic-square-sieve.py) · [Imprimitive finiteness](evenindex.md)

The obstruction can detect a failure invisible in the direct square tests at the same primes. For \(j=107,\ r=41\), the residues of \(5+4T_r(V_j)\) are 198 modulo 257 and 57246 modulo 65537, both nonzero squares. The right-hand numerators of (1) are 216 and 58024 modulo those primes, respectively, both nonsquares. At the known pair \(j=5,\ t=1189,\ r=1\), both tests retain the exponent and \(5+4t=69^2\). The verifier compares both entire sides of (1) on 23,720 instances, including 448 with a common prime factor and 11,357 with symbol \(-1\).

The earlier direct sieves use the square \(5+4T_r(t)\) after reduction at fixed rational primes. Equation (1) instead evaluates its symbol modulo a factor of \(\Psi_d(2t)\), whose primes vary with \(t\). The use of Jacobi symbols for squares in recurrence sequences goes back at least to Cohn. The comparison with Cohn and with the original four-term paper gives no priority certification for (1). [Cohn, *Lucas and Fibonacci numbers and some Diophantine equations*](https://www.cambridge.org/core/services/aop-cambridge-core/content/view/8C3F6FD78B5D3C2B2AB2AAE3BC766055/S2040618500035115a.pdf/lucas-and-fibonacci-numbers-and-some-diophantine-equations.pdf) · [Bauer and Bennett, §4](https://www.math.ubc.ca/~bennett/Erdos-Graham.pdf#page=4)

Every finite collection of these tests admits arbitrarily large prime balancing indices on \(h=1\). Take \(L\) to be a common period of the powers of \(3+\sqrt8\) modulo the chosen moduli. This element is a unit in each finite ring because its norm is 1. Then \(j\equiv1\bmod L\) gives \(V_j\equiv1\) at every modulus. The right numerator of (1) becomes \((2^b+1)^2\) there for every permitted \(r\), and the direct square test becomes \(5+4T_r(1)=9\). Dirichlet's theorem supplies primes in the progression. Thus no finite choice of these moduli can establish uniqueness by itself.

Using many pairwise coprime \(\Phi_d(-2)\) gives an upper bound \(X\exp[-\exp(c\sqrt{\log\log X/\log\log\log X})]\) for the number of integer bases \(t\le X\) permitting any odd exponent at all, for sufficiently large \(X\) and some absolute \(c>0\). This counts ordinary bases. Its right side still exceeds the size of the balancing sequence up to \(X\). [Proof of the counting bound](cyclotomic-base-count.md)
