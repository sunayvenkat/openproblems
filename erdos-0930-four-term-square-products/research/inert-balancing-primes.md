# How many inert prime divisors can a balancing number acquire?

Write \(\beta=3+2\sqrt2\) and \(\beta^j=U_j+\sqrt8 V_j\). On the fundamental even branch of the four-term problem the necessary square is \(y^2=4T_r(V_j)+5\), with \(j\) odd and \(r\) coprime to 6. The number \(V_j\) is odd, and every prime divisor of \(V_j\) is split or ramified in \(\mathbb Q(\sqrt5)\), because \(T_r(0)=0\). Below, an inert prime means a rational prime inert in that quadratic field. The previously established identity for \(V_{5j}/V_j\) shows that multiplication of the index by 5 preserves all inert-prime valuations. [Four-term reduction and the factorization at 5](mixed-density.md)

## An unconditional mean in every progression

Fix an arithmetic progression \(A\) of positive integers. For \(j\le J\) count only inert primes \(\ell\le\sqrt J\). The average, over \(j\in A\) through \(J\), of the number of such distinct divisors of \(V_j\) is
\[
                  \gg_A (\log\log J)^2.                                      \tag{1}
\]
The average of the logarithm of their product is \(\gg_A(\log J)(\log\log J)\).

There is a converse to the identity at 5. Let \(m\ge2\) contain a prime \(q\ne5\). In any fixed progression of odd integers prime to \(q\), both estimates hold for the inert primes that divide \(V_{mj}\) and do not divide \(V_j\). In particular the only positive multipliers that preserve all inert-prime valuations for every odd index are the powers of 5, including 1. Moreover in every such progression there are arbitrarily large \(j\) for which at least \(c_{A,m}\log j/\log\log j\) distinct inert primes occur for the first time in passing from \(V_j\) to \(V_{mj}\). Here “first” compares just these two terms.

These are lower bounds for arithmetic means. A proof that the indices with no inert divisor have natural density zero would require control of the concentration of the witnesses. The powers of 5 already give infinitely many such indices.

