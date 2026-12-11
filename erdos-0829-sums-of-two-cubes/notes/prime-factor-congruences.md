# When one prime determines a representation by two cubes

Let \(R(n)\) count ordered representations of \(n\) by two nonnegative cubes. An integer whose prime factors meet the following residue test has at most **one unordered representation**. The test can work when every one of exponentially many possible values of the sum of the cube bases passes the discriminant test at every prime factor of \(n\).

## Decoding with powers of three

Write \(n=Pp_1\cdots p_h\), with all primes distinct and congruent to one modulo three and \(h\ge1\). In \(\mathbb Z[\omega]\), where \(\omega^2+\omega+1=0\), choose generators \(P=\pi_0\bar\pi_0\), \(p_j=\pi_j\bar\pi_j\). Reduce at \(\pi_0\), and let \(L:\mathbb F_P^\times\to\mathbb Z/3^h\mathbb Z\) be discrete logarithm to a primitive root followed by reduction. Suppose \(3^{h+1}\mid P-1\). Put

\[
 X_j=L(\pi_j),\qquad Y_j=L(\bar\pi_j).
\]

**Theorem.** If, after reordering the primes, \(X_j,Y_j\equiv0\pmod{3^{j-1}}\) and \(X_j-Y_j\not\equiv0\pmod{3^j}\) for \(1\le j\le h\), then \(R(n)\le2\). The theorem gives a finite procedure to find the only possible sum \(a+b\). More generally, suppose \(u\) further distinct split primes occur to the first power, with no restrictions on their residues. Then \(R(n)\le6\cdot3^u\).

**Proof.** For a representation put \(s=a+b\) and \(\alpha=a+\omega b\). We have

\[
 n=s\alpha\bar\alpha,\qquad s+\omega\alpha+\bar\omega\bar\alpha=0.
\]

Square-freeness forces \(\gcd(a,b)=1\). At any prime factor, precisely one of \(s,\alpha,\bar\alpha\) vanishes at the chosen prime above it. Indeed any common prime of the linear factors divides \(3ab\), and all the primes of \(n\) are split and exceed three. Give \(p_j\) letter \(0\) when it occurs in \(s\), letter \(+\) when \(\pi_j\mid\alpha\), and letter \(-\) when \(\bar\pi_j\mid\alpha\). These letters give the factorization of \(\alpha\) up to the six units. Each unit has logarithm zero modulo \(3^h\) since \(6\cdot3^h\mid P-1\).

For each of the three possible letters at \(P\), reduce the linear identity modulo \(\pi_0\). The two surviving terms have ratio \(-1\). In their logarithmic equation the contributions at \(p_j\), in letter order \(0,+,-\), are

| Letter at \(P\) | Ratio, up to a unit | Three contributions at \(p_j\) |
| --- | --- | --- |
| \(0\) | \(\alpha/\bar\alpha\) | \(0,\ X_j-Y_j,\ Y_j-X_j\) |
| \(+\) | \(s/\bar\alpha\) | \(X_j+Y_j,\ -Y_j,\ -X_j\) |
| \(-\) | \(s/\alpha\) | \(X_j+Y_j,\ -X_j,\ -Y_j\) |

The first row has no contribution at \(P\). Each of the other rows has the fixed contribution \(-L(\bar\pi_0)\). In the third row \(\alpha\) contains \(\bar\pi_0\). All the displayed logarithms are taken only on units at \(\pi_0\).

In any row the three entries in column \(j\) are multiples of \(3^{j-1}\) with **all three different** residues modulo \(3^j\). For the second and third rows this follows because, after division by \(3^{j-1}\), any difference reduces modulo three to \(\pm(X_j-Y_j)/3^{j-1}\). Consequently the first digit determines the first letter, the next digit determines the next letter after subtracting the known contribution, and so on. Equivalently, at the first different column two words give different total logarithms. All \(3^h\) words have distinct totals.

