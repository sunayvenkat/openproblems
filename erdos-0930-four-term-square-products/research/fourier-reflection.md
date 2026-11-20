# Quartic growth from a square in the pure prime-degree field

## What does a global square root imply?

### Takeaway

Let \(p\ge19\) be prime, \(\theta=2^{1/p}>0\), and \(v\ge3\) an odd integer. If \(1+2v\theta+\theta^2\) is the square of an element of \(\mathbb Z[\theta]\), then
\[
                              v>p^4.
\tag{1}
\]
More strongly, if \(a=v_p(v^2-1)\ge1\), then \(v>p^{2a+4}\). These are uniform lower bounds on the base at a prime marked exponent. [Earlier pure-field square criterion](prime-indices.md)

### Cited findings

- The previous ideal-class argument proves that \(4v+2(\theta+\theta^{-1})\) has a square root in \(K=\mathbb Q(\theta)\) whenever \(4T_p(v)+5\) is a square, \(p^2\nmid 2^{p-1}-1\), and \(K\) has odd ordinary class number. Dividing this element by the square \(\theta^{p-1}\) gives \(1+2v\theta+\theta^2\). [Pure-field descent](prime-indices.md)
- For the same non-Wieferich primes, \(\mathcal O_K=\mathbb Z[\theta]\). The index can only be divisible by 2 or \(p\) by the polynomial discriminant. The polynomial \(X^p-2\) is Eisenstein at 2, and the translate \((X+2)^p-2\) is Eisenstein at \(p\). An Eisenstein generator generates the full integer ring locally in this totally ramified extension of \(\mathbb Q_\ell\). The claimed root is integral because its square is integral. [Local rings and Eisenstein generators](https://www.jmilne.org/math/CourseNotes/ANT.pdf)

### Inferences

Write \(B(X)=\sum_{i=0}^{p-1} b_iX^i\) with \(b_i\in\mathbb Z\) and \(B(\theta)^2=1+2v\theta+\theta^2\). The equality holds in \(\mathbb Z[X]/(X^p-2)\). All \(b_i\) except \(b_0,b_1\) are even. Indeed at the dyadic prime normalize the valuation by \(\nu(\theta)=1,\ \nu(2)=p\). The two factors \(B(\theta)\pm(1+\theta)\) have difference of valuation \(p\) and product \(2(v-1)\theta\) of valuation at least \(2p+1\). Hence both have valuation at least \(p\). Distinct power-basis monomials have valuations in distinct classes modulo \(p\), so every coefficient of \(B(X)-(1+X)\) is even.

Put \(L=(\log2)/p\), \(S=\theta+\theta^{-1}\), \(D=\theta-\theta^{-1}\), \(c_i=b_i\theta^i\), and \(i'=1-i\bmod p\) in \(\{0,\ldots,p-1\}\). Reducing \(B^2\) and reading the coefficient of \(X\) gives \(\sum_i c_ic_{i'}=2v\theta\). Parseval's identity for the discrete Fourier transform gives
\[
 \sum_i c_i^2=\frac{\theta}{p}\sum_{j=0}^{p-1}
 \left|2v+S\cos(2\pi j/p)+iD\sin(2\pi j/p)\right|.
\]
Every summand has positive real part. Subtract the sum of the real parts and use \(\sqrt{x^2+y^2}-x\le y^2/(2x)\). Since the mean of \(\sin^2(2\pi j/p)\) equals \(1/2\),
\[
  0<E=\tfrac12\sum_i(c_i-c_{i'})^2
        =\sum_i c_i^2-2v\theta
        \le\frac{\theta D^2}{4(2v-S)} .
\tag{2}
\]
In particular every reflected pair obeys \(\lvert c_i-c_{i'}\rvert\le\sqrt E\), since it occurs twice in the half-sum. If \(i\ne i'\), the equality \(b_i=b_{i'}\ne0\) is impossible. Indeed the resulting difference would have absolute value at least \(\theta-1\), whereas \(\sqrt E/(\theta-1)\le\sqrt\theta(1+\theta^{-1})/(2\sqrt{2v-S})<1\), using \(v\ge3,\ \theta<1.04\) for \(p\ge19\).

### Gaps

The argument uses the integer coefficients \(b_i\). A rational square norm alone gives no such coefficient vector. The last section explains the two separate arithmetic conditions needed to invoke (1).

## Why must two near-central coefficients differ by a multiple of \(2p\)?

### Takeaway

In characteristic \(p\), the reduced square root of \(1+2vX+X^2\) comes from the reciprocal polynomial \((1+2vX+X^2)^{(p+1)/2}\). At least one near-central reflected pair is nonzero and its coefficient difference is a multiple of \(2p\). Equation (2) then forces (1). [Identity for the lifted square](prime-indices.md)

### Cited findings

- Frobenius in characteristic \(p\) gives \(X^p-2=(X-2)^p\) and \(G(X)^p=G(2)\) in the quotient. The proof below gives the resulting coefficient identities directly. [Finite fields and Frobenius](https://www.jmilne.org/math/CourseNotes/FT.pdf)

### Inferences

Set \(f=1+2vX+X^2,\ m=(p+1)/2\) and work in \(\mathbb F_p[X]/(X-2)^p\). The residue \(s=B(2)\) is nonzero. Otherwise \(4v+5=f(2)=0\bmod p\) and \(f'(2)=4+2v=3/2\bmod p\) is nonzero, so a square would have a zero of order one. Frobenius now gives \(sB=f^m\). The coefficients \(C_i\) of the unreduced polynomial \(f^m\) satisfy \(C_i=C_{p+1-i}\). Only degrees \(p,p+1\) fold back to the two lowest coefficients when reducing. Thus
\[
       s b_i\equiv C_i=C_{p+1-i}\equiv s b_{p+1-i}\pmod p
                      \qquad(2\le i\le p-1).
\tag{3}
\]
If \(p\nmid v^2-1\), one has \(C_2\equiv(1-v^2)/2\ne0\). The derivative equality \(f(f^m)'=mf'f^m\) gives
\[
 (k+1)C_{k+1}=2v(m-k)C_k+(p+2-k)C_{k-1}.
\]
The coefficients \(C_{m+1},C_{m+2}\) cannot both vanish modulo \(p\), since the backwards recurrence down to \(k=3\) would imply \(C_2=0\). For some \(d=1\) or 2, both \(b_{m-d},b_{m+d}\) are therefore nonzero, congruent modulo \(p\), and even. By (2) they are unequal, so their difference has absolute value at least \(2p\).

When \(v=\epsilon+p^a w\), \(\epsilon=\pm1,\ p\nmid w,\ a\ge1\), the residue of \(B\) equals one of \(\pm(1+\epsilon X)\) modulo \(p\). In fact \(1+\epsilon X\) is a unit at \(X=2\), and these are the only square roots of its square in the local ring. The unit lifts with the same sign, giving
\[
 B\equiv\pm\left\{1+\epsilon X+
                  p^a w\,\frac{X}{1+\epsilon X}\right\}\pmod{p^{a+1}} .
\tag{4}
\]
To check (4), its right side squares to \(f\bmod p^{a+1}\), and the sum of two same-sign candidates is a unit. The identity
\[
 (1+\epsilon X)^{-1}=\frac{\sum_{i=0}^{p-1}(-\epsilon)^iX^i}{1+2\epsilon}
\]
holds in the quotient by \(X^p-2\). All the \(b_i\) for \(2\le i\le p-1\) have exact valuation \(a\), and a reflected pair has equal residues modulo \(p^{a+1}\), since the two exponents have the same parity. Taking \(d=1\) gives a nonzero difference of size at least \(2p^{a+1}\).

For either case, let \(M=p\) in the first and \(M=p^{a+1}\) in the second. Now \(2M\le |b_{m-d}-b_{m+d}|\). Express the difference in terms of \(c_{m-d}\pm c_{m+d}\), using \(\theta^{2m}=2\theta\). By (2) and Cauchy–Schwarz,
\[
 2M\le \sinh(dL)\sqrt{2v+E/\theta}
       +\frac{\cosh(dL)D}{2\sqrt{2(2v-S)}} .
\tag{5}
\]
For \(p\ge19,\ v\ge3,\ d\le2\), one has \(\sinh(dL)<1.39/p,\ E/\theta<1\), and the last term of (5) is less than \(1/p\). Indeed \(2L<0.074\), \(\sinh x\le x\cosh x,\ \cosh(0.074)<1.003,\ D=2\sinh L<1.39/p,\ S<2.01\). If \(v\le M^2p^2\), then \(\sqrt{2v+1}<\sqrt2 Mp+1\). Thus (5) implies \(2M<1.39\sqrt2\,M+2.39/p\), impossible for \(M\ge p\ge19\). This proves \(v>M^2p^2\), as claimed.

### Gaps

The two upper central residues may have a nonzero difference modulo \(p^2\) in the generic case. Palindromy of \(f^m\bmod p\) by itself gives only one power of \(p\).

## Which cases of the original equation does the bound cover?

### Takeaway

For favorable \(p\), any \(4T_p(v)+5=y^2\) requires \(v>p^4\). Consequently a mixed pair with prime odd index \(p\) and \(v=V_j\) requires \(V_j>p^4\). Subsequent interpolation gives a superpolynomial lower bound, accommodates every power-basis denominator, and excludes the global-square case on the fundamental mixed branch at all heights. [Mixed-index reduction](mixed-diophantine.md) · [All-prime extension and explicit cutoff](fourier-denominators.md)

### Cited findings

- The separate three-root \(S\)-unit argument is unconditional and gives \(\log\log(4v)\ll p^2\log(2p)\). For favorable \(p\) the earlier single-trace norm gives \(\log(4v)\ll p^2\log(2p)\). Both are upper bounds on \(v\). [Earlier bounds](mixed-diophantine.md)

### Inferences

For \(p\mid r\) with \(p\) favorable and \(4T_r(t)+5\) square, apply the theorem to \(v=T_{r/p}(t)\). In particular it applies at the original base when \(r=p\). It also applies without any class-number assumption whenever the integral power-basis square root is known directly.

### Gaps

If the relevant ordinary class group is even, the square root can define a nontrivial unramified quadratic extension. If \(p\) is Wieferich, an algebraic-integer root can have nonintegral power-basis coordinates. Neither case provides the integer divisibility used in (3) without additional information. These estimates give no contradiction for all \(v>p^4\).
