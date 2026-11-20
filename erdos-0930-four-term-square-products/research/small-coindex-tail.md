# How much can moderate-coindex balancing ranks exclude?

For \(\beta=3+\sqrt8=(1+\sqrt2)^2\), let \(z_\ell\) be the order of \(\beta^2\) in the split or nonsplit torus of order \(G_\ell=\ell-(2/\ell)\), for odd primes \(\ell\). Then \(z_\ell\mid n\) exactly when \(\ell\mid V_n\). Write \(i_\ell=G_\ell/z_\ell\). An inert prime divisor in \(\mathbb Q(\sqrt5)\) of \(V_n\) excludes the fundamental mark \(5+4T_r(V_n)=y^2\) for every odd \(r\). [Rank criterion and first moment](inert-balancing-primes.md)

## How much can shifted-prime divisibility conditions with varying cofactors remove?

### Takeaway

Let \(0<A<1-\log2\). Even taking every available shifted prime on both sides, the ranks \((\ell\pm1)/i>1\), \(i\mid\ell\pm1\), \(i\le(\log\ell)^A\), leave a set of positive natural density in every reduced progression. The upper density removed by the tail \(\ell>Y\) is \(O_A((\log Y)^{-c_A})\) for some \(c_A>0\).

### Cited findings

Ford determined the sharp order of the number of multiples of a large shifted prime \(\ell-1\). Here a variable divisor \(i\) can be removed before testing divisibility, and both \(\ell-1,\ell+1\) are admitted. The upper-bound sieve for fixed linear forms with bounded sifting dimension is used below. [Ford, *Integers divisible by a large shifted prime*](https://arxiv.org/abs/1604.00281) · [Selberg's upper sieve with error weights, Theorem 30](https://terrytao.wordpress.com/2015/01/21/254a-notes-4-some-sieve-theory/)

### Inferences

Write \(\Omega(n,y)=\sum_{p\le y}v_p(n)\). It is additive under products without a coprimality requirement. For \(1<B<2\), the fraction of \(n\le J\) with \(\Omega(n,y)>B\log\log y\) is
\[
             \ll_B (\log y)^{-Q(B)},\qquad Q(B)=1-B+B\log B>0.       \tag{1}
\]
Indeed \(B^{\Omega(n,y)}\) is a sum of nonnegative divisor weights, obtained from the local differences \(B^a-B^{a-1}\) at \(p^a\), \(p\le y\). Averaging the weights and bounding \(\lfloor J/d\rfloor/J\) by \(1/d\) bounds its mean by \(\prod_{p\le y}(1-1/p)/(1-B/p)\ll_B(\log y)^{B-1}\). Markov's inequality gives (1), uniformly in \(J,y\).

We record the weighted sieve bounds used in the argument. Fix \(0<s<1\). For \(D\) large, \(y\ge D^{c_1}\) with fixed \(c_1>0\), and \(i\ge1\), the count in a dyadic \(d\)-interval \((D,2D]\), weighted by \(s^{\Omega(d,y)}\) and restricted to \(id\pm1\) prime, is at most
\[
          C_{c_1,s}\left(\frac{i}{\varphi(i)}\right)^2
                         \frac{D}{(\log D)^{2-s}} .                  \tag{2}
\]
The same bound holds for \(1\le d\le D\) when one counts only \(id\pm1>D^{c_2}\), with a further fixed \(c_2>0\). For \(Z\ge y^{c_3}\) the unrestricted complementary factor satisfies
\[
               \sum_{m\le Z}s^{\Omega(m,y)}
                            \ll_{c_3,s} Z(\log y)^{s-1}.             \tag{3}
\]

To prove (2), pick all odd primes \(p\le z=\min(y,D^\kappa)\) with independent probability \(1-s\), where \(\kappa>0\) is a sufficiently small absolute constant, also smaller than \(c_2\) for the initial interval. For every \(d\) the probability that no selected \(p\) divides \(d\) is \(s^{\omega(d,z)}\ge s^{\Omega(d,y)}\). Sieve \(d\) against \(id\pm1\equiv0\bmod p\) for *all* odd \(p\le z\), and also against \(d\equiv0\bmod p\) at selected primes. At \(p\nmid i\) the classes are distinct. For a fixed selection the excluded-class counts \(\nu(p)\) are at most two, and at squarefree \(h\) the CRT counting error is \(O(\prod_{p\mid h}\nu(p))\). Selberg's upper sieve with divisor level \(D^{1/4}\) bounds the surviving count by
\[
    O\!\left(D\prod_{3\le p\le z}(1-\nu(p)/p)+D^{1/2}\log^{O(1)}(2D)\right)
\]
uniformly over selections. For clarity, in the denominator of the Selberg weights the untruncated Euler product assigns squarefree independent factors with inclusion probabilities \(\nu(p)/p\). Their mean \(\log h\le(2+o(1))\log z\), so for small \(\kappa\) the truncation at \(D^{1/4}\) retains a fixed proportion. The usual error is \(O(\sum_{h\le D^{1/2}}C^{\omega(h)})\) for an absolute \(C\), giving the stated polylogarithmic factor. Taking expectation gives the product with \(\nu(p)\) replaced by \(2-s\) at \(p\nmid i\) and \(1-s\) at \(p\mid i\). Mertens' estimate gives (2), with the displayed elementary correction for \(i\). Formula (3) follows from the same random choice and the one-class upper sieve with \(z=\min(y,Z^\kappa)\). Since \(Z\ge y^{c_3}\), \(\log z\) and \(\log y\) are comparable. Finally \(\sum_{i\le I}(i/\varphi(i))^2\ll I\), by expanding the multiplicative factor in squarefree divisors \(h\) with weights \(g(p)=O(1/p)\), then using \(\sum_h g(h)/h<\infty\).

Consider \(\ell\in(y,y^2]\) and \(n\le J\), first with \(y\le J^{1/4}\). An incidence \((\ell\pm1)/i=d\mid n\) gives \(n=dm\), with \(i\le I=(2\log y)^A\). Outside the exception in (1), the indicator of the bound on \(\Omega(n,y)\) is at most
\[
          s^{-B\log\log y}s^{\Omega(d,y)}s^{\Omega(m,y)} .
\]
Since \(d\le y^2+1\), (3) applies to the sum over \(m\le J/d\). Dividing (2) by \(D\) on each of \(O(\log y)\) dyadic ranges for \(d\) shows
\[
   \sum_{\substack{y<id\pm1\le y^2\\ id\pm1\ {\rm prime}}}
            \frac{s^{\Omega(d,y)}}{d}
       \ll \left(\frac{i}{\varphi(i)}\right)^2(\log y)^{s-1}.
\]
Here \(y/(2I)<d\le y^2+1\), so all relevant \(\log D\) are comparable with \(\log y\). Summing over \(i\) bounds the nonexceptional fraction by
\[
            \ll_{A,B,s}(\log y)^{A+2(s-1)-B\log s}.
\]
Choose \(s=1/2\) and \(B>1\) close enough to 1 that \(A<1-B\log2\). The exponent is negative.

The estimate also controls the part with \(\ell>J^{1/4}\), uniformly as \(J\) grows. Necessarily \(\ell\le J(\log\ell)^A+1\), hence \(\ell\ll J(\log J)^A\) and \(i\ll(\log J)^A\). Take \(y=J^{1/8}\) in (1). Here \(d\ge J^{1/4-o(1)}\) and \(m\le J^{4/5}\) for large \(J\). For each \(m,i\) apply the initial-interval version of (2) with \(D=J/m\ge J^{1/5}\) and \(id\pm1>J^{1/4}\). All the logarithms of \(D\) are comparable with \(\log J\). The elementary Euler product gives
\[
 \sum_{m\le J^{4/5}}\frac{s^{\Omega(m,J^{1/8})}}m
 \le \prod_{p\le J^{1/8}}(1-s/p)^{-1}
           \prod_{J^{1/8}<p\le J}(1-1/p)^{-1}
 \ll_s(\log J)^s.
\]
The bound for this part is again \(O_A((\log J)^{-c_A})\). To finish, use bands starting at \(y=Y,Y^2,Y^4,\ldots\) until their lower endpoints exceed \(J^{1/4}\), allowing overlap with the last large-prime estimate. Since the log sizes double, the upper bounds, including (1), sum to \(O_A((\log Y)^{-c_A})\) as \(J\to\infty\). Both shift signs contribute the same bound.

For any selection of ranks the finite unions of multiples are periodic. The uniform upper-density tail makes the full union and its complement have natural densities equal to their profinite measures. Choose \(Y\) large enough that the tail probability is less than \(1/2\), and condition the integer to be coprime to the lcm of all the ranks through \(Y\). This event has positive probability and excludes every selected small rank, as they exceed 1. Conditioning prime valuations to vanish at finitely many places can only lower the probability of any union of multiples: couple independent prime valuations with the same valuations outside those places and replace the others by zero. The same coupling applies in any reduced progression, where divisibility conditions away from its modulus have their ordinary probabilities by CRT. Thus the survivor set has positive natural density in each such progression.

### Gaps

The statement concerns a collection of necessary local tests. A positive density of survivors for that collection supplies no integer square.

## How far does the estimate extend for the actual order of the balancing unit?

### Takeaway

For the particular \(z_\ell=\operatorname{ord}_\ell(\beta^2)\), the preceding natural-density and tail conclusions hold for *every* fixed \(A<1/2\). Thus even all inert primes with actual coindex \(i_\ell\le(\log\ell)^A\) leave a positive-density set of indices passing their tests in each reduced progression.

### Cited findings

Thorner and Zaman give an effective Chebotarev estimate with relative error \(O(x\exp(-c\sqrt{\log x/[L:\mathbb Q]}))\) inside the main density factor, apart from the possible exceptional-zero term. That term is at most \(\operatorname{Li}(x)\) in absolute value for the upper bound used here. [Thorner–Zaman, equation (1-2)](https://msp.org/ant/2019/13-5/ant-v13-n5-p02-s.pdf#page=2) · [Earlier Kummer lower bound for balancing witnesses](inert-balancing-primes.md)

### Inferences

Uniformly for \(1\le i\le(\log x)^{A'}\), with fixed \(A'<1/2\), one has
\[
        \#\{\ell\le x:i\mid i_\ell\}
               \ll_{A'} \frac{x}{i\varphi(i)\log x}.                  \tag{4}
\]
Here and below absolute small ramified primes can be omitted. To see (4) put \(\eta=1+\sqrt2\), \(C=\mathbb Q(\zeta_{8i})\), \(L=C(\theta)\), \(\theta=\eta^{1/i}>0\). Then \([L:C]=i\). For any odd prime \(s\mid i\), \(\eta\) is not an \(s\)-th power in \(\mathbb Q(\sqrt2)\), whose units are generated by \(-1,\eta\). The usual norm argument gives degree \(s\) for the real radical there: if the degree were \(d<s\), its norm would give \(u^s=\eta^d\), contradicting coprimality with \(s\). This real field is not normal over \(\mathbb Q(\sqrt2)\), since there are nonreal conjugates. It therefore cannot be contained in the abelian extension \(C/\mathbb Q\). For \(s=2\), \(\sqrt{\eta}\) generates a real number field with a nonreal conjugate above \(1-\sqrt2\), so this root too cannot belong to \(C\). A proper Kummer subgroup of the \(i\)-th roots of unity would fix \(\eta^{1/s}\) for some \(s\mid i\). This proves the degree. The field is Galois over \(\mathbb Q\) since the other rational conjugate of \(\eta\) is \(-1/\eta\) and \(C\) contains the \(2i\)-th roots of unity. Its root discriminant is \(O(i^2)\): the cyclotomic part has root discriminant at most \(8i\), and the discriminant of the relative polynomial \(X^i-\eta\) generates the ideal \((i^i)\).

Let \(\tau=(2/\ell)\). If \(i\mid i_\ell\), then \(i\mid \ell-\tau\) and \(\eta^4\) has an \(i\)-th root in that torus. For split \(\ell\), Frobenius has the form \(\theta\mapsto\xi\theta\); for nonsplit \(\ell\) its form is \(\theta\mapsto\xi\theta^{-1}\), now with \(\xi^i=-1\). In either case all \(i\)-th roots of \(\eta^4\) differ from \(\theta^4\) by an \(i\)-th root of unity in the same split or norm-one group modulo \(\ell\). The existence of a root in that group implies \(\xi^4=1\), by taking Frobenius of \(\theta^4\). Reduction on these roots of unity is injective since \(\ell\nmid2i\); this holds automatically for any odd \(\ell\) with \(i\mid G_\ell\). There are at most four admissible lifts of each of \(O(1)\) residue classes modulo \(8i\) coming from \(\ell\equiv\pm1\bmod i\). This property is invariant under conjugacy by the finite-field interpretation, or the union of all lifts satisfying both conditions can be used since they express that same root-existence test. Its Chebotarev density is thus \(O(1/(i\varphi(i)))\). In equation (1-2), both range quantities \((\log D_L)^2/[L:\mathbb Q]\) and \([L:\mathbb Q](\log[L:\mathbb Q])^2\) are \(O(i^2\log^2(2i))\). The error there is \(o(x/\log x)\) inside the density factor uniformly in the given range. Summation over the allowed conjugacy classes yields (4).

Fix \(A<1/2\), choose \(A<A'<1/2\) to absorb fixed log-scaling constants, and count \(i=i_\ell\) as before. Interpolate (2) with (4) on each \(d\)-range using Hölder with \(0<\lambda<1\). For the first factor (2) use weight \(s^{1/\lambda}\) there, and for the second factor impose the weaker \(i\mid i_\ell\) in (4). For \(D\) in the ranges above and \(i\ll(\log D)^A\), the result is
\[
 \sum_{\substack{d\le D,\ id\pm1=\ell\ \mathrm{prime}\\
                 i\mid i_\ell,\ \ell\text{ above the sifting cutoff}}}
                 s^{\Omega(d,y)}
 \ll \left(\frac{i}{\varphi(i)}\right)^{2\lambda}
      \frac{D}{\varphi(i)^{1-\lambda}
          (\log D)^{1+\lambda(1-s^{1/\lambda})}} .                   \tag{5}
\]
For a dyadic \(d\)-range use the corresponding version of (2). Formula (4) at \(x\asymp iD\) bounds the unweighted second count by \(O(D/(\varphi(i)\log D))\). The initial interval also meets the sifting cutoff in the large-\(\ell\) application.

Now \(\sum_{i\le I}(i/\varphi(i))^{2\lambda}/\varphi(i)^{1-\lambda}\ll_\lambda I^\lambda\). Indeed this is a sum of \(i^{\lambda-1}(i/\varphi(i))^{1+\lambda}\), and the elementary bounded mean of the latter multiplicative factor followed by partial summation gives the claim. Repeating the previous two ranges changes the nonexceptional log exponent to
\[
       E=\lambda A+(s-1)+\lambda(s^{1/\lambda}-1)-B\log s .
\]
There exist \(B>1,\ 0<s,\lambda<1\) with \(E<0\). Choose \(s=1-\lambda^{2/3}\) with \(\lambda\) small. At \(B=1\), \(s-1-\log s=O(\lambda^{4/3})=o(\lambda)\), and \(s^{1/\lambda}\to0\). Thus \(E/\lambda\to A-1<0\). Finally increase \(B\) slightly above 1 keeping \(E<0\). Formula (1) stays valid. This proves the uniform tail and the positive-density survivor assertion for actual coindices through any fixed exponent \(A<1/2\). In the definition of \(i_\ell\), the orders \(z_\ell\) always exceed 1, since \(\ell\nmid V_1=1\).

### Gaps

Primes of substantially larger coindex are possible. This proof gives no upper bound for the union of the multiples of their ranks. The endpoint \(A=1/2\) is outside the uniform range established in (4).

## Is this compatible with the divergent mean count of inert prime divisors?

### Takeaway

In every fixed progression of earlier indices, the divergent first-moment lower bound persists even if one uses only primes whose actual coindex exceeds any prescribed \((\log\ell)^a\), \(a<1/2\). The multiple-set conclusion and this arithmetic mean concern different aspects of the distribution.

### Cited findings

The earlier Kummer construction in a progression gives inert primes \(\ell\equiv7\bmod8\) with \(z_\ell\) coprime to the progression modulus and \(\gg_H x/(h\varphi(h)\log x)\) occurrences of \(h\mid i_\ell\) on each dyadic range, for odd squarefree \(h\) prime to a fixed \(H\). [Inert balancing primes, rank conditions and Frobenius classes](inert-balancing-primes.md) · [Thorner–Zaman, equation (1-2)](https://msp.org/ant/2019/13-5/ant-v13-n5-p02-s.pdf#page=2)

### Inferences

The proof there remains valid for \(h\le(\log x)^\theta\) with every fixed \(\theta<1/2\). In its explicit bounds \(\log D_L\ll_H h^2\log(2h)\), \([L:\mathbb Q]\ll_Hh^2\), the two range tests are \(O_H(h^2\log^2(2h))\), the relative zero-free error is \(O(\log x\exp(-c_H\sqrt{\log x}/h))\), and the exceptional-zero inverse gap is \(O_H(h^2\log(2h))\). These all permit the stated range.

Given \(a<1/2\), choose \(a<a'<\theta<1/2\) with \(a'>0\). In the sum using \(i=\sum_{h\mid i}\varphi(h)\) keep only odd squarefree \(h\) prime to \(H\) in \(((\log x)^{a'},(\log x)^\theta]\). Except at bounded \(x\), each selected prime then has \(i_\ell>(\log\ell)^a\). On a dyadic interval through \(x\) the weight \(\sum 1/z_\ell\) is
\[
       \gg_H \frac{1}{\log x}
       \sum_{\substack{(\log x)^{a'}<h\le(\log x)^\theta\\
                       h\ {\rm squarefree},\ (h,2H)=1}}\frac1h
       \gg_{a,H}\frac{\log\log x}{\log x}.
\]
Each prime's counted weight is at most its actual \(i_\ell/(\ell-1)\). Summing through \(\ell\le\sqrt J\) as before yields the mean \(\gg(\log\log J)^2\) distinct inert divisors for indices through \(J\) in the progression, restricted to these larger coindices. The same insertion preserves the log-weighted lower bound as well.

### Gaps

This last lower bound cannot force a positive density of earlier *prime* indices to have such a witness. At a prime index \(q\) the rank of a witnessing inert prime would have to equal \(q\) exactly. Its smallest feasible prime size is studied by a different two-linear-forms sieve. [Least primes in the balancing classes](prime-balancing-indices.md)