In the first row the unique possible solution has every letter zero and hence \(s=n\), impossible since \(s^3\le4n\) and \(n>2\). The other two rows are interchanged by conjugating all the choices, so they yield the same \(s\). Given this \(s\), there is at most one unordered pair because \((a-b)^2=(4n/s-s^2)/3\). The test succeeds with a representation precisely when the last expression is a nonnegative integer square whose root has the same parity as \(s\) and is at most \(s\). With \(u\) extra primes, fix their \(3^u\) assignments first and allow all three rows. Each resulting \(s\) gives at most two ordered pairs. This proves both bounds.

For example \(49\,840\,689\,463=163\cdot3847\cdot61\cdot1303=167^3+3680^3\). With the primitive root \(2\bmod163\), take \(\omega\) to its image \(2^{54}\) and choose \(63+2\omega,\ 9+4\omega,\ 41+14\omega\), respectively. Their pairs of full discrete logarithms are \((143,4),(87,153),(117,126)\). The three columns distinguish the three successive digits. The only possible \(s\) is \(3847\). [Exact finite checks](../code/check_829_prime_congruences.mjs)

## Many candidate divisors pass all the local square tests

**Theorem.** There are infinitely many square-free \(n\) supported on primes \(1\bmod72\) with \(R(n)=0\) and at least

\[
 \exp\!\left(c\sqrt{\frac{\log n}{\log\log n}}\right)
\]

