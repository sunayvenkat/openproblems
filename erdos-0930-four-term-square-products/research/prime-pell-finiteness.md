# Finiteness for a square root in the pure-field power basis

Let \(\beta=3+\sqrt8\), \(\beta^j=U_j+\sqrt8 V_j\), and let \(T_p\) be the Chebyshev polynomial of the first kind. The following result concerns a possible odd partner of the four-term block starting at \((U_j-3)/2\).

**Theorem.** There are only finitely many pairs consisting of a positive odd \(j\) and a prime \(p\ge19\) for which \(t=V_j\ge3\), \(4T_p(t)+5\) is an integer square, and
\[
                1+2t\theta+\theta^2\text{ is a square in }\mathbb Z[\theta],
                \qquad \theta=2^{1/p}.
\]
In particular, the class of mixed pairs whose odd index has any prime factor \(p\) with \(p^2\nmid 2^{p-1}-1\) and \(h(\mathbb Q(2^{1/p}))\) odd is finite. The proof gives no numerical bound for its exceptional pairs.

## Two rational approximations from the same square root

We first allow any odd integer \(v\ge3\) in place of \(t\). Under the power-basis square hypothesis, the following estimate holds with an absolute implied constant:
\[
                                v\gg p^{9/2}.                         \tag{1}
\]
Write \(B(\theta)^2=1+2v\theta+\theta^2\) with \(B(X)=\sum_{i=0}^{p-1}b_iX^i\) in \(\mathbb Z[X]\), and \(h=(p+1)/2\). The Fourier and congruence identities give \(v>p^4\) and, uniformly for \(1\le k\le4\),
\[
 |b_{h-k}-e^{2kL/p}b_{h+k}|\ll(p\sqrt v)^{-1},
 \qquad |b_i|\ll\sqrt v,\qquad L=\log 2.
 \tag{2}
\]
Indeed, divide the reflected coefficient difference in equation (2) of the accompanying proof by \(\theta^{h-k}\). The individual coefficient bound follows from the same Parseval identity. For \(p\mid v^2-1\) that proof already gives \(v>p^6\). Assume henceforth \(p\nmid v^2-1\). [Fourier reflection, congruences and the quartic estimate](fourier-reflection.md)

There are distinct choices \(k\in\{1,2\}\) and \(\ell\in\{3,4\}\) for which both reflected pairs have nonzero coefficients modulo \(p\). In fact the reciprocal coefficients \(C_i=[X^i](1+2vX+X^2)^h\) satisfy
\[
 (i+1)C_{i+1}=2v(h-i)C_i+(p+2-i)C_{i-1},\qquad
 C_2=(1-v^2)/2\bmod p.
\]
Two consecutive zeros in either indicated range would propagate back to \(C_2=0\), as \(p+2-i\) is a unit for \(3\le i\le h+3\). For each chosen \(k\) put \(d_k=(b_{h-k}-b_{h+k})/p\). It is an integer by the reciprocity modulo \(p\), and is nonzero because equal nonzero integer coefficients would violate the strict reflected-pair bound. Equation (2) gives
\[
                        1\le |d_k|\ll \sqrt v/p^2.                   \tag{3}
\]

