# Primes first occurring on several rational lines

Let \(n=dm^3\) with \(d>0\) cube-free, \(t=\log(2d)\), and let \(T\) be any set of unordered positive representations at \(n\). Equivalently these are positive points of \(F_d:x^3+y^3=d\) up to interchange, with reduced denominator \(q(P)\mid m\). Write \(H=3\widehat h_{F_d}\). In positive rank the rational group is torsion-free. On the saturated rational line of \(P\) choose the sign of its generator \(G\) so that \(P=[j]G\), \(j\ge1\). Say that \(p\) first occurs at \(P\) **on its line** if \(p\mid q(P)\) and \(p\nmid q([i]G)\) for every \(1\le i<j\). This event can occur at most once per prime per unsigned rational line.

## Reading a large prime power at the generator

Put \(L=\log(2n)\), and let \(m_g\) be the part of \(m\) supported on \(p\equiv1\bmod3,\ p\nmid d\). Write \(s(P)\) for the number of those primes first occurring at \(P=[j]G\) on its line. For absolute constants \(C_0,C_1\), the number of positive unordered representations at \(n\) satisfying
\[
                         j^2\ge C_0(1+s(P))
\]
is at most
\[
 C_1(1+L/t)^{3/2}
 \left(1+\frac{\log m_g}{\log(2+\log m_g)}\right).
                                                                    \tag{A}
\]
This is an unconditional, rank-independent \(O((1+\log(2n))^{5/2})\) bound. In particular it covers every represented index \(j\ge\sqrt{C_0(1+\omega(m_g))}\) simultaneously across all lines. More generally, for every fixed \(A>0\), the points with \(j\ge j_0\) and \(s(P)\le A j^2\) have a fixed logarithmic-power bound depending on \(A\), with an absolute \(j_0\).

