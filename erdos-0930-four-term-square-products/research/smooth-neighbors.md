# Balancing indices within seven of a 5-smooth number

Let \(B(n)=n(n+1)(n+2)(n+3)\) and
\[
(3+\sqrt8)^j=U_j+V_j\sqrt8.
\]
For every pair \(n,m\) of positive integers with \(n+4\le m\) and \(B(n)B(m)\) square, one block starts at \((U_j-3)/2\) for a positive integer \(j\), called its balancing index.

**Theorem.** If \(\lvert j-2^a3^b5^c\rvert\le7\) for any nonnegative integers \(a,b,c\), then \((n,m)=(33,1680)\). The exponents can vary independently. Both block starts, the odd Pell index and the even Pell half-index are unrestricted. Equivalently, a second pair would require a prime greater than 5 in each of the fifteen positive integers from \(j-7\) through \(j+7\), whenever \(j>7\). [Exact integer certificate](smooth-neighbors.py)

For example, this excludes every \(j=15^a-2\), \(a\ge1\). These indices can have arbitrarily large least prime factor while lying arbitrarily far from a power of two. For any prescribed \(B\ge5\), take \(a\) divisible by \(q-1\) for every prime \(q\le B\) outside \(\{3,5\}\). Then \(15^a-2\) is \(-1\bmod q\) at those primes and \(-2\bmod3,5\). The permitted multiples of \(a\)'s common divisor have \(a\log_2 15\bmod1\) dense in \([0,1]\), since \(\log_2 15\) is irrational. Infinitely many values therefore lie in \([1/3,2/3]\), giving a distance from every power of two that tends to infinity. This proves that infinitely many excluded indices lie outside both earlier classifications by smoothness of \(j\) and proximity to powers of two. [Balancing indices with all prime factors at most 67](smooth-parameters.md) · [Indices near a power of two](binary-neighbors.md)

## A necessary exponent shared by all auxiliary fields

