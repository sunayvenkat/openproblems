# Four-term square products with an unrestricted partner

## Which pairs can have a first start at most one hundred million?

### Takeaway

**For every \(1\le n\le10^8\) and every integer \(m\ge n+4\), the only square product \(B_4(n)B_4(m)\) occurs at \((33,1680)\).** There is no upper bound on \(m\). The new finite-field argument removes all odd-index starts through \(10^8\) except 33, irrespective of their fundamental trace. [Standard-library certificate, option \(\texttt{--local-only}\)](mixed-search.py)

### Cited findings

- For \(H(n)=n^2+3n+1\), one has \(B_4(n)=H(n)^2-1\). A positive block in square class \(d\) has \(H(n)=T_s(a)\), where \(a>1\) is the fundamental integral Pell trace and \(T_s\) is a Chebyshev polynomial. Luca and Walsh prove that each square class supports at most one even-index block. [Luca–Walsh, pp. 282–283](https://hrcak.srce.hr/file/27924)
- Every square class also supports at most one odd-index block by the companion simultaneous-approximation argument. No marked index is divisible by 3 or 4. The latter two exclusions use known integral points on two elliptic curves and require no new higher-degree number-field computation. [Odd-index uniqueness](odd-pairs.md) · [Cubic and quartic cases](indices.md) · [LMFDB 216.a1](https://www.lmfdb.org/EllipticCurve/Q/216a1/)
- The previously published complete gap range is \(4\le m-n\le10^6\), with the same single pair. [Tengely, Theorem 2](https://shrek.unideb.hu/~tengely/ErdosGraham-I.pdf)

### Inferences

Any pair must have odd index \(s\) and even index \(2h\) in the same field. The exclusions of 3 and 4 give \(\gcd(6,s)=\gcd(6,h)=1\). At the even block,
\[
(2b+3)^2=4T_{2h}(a)+5=8T_h(a)^2+1.
\]
Put \(V_j+W_j\sqrt8=(3+\sqrt8)^j\). Then \(T_h(a)=W_j\) and \(b=(V_j-3)/2\). Since the odd block gives an odd \(T_s(a)\), the fundamental trace \(a\) is odd. Therefore \(W_j\) is odd and \(j\) is odd. This leaves four positive integers linked by \(H(o)=T_s(a)\), \(W_j=T_h(a)\), where \(o\) denotes the odd block's start. [Pell setup](search.md)

**Unrestricted modular test.** For each odd prime \(p\) use both cyclic groups \(G_-=\mathbb F_p^\times\), of order \(p-1\), and \(G_+=\ker(\operatorname{Norm}_{\mathbb F_{p^2}/\mathbb F_p})\), of order \(p+1\). Some \(\lambda\) in one of these groups satisfies \(a=(\lambda+\lambda^{-1})/2\bmod p\), including \(\lambda=\pm1\) in the degenerate cases. The traces of \(\lambda^s\) and \(\lambda^h\) are respectively \(H(o)\) and \(W_j\), using half-traces throughout. Taking a power prime to 6 preserves the 2-part and the 3-part of the element's order. Hence \(H(o)\) and \(W_j\) must occur in the same group with the same 2- and 3-parts of their orders. [Certificate](mixed-search.py)

All allowable odd-\(j\) residues of \(W_j\) are given by iterating the odd subsequence with starting values \(W_1=1,\ W_3=35\) and multiplier 34, subtracting the preceding term. For each group of order \(G\), write \(S=2^{v_2(G)}3^{v_3(G)}\). At the \(i\)-th power of a generator, the required part of the order is \(S/\gcd(S,i)\). Mark that class when its half-trace occurs among the odd-\(j\) residues. Permit a start \(o\bmod p\) only when \(H(o)\) belongs to a marked class in at least one group. Testing the prime divisors of \(G\) certifies the generator's order. At every prime through 41 the program compares this method to exhaustive calculation over all possible fundamental half-traces and admissible powers. [Finite-field verifier](mixed-search.py)

Exactly 59 primes through 997 impose restrictions. On \(1\le o\le10^8\) these leave 661 possibilities. Continuing through \(p=7681\) leaves precisely \(o=33\). Each modulus covers the entire permitted orbit of \(s,h,j\). The known even partner of 33 is 1680, and uniqueness of the even mark in that field excludes another one. If instead the earlier block is even-indexed and starts at most \(10^8\), the Pell recurrence gives \(2\le j\le11\). Even \(j\) are excluded by parity. For \(j=3,7,9,11\), respectively, \(W_j\) is zero modulo \(7,13,7,23\). Its eigenvalue then has order 4 in groups of respective orders \(8,12,8,24\). All four orders are coprime to \(h\). Thus the fundamental eigenvalue has order 4, and every odd-index trace vanishes modulo that prime. It would follow that \((2o+3)^2\equiv5\), a nonsquare in all four cases. The remaining \(j=5\) gives the known field. These two cases prove the stated theorem. [Local enumeration](mixed-search.py) · [All-height even parameters](search.md) · [Bauer–Bennett's known pair](https://www.math.ubc.ca/~bennett/Erdos-Graham.pdf)

### Gaps

Every possible second pair now has both starts above \(10^8\). Finite-prime sieves retain periodic classes containing arbitrarily large integers. [Certificate](mixed-search.py)

## Which local restrictions apply to every mixed pair?

### Takeaway

**The largest positive integer dividing both block products in every mixed pair is exactly \(B_4(33)=1,413,720\).** In fact this integer divides \(a^2-1\) for the associated fundamental Pell trace. The congruences from primes through 997 permit less than \(0.000006515432\) of all residue classes for the odd block's start. [Exact residue calculation](mixed-search.py) · [Known pair](https://www.math.ubc.ca/~bennett/Erdos-Graham.pdf)

### Cited findings

- The program computes the fraction of permissible classes by multiplying their individual fractions. The moduli are distinct primes, so the Chinese remainder theorem gives the exact product. Its value multiplied by \(10^{15}\), then rounded down, is \(6515431007\). This is a proportion of residue classes allowed by these specific primes. [Certificate](mixed-search.py)
- If the prime-17 index exclusion is used, both \(s\) and \(h\) are prime to 17. The common-prime obstruction itself uses only coprimality to 6. [Prime-index exclusions](prime-indices.md)

### Inferences

**Proof of the universal divisor.** A mixed pair has \(3\nmid j\). Indeed \(3\mid j\) gives \(7\mid W_j\) because \(W_3=35\) divides \(W_j\), and the local trace-zero argument above at 7 applies. Thus \(\gcd(j,6)=1\). The multiplier 34 for the odd subsequence, with \(W_1=1,\ W_3=35\), gives the following periodic lists. In the first two rows the order in the displayed list corresponds to odd \(j\bmod6\), in the third to odd \(j\bmod12\), and in the fourth to odd \(j\bmod8\). [Exact residue recurrence](mixed-search.py)

| \(p\) | \(W_j\bmod p\) on successive odd \(j\), starting at 1 | \(p-1,p+1\) |
|---:|---|---|
| 5 | \(1,0,-1\) | \(4,6\) |
| 7 | \(1,0,-1\) | \(6,8\) |
| 11 | \(1,2,1,-1,-2,-1\) | \(10,12\) |
| 17 | \(1,1,-1,-1\) | \(16,18\) |

Removing \(3\mid j\) leaves only \(W_j\equiv\pm1\) at every displayed prime. The established exclusion of marked indices divisible by 5 gives \(\gcd(h,30)=1\). Thus raising to \(h\) is an automorphism in either possible group of each displayed order. The half-trace \(W_j=\pm1\) forces \(\lambda^h=\pm1\), whence \(\lambda=\pm1\) and \(a^2\equiv1\bmod p\). At 3, the same odd subsequence gives \(W_j\equiv1,-1,1,-1,\ldots\bmod9\). The stronger cube divisibility \(27\mid a^2-1\) follows from \(3\nmid j\) and the valuation identities below. Also \(8\mid a^2-1\) for every odd \(a\). Therefore
\[
 2^3\cdot3^3\cdot5\cdot7\cdot11\cdot17=B_4(33)\ \mid\ a^2-1.
\]
The identity \(T_i(a)^2-1=(a^2-1)U_{i-1}(a)^2\) gives the divisor for both blocks. The known pair contains \(B_4(33)\) itself, which proves maximality. In particular every odd start \(o\) lies in \(\{0,-1,-2,-3\}\bmod p\) for all four primes, while its even partner \(b\) lies in \(\{0,-3\}\bmod p\). [Prime-5 index exclusion](indices.md) · [Known pair](https://www.math.ubc.ca/~bennett/Erdos-Graham.pdf)

The Pell sequence itself has the fixed divisor
\[
 \gcd_{\substack{j>1\\(j,6)=1}} (W_j^2-1)
 =W_4W_6=204\cdot6930=B_4(33).
\]
Indeed \(W_j^2-1=W_{j-1}W_{j+1}\). One of \(j-1,j+1\) is divisible by 4 and one by 6. If they are different members, use \(W_r\mid W_{kr}\). If they coincide, use \(\operatorname{lcm}(W_4,W_6)\mid W_{12}\), \(W_2\mid W_{j\mp1}\) on the other member, and \(\gcd(W_4,W_6)=W_2=6\). Equality is attained at \(j=5\). Also \(T_i(a)\equiv a\pmod{a^2-1}\) for odd \(i\) and \(T_i(a)\equiv1\pmod{a^2-1}\) for even \(i\), by the defining recurrence. Consequently \(B_4(33)\mid b(b+3)\) at the even block and \(H(o)\equiv W_j\equiv a\bmod B_4(33)\) at its odd partner. [Trace and Pell recurrences](mixed-search.py)

Two of the factors stay together even within the product. Put \(A=H(o)\). The same recurrence gives \(W_j\equiv j\bmod8\) for odd \(j\). Modulo 27, the sign of \(W_j\equiv\pm1\) at \((j,6)=1\) is determined by its value modulo 3. It is positive for \(j\equiv1\bmod4\) and negative for \(j\equiv3\bmod4\). The row at 11 has the identical sign rule, and modulo 4 we have \(A\equiv j\). Therefore \(1188=4\cdot27\cdot11\) divides \(A-1=o(o+3)\) or \(A+1=(o+1)(o+2)\). The identical rows at 5 and 7 show that 35 also divides one of those two integers. Its sign is positive at \(j\equiv1\bmod6\). The row at 17 and \(A\equiv j\bmod8\) give \(A\equiv\left(\frac{-2}{A}\right)\bmod17\), with the Jacobi symbol of positive odd denominator. [Exact residue recurrence](mixed-search.py)

The following individual-prime restrictions use only indices coprime to 6 and the oddness of \(j\). The additional \(3\nmid j\) and index-5 arguments above further shrink some rows. [Exact residue calculation](mixed-search.py)

| Prime | Forbidden residues of the odd block's start |
|---:|---|
| 7 | \(1,2,3\) |
| 11 | \(1,2,3,5,6,7\) |
| 13 | \(2,5,8\) |
| 17 | \(1,2,\ldots,13\) |
| 19 | \(4,12\) |
| 23 | \(3,6,14,17\) |

For 7 the odd Pell residues are \(0,\pm1\). If \(o\equiv1,3\bmod7\), \(H(o)=5\bmod7\) has eigenvalue of order 8. If \(o\equiv2\bmod7\), \(H(o)=4\bmod7\) has eigenvalue of order 6. The corresponding eigenvalue order of \(W_j\) would also have to be 8 or 6, since both group orders 6 and 8 have no other prime factors. The traces \(0,\pm1\) have respective orders 4, 1 and 2. [Certificate](mixed-search.py)

**An unrestricted partner for the first hundred million even parameters.** For every \(2\le j\le10^8\), the only possible pair is the known one at \(j=5\). The endpoint \(b_{100000000}\) has 76,555,137 decimal digits. This result also admits an arbitrary fundamental trace and an arbitrarily large index for the other block. Use the proven prime-index exclusions to put \(\mathcal S=\{2,3,5,7,11,13,17\}\). Choose a period \(L\) with all its prime factors in \(\mathcal S\). The residue \(e=sh^{-1}\bmod L\) is a single unit class. At each prime \(p\), use only groups whose orders have all prime factors in \(\mathcal S\). Suppose \(W_j\not\equiv\pm1\) and its eigenvalue lies in such a group with order dividing \(L\). The fundamental eigenvalue lies in the same group. Exponentiation by \(h\) preserves its exact order. Thus the odd mark reduces to \(T_e(W_j)\). The sole restriction on \(e\) used here is that \(4T_e(W_j)+5\) must be square modulo every chosen prime. Degenerate traces \(\pm1\) impose no restriction. An empty intersection modulo \(L\) excludes the parameter with no primitivity or index bound. The following passes were applied successively to the 49,999,999 odd parameters from 3 through 99,999,999. [Prime-index theorem](prime-indices.md) · [Verifier, option \(\texttt{--even-only}\)](mixed-search.py)

| Period \(L\) | Primes through | Surviving even-block parameters |
|---:|---:|---|
| 720 | 5,000 | 382,209 |
| 2,520 | 5,000 | 15,160 |
| 7,920 | 5,000 | 1,110 |
| 10,080 | 10,000 | 98 |
| 9,360 | 4,679 | 16 |
| 12,240 | 10,000 | \(5,22555259\) |
| 21,840 | 10,000 | \(5,22555259\) |
| 18,480 | 10,000 | \(5\) |

**An unrestricted partner for the first ten billion even parameters.** For \(2\le j\le10^{10}\) the unique parameter with a partner is still \(j=5\). Let \(k=(j-1)/2\). For each of the five periods \(D\) below, take the primes \(p\le10,000\) satisfying \((3+\sqrt8)^{2D}=1\) in \(\mathbb F_p[\sqrt8]\). The odd Pell coefficient \(W_{2k+1}\) modulo \(p\) then depends only on \(k\bmod D\). For each such \(D\), apply the preceding eight exponent tests on one complete residue system for \(k\). All tests allow an arbitrary half-index \(h\).

| Period \(D\) for \(k\) | 720,720 | 831,600 | 1,029,600 | 942,480 | 1,071,000 |
|---|---:|---:|---:|---:|---:|
| Admissible residues | 3,470 | 5,798 | 92,654 | 6,437 | 43,199 |

Enumerating all translates of the sparsest list, intersecting the other four lists and imposing \(3\le2k+1\le10^{10}\) leaves 5,053,612 parameters. The first eight global tests in the preceding table leave successively \(891433,268572,47160,5999,1186,244,49,17\). The remaining five passes are as follows.

| Exponent modulus | Primes through | Survivors |
|---:|---:|---|
| 27,720 | 15,000 | 8 |
| 15,840 | 15,000 | 4 |
| 3,600 | 15,000 | \(5,\ 4778373601,\ 4927022099\) |
| 2,520 | 30,000 | \(5,\ 4927022099\) |
| 12,240 | 30,000 | \(5\) |

The last two eliminations have short independent checks. For \(j=4778373601\) and \(L=2520\), use the primes \(503,1399,421,61,25411,647,359\) in order. The numbers of possible units \(e\bmod L\) up to sign are successively \(112,44,20,9,3,1,0\). For \(j=4927022099\) and \(L=12240\), the primes \(103,3061,29989,3673,12377,1531\) give \(576,224,92,32,2,0\). For each prime an independent computation obtained \(W_j\) from the lower-left entry of \(\left(\begin{smallmatrix}6&-1\\1&0\end{smallmatrix}\right)^j\), checked that its eigenvalue group has all prime factors in \(\mathcal S\), ran the Chebyshev recurrence for a full period \(L\), and tested square residues directly.

The known field at \(j=5\) has exactly one partner. For \(J=10^{10}\), \(\beta=3+\sqrt8\), the endpoint \(b_J=(\beta^J+\beta^{-J}-6)/4\) has **7,655,513,707 decimal digits**. Since \(\beta^J>60\), one has \(9\beta^J/40<b_J<\beta^J/4\). Rational logarithm enclosures for these endpoints give the same integer part of \(\log_{10} b_J\). Therefore the known pair is unique whenever the later start is at most \(b_J\). The even-index block itself can occupy either position. Reproduce the calculation using both options \(\texttt{--even-only --even-limit 10000000000}\). [Exact sieve and logarithm enclosure](mixed-search.py)

There are exact valuation conditions as well. For \(U=B_4(o)\) and \(V=B_4(b)\) one has
\[
v_2(U)=v_2(j^2-1),\qquad v_2(V)=v_2(j^2-1)+2,\qquad
v_3(U)=v_3(V)=2+v_3(j^2-1).
\]
Using \(17\nmid hs\), put \(\varepsilon=1\) or \(-1\) according as \(j\equiv1\) or \(-1\bmod4\). Then
\[
v_{17}(U)=v_{17}(V)=1+v_{17}(j-\varepsilon).
\]
To prove these identities, first note that \(W_j^2-1=W_{j-1}W_{j+1}\). The doubling formula \(W_{2k}=2V_kW_k\), with \(V_k\) odd, gives \(v_2(W_k)=v_2(k)\). The first zero of \(W_k\bmod3\) occurs at \(k=2\), with \(W_2=6\), and the first modulo 17 occurs at \(k=4\), with \(W_4=204\). For either odd prime \(p\) at its first zero \(k=r\), expanding \((V_r+W_r\sqrt8)^l\) gives \(v_p(W_{rl})=v_p(W_r)+v_p(l)\). Indeed multiplication of the index by a factor coprime to \(p\) preserves the valuation, and multiplication by \(p\) increases it by one, as seen from the first odd term of the binomial expansion. At \(p=3,17\), the fundamental trace is \(\pm1\bmod p\). At 3 this follows already from the odd \(W_j\) residues and \(a\equiv0\Rightarrow T_h(a)\equiv0\). At 17 it was proved above. The identity \(T_k(a)^2-1=(a^2-1)U_{k-1}(a)^2\) with \(U_{k-1}(\pm1)=(\pm1)^{k-1}k\) then gives the same odd-prime valuation at powers \(s\) and \(h\). The same identity modulo 2 applies at odd \(s,h\). Finally \(V=4W_j^2(W_j^2-1)\). [Pell notation](search.md) · [Prime-index exclusions](prime-indices.md)

### Gaps

The density of permissible residues for a fixed finite set of primes gives local restrictions. Showing that every other odd start has an obstructing prime would require an additional argument.

## Does a separate all-height calculation corroborate the result?

### Takeaway

An independent continued-fraction calculation and exact trace evaluation gives the same pair for \(n\le10^8\). It does not use the unrestricted order-class sieve in its elimination. [Verifier, default run](mixed-search.py)

### Cited findings

- Exhaustive trace decomposition for \(n\le10^8\) finds only ten nonfundamental traces, all at index two. The ten corresponding even parameters are \(2,\ldots,11\). [Earlier exact decomposition](search_four_blocks.py)
- The real-field form of the logarithmic lower bound used here is Theorem 9.4 of Bugeaud, Mignotte and Siksek. [Original formulation, p. 989](https://annals.math.princeton.edu/wp-content/uploads/annals-v163-n3-p05.pdf#page=21)

### Inferences

At a fundamental odd start put \(a=H(n)\), \(\alpha=a+\sqrt{a^2-1}\), \(\beta=3+\sqrt8\). The equation of an even partner is \(T_h(a)=W_j\), so
\[
0<\Gamma=\frac{\beta^j}{\sqrt8\alpha^h}-1
=\alpha^{-2h}+\frac{\beta^{-j}}{\sqrt8\alpha^h}
<\tfrac98\alpha^{-2h}.
\]
The three numbers lie in a real field of degree at most four. Here \(\log\alpha<39\), \(\log\beta<2\), and their conjugates have absolute values at most their positive values. Matveev's theorem applies with \(A_1=160,\ A_2=A_3=10\) and \(B=42h\), since \(j\log\beta=h\log\alpha+\log\sqrt8+\log(1+\Gamma)<42h\). Its coefficient is below \(10^{18}\), yielding \(2h\log\alpha<10^{18}(1+\log(42h))+1\). Monotonicity gives \(h<10^{40}\). [Explicit theorem](https://annals.math.princeton.edu/wp-content/uploads/annals-v163-n3-p05.pdf#page=21)

Two modular passes first restrict all possible \(h\), without assuming the logarithmic bound. With \(L=720,2520\), use a prime only at traces whose eigenvalue order divides \(L\). The classes of \(h\) are prime to 6 and \(8T_h(a)^2+1\) must be a quadratic residue. Their half-traces squared are invariant under sign of \(h\) and addition of \(L/2\). The first pass leaves 161,515 starts, the second 2,205. For each survivor, enclose \(\gamma=\log\alpha/\log\beta\) and \(\eta=\log\sqrt8/\log\beta\) with rational endpoints. Find integers \(p,q\) with \(\|q\eta\|-10^{40}|q\gamma-p|>1/1000\). Since \(0<j-h\gamma-\eta<\alpha^{-2h}\), this implies \(\alpha^{2h}<1000q\). The largest accepted \(q\) is \(958230528786442056067655857621217906259568\). Every survivor has \(h\le6\) after this bound. Testing the 2,206 admissible exponents by integer square root gives only the known pair. [Period and trace checks](mixed-search.py) · [Rational logarithm enclosures](odd-pairs-small.md)

Run \(\texttt{python mixed-search.py --local-only}\) with Python 3.8 or later for the standard-library finite-field proof. For the independent second calculation, omit the flag and provide NumPy. Keep the script beside \(\texttt{search_four_blocks.py}\) and \(\texttt{odd-pairs-small.py}\). [Certificate](mixed-search.py)

### Gaps

The independent logarithmic calculation uses the bound on the first start when choosing its height constants. The first two sections' local invariants apply at every height.
