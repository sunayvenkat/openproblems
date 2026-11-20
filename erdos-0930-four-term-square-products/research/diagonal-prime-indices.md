# Relative prime density on the diagonal of the two four-term blocks

Write \(\beta=3+\sqrt8\), \(\beta^j=U_j+V_j\sqrt8\), and \(T_r\) for the first-kind Chebyshev polynomial. On the fundamental even branch the square mark is \(5+4T_r(V_j)=y^2\). Luca and Walsh derive the Pell parametrization and conjecture the uniqueness of the pair of blocks. [Luca–Walsh](https://hrcak.srce.hr/file/27924) · [Reduction to the two indices](evenindex.md)

**Theorem.** Fix positive integers \(A,C,b,d\). Uniformly in the integer offsets \(B,D\), the primes \(q\le Q\) for which \(j=Aq^b+B,\ r=Cq^d+D\) are positive and \(5+4T_r(V_j)\) is an integer square number \(o_{A,C,b,d}(Q/\log Q)\). This holds in every fixed reduced prime progression. In particular it applies to the diagonal \(j=r=q\), to \(j=a q,\ r=c q\) for fixed positive cofactors, and to all fixed powers \(j=q^b,\ r=q^d\).

For the actual odd block with prime balancing index \(j=q\), **every** nonzero polynomial \(P\in\mathbb Q[X,Y]\) satisfies
\[
 \#\{q\le Q:q\text{ prime and a positive odd square mark }r
                       \text{ has }P(q,r)=0\}=o_P(Q/\log Q).
\]
No assumption on a class group, a generalized Riemann hypothesis or the distribution of Wieferich primes is used.

## How can the periods for the two indices be separated?

### Takeaway

For any previous sieve modulus \(M\), there are arbitrarily large primes \(\ell\) at which \(\beta\) has order exceeding \(\ell^{0.54}\), \(\gcd(\ell-1,M)\mid2\), and \(\gcd(\ell+1,M)\mid24\). We will use the split torus of order \(\ell-1\) for the first index and the nonsplit torus of order \(\ell+1\) for the second.

### Cited findings