distinct divisors \(s\in[1.1n^{1/3},1.3n^{1/3}]\) such that \(\Delta_s=(4n/s-s^2)/3\) is a positive integer and a unit square in \(\mathbb Z_q\) for **every** prime \(q\mid n\) and every prime \(q\le c'\sqrt{\log n/\log\log n}\). The constants are positive and absolute. One prime factor of each \(n\) certifies the absence of representations using the preceding table.

**Prescribing the residues.** Let \(h=3m\) tend to infinity and set \(M=72\prod_{5\le q\le h,\ q\ {\rm prime}}q\), so \(\log M=O(h)\). By Linnik's theorem choose \(P\equiv1\bmod{\rm lcm}(M,3^{h+1})\) with \(\log P=O(h)\). This also gives \(P>h\). Choose \(\pi_0\) and the primitive root in the theorem. Prescribe \(Y_1=-L(\bar\pi_0)\), \(X_1=Y_1+1\), and \(Y_j=0,\ X_j=3^{j-1}\) for \(2\le j\le h\), all modulo \(3^h\). Then in the \(+\) row the unique possibility is the word consisting entirely of \(+\), because its total, including the term at \(P\), is zero. Its sum is \(s=1\), and the conjugate row gives the same sum. The \(0\) row gives \(s=n\). Neither sum can represent \(n>2\). [Linnik's original theorem](https://www.mathnet.ru/php/archive.phtml?jrnid=sm&option_lang=eng&paperid=6196&wshow=paper)

Lift each prescribed logarithm to an even exponent modulo \(P-1\), which is possible since \(2\) and \(3^h\) are coprime. By the Chinese remainder theorem one can prescribe \(\pi_j\bmod MP\) with \(\pi_j\equiv1\bmod M\) and these prescribed residues at the two primes over \(P\). The second residue is identified with \(\bar\pi_j\bmod\pi_0\) by conjugation. Such a generator has norm \(p_j\equiv1\bmod M\), a quadratic residue modulo \(P\).

**Primes in the required intervals.** Put \(Y=\exp(C h\log h)\) for a sufficiently large absolute \(C\), and \(\eta=1/(100h)\). Choose \(p_1\) in \([Z,(1+\eta)Z]\) for \(Z=(5/4)\sqrt P\,Y\), and choose \(p_2,\ldots,p_h\) in \([Y,(1+\eta)Y]\). Each prescribed residue class supplies \(Y^{1-o(1)}\) rational primes in its interval, uniformly in the \(h\) classes. Here are details for the required uniformity.

In the ray class field of \(K=\mathbb Q(\omega)\) of modulus \(MP\), the group order and the largest character conductor norm \(\mathcal Q\) are at most \((MP)^2=\exp(O(h))\). Since the ordinary class number is one, an integral prime ideal in the ray class of a prescribed generator has a generator with the prescribed residue. Apply Theorem 1.4 of Thorner and Zaman to this abelian extension over the fixed field \(K\). In the notation of that theorem the two relative errors at either endpoint \(x\) are bounded by \(O(h^{-4})\) upon taking \(C\) large. Indeed \(\log x\asymp Ch\log h\) and the logarithm of the conductor parameter in that theorem is \(O_K(1+\log\mathcal Q)=O(h)\). The change of the main term on \([x,(1+\eta)x]\) is at least a constant times \(\eta\) times the main term at \(x\). In the only subtractive case, write \(F(x)={\rm Li}(x)-{\rm Li}(x^\beta)\). Then \(F(x)\le x(1-x^{\beta-1})/(\beta\log x)\), and \(F'(t)=(1-t^{\beta-1})/\log t\). The exceptional zero has \(\beta>1/2\) in the range where it is relevant. The same estimates give \(F((1+\eta)x)=O(F(x))\) there, since \(1-\exp(-u)\) is concave and \(\log((1+\eta)x)/\log x=1+O(\eta/\log x)\). The additive and zero-free cases follow from the ordinary logarithmic integral.

Stark's bound in their Theorem 3.3 gives \(1-\beta\ge\exp(-O(h))\) since the base field is fixed. Thus the interval count, including the reciprocal ray class number, is \(\gg x\exp(-O(h))/(h\log x)\). Degree-two primes contribute \(O(\sqrt x)\), and each rational prime has at most two degree-one prime ideals. This gives the claimed supply. [Thorner and Zaman, Theorems 1.4 and 3.3](https://msp.org/ant/2019/13-5/ant-v13-n5-p02-s.pdf)

**Pairwise quadratic residues.** We may choose the primes from their respective pools so that all pairwise Legendre symbols equal \(+1\). At each step require a prospective prime \(q\) to leave at least one third of each future pool \(B\) with \((p/q)=+1\). All primes are \(1\bmod4\), so the condition is symmetric. For a pool \(B\) of size at least \(Y^{0.9}\), Heath-Brown's quadratic large sieve gives

\[
 \sum_{\substack{q\le V\\q\ {\rm odd\ squarefree}}}
 \left|\sum_{p\in B}\left(\frac{p}{q}\right)\right|^2
 \ll_\epsilon V^{1+2\epsilon}|B|,
 \qquad V=2Z=Y^{1+o(1)} .
\]

Except at \(O_\epsilon(V^{1+2\epsilon}/|B|)\) primes \(q\) the inner sum has absolute value below \(|B|/4\), which leaves the desired third even after excluding \(p=q\). With \(\epsilon=1/100\) the union of the exceptions for all \(h\) future pools has size \(<Y^{1/2}\) for large \(h\). After any \(h\) restrictions the initial pools still have size \(3^{-h}Y^{1-o(1)}\ge Y^{0.9}\). Greedy choice therefore works. The imposed square norm modulo \(P\) supplies the same condition between \(P\) and each \(p_j\). [Heath-Brown, Theorem 1](https://matwbn.icm.edu.pl/ksiazki/aa/aa72/aa7234.pdf)

**The divisors.** Take \(s\) to be the product of any \(m\) of the \(p_j\) including \(p_1\). The ratio \(s/n^{1/3}\) lies between \((5/4)^{2/3}(1+\eta)^{-h/3}\) and \((5/4)^{2/3}(1+\eta)^{h/3}\), hence between \(1.1\) and \(1.3\). There are \(\binom{h-1}{m-1}=\exp(\Theta(h))\) choices. The discriminant is positive. If \(q\mid n/s\), it is \(-s^2/3\bmod q\), a nonzero square since \(q\equiv1\bmod3\). If \(q\mid s\), it is \(4(n/s)/3\bmod q\), a nonzero square since \(3\) and all complementary prime factors are squares modulo \(q\). At \(q\le h\), \(n\equiv s\equiv1\bmod M\) gives a unit square as well, including \(1\bmod8\) at two and \(1\bmod3\) at three. Hensel lifting proves the local assertions. Finally \(\log n=\Theta(h^2\log h)\). This proves the theorem.

For a finite witness take \(P=17497\) with primitive root \(5\), and multiply it by the six primes

\[
 6614074863446761,\quad40002332535721,\quad40066136565121,\quad
 40010367747601,\quad40065326017201,\quad40023433922761 .
\]

The product has 89 decimal digits. Multiplying the first prime in the list by each of the last five gives five qualifying divisors. Their discriminants pass the square tests at \(2,3,5\) and at all seven prime factors. In each of the three rows all \(729\) words yield different residues. The only sums the rows permit are \(n\) and \(1\). The verifier also exhausts all 128 divisors and certifies the primality of every factor with an element of full multiplicative order. [Exact finite checks](../code/check_829_prime_congruences.mjs)

## When the first cubic descent admits exponentially many classes

There are also infinitely many square-free \(t=Pp_1\cdots p_h\) with \(R(t)=R(t^2)=0\) for which the cubic-residue matrix on \(h+1\) primes has rank **exactly one**, and the indicated rational \(3\)-isogeny Selmer group has dimension \(h\). Here \(h\gg\sqrt{\log t/\log\log t}\). For \(n=t^2\) at least \(\exp(c\sqrt{\log n/\log\log n})\) distinct divisors in \([1.3n^{1/3},1.4n^{1/3}]\) pass the positive discriminant test at every prime dividing \(n\) and all primes up to \(c'\sqrt{\log n/\log\log n}\). For each such divisor at least one assignment of the prime factors also passes *all* equations of the first cubic-residue matrix. The one-prime higher-power test still excludes every representation.

Use the residue classes modulo \(MP\) from the square-free construction and take \(\pi_0\) primary, so \(\pi_0\equiv1\bmod3\). For this construction \(p_2\) occupies the enlarged interval \([Z,(1+\eta)Z]\) and every other \(p_j\) occupies the ordinary interval. Choose the primes so that \(p_j\) is a cube modulo \(p_i\) for **all distinct** \(i,j\) between \(1\) and \(h\).

Choose one primary generator for each rational prime in each pool, compatible with its ray class. For two different rational primes with chosen generators \(\pi,\lambda\), write \(U=(\pi/\lambda)_3\), \(V=(\bar\pi/\lambda)_3\). Cubic reciprocity gives

\[
 (N\pi/\lambda)_3=UV,\qquad (N\lambda/\pi)_3=U/V .
\]

Thus the two rational cubic-residue conditions are equivalent to \(U=V=1\). Test this by \(9^{-1}\sum_{a,b=0}^2U^a V^b\). If \(B\) is a future pool of generators, each of the eight nonconstant character sums \(S_{a,b}(\lambda)=\sum_{\pi\in B}U^aV^b\) has

\[
 \sum_{\lambda}|S_{a,b}(\lambda)|^2
       \ll_\epsilon W^{3/2+\epsilon}|B|,\qquad W=2Z=Y^{1+o(1)} .
\]

The outer sum may be restricted to one chosen generator per rational prime of norm at most \(W\). If just one exponent is nonzero, the cubic large sieve over the Eisenstein integers gives \(W^{4/3+\epsilon}|B|\), also for the conjugated input or character. When \(a=b\ne0\), the product is a character of the rational integer \(N\pi\). The cubic Dirichlet large sieve of Baier and Young gives \(W^{3/2+\epsilon}|B|\) by its term \(Q^{4/3}+Q^{1/2}M\). For \(a=-b\ne0\), reciprocity makes this a character of \(N\lambda\) indexed by \(\pi\). The dual form of the same inequality applies, with complex conjugation if needed. Dyadic subdivision costs at most logarithmic factors, absorbed in \(\epsilon\). Terms with equal underlying prime can be discarded at cost \(O(1)\) in each inner sum. [Heath-Brown, Theorem 2](https://ora.ox.ac.uk/objects/uuid%3A16c3966e-61cb-499d-839c-559b3794fcff) · [Baier and Young, Theorem 1.4](https://arxiv.org/abs/0804.2233)

For \(|B|\ge Y^{0.9}\), at most \(O_\epsilon(W^{3/2+\epsilon}/|B|)\) choices of \(\lambda\) have any of the eight sums larger in absolute value than \(|B|/20\). Every other choice retains at least \(|B|/20\) compatible primes for large \(h\). The union of the bad choices over all future pools is \(<Y^{0.8}\). After \(h\) selections \(20^{-h}Y^{1-o(1)}\ge Y^{0.9}\), so the same greedy procedure proves the claim.

Let \(A\) have off-diagonal entries \(c_i(p_j)\), defined by \((p_j/\pi_i)_3=\omega^{c_i(p_j)}\), and choose its diagonal so its rows sum to zero. Include \(P\) as index \(0\). All entries between distinct \(p_j\) vanish. Reciprocity gives \(c_0(p_j)=c_0(\pi_j)+c_0(\bar\pi_j)\) and \(c_j(P)=c_0(\pi_j)-c_0(\bar\pi_j)\). Both vanish for \(j\ge2\). The primary \(\pi_0,\bar\pi_0\) are mutual cubes by reciprocity and conjugation, so \(Y_1=-L(\bar\pi_0)\equiv0\bmod3\). Thus \(c_0(p_1)=c_1(P)\ne0\). The matrix is supported on indices \(0,1\), its two-by-two block is symmetric with row sums zero and its rank is one. All primes are \(1\bmod9\). Local descent therefore identifies the Selmer group for \(\psi:E_{-432t^2}\to E_{16t^2}\), \(E_b:y^2=x^3+b\), with the full \(h\)-dimensional kernel of \(A\). [Local calculation of this isogeny Selmer group](cubic-residue-matrix.md)

The one-prime computation gives \(R(t)=0\). For \(t^2\), still cube-free, the prime exponents in each letter are two, so every entry of the decoding table, including the fixed contribution, doubles. This preserves uniqueness modulo \(3^h\). The only possible sums are \(1,t^2\), proving \(R(t^2)=0\). Form \(s_0\) from \(h/3\) primes **including \(p_2\) and excluding \(p_1,P\)** and put \(s=s_0^2\). There are \(\binom{h-2}{h/3-1}=\exp(\Theta(h))\) such divisors. The ratio \(s/(t^2)^{1/3}\) lies between \((5/4)^{4/3}(1+\eta)^{-2h/3}\) and \((5/4)^{4/3}(1+\eta)^{2h/3}\), inside the claimed interval. Now \(t^2/s\) is already a square. Every \(q\mid s\) gives the unit square \(4(t^2/s)/3\bmod q\) since \(q\equiv1\bmod12\). The other prime tests follow as before.

The first matrix for \(t^2\) is \(2A^{\mathsf T}\). Its right-hand side is zero since all primes are \(1\bmod9\). Its only condition is \(w_P=w_1\). Give these two primes the same nonzero letter, give the factors of \(s_0\) letter zero and choose either sign at all the remaining primes. This produces the asserted matrix-compatible assignments for every divisor.

For a finite check take \(P=1297\) and \((p_1,p_2,p_3)=(40036841281,1802378185561,40047590521)\). The matrix has rank one and nullity three. The word with nonzero letters at \(P,p_1,p_3\) and zero at \(p_2\) can pass this matrix. For \(n=t^2\) the discriminant at \(s=p_2^2\) is a unit square at every prime factor and at two and three. The higher-power test excludes this \(s\). Direct enumeration of all \(81\) divisors independently gives \(R(t^2)=0\). [Exact matrix and divisor checks](../code/check_829_prime_congruences.mjs)

## Scope

The uniqueness criterion requires residue classes at successive powers of three in one \(\mathbb F_P^\times\). Arbitrary factorizations can have \(v_3(P-1)=1\) at every prime. The construction shows how a surviving real interval and many independent local square tests can coexist with empty representation sets. A uniform estimate on factorizations without the succession of distinct residues would still be needed for Erdős 829.