Write \(T_i\) for the first-kind Chebyshev polynomial and \(t\ge2\) for the fundamental positive integral Pell coordinate of the common squarefree part. The two blocks have marked indices \(2h,r\), with \(r\) odd, satisfying
\[
T_h(t)=V_j,\qquad 5+4T_r(t)=(2o+3)^2
\]
for the odd-index block start \(o\). The single-block exclusions give \(\gcd(rh,\prod_{p\le37}p)=1\), where the product is over primes. In particular \(h\) is odd. The second equation modulo 8 gives \(t\) odd. Then \(V_j\) is odd and \(V_{i+2}=6V_{i+1}-V_i,\ V_0=0,\ V_1=1\) makes \(j\) odd. [Luca and Walsh, pp. 282–285](https://hrcak.srce.hr/file/27924#page=2) · [Opposite parities of the marks](odd-pairs.md) · [Exclusions at 3 and 4](indices.md) · [Prime indices through 31](prime-indices.md) · [Degree 37](class37.md)

At an odd prime \(\ell\) put \(v=V_j\bmod\ell\), and take only \(v\ne\pm1\). The two eigenvalues \(z,z^{-1}\) with \(z+z^{-1}=2v\) belong to the split or norm-one cyclic group, of order
\[
G=\ell-\left(\frac{v^2-1}{\ell}\right).
\]
Use a field if every prime factor of \(G\) is at most 37. If \(u+u^{-1}=2t\), then \(u^h=z^{\pm1}\). The two possible groups intersect in \(\{1,-1\}\), so \(u\) belongs to the same group as \(z\). Since \(\gcd(h,G)=1\), their exact orders are the same integer \(d\). Every admissible pair satisfies
\[
5+4T_e(v)\ \text{is a square or zero modulo }\ell,\qquad
e\equiv r h^{-1}\pmod d,\qquad \gcd(e,d)=1. \tag{1}
\]
For any finite collection of fields, the same \(e\) works modulo the least common multiple of their orders. The orientation of the eigenvalue is immaterial because \(T_e(v)=(z^e+z^{-e})/2\). The program obtains \(d\) from \(G\) by successively removing prime factors whenever \(T_{d/p}(v)=1\). This criterion is exact since \(z^k+z^{-k}=2\) implies \((z^k-1)^2=0\) in a field.

## Periodicity in each independent exponent

For even \(N=2^a3^b5^c\), take generators \(S=(2,3,5)\) with \(a\ge1\), and the eight odd offsets \(s\in[-7,7]\). For odd \(N=3^b5^c\), take \(S=(3,5)\) and the seven even offsets \(s\in[-6,6]\). Thus \(j=N+s\) is odd in both cases.

Fix an onset \(A\) and a period \(E\) and put
\[
D=\gcd_{q\in S} q^A(q^E-1).
\]
For each \(q\in S\), every exponent \(a<A\) is treated separately as an exact value. For \(a\ge A\), the identity \(q^{a+E}\equiv q^a\bmod D\) reduces \(a\) to its representative in \([A,A+E)\). Varying the other exponents preserves this congruence after multiplication. In primes satisfying \((3+\sqrt8)^D=1\) in \(\mathbb F_\ell[X]/(X^2-8)\), all exponent tuples so represented give the same \(V_j\bmod\ell\). The construction supports independent lifts of every periodic coordinate when \(E\) increases to a multiple.

The first modulus is \(L=3\,603\,600\). All three generators satisfy \(q^{68}\equiv q^8\bmod L\). The certificate enumerates the full multiplicative orbit of the seed 2 or 1 modulo \(L\), adds the allowed offsets and runs (1) at the odd primes \(\ell\le5000\) satisfying \((3+\sqrt8)^L=1\). This initial stage uses several exponent moduli through \(360\,360\), using a field at a phase only for \(d\) dividing the phase and with the required prime factors of \(G\). The final phase of this initial stage uses ten primes listed in the checker. Each phase may choose its own common exponent, which preserves every genuine mark. It retains 6,857 even-\(N\) exponent tuples and 48 odd-\(N\) exponent tuples, counting offsets. [Initial phase calculation](mixed-density.py)

For \(A=8,\ E=60,120,240,720\), take the eligible primes \(\ell\le50\,000\) of period dividing \(D\). For each surviving tuple, start with the single residue modulo 1 and impose the successive tests (1). A new order \(d\) lifts each old residue from \(M\) to \(\operatorname{lcm}(M,d)\). Retain the units modulo \(d\) passing the square test, including the value zero in that test. Empty intersection excludes the entire tuple. When the next step would require more than 12,000 lifts the certificate retains the tuple. This cutoff and the reservation of \(j\equiv1,5\bmod D\) can only enlarge the survivor set.

| \(E\) | Eligible primes in the field pool | Even-\(N\) input | Even-\(N\) survivors | Odd-\(N\) input | Odd-\(N\) survivors |
|---:|---:|---:|---:|---:|---:|
| 60 | 229 | 6,857 | 23 | 48 | 13 |
| 120 | 252 | 35 | 27 | 16 | 15 |
| 240 | 337 | 41 | 22 | 20 | 16 |
| 720 | 543 | 40 | 17 | 28 | 11 |

Inputs at the next period count all lifts of each preceding survivor. The 13 even-\(N\) and 10 odd-\(N\) classes whose exponents are all below 8 give only the literal integers \(j=-1,1,5\). The remaining five classes each have just one variable exponent.

| \(j\) | Exponent representatives in \([8,728)\), modulo 720 | Prime cutoff for the last test | Number of fields | Survivors |
|---|---|---:|---:|---:|
| \(2^a-7\) | \(183,363,543,723\) | 200,000 | 919 | 0 |
| \(5^c-6\) | \(721\) | 50,000 | 586 | 0 |

Here the other generator exponents are exactly zero. Every exponent in a remaining class is at least 20, so the last test uses \(D=q^{20}(q^{720}-1)\) with the single generator \(q\). All five exponent intersections are empty. The earlier power-of-two certificate independently excludes the first four classes with a different modulus and a smaller allowable group-prime set. [Reproduce the counts and five final intersections](smooth-neighbors.py) · [Independent check for the power-of-two classes](binary-neighbors.py)

At \(j=1\) the even block would start at zero. At \(j=5\), \((U_5,V_5)=(3363,1189)\). Here \(h=1\), since any allowed \(h>1\) satisfies \(h\ge41\) and \(T_h(2)\ge T_6(2)=1351>1189\). The even block starts at 1680 and \(5+4\cdot1189=69^2\) gives the odd start 33. Every odd mark in this class has \(3\mid 2o+3\), since \(1189\equiv1\bmod3\) and \(T_r(1)=1\). Luca and Walsh's uniqueness result in their \(3\mid X\) case gives the unique odd partner. The negative control \(j=-1\) lies outside the positive parametrization. [Luca and Walsh, pp. 284–285](https://hrcak.srce.hr/file/27924#page=4) · [Bauer and Bennett, §4](https://personal.math.ubc.ca/~bennett/Erdos-Graham.pdf#page=4)

The cited primary papers investigate coincident squarefree parts and the known four-term example. Their stated classifications concern different parameters. The calculation above restricts how close the balancing index of a second pair can be to an arbitrary 5-smooth number. Global four-term uniqueness remains open. [Erdős problem 930](https://conjectures.io/problems/erdos930-erdos-930) · [ErdősProblems.ai entry](https://erdosproblems.ai/wiki/problems/diophantine_problems/E0930)