The analytic inputs are Bombieri–Vinogradov up to any fixed power strictly below \(1/2\), the prime number theorem for arithmetic progressions of fixed modulus, and the Brun–Titchmarsh upper bound on an interval of length \(X\). [Bombieri, *On the large sieve*](https://doi.org/10.1112/S0025579300005313) · [Montgomery–Vaughan, Theorem 2](https://personal.science.psu.edu/rcv4/personal/Publications/large_sieve.pdf)

### Inferences

Require \(\ell\equiv7\bmod16\), \(\ell\equiv2\bmod9\), and \(\ell\equiv2\bmod s\) for every prime \(s\ge5\) dividing \(M\). This is one reduced class \(a\bmod m\) with \(m\) fixed during the choice of \(\ell\). The first congruence splits \(\sqrt2\) and gives \(v_2(\ell-1)=1,\ v_2(\ell+1)=3\). The second gives \(v_3(\ell-1)=0,\ v_3(\ell+1)=1\). No prime \(s\ge5\) dividing \(M\) divides either neighbor.

Here are details ensuring the large order in this specific progression. Sum \(\log(\ell-1)\) over primes \(X<\ell\le2X,\ \ell\equiv a\bmod m\). The total is \((1+o_m(1))X/\varphi(m)\). The portion of this sum from powers of primes dividing \(m\) is \(o_m(X)\). Indeed for each fixed such prime \(s\), Brun–Titchmarsh bounds the contribution up to \(s^v\le\sqrt X\) by \(O_s(X/\log X)\), even after dropping the progression on \(\ell\), and simple integer counting of the remaining powers gives \(O_s(\sqrt X+(\log X)^2)\).

For prime powers \(d\le X^{0.49}\) coprime to \(m\), combine the conditions \(\ell\equiv a\bmod m\), \(\ell\equiv1\bmod d\) by CRT. Bombieri–Vinogradov applied to the distinct moduli \(md\), with the maximum over reduced classes in the error term, gives for their portion
\[
 \frac{\operatorname{Li}(2X)-\operatorname{Li}(X)}{\varphi(m)}
       \sum_{\substack{d\le X^{0.49}\\(d,m)=1}}\frac{\Lambda(d)}{\varphi(d)}
       +o_m(X)
 = (0.49+o_m(1))X/\varphi(m).
\]
The extra factor \(\Lambda(d)\le\log X\) is absorbed in the logarithmic saving. The weighted sum equals \(\log(X^{0.49})+O_m(1)\) by prime Mertens and convergence of the higher powers. All prime powers \(s^v>X^{0.49}\), \(v\ge2\), together contribute \(o(X)\), even counting integers in place of primes. For \(s^v\le2X\), use \(2X/s^v+1\); the convergent tail of \(\sum_{s,v\ge2}\log(s)/s^v\) gives \(o(X)\), and the sum of the \(+1\) terms is \(O(\sqrt X(\log X)^2)\).

For primes \(X^{0.49}<s\le X^{0.55}\), Brun–Titchmarsh in the reduced class modulo \(ms\) bounds the count by \(2X/(\varphi(m)(s-1)\log(X/(ms)))\). For fixed \(m\) and large \(X\) the logarithm is at least \(0.44\log X\). Prime Mertens now bounds this portion by \((2(0.55-0.49)/0.44+o_m(1))X/\varphi(m)\). Together the two ranges contribute less than \(0.78 X/\varphi(m)\) for large \(X\). Consequently \(\gg_m X/\log X\) of our primes have a prime factor \(P>X^{0.55}\) in \(\ell-1\), since each prime \(\ell\) contributes at most \(\log(2X)\).

At either split embedding write \(H_\ell=\operatorname{ord}_\ell(\beta)\). If \(P\nmid H_\ell\), then \(H_\ell\mid(\ell-1)/P\), hence \(H_\ell\le2X^{0.45}\). All these exceptional primes divide
\(\prod_{n\le2X^{0.45}} |N_{\mathbb Q(\sqrt2)/\mathbb Q}(\beta^n-1)|\).
None of the factors vanishes and the logarithm of the product is \(O(X^{0.90})\). Thus only \(o(X/\log X)\) primes in the dyadic interval are exceptional. The others satisfy \(H_\ell\ge P>X^{0.55}>\ell^{0.54}\) for large \(X\).

### Gaps

The modulus \(m\) is fixed before \(X\) tends to infinity. These estimates suffice for arbitrarily many successive finite sieve stages. The proof below does not use uniform prime distribution for a modulus growing with the number of balancing indices being counted.

## How many prime residue classes fail the square test?

### Takeaway

One auxiliary prime as above rules out at least one fifth of the reduced classes above *every* reduced class modulo \(M\), once \(\ell\) is sufficiently large for the fixed profile. A common \(\ell\) works for all classes above \(M\).

### Cited findings

The finite-field input is the Hasse–Weil bound for a smooth projective geometrically integral curve over \(\mathbb F_\ell\), together with Riemann–Hurwitz for a quadratic cover. Chebyshev traces of elements of the split and nonsplit tori provide the two cyclic groups used below. [Hasse–Weil bound, Corollary 7.2.1](https://math.mit.edu/~poonen/papers/Qpoints.pdf) · [Gassert, *Chebyshev action on finite fields*](https://doi.org/10.1016/j.disc.2013.10.014)

### Inferences

Use \(\chi\) for the quadratic character of \(\mathbb F_\ell\), with \(\chi(0)=0\). Let \(G_1=\mathbb F_\ell^\times\), \(G_2=\{z\in\mathbb F_{\ell^2}^\times:z^{\ell+1}=1\}\), and choose \(\sqrt8\in\mathbb F_\ell\). On the corresponding algebraic tori take the rational functions
\[
 f_1(w)=\left(\frac{w-w^{-1}}{2\sqrt8}\right)^2-1,\qquad
 f_2(z)=5+2(z+z^{-1}).
\]
Their values lie in \(\mathbb F_\ell\) on their respective groups of rational points. For either function, every coset \(uH\) of a subgroup of the appropriate group satisfies
\[
 \left|\sum_{w\in uH}\chi(f_i(w))\right|=O(\sqrt\ell) .                 \tag{1}
\]
The implied constant is absolute, including when the index of \(H\) grows. Indeed let \(d=[G_i:H]\). The power map \(z\mapsto uz^d\) parametrizes the coset \(d\)-to-one. The smooth projective compactification of either one-dimensional torus is a genus-zero curve with \(\ell+1\) rational points, with at most two geometric boundary points. Over the algebraic closure \(f_1\) has four simple nonzero zeros, from \(w^4-34w^2+1\); \(f_2\) has the two simple zeros \(-2,-1/2\). These assertions hold for \(\ell>3\). Because \(\ell\nmid d\), substitution \(uz^d\) preserves simplicity of all the \(4d\) or \(2d\) pulled-back zeros. It gives a geometrically integral quadratic cover, ramified at most at these zeros and two boundary points. Its genus is at most \(2d\) by Riemann–Hurwitz. At its interior points the fiber has \(1+\chi(f_i(uz^d))\) rational points, including at each simple zero. Removing the at most two base boundary points changes the point-count difference by at most four. Apply Hasse–Weil and divide by \(d\) to get (1).

Put \(m_-=\ell-1,\ m_+=\ell+1,\ K_\ell=\operatorname{lcm}(m_-,m_+)\). Condition on one reduced class of \(q\bmod M\) and select uniformly a reduced residue class above it modulo \(\operatorname{lcm}(M,K_\ell)\). Then \(q\bmod m_-\) is uniform amongst all units, and \(q\bmod m_+\) is independently uniform amongst units in one fixed class modulo \(d_0=\gcd(M,m_+)\mid24\). Indeed both coordinates are odd, their only shared modulus is 2, and the previous modulus meets \(m_-\) in a divisor of 2. Pairwise compatibility suffices by CRT.

Set \(h_1=\operatorname{ord}_\ell(\beta^A)\ge H_\ell/A\). The variable \(w=\beta^{Aq+B}\) is uniform on the translate by \(\beta^B\) of the generators of this cyclic subgroup. Reduction of unit classes modulo \(m_-\) to unit classes modulo \(h_1\) is surjective with equal fibers. By Möbius inclusion-exclusion on the divisors of \(h_1\), (1) bounds the character sum over these generators by \(O(\tau(h_1)\sqrt\ell)\). The proportion with \(t=(w-w^{-1})/(2\sqrt8)=V_{Aq+B}\) satisfying \(\chi(t^2-1)=-1\) is \(1/2+o(1)\). Here \(f_1\) has at most four zeros, and \(\varphi(h_1)=\ell^{0.54-o(1)}\) or larger, using \(\tau(n)=n^{o(1)}\) and \(n/\varphi(n)=n^{o(1)}\).

For such a \(t\), choose \(z=t+\sqrt{t^2-1}\in G_2\), with either choice of root. Its order does not depend on this choice. For all but \(o(1)\) of the initial classes one also has \(\operatorname{ord}(z)>\ell^{0.52}\). In fact \(G_2\) has at most \(\ell^{0.52}\tau(\ell+1)\) elements of order at most this threshold, since every possible order divides \(\ell+1\). Each element determines its trace \(t=(z+z^{-1})/2\), and at most two choices of \(w\) give a specified \(t\). Divide by \(\varphi(h_1)\) to get the assertion.

Conditional on any such first coordinate, the second coordinate takes the unit values described above. Put \(h_2=\operatorname{ord}(z^C)\ge\operatorname{ord}(z)/C\), \(d_1=\gcd(d_0,h_2)\). The reduction of the permitted classes to \(q\bmod h_2\) is uniform on the \(\varphi(h_2)/\varphi(d_1)\) units in one fixed class modulo \(d_1\). This is CRT, or the surjectivity of unit reduction onto the divisors of \(m_+\). Since \(d_1\le24\), this count is \(\gg\ell^{0.52-o(1)}\). When estimating the sum of \(\chi(f_2(z^D(z^C)^q))\), impose coprimality to \(h_2\) by Möbius inversion, retaining the fixed congruence modulo \(d_1\). For any divisor \(s\mid h_2\), the conditions \(s\mid q\) and the fixed residue modulo \(d_1\) give either no exponents or precisely one class modulo \(\operatorname{lcm}(s,d_1)\mid h_2\). Their image is a coset to which (1) applies. The total character sum is \(O(\tau(h_2)\sqrt\ell)\). There are at most two zeros in this set because its map to \(z^D(z^C)^q\) is injective. Therefore the conditional proportion with
\[
          \chi\!\left(5+4T_{Cq+D}(V_{Aq+B})\right)=-1
\]
is \(1/2+o(1)\), uniformly in the first coordinate and in the old class. Multiplying the two proportions proves a discarded fraction at least \(1/4-o(1)>1/5\). The argument uses only the cases with \(t\) on the nonsplit side.

#### Powers of the prime parameter

For \(H\mid |G_i|\), let \(g\) have exact order \(H\), let \(c\in G_i\), and put \(U_H=(\mathbb Z/H)^\times\). Whenever \(H\ge\ell^{0.51}\), every multiplicative character \(\psi\) of \(U_H\) satisfies
\[
 \left|\sum_{n\in U_H}\psi(n)\chi(f_i(cg^n))\right|
       \ll \varphi(H)\ell^{-1/1000}.                                     \tag{2}
\]
All constants are absolute and uniform in \(H,c,\psi\). To see this, use the set \(\mathcal A\) of primes \(a\le \ell^{1/300}\) coprime to \(H\). Its cardinality is \(\ell^{1/300-o(1)}\) by the prime number theorem, since \(H\le\ell+1\) has \(O(\log\ell)\) distinct prime factors. For each such \(a\), multiplication by \(a\) permutes \(U_H\). Thus the sum in (2), denoted \(S\), equals
\[
  \frac1{|\mathcal A|}\sum_{n\in U_H}\psi(n)
              \sum_{a\in\mathcal A}\psi(a)\chi(f_i(cg^{an})).
\]
For distinct \(a,a'\) the correlation of the two inner functions, summed over \(n\in U_H\), is
\[
                         O((a+a')\tau(H)\sqrt\ell).                       \tag{3}
\]
Indeed apply Möbius inversion on \(H\), then the proof of (1) on the resulting subgroups, using the function
\(f_i(cX^a)f_i(cX^{a'})\). The two factors have \(4a,4a'\) or \(2a,2a'\) distinct simple zeros on the geometric torus. Their unequal cardinalities leave a simple zero. After any subgroup parametrization \(X=W^v\), \(v\mid |G_i|\), at least one simple zero persists and there are \(O((a+a')v)\) zeros and poles in total. The quadratic cover is therefore geometrically integral and has genus \(O((a+a')v)\). Normalizing it can alter the affine point count at the shared zeros of the two factors, all of multiplicity two, in addition to the boundary. The discrepancy there is \(O((a+a')v)\), which is sufficient after dividing by \(v\). This proves (3) independently of the order of \(\psi\).

Cauchy–Schwarz in \(n\), followed by expanding the square, gives
\[
 \frac{|S|^2}{\varphi(H)^2}
 \ll \frac1{|\mathcal A|}
     +\frac{\ell^{1/300}\tau(H)\sqrt\ell}{\varphi(H)}.
\]
Since \(\varphi(H)\ge \ell^{0.51-o(1)}\), the two terms are respectively \(\ell^{-1/300+o(1)}\) and \(O(\ell^{-1/150+o(1)})\). This proves (2).

If \(u\) runs uniformly over units of \(H\) in one reduced class modulo a divisor \(e\le24\) of \(H\), then \(u^s\), for fixed positive \(s\), runs uniformly over a multiplicative coset in \(U_H\) of index at most
\[
                     \varphi(e)s^{\,\omega(H)+1}=\ell^{o_s(1)}.
\]
The initial classes form a coset of the reduction kernel. The kernel of the \(s\)-th power map on \(U_H\) has size at most \(s^{\omega(H)+1}\), by the decomposition of each odd prime-power unit group into one cyclic factor and that of the dyadic group into at most two. Character orthogonality and (2) show that on any such coset the normalized average of \(\chi(f_i(cg^n))\) is \(o_s(1)\). Indeed the coset indicator is the average of the characters of the quotient, and its relative size is the reciprocal of the index.

Return to \(j=Aq^b+B,\ r=Cq^d+D\). In the first torus replace the generators of \(\langle\beta^A\rangle\) by the image of \(q^b\) on its unit exponent classes. Its size remains at least \(\ell^{0.54-o_{A,b}(1)}\), and (2) gives a nonsplit fraction \(1/2+o(1)\). The count excluding \(\operatorname{ord}(z)\le\ell^{0.52}\) still loses only \(o(1)\). In the second torus use the image of \(q^d\) in the one permitted exponent class of the preceding paragraph, with \(h_2\ge\ell^{0.52}/C>\ell^{0.51}\). Again the nonsquare proportion is \(1/2+o(1)\). The zero counts remain bounded before dividing by each coset size. This proves the same deletion fraction uniformly in the offsets \(B,D\), which only translate the respective torus cosets.

### Gaps

A vanishing square test modulo an auxiliary prime permits that local test to pass. Only the strictly negative character is counted as an exclusion.

## What does iteration prove about the actual balancing indices?

### Takeaway

The exceptional prime set has upper relative density at most \((4/5)^n\) for every fixed \(n\). It follows that it has relative density zero, including when \(j=r=q\).

### Cited findings

The earlier algebraic-relation sieve gives \(O(J/\log\log J)\) for ambient integral indices, which by itself is larger than the number of primes. The roughness sieve for prime \(j=q\) with \(r=kq+e\) used \(e\ne0\). Its estimate for nonzero offsets retains independent value and is quantitative. [Algebraic relations between indices](mixed-index-laws.md) · [Earlier prime-index offset bound](prime-balancing-unit-exponents.md)

### Inferences

Start with any fixed reduced prime progression and its modulus \(M\). Choose \(\ell\) as above and pass to the classes modulo \(\operatorname{lcm}(M,K_\ell)\). Discard the classes where the marked integer is a quadratic nonresidue at \(\ell\). The result holds in each old reduced class. Repeat any finite number \(n\) of times, choosing the entire previous modulus as the next \(M\). Dirichlet's prime number theorem for each fixed final modulus gives relative upper density at most \((4/5)^n\) in the initial progression, since the finitely many primes dividing that modulus do not affect density. Taking \(n\to\infty\) proves the theorem. In particular the number of diagonal prime balancing indices at most \(Q\) is \(o(Q/\log Q)\).

The auxiliary primes and deletion fractions are independent of \(B,D\). For fixed \(n\) there are only finitely many classes in the final modulus. The prime number theorem therefore supplies the same asymptotic upper bound uniformly over all choices of retained classes, including when the offsets vary with the counting bound. This gives the offset uniformity in the first theorem.

A small numerical instance has an exact all-height proof. Modulo 19, the pair \((U_q,V_q)\) has period 20, by \(\beta^{20}=1\) in the quadratic ring. For \(q\equiv3,7,13,17\bmod20\), the four \(V_q\) residues are respectively \(-3,-3,3,3\). Since \(T_q(3)=U_q\) and \(q\) is odd, direct powering gives
\[
\begin{array}{c|rrrr}
q\bmod20&3&7&13&17\\ \hline
U_q\bmod19&4&15&15&4\\
5+4T_q(V_q)\bmod19&8&2&8&2 .
\end{array}
\]
Both 2 and 8 are quadratic nonresidues modulo 19. Thus every odd prime \(q\equiv2,3\bmod5\) fails the diagonal square test, with no bound on \(q\). This one modulus accounts for half the prime classes modulo 5.

#### A progression excluding all powers at once

Inside **every** prescribed reduced prime progression there is a reduced subprogression on which no prime \(q\) admits a square mark \(r=q^d\), **simultaneously for every** \(d\ge0\). More generally, fix any nonempty finite set \(E\) of positive odd integers. The subprogression and a single prime \(\ell\) can be chosen to exclude all positive \(r=F(q)\) for all integer polynomials \(F\) satisfying \(|F(1)|\in E\). This includes \(r=kq^d\) for every \(k\in E\) and every \(d\), with both the progression and its witness prime fixed before \(d\) is chosen.

Choose \(\ell\) as in the first section, sufficiently large in terms of \(E\). For \(u\in G_1\) and \(s\mid\ell-1\) consider the two covers of the \(t\)-line
\[
 t=\frac{uW^s-(uW^s)^{-1}}{2\sqrt8},
 \qquad t=\frac{Z^{24}+Z^{-24}}2 ,
\]
where \(W\) belongs to the split torus and \(Z\) to the nonsplit torus. The geometric degrees are \(2s\) and 48. Over the algebraic closure they are tame dihedral Galois covers: roots of unity act on each source, together with scaled inversion on the first and inversion on the second. The finite branch values are \(\{\pm i/\sqrt8\}\) and \(\{\pm1\}\), respectively. For \(\ell>3\) they are disjoint. A common geometric subextension could ramify only at infinity, and would be tame there. Riemann–Hurwitz forbids any nontrivial tame cover of the projective line ramified at just one point: in degree \(n>1\) its genus would satisfy \(2g-2\le-2n+(n-1)<-2\). Hence the normalized fiber product is geometrically integral, of degree \(96s\) over the \(t\)-line.

For each \(k\in E\), put \(D_k(t)=5+4T_k(t)\). Each has simple roots in characteristic zero, none among the branch values just listed. At \(t=\pm1\) its values are 9 and 1. At \(t=\pm i/\sqrt8\) its Chebyshev term for odd \(k\) is purely imaginary. Also the root sets for distinct \(k\) are disjoint. Indeed \(t=(v+v^{-1})/2\) at a common root would give \(v^k,v^{k'}\in\{-2,-1/2\}\), forcing \(k=k'\) by taking absolute values. These separations persist modulo all but finitely many \(\ell\), by the nonzero discriminants and resultants. Thus each nonempty product of distinct \(D_k(t)\) has a simple zero at a point where the fiber product is unramified. Taking its square root gives a geometrically integral cover. All these covers have degree \(O_E(s)\) over the line, stay tame, and branch above a set of \(O_E(1)\) values. Riemann–Hurwitz bounds each genus by \(O_E(s)\).

Count \(W,Z\) over \(\mathbb F_\ell\) using Hasse–Weil on the fiber product and on these quadratic covers. After omitting all points over their finitely many branch values and over infinity, the fiber product has \(\ell+O_E(s\sqrt\ell)\) points. For every nonempty product of the \(D_k\), its quadratic-character sum over these points is \(O_E(s\sqrt\ell)\), by subtracting the two curve counts. Expanding \(\prod_{k\in E}\bigl((1-\chi(D_k(t)))/2\bigr)\), leaves \(\ell/2^{|E|}+O_E(s\sqrt\ell)\) points where every character is negative.

For each resulting \(w=uW^s\) there are exactly \(s\) choices of \(W\) and 48 choices of \(Z\). Indeed the two roots \(z,z^{-1}\) of trace \(2t\) are distinct, both in \(G_2^{24}\), and \(\gcd(24,\ell+1)=24\). Conversely such a \(w\) and such trace roots always produce these counts. Dividing by \(48s\) shows that a coset \(H=u G_1^s\) contains
\[
                \frac{|H|}{48\cdot2^{|E|}}+O_E(\sqrt\ell)
\]
witnesses, counted away from the omitted branch values. Möbius inversion on the cyclic group \(\langle\beta\rangle\) now supplies \(\varphi(H_\ell)/(48\cdot2^{|E|})+O_E(\tau(H_\ell)\sqrt\ell)>0\) primitive witnesses for large \(\ell\).

Pick one, \(w=\beta^a\) with \(a\) a unit modulo \(H_\ell\), and lift \(a\) to a unit class modulo \(\ell-1\). Write \(L=(\ell+1)/24\). Its gcd with \(M\) and with \(\ell-1\) is one, because \(v_2(\ell+1)=3,\ v_3(\ell+1)=1\), and no prime at least 5 dividing \(M\) divides \(\ell+1\). Impose \(q\equiv a\bmod\ell-1\) and \(q\equiv1\bmod L\), together with the initial reduced class modulo \(M\). CRT gives a reduced progression, since the old modulus meets \(\ell-1\) only at parity. Its primes all have \(V_q\equiv t\bmod\ell\), and the order of \(z\in G_2^{24}\) divides \(L\). Hence \(F(q)\equiv F(1)\bmod\operatorname{ord}(z)\). The negative character of \(D_{|F(1)|}(t)\), together with \(T_{-k}=T_k\) under the trace convention, gives the claimed simultaneous exclusion.

#### General algebraic relations at prime balancing indices

Factor \(P\) over \(\mathbb Q[X,Y]\). A factor in \(X\) alone allows finitely many \(q\). An irreducible factor of \(Y\)-degree at least two remains irreducible in \(\mathbb Q(X)[Y]\) by Gauss's lemma. Apart from finitely many degree drops, any specialized rational root makes the specialized polynomial reducible. Quantitative Hilbert irreducibility bounds all such integers \(q\le Q\) by \(O_P(\sqrt Q\log Q)\), which is already \(o(Q/\log Q)\). For a nonmonic polynomial one can replace \(Y\) by \(Z/a(X)\) and multiply by \(a(X)^{\deg_Y P-1}\), where \(a\) is the leading coefficient, to obtain a monic polynomial with the same root condition away from its zeros. [Cohen, *The Distribution of Galois Groups and Hilbert's Irreducibility Theorem*](https://doi.org/10.1112/plms/s3-43.2.227) · [Zywina, Theorem 1.2](https://pi.math.cornell.edu/~zywina/papers/Quantitative-HIT.pdf)

An irreducible linear factor gives \(r=G(q)/H(q)\) with relatively prime integer polynomials over \(\mathbb Q\). If \(H\) is nonconstant, Bézout gives a fixed nonzero integer divisible by \(H(q)\) at every integral specialization, allowing only finitely many \(q\). For constant denominator \(m\ne0\), write \(r=G(q)/m\). A constant positive odd \(r=s\ge3\) allows only finitely many \(q\), by Siegel on \(y^2=4T_s(t)+5\), with \(t=V_q\). The degree is odd and at least three and all roots are simple, since the only finite critical values of \(T_s\) are \(1,-1\). For \(r=1\) use the elliptic quartic \((y^2-5)^2+2=2U_q^2\), obtained by substituting \(t=(y^2-5)/4\) in \(U_q^2=8t^2+1\). Its four roots are distinct. Again there are only finitely many integral points. [Siegel's theorem](https://arxiv.org/abs/0907.2097)

Now suppose \(G\) has a nonconstant irreducible factor \(F(X)\) other than \(X\). Outside finitely many bad primes, all primes \(s\) splitting completely in the splitting field of \(F\) give at least one reduced root class of \(F\bmod s\), as \(F(0)\ne0\). Their reciprocals diverge by Chebotarev and partial summation. Omit also \(s\mid 2m\). In that root class, \(s\mid r\) at every integral specialization. But for each fixed \(s\) there are only finitely many actual marked \(q\) with \(s\mid r\): set \(v=T_{r/s}(V_q)\ge V_q\) and apply the same Siegel argument to \(y^2=4T_s(v)+5\). Thus any finite set of these primes rules out one of the \(s-1\) reduced classes for each \(s\), with only finitely many exceptional \(q\). By CRT and the prime number theorem in fixed progressions, their product bounds the relative upper density by \(\prod_s(1-1/(s-1))\). Let the finite sets increase. The product tends to zero. [Chebotarev density theorem](https://math.mit.edu/classes/18.785/2018fa/LectureNotes28.pdf)

The remaining nonconstant case is \(r=cq^d\) with \(c\) rational, \(d\ge1\). A nontrivial reduced denominator can divide \(q^d\) for at most one prime \(q\), and a negative \(c\) gives no positive \(r\). For positive integral \(c\) use the power-profile theorem just proved. Finite unions finish the argument. The same proof applies within every fixed reduced prime progression, since a set of density zero amongst all primes also has relative density zero in each such progression.

### Gaps

The theorem allows an infinite zero-density set of diagonal primes. It gives no numerical last exception or uniform control for unrestricted growing cofactors \(j/q,r/q\). The finite-field references describe the power maps on both tori. The prior work checked here does not establish this density-zero conclusion for the nested prime-index square.
