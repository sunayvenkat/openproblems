# Global gap bounds and the form of a possible infinite family in Erdős 931

Fix \(k\ge l\ge3\). Write \(F_k(x)=\prod_{i=1}^k(x+i)\). We study \(x\ge0,\ y\ge x+k\) with \(\operatorname{rad}F_k(x)=\operatorname{rad}F_l(y)=R\), and put \(d=y-x\). The finiteness of all such pairs remains open.

## Consecutive differences contain every common prime

Every \(p\mid R\) divides some \(x+i\) and some \(y+j\). Hence it divides \(d+j-i\). All of these differences are positive because \(d\ge k\). Consequently
\[
 R\mid \prod_{h=1-k}^{l-1}(d+h).
\]
For the particular later terms \(y+j,y+j+1\), only the \(k+1\) differences \(d+j-k,\ldots,d+j\) are needed. For the early terms \(x+i,x+i+1\), only \(d-i,\ldots,d-i+l\) are needed.

For each \(A>0\), only finitely many admissible pairs have \(d\le(\log y)^A\). Indeed, Stewart and Yu's second theorem applied to \(1+(y+1)=y+2\) gives \(\log(y+2)\ll_\eta\operatorname{rad}((y+1)(y+2))^\eta\), for every \(\eta>0\). Their factor \(p'\) equals one because one summand is one. The radical is at most \((d+1)^{k+1}\). Choosing \(\eta<1/(A(k+1))\) proves the assertion. [Stewart and Yu, *On the abc conjecture, II*, Theorem 2](https://uwaterloo.ca/pure-mathematics/sites/default/files/uploads/documents/s0012-7094-01-10815-6.pdf)

**Uniform version for rational slopes.** For any fixed \(B>0\), only finitely many admissible pairs allow positive coprime integers \(p,q\) satisfying
\[
  \max(p,q,|qy-px|)\le \bigl(\log(y+l)\bigr)^B.
\]
Put \(L=\log(y+l)\), \(z=qy-px\). A sequence of distinct pairs has \(L\to\infty\). Stewart and Yu applied to the later consecutive pair gives \(L\ll_\eta (x+k)^{k\eta}\); hence \(x\) eventually exceeds every fixed power of \(L\). The assumed inequality forces \(p\ge q\), since otherwise \(qy-px\ge x\), and it also gives \(\log x\sim\log y\). If a prime divides \(x+i\) and \(y+j\), it divides
\[
 D_{ij}=q(y+j)-p(x+i)=z+qj-pi.
\]
The product of the nonzero \(|D_{ij}|\) is \(L^{O_{k,l,B}(1)}\). Call a row or column unmatched when it contains no zero \(D_{ij}\). All prime divisors of its block entry divide this product. If two columns are unmatched, divide the two entries by their gcd and apply Stewart and Yu to their fixed nonzero difference divided by the same gcd. The least greatest prime factor among the three terms is at most \(l\), and their common radical product bound is still a fixed power of \(L\). This gives \(\log y\ll_\eta L^{O_{k,l,B}(1)\eta}\), a contradiction for small \(\eta\). Two unmatched rows give the same contradiction using \(\log x\sim\log y\).

It remains that at most one row and one column are unmatched. If \(p=q=1\), disjointness makes every \(D_{ij}\) nonzero. Otherwise \(p\ge2\). The matched column indices belong to one residue class modulo \(p\), so there are at most \(1+\lfloor(l-1)/p\rfloor\). To cover at least \(l-1\) columns and \(k-1\) rows requires \(k=l=3\), \(p=2,q=1\). A zero now forces the integer \(z=2i-j\) into a fixed finite set. The single unmatched row and column provide \(2(x+i_0)\) and \(y+j_0\) with a fixed nonzero difference after passing to one choice of \(z,i_0,j_0\). Both have prime divisors in a fixed finite set since the nonzero \(D_{ij}\) are bounded. The \(S\)-unit equation gives only finitely many such pairs. This proves the uniform assertion.

Assuming the classical \(abc\) conjecture, for every \(\epsilon>0\),
\[
 d\gg_{k,l,\epsilon}
 \max\!\left(x^{(k-1)/(k+l-1)-\epsilon},
             y^{(l-1)/(k+l-1)-\epsilon}\right).
\]
Shorey and Tijdeman's Theorem 8.1(b) gives \(R\gg x^{k-1-\eta}\) and \(R\gg y^{l-1-\eta}\); the displayed divisibility gives \(R\ll(d+1)^{k+l-1}\). The fixed \(x=0\) boundary has only finitely many partners. [Shorey and Tijdeman, *Arithmetic properties of blocks of consecutive integers*, Theorem 8.1(b)](https://arxiv.org/pdf/1612.05438)

In fact, for any fixed integer polynomial \(H(X,Y)\), set
\[
 \Delta_H=\{H(-i,-j):1\le i\le k,\ 1\le j\le l\},\qquad s=|\Delta_H|.
\]
Then \(R\mid\prod_{\delta\in\Delta_H}(H(x,y)-\delta)\). Outside the finitely many *level curves* \(H=\delta\), the same arguments show that \(|H(x,y)|>(\log y)^A\) for all sufficiently large admissible \(y\), and that under \(abc\) it is \(\gg\max(x^{(k-1)/s-\epsilon},y^{(l-1)/s-\epsilon})\). For \(H(X,Y)=U(X)-V(Y)\) with \(U,V\) nonconstant, only finitely many admissible pairs lie on those levels by the [separated-equation theorem](../../reports/Erdos%20931%20-%20fixed%20multiplicities.md).

## Counting by gap, with no height cutoff

For every \(\epsilon>0\), a prescribed gap \(d\) contributes \(O_{k,l,\epsilon}(d^\epsilon)\) pairs even when \(x,y\) are unbounded. In fact the total over \(k\le d\le D\) is \(O_{k,l}(D(1+\log D)^{C_l})\) for a constant \(C_l\).

Use the first two early terms. Let \(s_d\) count the distinct prime factors of \(M_d=\prod_{h=-1}^{l-1}(d+h)\). The pair \((-(x+1),x+2)\) is a solution to \(u+v=1\) in a multiplicative group of rank \(2s_d\). The Beukers–Schlickewei bound gives at most \(2^{8(2s_d+1)}\) possibilities. Since \(M_d\ll_l d^{l+1}\), the estimate \(s_d!\le M_d\) gives \(s_d=O_l(\log d/\log\log d)\) and proves the pointwise claim. [Beukers and Schlickewei, Theorem 1.1](https://webspace.science.uu.nl/~beuke106/s-units.pdf)

For the sum set \(z=2^{16}\), \(s=l+1\). Bound \(z^{\omega(M_d)}\) by \(\prod_{h=-1}^{l-1}z^{\omega(d+h)}\). Hölder's inequality with all exponents equal to \(s\) reduces the mean to the mean of \((z^s)^{\omega(n)}\). For the integer \(q=z^s\), this is at most the \(q\)-fold divisor function, whose sum up to \(X\) is at most \(X(1+\log X)^{q-1}\) by summing its defining factorizations. This proves the logarithmic version.

More generally, on any level \(H(x,y)=b\) with \(b\notin\Delta_H\), the same unit-equation argument bounds the number of admissible pairs by \(O_{H,k,l,\epsilon}((1+|b|)^\epsilon)\), with no height cutoff. Use all prime divisors of \(\prod_{\delta\in\Delta_H}(b-\delta)\) and the two consecutive early terms. For each candidate \(x\) from that unit equation, the two consecutive late terms give at most the same unit-equation bound for \(y\). Multiplying the bounds doubles the absolute constant in the exponent of the number of primes, which preserves the stated estimate. Summing over \(|b|\le D\), \(b\notin\Delta_H\), gives \(O_{H,k,l}(D(1+\log D)^{C_H})\) by the same shifted Hölder argument. Thus the finite list of exceptional translates of any prescribed plane curve is explicitly indexed by its values on the marked grid. The estimate leaves the behaviour on those translates open.

## Entire gap strips by positive Pell equations

The [checker](verify_gap_strip.py) and [exact output](gap_strip_certificate.txt) give the following complete counts with no upper bound on the starting coordinates.

| Earlier length \(k\) | Later length \(l\) | Maximum \(y-x\) | Number of pairs |
|---:|---:|---:|---:|
| 3 | 3 | 1,000 | 15 |
| 4 | 3 | 500 | 23 |
| 4 | 4 | 250 | 5 |

For each \(d\) choose an adjacent pair in either block and take the prime divisors of the applicable differences above. The checker chooses the pair whose allowed primes have the smallest product. For each squarefree product \(\Delta\) of these primes, including \(1\) and excluding \(2\), solve \(U^2-2\Delta V^2=1\). If \(P\) is the largest allowed prime, Lehmer proved that every pair of consecutive positive integers supported on those primes occurs as \(((U_h-1)/2,(U_h+1)/2)\) for a multiple \(1\le h\le\max(3,(P+1)/2)\) of the fundamental solution. Only \(V_h\) supported on the allowed primes need be used. The consequence of Lehmer's theorem is an exact search in each gap. The final step tests *every* term in both original blocks. The self-check recovers all 23 consecutive pairs supported on \(2,3,5,7\). The output was also compared against the independently generated earlier sieve through 5,000,000 after aligning the conventions for the starting coordinates. [D. H. Lehmer, *On a problem of Størmer*, Theorem 1](https://doi.org/10.1215/ijm/1256067456)

## If a fixed algebraic curve contains infinitely many admissible points

In that case there is an explicit one-parameter subfamily on which **every sufficiently large index** gives an admissible pair. The parameter can be either an arithmetic progression, one rational prime raised to successive powers with fixed scale and translation, or successive powers of a unit in a real quadratic field. In particular the counting function of admissible pairs on the curve up to height \(X\) is \(\gg_C\log X\) for all sufficiently large \(X\).

An active irreducible component is defined over \(\mathbb Q\) and has smooth normalization \(\mathbb P^1\). By the integral-point and unmatched-fibre argument, the common pole set is either a single rational point or two real quadratic conjugate points. If it consists of one point there is at most one unmatched finite geometric point between the inverse images of the two marked grids; for two poles there are none. Horizontal or vertical components are already finite. [Geometric reduction](../../reports/Erdos%20931%20-%20polynomial%20graphs%20and%20conics.md) · [Alvanos, Bilu and Poulakis on the ordinary integral two-pole classification](https://arxiv.org/abs/0907.2097)

**One pole.** Choose a rational parameter \(t\) with that pole at infinity, so \(x=f(t),y=g(t)\) for \(f,g\in\mathbb Q[t]\). The denominators of the rational parameters at integral points are bounded divisors of one fixed integer. Indeed, clear the coefficient denominators in \(f(t)-x\) and use the rational-root theorem at the resulting integer polynomial, whose leading coefficient is independent of \(x\). Rescale to an integer parameter \(T\) and retain the notation \(f,g\).

Let a finite set \(S\) of rational primes contain coefficient denominators and contents in the primitive factorizations of \(F_k(f(T)),F_l(g(T))\), and the primes dividing resultants between distinct factors. Outside \(S\), reductions of distinct factors have no common root. The only possible exclusive irreducible factor is a single primitive linear polynomial \(L(T)=aT+b\) with \(a\ne0\), since a unique unmatched geometric root is Galois-fixed. In its absence both prime supports agree outside \(S\) for every integer parameter yielding integer coordinate values. In its presence they agree at such parameters precisely when \(L(T)\ne0\) is supported on \(S\); the parameter \(L(T)=0\) is excluded from the admissible positive blocks.

Choose an unbounded real parameter ray containing infinitely many admissible parameters. On this ray \(f\ge0\) and \(g-f-k\ge0\) eventually, since these are polynomial inequalities. If \(D_0\) clears the coefficient denominators of both \(f,g\), take \(M=D_0\prod_{p\in S}p\). For \(T\equiv T_*\pmod M\) with \(T_*\) admissible, both coordinate changes are integers divisible by every \(p\in S\). Hence the support tests at these primes keep the same outcome.

With no unmatched factor, take the whole residue class on the chosen ray. The heights grow polynomially in the index. With \(L\) present, \(|L(T)|\) is unbounded along that ray and is supported on the fixed set \(S\), so some \(p\in S\) has unbounded valuation on a subsequence. Choose a witness \(T_*\) on the ray so far out that \(\operatorname{sgn}(L(T_*)/a)\) is the ray's sign, and with \(v_p(L(T_*))\ge v_p(|a|M)\). Choose \(e>0\) so that \(p^e\) is one modulo the prime-to-\(p\) part of \(|a|M\). For \(j\ge0\) define
\[
       T_j=\frac{L(T_*)p^{ej}-b}{a}.
\]
The integer \(L(T_*)(p^{ej}-1)\) is divisible by \(|a|M\), also at \(p\) by choice of the witness. Thus \(T_j\) is integral and congruent to \(T_*\) modulo \(M\). The parameters escape on the correct ray, \(L(T_j)\) remains supported on \(S\), and their coordinate heights grow at most exponentially in \(j\).

**Two poles.** Write \(K\) for their real quadratic field and \(\sigma\) for its nonidentity automorphism. Choose a degree-one parameter \(u\) over \(K\) vanishing at the first pole and infinite at the second; scale it to value one at a rational point away from the poles. Then \(u^\sigma=1/u\) as rational functions, since their divisors coincide and their values agree there. A finite nonzero \(u\in K\) gives a rational point of the source exactly when \(u^\sigma=1/u\). Both \(x=f(u)\) and \(y=g(u)\) are Laurent polynomials over \(K\).

Choose a real end approached by infinitely many admissible points. It specifies a sign of \(u\) and either \(|u|\to0\) or \(|u|\to\infty\). Pick an admissible witness \(u_*\) on that sign component and a totally positive norm-one unit \(\eta\in\mathcal O_K^\times\) bigger than one in the chosen real embedding. Let \(S\) include all rational primes below places where \(u_*\) is not a unit, where a coefficient denominator occurs, or where primitive factorizations of \(F_k(f(u)),F_l(g(u))\) have bad contents. The two Laurent expressions have the same finite nonzero roots, so over \(K\) they have exactly the same distinct Laurent irreducible factors. At places away from \(S\), all evaluations at \(u_*\eta^j\) are integral and their prime supports coincide.

At every place above a prime \(p\in S\), choose a sufficiently large power of the prime ideal that congruence of a unit \(v\) to one modulo this power makes both \(f(u_*v)-f(u_*)\) and \(g(u_*v)-g(u_*)\) lie in \(p\mathcal O_{K,\mathfrak p}\). This follows term by term for the finitely many Laurent monomials and also holds with \(v^{-1}\). The residue unit groups are finite, so one exponent \(e>0\) works for all primes and all \(v=\eta^{ej}\), \(j\in\mathbb Z\). Now \(u_j=u_*\eta^{ej}\) is norm one and has the witness's sign. Let \(j\to+\infty\) or \(j\to-\infty\) according to the chosen end. The coordinates are rational, integral everywhere, and retain their divisibilities by \(p\in S\). On the chosen end the real inequalities hold eventually because they are Laurent polynomial inequalities valid along an unbounded subsequence. The heights are at most exponential in \(|j|\).

In all three cases there are only finitely many repeated images from different parameters, since the normalization is one-to-one off the finitely many singularities of the plane curve. The claimed logarithmic lower bound follows. Under the [truncation-one Vojta reduction](../../reports/Erdos%20931%20-%20polynomial%20graphs%20and%20conics.md), an infinite set of ordered admissible pairs would contain one of these entire eventual families and would therefore satisfy the same lower bound globally. No such family for the catalog order has been produced.

