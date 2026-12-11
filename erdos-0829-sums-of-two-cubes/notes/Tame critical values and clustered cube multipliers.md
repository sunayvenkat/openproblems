# Tame critical values and clustered cube multipliers in Erdős 829

The December 2 audit leaves an exponential bound for collisions at exponent three and cluster size \(3k\), already for \(k=7\). A prime of the cube-free cofactor can instead force the discriminant polynomial of **every** candidate to be squarefree. This gives at most one primitive representation for each allocation of the cofactor. When the offsets have distinct residues at this prime, the same uniqueness holds over **all coordinate gcds combined**. Both assertions are unconditional. [Earlier collision bound and audit](Mason-Stothers%20Runge%20closure%20and%20multi-scale%20cluster%20exclusion.md)

## A valuation lemma

Normalize \(v=v_p\) by \(v(p)=1\), also on \(\overline{\mathbb Q}_p\). Take distinct \(r_i\in\mathbb Q_p\) and nonzero integers \(w_i\). Put

\[
 f(X)=\prod_i(X-r_i)^{w_i},\qquad
 d=\max\left(\sum_{w_i>0} w_i,\ -\sum_{w_i<0} w_i\right).
\]

If \(p>d\), every nonzero finite critical value of \(f\) attained away from its zeros and poles at a finite point has integral valuation.

**Proof.** For such a point \(z\), let \(h=\max_i v(z-r_i)\), and choose \(j\) attaining it. Every distance of valuation less than \(h\) has valuation \(v(r_i-r_j)\in\mathbb Z\). Thus nonintegral \(v(f(z))\) forces nonintegral \(h\). In this case \(C=\{i:v(r_i-r_j)>h\}\) consists exactly of the indices at distance of valuation \(h\), with \(j\in C\). Write \(u=\sum_{i\in C}w_i\). Then \(v(f(z))\in uh+\mathbb Z\), so \(u\ne0\). In the residue field of an extension containing \(z\),

