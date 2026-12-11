# A genus-two bound for denominator square classes on cubic twists

Let \(d>0\) be cube-free, \(d\ne2\), let \(K_d=\mathbb Q(\sqrt[3]{d/2})\), and put \(H_d=|\mathrm{Cl}(K_d)[2]|\). Write every affine rational point on \(F_d:x^3+y^3=d\) as \(P=(a/w,b/w)\) with \(w>0\) and primitive integral projective coordinates. Cube-freeness implies \(\gcd(a,b)=1\). Let \(h_+(d)\) count the primes \(p\equiv1\pmod3\) dividing \(d\). For a finite set \(S\) of primes congruent to one modulo three, let \(\mathcal P(d,S)\) consist of the points for which \(v_p(w)\) is even at every such prime outside \(S\). All valuations at primes congruent to two modulo three and at three are unrestricted.

**Proposition.** There are absolute constants \(C_0,C_1,C_2>0\) such that

\[
 |\mathcal P(d,S)|\le C_0 2^{h_+(d)}H_d^{C_1}
 \prod_{p\in S,\ p\nmid d}\left(1+C_2^{k_d(p)-1}\right),                 \tag{1}
\]

where \(k_d(p)\) is the number of prime ideals above \(p\) in \(K_d\). In particular, for each fixed twist the bound is \(O_d(C^{|S|})\) for an absolute \(C\). It applies to the union across all denominators. In particular arbitrarily large split primes may occur to any even exponent. No positivity condition is needed for (1).

## A square class of the sum gives one curve

The sum \(s=x+y=(a+b)/w\) is positive since \(d>0\) and \(x^2-xy+y^2>0\). Let \(\delta>0\) be its square-free part in \(\mathbb Q^\times/\mathbb Q^{\times2}\). There is a unique \(U\in\mathbb Q_{>0}\) with \(s=\delta U^2\). With \(V=U(x-y)\), the identity \(4d=s^3+3s(x-y)^2\) gives

\[
 C_{d,\delta}:\quad 3V^2=4d/\delta-\delta^2 U^6.                     \tag{2}
\]

Conversely, \(U>0\) and \(V\) recover the ordered point as \(x=(\delta U^2+V/U)/2\), \(y=(\delta U^2-V/U)/2\). The smooth projective completion of (2) has genus two, since its sextic has six simple roots. All these curves are geometrically isomorphic to \(Y^2=1-X^6\).

Write \(s_0=a+b\) and \(q_0=a^2-ab+b^2\), so \(s_0q_0=dw^3\). A common prime of \(s_0,q_0\) divides three, by \(q_0=s_0^2-3ab\) and the coprimality of \(a,b\). If \(p\equiv2\pmod3\), the form \(a^2-ab+b^2\) does not vanish modulo \(p\) on a primitive pair. Consequently \(v_p(s)\equiv v_p(d)\pmod2\). If \(p\equiv1\pmod3\), \(p\nmid d\), and \(v_p(w)\) is even, both \(v_p(s_0)\) and \(v_p(w)\) are even. Thus at split primes only those dividing \(d\) or belonging to \(S\) can occur in \(\delta\). At three we can allow either parity. Indeed \(v_3(q_0)=1\) when \(3\mid s_0\) and is zero otherwise. This gives at most \(2^{1+h_+(d)}\) choices away from \(S\setminus\{p:p\mid d\}\), including the forced inert factors.

## Two elliptic quotients with the same cubic field

The two maps to the displayed Weierstrass curves are

\[
\begin{array}{ll}
 E^+_{d,\delta}:Y^2=X^3+108d\delta^3,&
       (X,Y)=(-3\delta^2U^2,\,9\delta^2V),\\[2mm]
 E_d:Y^2=X^3-432d^2,&
       (X,Y)=(12d/(\delta U^2),\,36dV/(\delta U^3)).
\end{array}                                                           \tag{3}
\]

Substitution proves both identities. They extend across the missing points on the smooth projective curve. Their invariant differentials pull back to nonzero constant multiples of \(U\,dU/V\) and \(dU/V\), respectively, a basis of the regular differentials. Hence the Jacobian of (2) is isogenous over \(\mathbb Q\) to their product. The second elliptic curve is the usual Weierstrass model of \(F_d\).

Both cubic polynomials defining the two elliptic curves' rational 2-descent have the same cubic root field \(K_d\). For \(E^+\) one may take \(-3\delta\sqrt[3]{4d}\) as the root, and for \(E_d\) one takes \(3\sqrt[3]{16d^2}\). The first generates \(\mathbb Q(\sqrt[3]{d/2})\) and the second generates the same field by squaring the cubic generator. The hypothesis \(d\ne2\) ensures irreducibility.

