# An unconditional certificate for the class number of \(\mathbb Q(\sqrt[19]{2})\)

**Theorem.** The ordinary ideal class number of \(K=\mathbb Q(\theta)\), \(\theta^{19}=2\), is one. Consequently no positive four-term block can occur at a Pell index divisible by 19.

## Principal ideals of small norm

For each of the 11,491 primes \(q\le130000\) with \(q\not\equiv1\bmod19\), the certificate gives nineteen integers \(b_i\) for which
\[
                  |N_{K/\mathbb Q}(\textstyle\sum_{i=0}^{18}b_i\theta^i)|=q .
\]
Thus \(K\) has a principal prime ideal of norm \(q\) for each listed \(q\). The independent checker generates the primes by the sieve of Eratosthenes, then takes the exact integer determinant of multiplication by each proposed generator in the power basis. For row \(i\) and column \(j\), its entry is \(b_{i-j\bmod19}\), multiplied by 2 when \(i<j\). A generator of prime absolute norm generates a prime ideal, even without any information about the rest of the class group. PARI/GP was used to find these witnesses. The checker uses only Python's standard library. [Compressed integer witnesses](class19-witnesses.jsonl.gz) · [Independent norm and prime-sum checker](prime-class-check.py) · [Witness generation](prime-class-witnesses.gp)

## The explicit formula

Write \(h=h(K)\) and \(H\) for the ordinary Hilbert class field. Its degree is \(19h\), and its real places number \(h\). It has the same root discriminant as \(K\), at most \(19\cdot2^{18/19}\) by the polynomial discriminant. Every listed prime ideal splits into \(h\) ideals of the same norm in \(H\). Put \(\eta=1/19,\ c=10\), and \(F(x)=e^{-x^2/c^2}/\cosh(x/2)\). Poitou's explicit formula, with this test function, gives
\[
  0\ \ge\ A-\frac{2c\sqrt\pi}{19h}+
  \frac4{19}\sum_{q}\sum_{m=1}^{12}
        \frac{\log q}{q^m+1}e^{-(m\log q/c)^2},
\]
where the outer sum is over the listed primes and
\[
 A=\eta\pi/2+\gamma+\log(8\pi)-\log\operatorname{rd}(H)
  -\frac12\int_0^\infty (1-F(x))
          \bigl(\operatorname{csch}(x/2)+\eta\operatorname{sech}(x/2)\bigr)\,dx .
\]
Here the zero sum has nonnegative real part unconditionally for Miller's test function. Every omitted prime-ideal term is nonnegative. The pole term uses \(\int_0^\infty F(x)\cosh(x/2)\,dx=c\sqrt\pi/2\). The real-place coefficient \(\eta\) comes from the general explicit formula for mixed signature. [Miller, §§4–5, especially the formula for arbitrary signature on p. 384](https://www.impan.pl/shop/publication/transaction/download/product/83125#page=4)

For an upper bound on the integral put \(u=x/2\). The part with \(e^{-x^2/c^2}\) replaced by 1 is
\(\log 2+\eta(\pi/2-1)\), by integrating \(\operatorname{csch}u-2\operatorname{csch}(2u)\) and \(\operatorname{sech}u-\operatorname{sech}^2u\). The remaining part is bounded above by
\[
 \frac4{c^2}\int_0^\infty u^2
   \bigl(2\operatorname{csch}(2u)+\eta\operatorname{sech}^2u\bigr)\,du
       =\frac{7\zeta(3)/2+\eta\pi^2/3}{c^2},
\]
by \(1-e^{-z}\le z\). Expanding the hyperbolic functions in exponentials evaluates the integrals. Consequently
\[
 A\ \ge\ \gamma+\log(4\pi)+\eta-\log(19\cdot2^{18/19})
       -\bigl(7\zeta(3)/2+\eta\pi^2/3\bigr)/100>-0.485 .
\]
For the decimal comparison it suffices to use \(\gamma>0.57721\), \(3.14159<\pi<3.14160\), and \(\zeta(3)<1.21\). The independent calculation rounds the finite prime sum down and gives **\(1.435229061709114174723242435566142\)** as a lower bound. If \(h\ge2\), the pole term is at most \(10\sqrt\pi/19<0.934\), and the right side of the explicit inequality would exceed \(-0.485-0.934+1.435>0\). This contradiction gives \(h=1\).

## Consequence for the four-term problem

The field entry used in the previous proof reported class number one under GRH. The explicit formula and the verified generators now give this input unconditionally. The prime 19 is non-Wieferich. The original descent therefore makes \(4v+2(\theta+\theta^{-1})\) a square in \(K\) whenever \(4T_{19}(v)+5\) is an integer square for \(v\ge2\). The existing signed-trace enclosure bounds \(v<10^7\), and the finite square check leaves only \(v=1\) among positive bases tested. Hence no \(v\ge2\) exists. Since \(T_{ab}=T_a\circ T_b\), this excludes every marked index divisible by 19 at every integer base. [Signed traces and exact square checks](odd-index-traces.py) · [Descent and error bound](prime-indices.md) · [Database's earlier GRH designation](pure-field-classes.json)