Their logarithmic density does exist and equals their upper natural density. Indeed their complement is the set of multiples of the appearance ranks of inert primes, taking rank 2 for the prime 2. Davenport and Erdős identify the logarithmic density of this union with its lower natural density and with the supremum of the densities of its finite subunions. In particular the upper natural density of the survivor set is exactly the infimum of the finite rank-sieve densities. [Davenport–Erdős, *On sequences of positive integers*, Theorem 1](https://renyi.hu/~p_erdos/1936-04.pdf)

### Rank conditions and the Frobenius classes

Use \(D\) for the modulus of the progression, enlarging it to include \(2q\) and treating its finitely many component classes separately in the multiplier assertion. For \(\ell\ne2\), the rank \(z_\ell\) is the order of \(\beta^2\) in the split multiplicative group or the nonsplit norm-one group over \(\mathbb F_\ell\). Indeed \(\ell\mid V_j\) precisely when \(\beta^{2j}=1\). We use one of the following fixed prime families \(\mathcal P\).

- For (1), take \(\ell\equiv7\pmod8\), \(\ell\equiv2\pmod5\), and \(\ell\equiv-1\pmod a\) at each odd prime \(a\mid D\) other than 5. The element \(\beta=(1+\sqrt2)^2\) is a square in \(\mathbb F_\ell^\times\), and \((\ell-1)/2\) is odd. Set \(u_\ell=z_\ell\), which is coprime to \(D\), and \(G_\ell=\ell-1\).
- For an odd multiplier prime \(q\ne5\), take the same conditions, replacing the one at \(q\) by \(\ell\equiv1+q\pmod{q^2}\). Further require \(\beta\) to be a non-\(q\)-th power in \(\mathbb F_\ell^\times\). The group order \(G_\ell=\ell-1\) has \(q\)-valuation one, as does \(z_\ell\). Hence \(z_\ell=q u_\ell\) with \((u_\ell,D)=1\).
- For \(q=2\), take \(\ell\equiv3\pmod8\), \(\ell\equiv2\pmod5\), and \(\ell\equiv1\pmod a\) at each odd \(a\mid D\) other than 5. Now \(G_\ell=\ell+1\). In \(\mathbb F_{\ell^2}\), the unit \(\eta=1+\sqrt2\) satisfies \(\eta^{\ell+1}=-1\). Since \(v_2(\ell+1)=2\), one has \(v_2(\operatorname{ord}\eta)=3\). Thus \(z_\ell=\operatorname{ord}(\eta^4)=2u_\ell\) with \((u_\ell,D)=1\).

In the multiplier cases, for \(q\nmid j\) and \(u_\ell\mid j\) we have \(z_\ell\mid mj\) and \(z_\ell\nmid j\). In every case write \(i_\ell=G_\ell/z_\ell\) for the index of the generated subgroup. The following uniform estimate is the ingredient that counts prime divisors with a prescribed quadratic character. Let \(H\) be a fixed common modulus for the displayed conditions on \(\ell\), including 40. There is a fixed \(\delta>0\) such that for every odd squarefree \(h\le(\log x)^{1/20}\) prime to \(H\),
\[
 \#\{x/2<\ell\le x:\ell\in\mathcal P,\ h\mid i_\ell\}
            \gg_H \frac{\delta x}{h\varphi(h)\log x}.                       \tag{2}
\]

To prove this, put \(C_h=\mathbb Q(\zeta_{Hh})\). Take \(b=qh\) in the odd multiplier case and \(b=h\) otherwise. The field \(L_h=C_h(\beta^{1/b})\), with positive real radical, is Galois over \(\mathbb Q\) since the rational conjugates of \(\beta\) are \(\beta,\beta^{-1}\). For each odd prime \(s\mid b\), the unit \(\beta\) is not an \(s\)-th power in \(\mathbb Q(\sqrt2)\), whose units are generated by \(-1,1+\sqrt2\). If \(\beta^{1/s}\) had degree \(d<s\) over this field, its norm would give \(w^s=\beta^d\). Bézout's identity would make \(\beta\) an \(s\)-th power. Thus the field generated by this real root has degree \(s\) over \(\mathbb Q(\sqrt2)\) and is not normal there, since the other roots are nonreal. It cannot be a subfield of the abelian field \(C_h\). The relative Galois group of \(L_h/C_h\) is cyclic of order exactly \(b\). Indeed it acts by \(b\)-th roots of unity on the radical, and a group order dividing \(b/s\) would fix \(\beta^{1/s}\).

In the first two cases prescribe \(\ell\equiv1\pmod h\) and select the lifts of the rational congruence class that fix \(\beta^{1/h}\). These conditions give an \(h\)-th root in \(\mathbb F_\ell^\times\). In the odd multiplier case additionally select any nontrivial action on \(\beta^{1/q}\), which realizes the required nonresidue. These two choices are independent because \((h,q)=1\) and the Kummer group has order \(qh\). In the even multiplier case prescribe \(\ell\equiv-1\pmod h\) and select the lift sending \(\beta^{1/h}\) to \(\beta^{-1/h}\). Its reduction is an \(h\)-th root in the norm-one group. In all cases \(\beta^2\) is an \(h\)-th power in the cyclic group of order \(G_\ell\), and \(h\mid G_\ell\), so \(h\mid i_\ell\). The properties are invariant under conjugacy, which can also be seen by replacing either chosen radical by a root of unity times its inverse or itself. Exactly the fraction \(\delta/(h\varphi(h))\) of the Galois group is selected, where \(\delta=1/\varphi(H)\) except for the extra factor \((q-1)/q\) in the odd multiplier case. Enlarge \(H\) only by choosing a single compatible reduced class if a refinement is desired.

Here are the uniformity details in (2). With \(n=[L_h:\mathbb Q]\), one has \(n\ll_H h^2\) and \(|\operatorname{disc}L_h|^{1/n}\le Hh b\ll_H h^2\). The cyclotomic root discriminant is at most \(Hh\), and the relative discriminant divides the polynomial discriminant of \(X^b-\beta\), which generates the ideal \((b^b)\). If an exceptional real zero \(\gamma\) has \(1-\gamma<(16\log|\operatorname{disc}L_h|)^{-1}\), Stark's Lemma 10 supplies a quadratic subfield \(E\subset L_h\) whose zeta function vanishes at \(\gamma\). Its root discriminant is at most that of \(L_h\). The quadratic case of the effective bound (1-4) of Thorner–Zaman now gives \((1-\gamma)^{-1}\ll_H h^2+\log(2h)\). A zero outside Stark's range gives \((1-\gamma)^{-1}\ll_H h^2\log(2h)\) directly. Consequently \((1-\gamma)\log x\to\infty\) uniformly in the stated range. The effective Chebotarev formula (1-2) of Thorner–Zaman at \(x\) and \(x/2\) yields the prime density above with relative error tending to zero uniformly. Its hypothesis holds since \((\log|\operatorname{disc}L_h|)^2/n+n(\log n)^2\ll_H h^2\log^2(2h)\). Its relative error term from the remaining zeros is \(O(\log x\exp[-c\sqrt{\log x/n}])\). Sum over the selected conjugacy classes to obtain (2). [Stark, Lemma 10, pp. 146–147](https://gdz.sub.uni-goettingen.de/download/pdf/PPN356556735_0023/PPN356556735_0023.pdf) · [Thorner–Zaman, equations (1-2) and (1-4)](https://msp.org/ant/2019/13-5/ant-v13-n5-p02-s.pdf)

### Summing the witnesses

The identity \(i=\sum_{d\mid i}\varphi(d)\) and (2) give on each dyadic interval
\[
 \sum_{x/2<\ell\le x,\,\ell\in\mathcal P}\frac1{u_\ell}
 \gg_H\frac1{\log x}
 \sum_{\substack{h\le(\log x)^{1/20}\\ h\ {\rm squarefree},\ (h,H)=1}}\frac1h
 \gg_H\frac{\log\log x}{\log x}.
\]
Indeed \(1/u_\ell\ge i_\ell/(\ell+1)\), and the squarefree integers coprime to fixed \(H\) have positive density. For \(\ell\le\sqrt J\), the fraction of indices through \(J\) in the stated progression divisible by \(u_\ell\) is \(1/u_\ell+O_D(1/J)\), hence at least \(1/(2u_\ell)\) for large \(J\). Summing the dyadic lower bound for \(x=2^k\le\sqrt J\) gives (1) from \(\sum_{k\le K}(\log k)/k\asymp(\log K)^2\). Weighting each witness by \(\log\ell\) introduces a factor \(\asymp k\) and gives the logarithmic-radical estimate. Both sums count each rational prime at most once for each \(j\).

For the large individual examples, form \(L=\operatorname{lcm}_{\ell\in\mathcal P,\,\ell\le x} u_\ell\). The prime number theorem gives \(\log L\le \log\operatorname{lcm}(1,\ldots,\lfloor x\rfloor+1)=O(x)\). As \((L,D)=1\), some \(j\le DL\) in the specified progression is divisible by \(L\). The family \(\mathcal P\) contributes \(\gg_H x/\log x\) distinct primes, by (2) at \(h=1\). Such \(j\) tend to infinity because each fixed term has only finitely many prime divisors. This proves the asserted lower bound in terms of \(j\).

## The two rational half-traces

The established condition \((r,6)=1\) gives \(T_r(1/2)=1/2\) and \(T_r(-1/2)=-1/2\). The square would force 7 to be a square modulo every prime dividing \(2V_j-1\), and 3 to be a square or zero modulo every prime dividing \(2V_j+1\). The Pell identity
\[
                     U_j^2-3=2(2V_j-1)(2V_j+1)
\]
already gives the latter property and also gives a square root of 3 at divisors of \(2V_j-1\). In particular 7 divides neither neighbor, since 3 is a nonresidue there. Every unramified prime divisor of \(2V_j-1\) must therefore split completely in \(\mathbb Q(\sqrt3,\sqrt7)\).

For odd \(j\) the full Jacobi symbol \((7/(2V_j-1))\) equals \(((2V_j-1)/7)\), as its positive odd denominator is 1 modulo 4. The values \(V_j\bmod7\) are \(0,1,-1\) for \(j\equiv0,1,2\pmod3\). Thus this symbol yields exactly \(3\nmid j\). Individual primes can still detect a failure invisible in that total sign and in the complete test on \(V_j\). For example, \(j=25\) has no inert prime dividing \(V_j\), but \(23\mid 2V_{25}-1\) and \((7/23)=-1\). Indeed the two images of \(\beta\bmod23\) are 13 and 16, each of order 11, and \(25\equiv3\pmod{11}\) with \(2V_3-1=69\). The preceding classification of smooth indices already excludes this individual \(j\). [Existing all-partner smooth-index theorem](mixed-density.md)