For \(Y^2=X^3+c\) with irreducible cubic and a root \(\theta\), the standard 2-descent map sends an affine rational point to the square class of \(X-\theta\) in the cubic field. Its kernel is twice the rational point group, and the norm of its image is a square. At \(p\nmid6d\delta\), the valuation at every prime above \(p\) is even. If \(X\) has a denominator at \(p\), its valuation is negative and even by the Weierstrass equation. Otherwise, any prime dividing \(X-\theta\) must be the sole degree-one prime specified by the simple root \(X\bmod p\), since the discriminant of the generator is a unit there. Its valuation is even by the norm. At \(p\mid d\), \(p>3\), the pure cubic field has a unique place above \(p\), totally ramified, with residue degree one. Square norm forces even valuation there regardless of \(\delta\). [Classical 2-descent and cubic class groups, Theorem 5.2 and surrounding discussion](https://www.math.kobe-u.ac.jp/HOME/tani/bstttz.pdf)

At a prime \(p\mid\delta\), \(p\nmid6d\), the parity vector of valuations has at most \(2^{k_d(p)-1}\) possibilities. Indeed the sum of its entries weighted by residue degree must be even, and at least one residue degree is odd since their sum is three. Such primes lie in \(S\). At the primes above \(2,3\) the number of parity vectors is at most \(2^6\). For all specified parities the size of a nonempty fiber of this map on field square classes equals the number of classes with all valuations even. Its cardinality is \(H_d\cdot|\mathcal O_{K_d}^\times/\mathcal O_{K_d}^{\times2}|=4H_d\), by the ideal-to-class map and the signature \((1,1)\). It follows for the two rational ranks that

\[
 2^{r_d}\ll H_d,\qquad
 2^{r^+_{d,\delta}}\ll H_d
    \prod_{p\mid\delta,\ p\nmid6d}2^{k_d(p)-1}.                    \tag{4}
\]

Uniform Mordell–Lang bounds the number of rational points of (2) by \(c^{1+r_d+r^+_{d,\delta}}\) with absolute \(c>1\), since the genus and ground field are fixed. Apply (4), then sum over the available subsets of \(S\setminus\{p:p\mid d\}\). This proves (1). [Dimitrov, Gao and Habegger, Theorem 1.1](https://annals.math.princeton.edu/2021/194-1/p04)

## Consequences and an exact example

For an integer \(n=dm^3\) and a representation \(A^3+B^3=n\), the square class is \(\delta=[m(A+B)]\). If \(A\ne B\), (3) gives an infinite-order rational point of \(E^+_{d,\delta}\). Its \(X\)-coordinate is negative and its \(Y\)-coordinate is nonzero. For a positive Mordell coefficient \(c\), the only rational torsion with negative \(X\) on \(Y^2=X^3+c\) is the point with \(Y=0\), when present. This follows from the rational torsion classification for Mordell curves. It also follows without that classification: choose good primes \(p\equiv2\pmod3\). Then the curve has \(p+1\) points modulo \(p\), by bijectivity of cubing. Choosing primes in progressions by Dirichlet and injecting torsion away from \(p\) forces its order to divide six (take \(p\equiv5\pmod{18}\) to exclude 9 and \(p\equiv5\pmod{12}\) to exclude 4, and avoid \(p\equiv-1\) modulo each prime \(>3\)). For points of order three the 3-division polynomial \(3X(X^3+4c)\) gives only \(X=0\) over the reals since \(Y^2=-3c\) in the alternative. Rational order six requires rational points of orders two and three, hence \(c\) is a sixth power, and scaling reduces to \(Y^2=X^3+1\), whose six torsion points are \(O,(-1,0),(0,\pm1),(2,\pm3)\). Thus the only sum divisors \(A+B\) that can contribute, apart from an equal pair, have positive rank on their indicated auxiliary quadratic twist.

For \(d=397\) take \(a=37,b=360,w=49\). Then \(a^3+b^3=46{,}706{,}653=397\cdot7^6\), \(a+b=397\), and \(a^2-ab+b^2=117{,}649=7^6\). The denominator has a split prime squared, and the point is counted with \(S=\varnothing\). The square class is \(\delta=397\), with \(U=1/7,V=-323/343\). Equation (2) reduces to \(3\cdot323^2=4\cdot7^6-397^2=312{,}987\).

Qualitative finiteness for a fixed square class \(w=t z^2\) already follows from the generalized Fermat theorem applied to \(a^3+b^3=dt^3z^6\). Everest, Reynolds and Stevens proved analogous finiteness for perfect-power Weierstrass denominators. The quantitative estimate (1) allows arbitrary parity at every inert prime and depends on the number of exceptional split primes independently of their sizes. In #829 itself there can be many split primes of unrestricted odd valuation, and \(H_d\) also varies with \(d\). Bounding representations only on integer fourth powers would already give all of #829 since scaling both cube bases by \(n\) injects the fiber at \(n\) into that at \(n^4\). [Darmon and Granville](https://www.math.mcgill.ca/darmon/pub/Articles/Research/12.Granville/pub12.pdf) · [Everest, Reynolds and Stevens](https://doi.org/10.1112/blms/bdm061) · [Bhakta on square and higher-power denominators](https://arxiv.org/html/2606.00466v2#S2.SS2)
