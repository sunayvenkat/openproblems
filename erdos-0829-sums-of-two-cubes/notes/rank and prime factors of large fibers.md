# Rank and prime factors forced by a large count of two-cube representations

Write \(n=dm^3\) with \(d\) cube-free and let \(r_d\) be the rational rank of \(x^3+y^3=d\). Count ordered nonnegative pairs by \(R(n)\). For \(n\to\infty\) set
\[
 H=\log n,\quad L=\log H,\quad X=H/L,\quad
 \sigma=\log\max(1,R(n))/X,\quad
 \alpha=\log d/H,\quad
 \beta=H^{-1}\sum_{\substack{p\mid d\\p\equiv1\ (3)}}\log p .
\]
Let \(h\) and \(i\) count the distinct prime divisors of \(d\) congruent to \(1\) and \(2\bmod3\), respectively. The constants \(A=0.06188510533\ldots\), \(B=0.18968313643\ldots\) and \(\kappa=2A+B=0.31345334711\ldots\) come from the [elliptic and ternary code estimate](height-root-spherical-code.md). Put
\[
 \lambda=\tfrac13\log(1+e^B)=0.26415982801\ldots .
\]

**Two unconditional bounds.** Uniformly in positive integers \(n\),
\[
\begin{split}
 \sigma&\le A r_d/X+B h/X+\lambda(1-\alpha)+o(1), \tag{1}\\
 \sigma&\le\kappa\beta+A(\alpha-\beta)+\lambda(1-\alpha)
        -2A\,\operatorname{rank}_{\mathbb F_3}M(d)/X+o(1). \tag{2}
\end{split}
\]
Here \(M(d)\) is the cubic-residue matrix of the split prime divisors. Also, along every sequence with \(r_d=o(X)\), one has \(\sigma\to0\), even if \(m\) has arbitrarily many prime factors. This includes every sequence with \(\log d=o(\log n)\).

For example, suppose \(\sigma\ge0.30\) along a sequence. Then \(d\ge n^{0.72707-o(1)}\), its split prime divisors have product at least \(n^{0.72707-o(1)}\), and
\[
 r_d\ge(1.45415-o(1))\,\frac{\log n}{\log\log n}.
\]
In particular, an improvement on the general bound for ranks in this specific regime would improve the pointwise count. The displayed example concerns growth at the upper-bound scale. A count growing faster than all powers of \(\log n\) can still have \(\sigma\to0\).

**Common factors and the cost of the multiplier.** Let \(R_*(N)\) count primitive pairs and count the axes directly at \(N=1\). For every fixed \(\epsilon>0\), the product estimate gives
\[
 R_*(dv^3)\ll_\epsilon
 \exp((A+\epsilon)r_d+(B+\epsilon)\,\omega_+(dv^3)),
\]
where \(\omega_+\) counts distinct split primes. Every representation of \(n\) occurs in exactly one term of \(\sum_{v\mid m}R_*(dv^3)\). Put \(E=e^{B+\epsilon}\). A prime \(p^u\parallel m\) already dividing \(d\), or an inert or ramified prime outside \(d\), supplies \(u+1\) choices after the fixed prefactor \(E^h\) is taken out. A split prime outside \(d\) supplies \(1+uE\). Each local factor is at most both \(1+uE\) and \((1+E)^u\).

For \(p\le H/L^3\) the sum of the logarithms of the factors is \(O_\epsilon(H/L^2)\), since \(u\ll H\). At the other primes \(\sum u\le\log m/(L-3\log L)\). Divide by \(X\), use \(3\log m=(1-\alpha)H\), and then let \(\epsilon\) decrease to zero. The coefficients of \(\epsilon\) stay bounded since \(r_d\le 2h+i+1\ll X\). This proves (1). The same cutoff gives \(h/X\le\beta+o(1)\) and \(i/X\le\alpha-\beta+o(1)\). Substituting the [descent bound](dense-prime-residue-rank.md)
\[
 r_d\le2h+i+\mathbf1_{3\mid d}-2\operatorname{rank}_{\mathbb F_3}M(d)
\]
proves (2). Since \(A< B<\lambda<\kappa\), (2) gives \(\beta\ge(\sigma-\lambda)/(\kappa-\lambda)-o(1)\) and \(\alpha\ge\beta\). By (1), \(Ar_d/X\ge\sigma-\lambda+(\lambda-B)\alpha-o(1)\). These give the numerical conclusions.

**Small cores and small ranks.** On the fixed Fermat curve, the scaled point of a representation has canonical height at most \(H/9+O(1)\). Every nontorsion point of its rational twist lattice has canonical height at least \(c\log(2d)\), with an absolute \(c>0\). This follows from the denominator height formula, which bounds the height below by \((\log d)/9-O(1)\), and Northcott finiteness for the finitely many remaining cores. The torsion multiplicity is absolutely bounded. Packing balls therefore gives
\[
 \log\max(1,R(n))\ll 1+r_d\log\left(2+\frac{H}{\log(2d)}\right).
\]
The rank bound and the product of the first \(j\) primes give \(\log(2d)\gg r_d\log(2+r_d)\) at positive rank. For \(r_d<\sqrt H\), packing gives \(O(\sqrt H\,L)=o(X)\). For \(r_d\ge\sqrt H\) it gives \(O(r_d\log(2+CX/r_d))\), which is \(o(X)\) if \(r_d/X\to0\). Finally \(\log d=o(H)\) implies \(r_d=o(X)\) by the same prime-product bound, splitting at \(r_d=\sqrt H\). [Height and minimum spacing on the cubic twists](geometry.md)

**Reduction to a single primitive equation near the upper bound.** For any fixed \(\delta>0\), an integer with \(\sigma\ge\kappa-\delta\) satisfies \(3\log m/H\le\delta/(\kappa-\lambda)+o(1)\) by (2). At least one \(v\mid m\) gives
\[
 \log R_*(dv^3)\ \ge\
 \left(\kappa-\delta-\frac{\log 2}{3}\frac{\delta}{\kappa-\lambda}-o(1)\right)X .
\]
Indeed \(R(n)\le\tau(m)\max_{v\mid m}R_*(dv^3)\). Splitting the primes of \(m\) at the same cutoff and using \(u+1\le2^u\) gives \(\log\tau(m)\le((1-\alpha)\log2/3+o(1))X\). Thus near the numerical upper bound one can select a single primitive equation while retaining a quantified fraction of the logarithm of the original count.