Use the rational isogeny \(\phi:F_d\to E'_d\), \(E'_d:y^2-dy=x^3\), whose abscissa has reduced denominator \(q^2\). For \(p\nmid 3d\) with \(p\nmid j\), record the reduction \(Z=\overline{\phi G}\in E'_d(\mathbb F_p)[j]\) if \(p^e\mid q(P)\), \(e\ge1\). There are at most \(j^2\) possibilities. If \(P'=[j]G'\) gives the same \(Z\) and \(p^a\mid\gcd(q(P),q(P'))\), then
\[
                            p^a\mid q(G-G')                           \tag{B}
\]
for distinct oriented points. Indeed \(\phi(G-G')\) belongs to the first formal subgroup and its multiple by \(j\) belongs to level \(a\). Multiplication by a \(p\)-adic unit preserves formal depth. For a good split prime first occurring on the line, \(Z\) has exact order \(j\) and \(p\nmid j\) automatically. The reduction of \((0,0)\) has order three. The only multiple of \(p\) in the Hasse interval for \(p\ge7\) is \(p\), so \(p\) cannot divide the group order. [Formal subgroups and height bounds](geometry.md) · [Order of reduction at a first occurrence](The%20size%20of%20primes%20new%20on%20a%20rational%20line.md#the-missing-factors-of-the-annihilator)

In particular, if several such records \((p,a,Z)\) at distinct primes agree, their full product divides \(q(G-G')\). Quadraticity and the height bound give
\[
   \sum_{\rm matching} a\log p
       \le \log q(G-G')\le 4\max(H(G),H(G'))+C_2                      \tag{C}
\]
for an absolute \(C_2\). In any one translate \(T_0+[j]\Lambda\), take \(G=(P-T_0)/j\). Its reduction after the isogeny lies among the at most \(j^2\) preimages of \(-\overline{\phi T_0}\). The right side of (C) can then be taken as \(H(P-P')/j^2+C_2\), independent of the translate.

For one point \(P\), keep the largest dyadic \(a\le e=v_p(q(P))\) at each of its good split first occurrences. If one has \(a\log p>4H(G)+C_2\), the label \((j,p,a,Z)\) excludes every other oriented point at the same index and at most its height. In particular no two qualifying points can choose the same label, by (C) applied in height order. At large \(j\) the retained weights sum to at least \(c j^2 H(G)\) for an absolute \(c>0\). Indeed \(H(G)\gg t\), so \(H(P)>C_3t\) for \(j\) above an absolute threshold. The good split first occurrences then have total weight \(\gg H(P)\), and dyadic rounding costs a factor at most two. This good-prime estimate includes the removal of bad split primes for \(j\ge2\). Consequently \(j^2\ge C_0(1+s(P))\) guarantees a qualifying label if \(C_0\) is sufficiently large. [Full valuations at good split first occurrences](The%20size%20of%20primes%20new%20on%20a%20rational%20line.md#keeping-the-full-valuations-removes-the-abc-assumption)

Every represented index is at most \(J=C\sqrt{L/t}\) by \(H(G)\gg t\) and \(H(P)\ll L\). The total number of possible pairs \((p,a)\) is
\[
 B=\sum_{p^b\parallel m_g}(1+\lfloor\log_2 b\rfloor)
       \ll 1+\frac{\log m_g}{\log(2+\log m_g)} .
\]
At each pair the combined number of reduction labels over all \(j\le J\) is at most \(\sum_{j\le J}j^2=O((1+J)^3)\). In fact the exact-order classes are disjoint, so it is also at most \(\#E'_d(\mathbb F_p)\). This proves (A). For \(s(P)\le A j^2\) and \(j\ge j_0\), take \(b\) a sufficiently large absolute multiple of \(1+A\). The largest \(b\) retained weights together exceed \(4H(G)+C_2\), using the full sum when fewer than \(b\) factors occur. Lists of at most \(b\) records distinguish all such points by (C). There are \(O_b((1+J)^{2b+1}(1+B)^b)\) lists including the common index. [Dyadic label count](Counting%20heights%20by%20early%20occurrences%20of%20prime%20powers.md#why-the-bound-at-a-single-integer-is-uniform)

## Counting only primes reused at one integer

Let \(s\) count all \(p\equiv1\bmod3\) dividing \(m\). At each such \(p\), list the positive integers \(v_p(q(P))\) for points \(P\in T\) where \(p\) first occurs on the line of \(P\). For \(k\ge1\) let \(e_p(k)\) be the \(k\)-th largest entry, counting multiplicity, or zero if there are fewer than \(k\) entries. Put
\[
       M_k=\prod_{p}p^{e_p(k)},\qquad s_k=\omega(M_k).
\]
Thus \(s_k\) counts primes first occurring on at least \(k\) different lines represented at **this same integer**. The lines are pairwise distinct. All statements also apply if \(T\) contains just one point per distinct height.

Under ordinary rational Vojta with empty boundary on the fixed pair-proximity fourfold, for every \(\epsilon>0\),
\[
 |T|\ \le\ (k-1)s+
 C_\epsilon\,2^{\epsilon s_k}
       \log\!\left(3+\frac{\log M_k}{t}\right).                       \tag{1}
\]
The constant is independent of \(k,d,m\) and the rank. In particular for fixed \(A,B\), the condition \(s_k\le A\log\log(3n)\) at any \(k\le(\log(3n))^B\) gives a fixed logarithmic-power bound, even if the total number \(s\) is much larger. With \(k=2\) the cost of every prime used on just one line is covered by the additive \(s\).

Unconditionally, for an absolute \(C\) and rational rank \(r\), the same argument gives
\[
 |T|\ \le\ (k-1)s+
 C\log\!\left(3+\frac{\log M_k}{t}\right)
       \exp\!\left(C(r+1)\log\!\left(2+\frac{s_k}{r+1}\right)\right). \tag{2}
\]
These inequalities include points on nonsaturated multiples and allow all denominator exponents.

**Proof.** Remove each point having a first-occurring split prime \(p\) for which \(v_p(q(P))>e_p(k)\). At each prime there are at most \(k-1\) such points, including when the \(k\)-th entry is zero or is tied. For every remaining \(P\) above \(C_0t\), the [unconditional weight bound on a rational line](Which%20shorter%20points%20can%20cover%20a%20denominator.md#how-much-of-a-denominator-is-new-on-its-own-line) gives
\[
     cH(P)\le \log\gcd(q(P),M_k)\le \log q(P)\le C H(P).              \tag{3}
\]
Indeed the full valuations of all its first-occurring split primes are at most their respective \(e_p(k)\). Split primes dividing \(d\) are included. The low positive points number \(O(1)\) under the fourfold conjecture and \(O(C^r)\) unconditionally by the height minimum and lattice packing. Rank zero costs an absolute constant.

For a shell \(Y\le H(P)<2Y\) above \(C_0t\), use normalized coordinates \(x_{P,p}=\min(v_p(q(P)),e_p(k))\log(p)/\log\gcd(q(P),M_k)\). Their sum is one by definition. If a class has pairwise \(\log\gcd(q(P),q(Q))\le\eta Y\), then \(\sum_p\min(x_{P,p},x_{Q,p})\le\eta/c\) by (3). The square roots are therefore nonnegative unit vectors in dimension \(s_k\) with off-diagonal inner products at most \(\sqrt{2\eta/c}\). The symmetric-tensor Gram bound gives at most \(2^{\epsilon s_k}O_\epsilon(1)\) such vectors for sufficiently small fixed \(\eta=\eta(\epsilon)>0\). The conjectural coloring uses only \(O_\eta(1)\) classes. Without Vojta, covering the height shell by balls of radius \(c'\sqrt{\eta Y}\) gives \((C/\sqrt\eta)^r\) classes by the denominator subgroup inequality. Optimizing \(\eta\) gives the exponential in (2), exactly as for the untruncated coordinates. All these high shells have \(Y\le c^{-1}\log M_k\), which supplies the logarithmic factor. [Coloring theorem](Products%20of%20denominators%20at%20one%20integer.md#a-height-comparison-for-pairs) · [Tensor estimate and unconditional optimization](Split%20primes%20of%20the%20multiplier%20and%20division%20by%20three.md#counting-without-a-rank-factor-under-ordinary-vojta)

For example let \(N=|T|\) and \(s>0\), and take \(k=1+\lfloor N/(2s)\rfloor\). At least \(N/2\) points survive removal. Consequently (1) gives
\[
 s_k\ \ge\ \frac1\epsilon
 \log_2\!\left(\frac{N}{2 C_\epsilon\log(3+\log m/t)}\right).         \tag{4}
\]
In a sequence with \(N\) exceeding every power of \(\log(2n)\), this implies \(s_k/\log N\to\infty\). Each of those primes first occurs on more than \(N/(2s)\) distinct represented lines. The weights in such a family cannot be accounted for by arbitrarily many primes that recur only a few times.

## What a family with too many heights would have to share

Here is an unconditional reduction preserving simultaneous prime tests and the index \(j\). Put \(L=\log(2n)\). Suppose a sequence of integers has \(D\) distinct positive heights with \(\log D/\log L\to\infty\). Choose one point per height. Some dyadic height interval and some single index \(j\) contain a set \(S\) of \(D/L^{O(1)}\) of these points, since \(H(P)\ll L\), \(H(G)\gg t\), and \(j^2=H(P)/H(G)\). Rank zero has only boundedly many points. All lines in \(S\) are distinct.

Each \(P=(u/q,v/q)\in S\), oriented with \(u\le v\), gives one record for every \(p^e\parallel q\). Record \(p,e\), the root \(u/v\bmod p^{3e}\), and whether \(p\) first occurs on the line of \(P\). This ratio is defined since \(\gcd(uv,q)=1\). It solves \(z^3=-1\bmod p^{3e}\). There are at most three roots even at 3 and 2, by the unit groups of prime powers (cubing is invertible on the units at 2). Thus there are at most \(6\Omega(m)\) different records over the whole integer.

For any positive integer \(b\), let \(A_b=(1+6\Omega(m))^b\), bounding the number of lists of at most \(b\) distinct records by padding and ordering. There is a subset \(S'\subseteq S\) retaining at least half of \(S\) such that each list of at most \(b\) records present together at a point of \(S'\) occurs together at at least \(\max(1,\lfloor |S|/(2A_b)\rfloor)\) points of \(S'\). To prove this, whenever a nonempty list class has fewer members than the proposed minimum, delete its members. The class becomes empty permanently. There are at most \(A_b\) deletions of classes, removing at most \(|S|/2\) points in all. For every fixed \(b\), the number of surviving witnesses to each observed list still exceeds every power of \(L\). One can even take \(b\to\infty\) with \(b\log(2L)=o(\log D)\).

Every such set of witnesses spans unbounded rational dimension along the sequence. Indeed \(K\) points of height \(\ll L\) in dimension \(h\) have \(K\le(1+C\sqrt{L/t})^h\), by spacing in their own lattice. This forces \(h\to\infty\) when \(\log K/\log L\to\infty\). Clearing \(S'\) by its own lcm gives a divisor of the original \(m\). In particular the *largest* exponent of every prime in this smaller multiplier occurs at many different heights of the retained set, with the same oriented root and the same first-occurrence status as a point attaining it. The conclusion holds simultaneously for any fixed number of prescribed records that actually occur together. The [uniform bound per exact height](Canonical%20height%20levels%20and%20primitive%20denominator%20primes.md) makes a superpolynomial count of positive representations equivalent to a superpolynomial count of heights along a subsequence.

## The same prime first occurs at index three on every line of one twist

On \(F_{37}\), take the Mordell–Weil basis \(A=(19,18)/7,\ B=(10,-1)/3\) in primitive Fermat coordinates. Put \(G_1=A-B=(4,-3)\) and \(G_2=A-2B=(-61,69)/14\). Their coefficient determinant is \(-1\), so these too are primitive independent generators. [Basis data, Figure 2](https://arxiv.org/pdf/math/0703553#page=32) · [Fermat coordinate arithmetic](../code/check_829_rank_two_prime_minima.py)

| Point | Positive primitive numerators of \(3G\) | Denominator of \(3G\) | \(q(G),q(2G),q(3G)\bmod19\) |
| --- | --- | ---: | --- |
| \(G_1\) | \(241757,\ 333667\) | \(111492\) | \(1,\ 15,\ 0\) |
| \(G_2\) | \(19082911685529259,\ 49051281534447149\) | \(15003720933583914\) | \(14,\ 8,\ 0\) |

Both third denominators have exact 19-adic valuation one, and 19 divides both positive definite numerator factors \(u^2-uv+v^2\). Their roots \(u/v\bmod19^3\) are \(4040\) and \(2820\), which are inverses. Swapping the coordinates of one triple makes even the oriented roots agree. The two generator reductions on \(E'_{37}(\mathbb F_{19})\) are \((12,7)\) and \((8,11)\). Their abscissas already distinguish them up to sign. Clearing the two triples takes \(m=4891213024348355964\). The points have different heights by the positive-sector height bounds, since their denominators differ by more than \(10^{11}\). [Exact verification](../code/check_829_split_multiplier.py)

In fact **19 first occurs at index three on every saturated rational line of \(F_{37}(\mathbb Q)\)**. Both displayed reductions have order three, as shown by the three successive denominators. Different abscissas exclude equality up to sign, so the two reductions form a basis of \(E'_{37}[3]\). Since \(G_1,G_2\) form a basis over \(\mathbb Z\), the kernel of reduction after \(\phi\) is exactly \(3F_{37}(\mathbb Q)\). Every primitive vector is nonzero modulo three and has reduction of order exactly three. More generally a good prime first occurs at the same index \(j\) on every rational line if and only if its reduction kernel is \(j\Lambda\), since each nonzero point is a multiple of a primitive one. For \(j>1\) this can happen only in rank at most two, because \(\Lambda/j\Lambda\) then embeds in \(E'_d[j]\).

The unique unsigned minimum for 19 in the **whole signed group** is \(3G_1=(241757,333667)/111492\). In the basis \(G_1,B\), use units \(\log(2)/24576\) for the height. Three exact duplications give intervals \([50240,51072]\), \([81280,82112]\), \([112768,113600]\) for \(H(G_1),H(B),H(G_1+B)\), respectively. Thus the absolute cross coefficient of the binary form is at most \(20416<H(G_1)<H(B)\) in these units. For nonzero integer coordinates \(a,b\), use \(2|ab|\le a^2+b^2\) to get \(H(aG_1+bB)\ge H(G_1)+H(B)-20416>H(G_1)\). The axes leave just \(\pm G_1\) as shortest points. Multiplying by three gives the stated minimum of the reduction kernel. [Rational duplication and certified error](Canonical%20height%20levels%20and%20primitive%20denominator%20primes.md#independent-numerical-check-of-the-height-identity)

There is also an exact-depth example of (B) on the same curve. For \(G=A+B,\ G'=4A-3B\), both reductions after the isogeny are \((5,1)\) at 7. The denominators of \(2G,2G'\) have valuations three and two. The difference \(G'-G\) has denominator \(5318607\), with valuation exactly two at 7.

## A prescribed list can recur at many distinct heights

Fix a twist of rank at least two, a primitive direction \(G_0\), a fixed \(j\ge1\), and a finite list of primes of \(q([j]G_0)\) with their exact depths and oriented roots. One can take the **whole** prime factorization of this seed denominator. There are infinitely many integers on this same twist with
\[
          \gg_{d,G_0,j,\mathrm{list}}
             \frac{\sqrt{\log n}}{\log(2+\log n)}
\]
different positive represented heights on distinct primitive directions at index \(j\), all reproducing the list and its first-occurrence status on the seed line. Here the orientation may be chosen separately for each point. If the seed has both coordinates positive and unequal one may instead require its particular coordinate ordering. The new points can all be chosen higher than the seed.

Choose \(B\) extending \(G_0\) to two members of an integral basis. At each selected prime, the exact depths, the ratios at \([j]G_0\), and the first-level memberships of \([i]G_0\) for \(1\le i<j\) are locally constant in \(G_0\in F_d(\mathbb Q_p)\). For ratios use primitive projective coordinates with the second numerator a unit. For earlier membership use the open finite-index denominator subgroup. By compactness and the local group topology these finitely many conditions persist throughout \(G_0+M\Lambda\) for some fixed integer \(M\ge1\), with \(\Lambda=F_d(\mathbb Q)\). In fact a sufficiently small open subgroup of the local compact group lies in each required neighborhood of the identity, and its finite quotient has finite exponent.

Consider \(G=aG_0+bB\) with \(a,b\in[T,2T]\), \(a\equiv1\bmod M,\ b\equiv0\bmod M\). A positive proportion have \(\gcd(a,b)=1\) and \([j]G\) in a specified open subarc of the positive sector. For finitely many excluded common prime divisors this follows by real equidistribution separately in each residue class, because a nontorsion basis point has irrational real angle. The density of the arithmetic conditions alone tends to \(M^{-2}\prod_{\ell\nmid M}(1-\ell^{-2})>0\). Primes \(\ell>K\) dividing both coordinates cost \(O(T^2/K)\) pairs, since \(\ell\le2T\) and there are \(O((T/\ell)^2)\) pairs for each \(\ell\). Taking \(K\) large gives the asserted positive proportion together with the real condition. All these directions are distinct and primitive in the full lattice. Their heights are \(\asymp T^2\) with constants depending on the fixed data.

The binary quadratic-form argument for [distinct canonical heights](Counting%20heights%20by%20early%20occurrences%20of%20prime%20powers.md#how-many-different-minimum-heights-occur) bounds the total number of ordered equal-height pairs in this box by \(O(T^2\log(2T))\). The chosen positive subset therefore has \(\gg T^2/\log(2T)\) distinct heights. Its denominators have logarithms \(O(T^2)\), so their lcm has log \(O(T^4)\), and it tends to infinity because the points are positive with growing height. This proves the displayed assertion. The copied primes can all be old in the full group, since the seed itself has smaller height. Other primes of the new denominators are free to supply their first occurrences. Whether every sufficiently high positive point has such an additional witness remains open.