Write \(A_k=(b_{h-k}+b_{h+k})/2\). Solving (2) for this arithmetic mean gives
\[
 \frac{kA_k}{d_k}
 =\frac{kp}{2}\coth(kL/p)+O\bigl((|d_k|\sqrt v)^{-1}\bigr)
 =\frac{p^2}{2L}+\frac{k^2L}{6}
   +O\bigl(p^{-2}+(|d_k|\sqrt v)^{-1}\bigr).
 \tag{4}
\]
All constants are uniform since \(1\le k\le4\). To obtain the first error term, divide (2) by \(e^{2kL/p}-1\), which is bounded below by \(2kL/p\). The second equality uses \(\coth x=x^{-1}+x/3+O(x^3)\). Since \(v>p^4\), both errors in the last expression are \(O(p^{-2})\). Subtract (4) for \(k,\ell\). The leading term cancels. We obtain
\[
 \left|L-\frac{6}{k^2-\ell^2}
              \left(\frac{kA_k}{d_k}-\frac{\ell A_\ell}{d_\ell}\right)\right|
          \ll p^{-2}.
\]
The rational approximation has reduced denominator \(q\le 2|k^2-\ell^2|\,|d_kd_\ell|\ll v/p^4\). Marcovecchio proves \(\mu(\log 2)<3.57455391\). In particular \(|\log 2-a/q|\gg q^{-4}\) for all rationals, the finitely many small denominators being absorbed in the constant. Hence \(q\gg p^{1/2}\), proving (1). The argument also gives \(v\gg_\mu p^{4+2/\mu}\) for any \(\mu>3.57455391\). [Marcovecchio, Theorem 1.1](https://doi.org/10.4064/aa139-2-5)

## A fixed-dimensional application of the Subspace Theorem

Set \(t=V_j\), \(w=(1+\sqrt2)^j\), \(F=\mathbb Q(\sqrt2)\), and \(a=2^{-1/4}\). We have \(w^2=\beta^j\) and
\[
          t=(w^2-w^{-2})/(4\sqrt2),\qquad
          2\sqrt t=a w(1+O(w^{-4})).
\]
Multiplying \(B(\theta)\) by \(\theta^{(p-1)/2}\) gives a square root of \(4t+2(\theta+\theta^{-1})\). The integral trace estimate supplies integers \(m,c>0\), \(1\le c\le p\), with \(|m^2-4c^2t|\le 5cp+34p^2/(4t)\). This follows by taking the field trace of the root and using the signs of the \(p\) conjugate square roots in their expansion about \(2\sqrt t\). A simultaneous change of signs and absolute values is harmless in the squared estimate. By (1), \(p\ll t^{2/9}\). Dividing by \(m+2c\sqrt t\), and then using \(c\le p\), yields
\[
                      |m-acw|\ll p/w.                                \tag{5}
\]
[Integral trace and signs](mixed-diophantine.md)

Use two sets of exponents
\[
 I=\{-4,-2,0,2,4\},\qquad J=\{-5,-3,-1,1,3,5\}.
\]
Form an eleven-dimensional integer vector as follows. Take \(m\), both coefficients in the basis \(1,\sqrt2\) of \(m w^i\) for \(i=2,4\), and both coefficients of \(c w^s\) for \(s=1,3,5\). On this vector the eleven quantities \(m w^i\) for \(i\in I\) and \(c w^s\) for \(s\in J\) are evaluations of independent algebraic linear forms. Indeed, \(j\) is odd, so \(\bar w=-w^{-1}\), and the two forms on each coefficient pair recover its positive and negative powers. Replace the five forms \(m w^i\) by \(m w^i-a c w^{i+1}\), leaving the other six fixed. This triangular change preserves independence.

Since each exponent set sums to zero, the product of the absolute values of these eleven forms is
\[
             |m-acw|^5 c^6\ll p^{11}w^{-5}\ll t^{-1/18}.
\]
The maximum norm \(H\) of the integer vector grows with \(t\) and is \(\ll p w^5\ll t^3\). Consequently the product is below \(H^{-1/70}\) for sufficiently large \(t\). Schmidt's Subspace Theorem places the vectors in finitely many proper rational linear subspaces. [Schmidt, *Norm form equations*](https://doi.org/10.2307/1970824) · [Evertse, Theorem 10.1.2](https://pub.math.leidenuniv.nl/~evertsejh/Subspace.pdf#page=3)

No fixed proper rational subspace can contain a sequence with \(t\to\infty\). Its rational linear relation gives \(mP(w)+cQ(w)=0\) for fixed Laurent polynomials over \(F\) supported on \(I,J\), respectively. They are not both zero, by the invertible coefficient change. If either vanishes identically, the other cannot vanish at infinitely many distinct \(w\). Otherwise \(m/(cw)=-Q(w)/(wP(w))\). As \(w\to\infty\), (5) implies this ratio tends to \(a\). A rational function over \(F\) with a finite nonzero limit at infinity has that limit in \(F\). Yet \(a=2^{-1/4}\notin F\), since \(X^4-2\) is Eisenstein at 2. This contradiction bounds \(t\) qualitatively. Equation (1) bounds \(p\) at each remaining \(t\), proving finiteness.

## Scope and priority

For a mixed pair the even half-index exceeds one in only finitely many cases. In the remaining cases \(t=V_j\) and \(j\) is odd. The previous composite-index argument excludes the stated odd-class-number, non-Wieferich prime divisors from composite odd indices at all sufficiently large bases. For a prime odd index those two conditions give a square in the full power basis, by the descent and monogenicity arguments. This proves the corollary. The contrapositive applies to *every* prime divisor of the odd index outside one finite exceptional set. [Even-index finiteness](evenindex.md) · [Composite indices](mixed-diophantine.md) · [Power-basis condition](fourier-reflection.md)

The irrationality measure and the Subspace Theorem are published results. The Laurent-polynomial contradiction uses the fixed Pell parameter of the four-term construction. Neither the argument by itself nor the prior integer searches identify the finite exceptional set. A nonsquare in the pure field remains possible for an unbounded set of primes. [Luca and Walsh, original four-term conjecture](https://hrcak.srce.hr/file/27924)
