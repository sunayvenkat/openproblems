# Prime divisors of a marked Pell index for four consecutive factors

Let \(T_i\) denote the Chebyshev polynomial with \(T_i(\cos\theta)=\cos(i\theta)\). For any integer \(v\ge2\), the condition \(4T_i(v)+5=y^2\) is impossible if any prime \(5\le p\le31\) divides \(i\). All nine prime exclusions are unconditional. Together with the elliptic calculations at 3 and 4, they imply that every marked index other than 1 or 2 has an odd prime factor and all of its odd prime factors are at least 37. [Luca and Walsh, pp. 282–283](https://hrcak.srce.hr/file/27924#page=2) · [Indices 3 and 4](indices.md) · [Degree 19](class19.md) · [Degree 23](class23.md) · [Degrees 29 and 31](class29-31.md)

## Descent for an odd prime

Take a prime \(p\ge5\) such that \(p^2\nmid 2^{p-1}-1\). Let \(h=2^{1/p}>0\) and suppose the ordinary class number of \(K=\mathbb Q(h)\) is odd. Write
\[
\gamma=2(h+h^{-1})=2h+h^{p-1}.
\]
We prove that \(4T_p(v)+5=y^2\) for \(v\ge2\) forces \(4v+\gamma\) to be a square in \(K\). The field-theoretic facts used are the odd-residue-characteristic quadratic ramification criterion, Hensel's lemma, and the Hilbert class field correspondence. [Milne, *Algebraic Number Theory*](https://www.jmilne.org/math/CourseNotes/ANT.pdf) · [Milne, *Class Field Theory*](https://www.jmilne.org/math/CourseNotes/CFT.pdf)

In fact \(v\) must be odd, since an even \(v\) makes \(T_p(v)\) even and the right-hand side would be \(5\bmod8\). Put \(W=4v\), \(D_p(X)=2T_p(X/2)\), and
\[
 f(W)=2^{p-1}\{2D_p(W/2)+5\}.
\]
The recurrence \(D_{j+1}(X)=X D_j(X)-D_{j-1}(X)\), \(D_0=2,\ D_1=X\), shows that \(f\) is a monic integral polynomial of degree \(p\). The identity \(D_p(a+a^{-1})=a^p+a^{-p}\) gives \(f(-\gamma)=0\). The element \(\gamma\) has trace zero and is positive at the real place, so it generates the prime-degree field \(K\). With \(\zeta\) a primitive \(p\)-th root of unity, write
\[
  \gamma_j=2(h\zeta^j+h^{-1}\zeta^{-j}),\qquad 0\le j<p.
\]
It follows that \(\prod_j(W+\gamma_j)=f(W)=2^{p-1}y^2\) is a rational square.

For a rational prime \(\ell\nmid 6p\), the roots of \(f\) have distinct reductions. Indeed the difference of two conjugates factors as
\[
  \gamma_i-\gamma_j=2h(\zeta^i-\zeta^j)
       (1-h^{-2}\zeta^{-i-j}).
\]
The first factor is a unit over such \(\ell\) for \(i\ne j\), and vanishing of the final factor would imply \(h^{2p}=4\equiv1\bmod\ell\). Thus \(\ell\nmid\operatorname{disc}(f)\). The factorization criterion in \(\mathbb Z[-\gamma]\) implies that at most one prime over \(\ell\) divides \(W+\gamma\), with residue degree one. Its valuation is even by the norm.

At 3, the discriminant of \(X^p-2\) is a 3-adic unit, so its factors describe the primes above 3. A root other than \(-1\) in the residue field has order \(2p\). Modulo 3 the reduction of \(\gamma\) is \(-h-h^{-1}\). If \(W+\gamma\) vanished at a prime with such a root, then \(h+h^{-1}\) would belong to \(\mathbb F_3\), putting \(h\) in \(\mathbb F_9^\times\). Its order would divide 8, contrary to \(2p\ge10\). The unique remaining prime corresponds to \(h=-1\) and has residue degree one. At 2 and \(p\), respectively, \(X^p-2\) and \((X+2)^p-2\) are Eisenstein. Hence each of these rational primes is totally ramified, with a single residue-degree-one prime. At every finite place the valuation of \(W+\gamma\) is therefore even.

At the dyadic prime take \(\nu(h)=1\), so \(\nu(2)=p\). The identity
\[
  \frac{W+\gamma}{h^{p-1}}=(1+h)^2+h^{p+1}(v-1)
\]
makes \(W+\gamma\) a local square. Indeed \(p-1\) is even, \(\nu(1+h)=0\), and the last summand has valuation at least \(2p+1>2\nu(2)\). At the real place \(W+\gamma>0\). Thus \(K(\sqrt{W+\gamma})/K\) is unramified at all finite places and split at all real places. The odd ordinary class number excludes a quadratic extension with these properties. Consequently there exists \(z\in\mathcal O_K\) with \(z^2=W+\gamma\).

## Integral trace and effective height bound

Set \(s=2\sqrt v\) and \(G=2(h+h^{-1})<5\), using \(1<h\le 2^{1/5}<6/5\). Then \(|\gamma_j|\le G<5\). For \(s^2\ge25\) write
\[
  z_j=\sigma_j s\sqrt{1+\gamma_j/s^2},\qquad
  \sigma_0=1,\qquad \sigma_j=\sigma_{p-j}\in\{-1,1\}.
\]
These are all the conjugates of \(z\), with the square root of positive real part and the overall sign fixed. Set \(c=\sum_j\sigma_j\) and \(S=\sum_j\sigma_j\gamma_j\). The identity
\[
\sqrt{1+w}-1-w/2=-\frac{w^2}{2(1+\sqrt{1+w})^2}
\]
gives \(\operatorname{Tr}(z)=cs+S/(2s)+R\) and \(|R|\le 25p/(2s^3)\). Since \(|c|\le p\) and \(|S|\le 5p\),
\[
\left|\big((\operatorname{Tr} z)^2-4c^2v\big)-cS\right|
 \ \le\ \frac{25p^2}{s^2}
      +\frac1{s^2}\left(\frac{5p}{2}+\frac{25p}{2s^2}\right)^2
 \ \le\ \frac{34p^2}{4v}.
\tag{1}
\]
The parenthesized expression on the left is an integer.

For a mixed sign pattern,
\[
   cS=cG A,\qquad
   A=1+\sum_{j=1}^{(p-1)/2}\sigma_j\, 2\cos(2\pi j/p).
\]
The number \(A\) is nonzero. If it vanished, the polynomial \(\sum_{j=0}^{p-1}\sigma_j X^j\) would be a scalar multiple of the \(p\)-th cyclotomic polynomial, making every sign equal. The integer \(c\) is odd. Since \(G\) generates \(K\), of degree \(p\), while \(A\) belongs to the real cyclotomic field of degree \((p-1)/2\), the two fields have trivial intersection and \(cGA\) is irrational. In particular the minimum distance \(\delta_p>0\) of these finitely many mixed limits to the nearest integer can be bounded effectively by real root isolation. For \(v>34p^2/(4\delta_p)\), (1) excludes every mixed pattern.

For the all-positive pattern \(S=0\). Once the upper bound in (1) is less than 1, it gives \((\operatorname{Tr}z)^2=4p^2v\), hence \(v\) is an integer square. Each conjugate of the algebraic integer \(z-2\sqrt v\) has absolute value
\[
 \frac{|\gamma_j|}{s|1+\sqrt{1+\gamma_j/s^2}|}<\frac5s\le1.
\]
Its norm is an integer of absolute value less than 1, so it vanishes. This contradicts \(z^2=4v+\gamma\).

## Verified primes

The table gives rational lower bounds on \(\delta_p\), the height at which (1) excludes all solutions, and the number of candidates remaining after congruence filters below that height. The count of exact square tests includes \(v=1\), which always gives \(y^2=9\). For every row it was the sole square. The local checks use only integer arithmetic. Every sign interval is obtained by verifying opposite polynomial signs at rational endpoints and accounting for all roots by degree. The real cyclotomic polynomial used is \(1+\sum_{j=1}^{(p-1)/2}D_j(X)\), which has the distinct roots \(2\cos(2\pi j/p)\). The modulus in the first congruence filter is \(8\cdot9\cdot5\cdot7\cdot11\), followed by eight readily checked prime moduli. [Reproducible verification](odd-index-traces.py)

| \(p\) | \(\delta_p\) exceeds | Height \(v\ge\) | Exact square tests below height | Class-number input |
|---:|---:|---:|---:|---|
| 5 | \(1/200\) | 100,000 | 88 | proved by explicit Minkowski generators |
| 7 | \(1/20\) | 10,000 | 7 | proved by explicit Minkowski generators |
| 11 | \(1/250\) | 300,000 | 85 | unconditional Magma computation |
| 13 | \(1/125\) | 200,000 | 45 | unconditional Magma computation |
| 17 | \(1/500\) | 1,250,000 | 306 | unconditional LMFDB record |
| 19 | \(1/3000\) | 10,000,000 | 3,311 | [unconditional explicit formula and 11,491 norm witnesses](class19.md) |
| 23 | \(1/3500\) | 16,000,000 | 3,667 | [unconditional relative explicit formula and 7,494 norm witnesses](class23.md) |
| 29 | \(1/26000\) | 190,000,000 | 43,551 | [relative explicit formula and 75,682 norm witnesses](class29-31.md) |
| 31 | \(1/21000\) | 175,000,000 | 39,867 | [relative explicit formula and 78,139 norm witnesses](class29-31.md) |

For \(p=7\), the polynomial discriminant bound \(7^7 2^6\) and signature \((1,3)\) give a Minkowski bound less than 92. The only rational primes small enough for a possible prime ideal of residue degree at least two are \(2,3,5,7\). The primes 2 and 7 are totally ramified. For \(\ell=3,5\) there is one linear factor and one degree-six factor because the seventh-power map is bijective on \(\mathbb F_\ell^\times\) and \(\operatorname{ord}_7(\ell)=6\). For every other prime \(\ell<92\) count the roots of \(X^7-2\) in \(\mathbb F_\ell\). There is at most one. The resulting twenty-one degree-one primes all have explicit principal generators, with norm checked by integer determinants. A separate direct test of all \(v\) from 2 to 9,999 confirms the sieve result. The analogous five-generator proof for \(p=5\), and its independent Jacobian descent, are given in the companion note. [Septic Minkowski and direct scan certificate](index7.py) · [Full quintic proof](indices.md)

For \(p=11,13\), the class groups were computed with Magma's unconditional default. For \(p=17\), the LMFDB records class number 1 without a GRH designation. Its degree-19 entry explicitly sets \(\texttt{used_grh}=\texttt{true}\). The independent degree-19 and degree-23 certificates above prove class number one using integral norms and Poitou's explicit formula. Both primes satisfy \(p^2\nmid 2^{p-1}-1\), as required by the descent. [Magma class-group input](odd-index-classes.m) · [Magma class-group record](odd-index-classes.xml) · [Magma unconditional defaults](https://magma.maths.usyd.edu.au/magma/handbook/text/416) · [Degree-17 field](https://www.lmfdb.org/NumberField/17.1.54214017802982966177103872.1) · [Degree-19 data](https://www.lmfdb.org/api/nf_fields/?label=19.1.518630842213417245507316350976.1&_fields=label,coeffs,class_number,used_grh&_format=json) · [Database reliability](https://www.lmfdb.org/NumberField/Reliability)

Finally \(T_{ab}=T_a\circ T_b\), and \(T_b(v)\) is an integer at least 2 for \(v\ge2\). Each prime exclusion therefore removes all multiples of that prime as Pell indices.