\[
 (z-r_j)\frac{f'(z)}{f(z)}
   =\sum_i w_i\frac{z-r_j}{z-r_i}\equiv u\pmod{\mathfrak m}.
\]

The fractions reduce to one on \(C\) and zero off \(C\). Since \(0<|u|\le d<p\), the derivative is nonzero. This proves the assertion. The same proof works at a smaller prime if each cluster of the displayed form has total weight either zero or prime to \(p\). A rational constant multiplier of \(f\) shifts valuations by an integer.

In particular, take coprime monic products of distinct rational linear factors \(R,S\) of degrees \(2j,j\), with \(j>0\). If \(e\ge1\), \(\delta\in\mathbb Q^{\times}\), \(p>2j\), and \(e\nmid v_p(\delta)\), then

\[
                         R^e-\delta S^{2e}
\]

is squarefree in \(\mathbb Q[X]\). At a repeated root \(z\), neither \(R\) nor \(S\) vanishes. The function \(f=R/S^2\) would satisfy both \(f'(z)=0\) and \(v_p(f(z))=v_p(\delta)/e\). The lemma excludes this. The argument takes place in characteristic zero.

## One primitive support for each cofactor allocation

Let \(M\ge1\) be cube-free, \(M\ne2\), and \(k\ge1\). Let \(0\le c_1<\cdots<c_{3k}\le B\) be integral, \(B\ge1\), and suppose the numbers \(t+c_i\) are positive powers of distinct primes coprime to \(3M\). For an odd positive integer \(e\), set

\[
 N=M\prod_{i=1}^{3k}(t+c_i)^e,\qquad
 C=M^2+4M,\qquad t>(2000ekBC^4)^{4ek}.
\]

For a primitive positive pair \(u^3+v^3=N\), let \(b\) be the part of \(u+v\) supported on primes of \(M\). There are at most \(2^{\omega(M)}\) possibilities. Indeed, \(\gcd(u+v,u^2-uv+v^2)\mid3\), and if \(3\mid M\) the second factor has 3-adic valuation one. The real inequalities \(N<(u+v)^3<4N\) and the size of \(t\) force the remaining part of \(u+v\) to consist of exactly \(k\) full blocks. With their index set \(I\), write

\[
 S_I=\prod_{i\in I}(X+c_i),\quad R_I=\prod_{i\notin I}(X+c_i),
 \quad \delta=\frac{b^3}{4M},\quad W_I=R_I^e-\delta S_I^{2e}.
\]

For two represented supports at the same \(b\), the Runge expansion at infinity gives \(W_I W_J\in\mathbb Q[X]^2\). The leading coefficient of each \(W\) is \(1-\delta\ne0\), since \(4M\) cannot be a cube for cube-free \(M\ne2\). The estimate below gives this implication at exponent three even when the active sets have different sizes. [Runge argument for the product](Runge%20exclusion%20for%20clustered%20prime%20powers.md) · [General exponent, Theorem 3](Sidon-quotient%20rank%20bounds%20and%20hyperelliptic%20Young-lattice%20Runge%20exclusion.md)

**Theorem 1.** If some \(p>2k\) satisfies \(e\nmid v_p(b^3/(4M))\), at most one unordered positive primitive pair has this \(b\). In particular, for \(e=3\), a single prime \(p>2k\) dividing \(M\) works for **every** \(b\), including \(p=3\) if \(k=1\). The primitive fiber then contains at most \(2^{\omega(M)}\) unordered pairs.

Indeed both polynomials are squarefree by the lemma. A square product forces equality of their root sets, hence equality of the polynomials because their leading coefficients agree. For \(x>0\), let \(L(x)=\prod_i(x+c_i)\). The expression \(L(x)^e/s^e-\delta s^{2e}\) is strictly decreasing for \(s>0\). Evaluating the identity at every \(x>0\) therefore gives \(S_I=S_J\), hence \(I=J\). The realized coordinate sum determines the unordered pair. At \(e=3\), \(v_p(b^3/(4M))\equiv-v_p(M)\not\equiv0\pmod3\) for every odd \(p\mid M\).

**All cube-free cofactors, per allocation.** At \(e=3\), the previous exponential-in-\(k\) bound for one \(b\) becomes \(\exp(O(k/\log(2k)))\), uniformly in \(M\). If a prime \(p>2k\) divides \(M\), use Theorem 1. Otherwise \(\omega(M)\le\pi(2k)\). The rational rank of \(x^3+y^3=M\) is at most \(2\omega(M)+2\) by 3-descent, and primitive pairs of one exact denominator inject, in positive rank, into the corresponding formal subgroup modulo doubling. These give \(O(2^{2\pi(2k)+2})\) primitive pairs even before fixing \(b\) in this second case. Rank-zero torsion is absolutely bounded. [Exact-denominator injection](secants.md) · [3-descent rank bound](height-root-spherical-code.md)

## A common polynomial across different coordinate gcds

Now take \(e=3\) and require each \(p_i=t+c_i\) to be **prime**. Keep \(M,k,B,C,t\) as above. For any positive representation, remove its gcd \(g\) and write the primitive coordinates as \(u,v\). Since \(M\) is cube-free, \(g\mid \prod_i p_i\). Every cluster prime occurs in exactly one of three places. It divides \(g\), its cube divides \(u+v\), or its cube divides \(u^2-uv+v^2\). Denote the latter two index sets by \(I,J\) and put

\[
 S=\prod_{i\in I}(X+c_i),\quad R=\prod_{i\in J}(X+c_i),
 \qquad A=4M/b,\quad D=b^2,\quad U=A-D.
\]

Here \(b\) is the part of the **primitive** coordinate sum supported on \(M\), as above. Thus

\[
 u+v=bS(t)^3,\quad u^2-uv+v^2=(M/b)R(t)^3,\quad
 V(X)=A R(X)^3-D S(X)^6,\quad V(t)=3(u-v)^2.                 \tag{1}
\]

Write \(j=|I|\), \(l=|J|\). The real size test for (1) is
\[
 1< (b^3/M)S(t)^6/R(t)^3<4 .
\]
The primitive diagonal would force \(M=2\). The variable factor is \(t^{6j-3l}\) times a factor between \(1/2\) and 2, since \((6j+3l)B/t\le18kB/t<\log 2\). Also \(1/M\le b^3/M\le M^2\). The threshold forces \(l=2j\), and disjointness then gives \(0\le j\le k\). In particular \(V\) has degree \(6j\) and nonzero leading coefficient \(U\), the same for all pairs in this \(b\)-class.

**Theorem 2.** Suppose some \(p>2k\) divides \(M\). At fixed \(b\), every positive representation of \(N\), allowing every gcd, gives the **same** polynomial \(V(X)\). In particular all have the same \(j\) and the same primitive difference \(|u-v|\).

Here are the uniform estimates for the passage from an integer square to a polynomial square. For two possibly different sizes \(j_1,j_2\) put \(s=3(j_1+j_2)\le6k\), \(s_0=6k\), \(L=192kBC\), \(D_0=4U^2\), and \(H=(6000kBC^4)^{12k}\). If \(s=0\) the product is already the constant \(U^2\). Otherwise, normalize each reverse polynomial by \(U\). On \(|z|\le1/L\) it differs from 1 by at most
\[
 \frac{A+D}{|U|}\big(\exp(6kB/L)-1\big)<1/16.
\]
The square root of their product with constant term 1 has coefficients \(a_h\) with \(|a_h|\le2L^h\) by Cauchy's estimate. Also \(D_0^h a_h\in\mathbb Z\), since the product has coefficient denominators dividing \(U^2\) and \(4^l\binom{1/2}{l}\in\mathbb Z\). Put \(E(X)=|U|\sum_{h=0}^{s}a_h X^{s-h}\). For \(t>H\) the error \(|\sqrt{V_1(t)V_2(t)}-E(t)|\le4|U|L^{s+1}/t<D_0^{-s}\). The square root is an integer by (1), and \(D_0^s E(t)\) is integral, so equality holds.

For clarity, a uniform upper bound for every coefficient of \(D_0^{2s}(V_1V_2-E^2)\) is
\[
 (8s_0+5)C^2(4C^2 L)^{2s_0}.
\]
Indeed, at reversed index \(h\le2s\) the coefficient before denominator clearing is bounded by \(C^2\binom{2s}{h}B^h+4U^2(h+1)L^h\). Use \(\binom{2s}{h}B^h\le(2sB)^h\le L^h\) and \(D_0\le4C^2\). The displayed bound and \(4|U|L^{s+1}D_0^s\) are both below \(H\), using \(s_0=6k\), \(4C^2L=768kBC^3\), \(C\ge5\). A nonzero integer polynomial with root \(t\ne0\) has its lowest nonzero coefficient divisible by \(t\). Thus the residual is identically zero.

For \(j>0\), the valuation lemma makes \(V=A(R^3-\delta S^6)\) squarefree, with \(\delta=D/A\); a nonzero constant at \(j=0\) has no roots. Because \(V_1V_2\) is a square, their sets of simple roots coincide. Their equal leading coefficients give \(V_1=V_2\), as claimed.

**Corollary 2a.** Suppose in addition that the offsets \(c_i\) have pairwise distinct residues modulo one odd prime \(p\mid M\) with \(p>2k\). At most one unordered positive representation occurs at each \(b\), across **all** gcds. Thus
\[
                    R(N)\le 2^{1+\omega(M)} .
\]
Here \(M>1\) is cube-free, so \(N\) has no axial pair, and \(M\ne2\) excludes the diagonal.

To recover the actual supports from \(V\), put \(w=v_p(\delta)\ne0\). If \(w>0\), reduce \(V/A=R^3-\delta S^6\) modulo \(p\). Its reduction is \(R^3\), whose roots label \(J\) uniquely. Equality of \(V\) now determines \(S^6\) over \(\mathbb Q\), hence the monic \(S\). If \(w<0\), reduce \(-V/D=S^6-\delta^{-1}R^3\) instead and recover \(I\) first. Knowing \(I,J\) recovers \(g\) and \(u+v\). More generally, if residue classes coincide, the two reductions still determine the **number** of chosen indices in each residue class on their respective sides. This follows from root multiplicities of \(R^3\) or \(S^6\).

**Corollary 2b.** Without the distinct-residue condition, assume the uniform bound \(B_4\) for the number of rational points on a smooth projective curve of genus four over \(\mathbb Q\). Then at most \(B_4\) unordered positive pairs occur at a given \(b\), over all gcds, provided a prime \(p>2k\) divides \(M\). Indeed the common value \(w=V(t)/A\) is nonzero by (1). Every such pair gives a rational point
\[
                 (x,y)=(S(t),R(t)),\qquad y^3=\delta x^6+w .
\]
The map is injective by unique factorization of the distinct primes \(p_i\). The degree-three cover of the \(x\)-line has six simple branch points, all with index three, and three unramified geometric points over infinity. Riemann–Hurwitz gives \(2g-2=-6+12=6\). The uniformity assumption is a consequence of weak Bombieri–Lang. [Caporaso on fixed-genus uniformity](https://www.mat.uniroma3.it/users/caporaso/2003RemarksTRAN.pdf)

## When adding prime cubes preserves an entire fiber

There is a second way to handle every gcd which also works when all primes of \(M\) are small. In (1), if \(U/3\) is a positive rational square, any represented choice has \(j=0\). To see this, use the constant polynomial \(V_2=U\) in the product estimate. The value \(UV(t)=3U(u-v)^2\) is an integer square, so \(UV(X)\) is a polynomial square. For \(j>0\), at any index \(i\in J\) the value of \(V(-c_i)\) is \(-D S(-c_i)^6<0\). This contradicts \(U>0\). This argument only uses the leading coefficient and works even if a different congruence prevents an actual base pair at \(M\).

**Exact example.** Let \(M=1729=7\cdot13\cdot19\), let \(k\ge1\) be arbitrary, and let \(p_i=t+c_i\) be \(3k\) distinct primes coprime to \(3M\) satisfying the threshold above for \(e=3\). Write \(m=\prod_i p_i\). Then the complete list of unordered positive representations of \(1729m^3\) is
\[
                         \{m,12m\},\qquad \{9m,10m\}.
\]
Indeed, after degrees balance, the factor \(S(t)^6/R(t)^3\) lies between \(1/2\) and 2. Thus \(1729/2<b^3<8\cdot1729\), and the only divisors \(b\) of 1729 in this range are 13 and 19. Their values of \(U/3\) are \(121\) and \(1\). Every cluster prime therefore divides the coordinate gcd. Dividing by \(m\) gives precisely the two displayed base pairs by (1). There are no axial or diagonal pairs. In particular \(R(1729m^3)=4\) for every cluster size. At \(k=7\), each base sum \(b=13,19\) gives \(\binom{21}{7}=116{,}280\) candidate primitive supports. All pass the real size test at sufficiently large centers because \(b^3/1729\) is strictly between 1 and 4, and none gives an actual primitive pair.

**Theorem 3.** For each positive integer \(n_0\) there is an effectively selectable modulus \(L_0=L_0(n_0)\) with the following property. For every \(k\ge1\) and every set of \(3k\) distinct primes \(p_i=t+c_i\equiv1\bmod L_0\) coprime to \(3n_0\), \(0\le c_i\le B\), take
\[
                t>\big(6000kB(n_0^2+4n_0)^4\big)^{12k}.
\]
Every nonnegative representation of \(n_0(\prod_i p_i)^3\) is a scaling by \(\prod_i p_i\) of a nonnegative representation of \(n_0\). In particular their ordered counts agree. The modulus is independent of \(k,B,t\). For each fixed \(n_0,k\), infinitely many prime clusters satisfy these hypotheses.

If \(n_0=2s^3\), take \(L_0=1\). The theorem that three positive integer cubes in arithmetic progression are equal gives just the diagonal representation at both inputs. For the other cube-free parts, range over all \(h^3\mid n_0\), put \(M=n_0/h^3\), and range over \(b\mid M\). The leading coefficient \(U=4M/b-b^2\) is nonzero, since \(b^3=4M\) would give \(4n_0=(hb)^3\). For each \(U>0\) with \(3U\) nonsquare, choose a prime \(\ell\nmid 6n_0 U\) with \(\left(\frac{3U}{\ell}\right)=-1\). Such primes exist by the prime number theorem in arithmetic progressions for the nontrivial quadratic character of the corresponding quadratic field. Take \(L_0\) to be the product of the distinct chosen primes, with empty product 1. [Darmon–Merel, Main Theorem, part 1](https://www.math.mcgill.ca/darmon/pub/Articles/Research/18.Merel/paper.pdf#page=2)

For a positive representation let \(h\) be the part of its gcd supported on \(n_0\). After also removing the neutral cluster primes, the primitive pair has exactly the description (1) for this \(M\); the proof of degree balance requires only \(b\mid M\) and \(U\ne0\). The reverse-polynomial estimate on \(|z|\le1/L\) shows that \(V(t)\) has the sign of \(U\), so \(U>0\). If \(3U\) is a nonsquare, then \(3V(t)\equiv3U\bmod\ell\), since all \(p_i\equiv1\bmod\ell\). This contradicts (1). If \(3U\) is a square, use the constant-polynomial argument to obtain \(j=0\). In either case any actual representation has every cluster prime in its gcd. Axial pairs correspond exactly under scaling. For infinitude, apply the prime number theorem in the fixed progression \(1\bmod L_0\) in \([T,2T]\). Partition this interval into bins of length \(O_{n_0,k}(\log T)\), choosing the implied constant large enough that some bin contains \(3k\) primes. Their minimum may serve as \(t\), and the explicit threshold holds for all sufficiently large \(T\). The same existence argument gives the unrestricted-residue 1729 examples.

## Arithmetic checks

The verifier certifies squarefreeness for 210 integer polynomials by reduction at primes of good degree and contrasts them with a polynomial having a double root. It enumerates all divisors at two base inputs and three multiples. For a separate example with the first 21 primes congruent to \(1\bmod3\) above \(10^8\), it checks every one of the \(232{,}560\) size-seven choices for the two cofactor sums, by exact integer square roots. Every choice passes the real test and none passes the integer square test. This last input is below the stated Runge threshold, and only the primitive supports were enumerated at that size. The infinite-family conclusion follows from the proof. [Reproducible Python check](../code/check_829_tame_runge.py)
