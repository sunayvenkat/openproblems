# Complex multiplication and successive minima below the r/4 exponent

Fix a cube-free \(d>0\) for which \(F_d:u^3+v^3=d\) has rank \(r\ge3\). Put \(t=\log(2d)\) and \(L=1+\log(m_+)/t\), where \(m_+\) is the part of \(m\) at primes \(p\equiv1\bmod3\). The recorded upper bound at these ranks is \(R(dm^3)\ll_r L^{r/4}\), improved by higher moments from rank five on. The sharp lower exponent is \(r/(r+2)\). [Theorem 1 and its proof](../reports/Counting%20sums%20of%20two%20cubes.md#prime-power-divisibility-controls-points-in-small-balls)

This note lowers the exponent by exactly \(1/(2(r+1))\), to

\[
 e_r=\frac{(r-1)(r+2)}{4(r+1)}=\frac r4-\frac1{2(r+1)},
\]

for every multiplier whose split primes satisfy a local condition. The condition is automatic at primes dividing \(d\) and at primes where \(E_d(\mathbb F_p)\) is cyclic. It can fail on at most \(L^{1/(r+1)}\) further primes at no cost. In rank three the exponent drops from \(3/4\) to \(5/8\), against the lower bound \(3/5\). In rank four it drops from \(1\) to \(9/10\), the first improvement there.

## Statement

Let \(\Lambda=\phi F_d(\mathbb Q)\subset E_d(\mathbb Q)\), with \(E_d:Y^2-dY=X^3\), \(\phi(u,v)=(-uv,u^3)\), and squared norm \(\widehat h/t\). Let \(\omega\) be a primitive cube root of unity, acting by \([\omega](X,Y)=(\omega X,Y)\). At a split prime \(p\nmid d\) let \(\rho_p:\Lambda\to E_d(\mathbb F_p)\) be reduction, and define the **CM defect**

\[
 g_p=\frac{\bigl|\rho_p(\Lambda)+\omega\rho_p(\Lambda)\bigr|}{|\rho_p(\Lambda)|}.
\]

It is an integer. It equals \(1\) when \(E_d(\mathbb F_p)\) is cyclic, because every subgroup of a cyclic group is the unique one of its order and hence \(\omega\)-stable. It is at most the smaller invariant factor \(h_p\). For \(B\ge1\) put \(s_B=\#\{p\mid m_+:\ p\nmid d,\ g_p>B\}\).

**Theorem.** For every fixed \(r\ge3\), uniformly in \(d\) of rank \(r\), \(m\) and \(B\),

\[
 R(dm^3)\ll_r L^{\frac{r^2-4}{4r}}\bigl(BL^{\frac1{r+1}}+s_B\bigr)^{\frac{r+2}{2r}}
          +L^{\frac r{r+2}}\log(2L).
 \tag{1}
\]

In particular \(R(dm^3)\ll_r L^{e_r}\) whenever at most \(L^{1/(r+1)}\) good split primes of \(m\) have \(g_p>1\). This covers every \(m\) whose good split primes all have cyclic \(E_d(\mathbb F_p)\), and every \(m\) with at most \(L^{1/(r+1)}\) distinct prime factors \(p\equiv1\bmod3\), for example a prime power. Also \(R(dm^3)\ll_{r,B}L^{e_r}\) whenever every \(g_p\le B\).

| \(r\) | \(3\) | \(4\) | \(5\) | \(6\) |
|---|---|---|---|---|
| previous exponent | \(3/4\) | \(1\) | \(175/144\) | \(36/25\) |
| \(e_r\) | \(5/8\) | \(9/10\) | \(7/6\) | \(10/7\) |
| lower exponent \(r/(r+2)\) | \(3/5\) | \(2/3\) | \(5/7\) | \(3/4\) |

From rank seven on, the higher-moment exponents remain smaller.

## Proof

**Step 1: per-level lattice counting in a shell.** For each level \(p^e\mid m_+\) let \(\Gamma_\alpha=\Gamma_{p,e}\subset\Lambda\) be its formal sublattice, of weight \(\mu_\alpha=\log p/t\) and index \(I_\alpha\). Let \(\lambda_1(\alpha)\le\dots\le\lambda_r(\alpha)\) be its successive minima. Let \(S_T\) be the represented points with \(T\le\|P\|<2T\). For \(T\) above an absolute constant, every \(P\in S_T\) has \(f(P)=\sum_{\Gamma_\alpha\ni P}\mu_\alpha\ge cT^2\), by the split-part height inequality of the report. Henk's lattice-point bound \(\#(\Gamma\cap B(R))\le2^{r-1}\prod_i(2R/\lambda_i+1)\) then gives

\[
 cT^2|S_T|\le\sum_\alpha\mu_\alpha\#\bigl(\Gamma_\alpha\cap B(2T)\setminus\{0\}\bigr)
 \ll_r\sum_{\lambda_1(\alpha)\le2T}\mu_\alpha\frac{(2T)^{k_\alpha(T)}}{\lambda_1(\alpha)\cdots\lambda_{k_\alpha(T)}(\alpha)},
 \tag{2}
\]

where \(k_\alpha(T)=\#\{i:\lambda_i(\alpha)\le2T\}\). [Henk, Successive minima and lattice points](https://arxiv.org/abs/math/0204158)

**Step 2: summing the shells below \(T_1\).** Fix a level and sum \(T^{-2}(2T)^k/(\lambda_1\cdots\lambda_k)\) over dyadic \(T\le T_1\).
- The range \(k=1\) is geometric and decreasing, so it gives \(O(\lambda_1^{-2})\).
- The range \(k=2\) is constant on each shell, so it gives \(O(\log(2+T_1)/(\lambda_1\lambda_2))\).
- For \(k\ge3\) the sum is geometric and increasing, so it gives \(O(T_1^{k-2}/(\lambda_1\cdots\lambda_k))\).

Every nonzero vector of norm at most \(s\ge1\) carries weight \(O(1+s^2)\), and there are \(O_r(s^r)\) of them, because \(\Lambda\) has absolute positive minimum. Hence the levels with \(\lambda_1\le s\) weigh \(O_r(\min(L,s^{r+2}))\). Partial summation gives \(\sum_\alpha\mu_\alpha\lambda_1(\alpha)^{-k}\ll_rL^{1-k/(r+2)}\) for \(k<r+2\). Using \(\lambda_1\cdots\lambda_k\ge\lambda_1^k\) for \(k<r\), and Minkowski's second theorem \(\lambda_1\cdots\lambda_r\gg_r AI_\alpha\) for \(k=r\), with \(A\) the covolume of \(\Lambda\), gives

\[
 \sum_{T\le T_1}|S_T|\ll_r L^{\frac r{r+2}}\log(2L)
 +\sum_{k=3}^{r-1}T_1^{k-2}L^{1-\frac k{r+2}}
 +\frac{T_1^{r-2}}A\sum_\alpha\frac{\mu_\alpha}{I_\alpha}.
 \tag{3}
\]

**Step 3: the CM pigeonhole in dimension \(2r\).** Put \(M=\Lambda+\omega\Lambda\subset E_d(K)\), \(K=\mathbb Q(\omega)\). It is free of rank \(2r\). If \(\sum_i(a_iP_i+b_i\omega P_i)=O\), applying complex conjugation and subtracting gives \((\omega-\omega^2)\sum b_iP_i=O\), so all \(b_i\) vanish, and then all \(a_i\). The automorphism \(\omega\) preserves \(\widehat h\), and complex conjugation fixes \(\Lambda\) and conjugates \(\omega\). Together with \(1+\omega+\omega^2=0\) this gives \(\langle P,\omega Q\rangle=\langle P,\omega^2Q\rangle=-\langle P,Q\rangle/2\) for \(P,Q\in\Lambda\). So the Gram matrix of \(M\) is that of \(\Lambda\) tensored with \(\bigl(\begin{smallmatrix}1&-1/2\\-1/2&1\end{smallmatrix}\bigr)\), and \(\operatorname{covol}M=(3/4)^{r/2}A^2\).

At a split prime choose \(\mathfrak p\mid p\). Then \(E_e(K_{\mathfrak p})\) is \(\omega\)-stable, and the index of \(\tilde\Gamma_\alpha=M\cap E_e(K_{\mathfrak p})\) in \(M\) is \(J_\alpha=|\rho(\Lambda)+\omega\rho(\Lambda)|\) at depth \(e\). The local group \(E(\mathbb Q_p)/E_e\) is the product of \(E(\mathbb F_p)\) and the cyclic \(p\)-group \(E_1/E_e\), whose orders are coprime. Hence \(J_\alpha=g_pI_\alpha\) at every depth, and \(J_\alpha=I_\alpha\) at split \(p\mid d\), where the local quotient is cyclic. [Local quotients](cm-denominator-nets.md#counting-local-subgroups-by-their-index)

Take a box of more than \(V\) points of \(M\), with sides adapted to a reduced basis. As in the rank-two case, using only the basis directions shorter than the radius shows that all \(O_r(V)\) differences have squared norm \(\ll_r(A^2V)^{1/r}\). Each level with \(J_\alpha\le V\) contains one of these differences. By the \(E_d(K)\) form of the height–weight inequality, each difference carries total weight \(\ll1+\) its squared norm. Thus

\[
 \sum_{J_\alpha\le V}\mu_\alpha\ll_r A^{2/r}V^{1+1/r}.
 \tag{4}
\]

**Step 4: the reciprocal-index sum.** For the levels at primes with \(g_p\le B\), the bound (4) with \(V=BU\) controls the weight of index at most \(U\). Integrating against the total weight \(L\) gives

\[
 \sum_{g_p\le B}\frac{\mu_\alpha}{I_\alpha}\ll_r A^{\frac2{r+1}}B\,L^{\frac1{r+1}}.
\]

At each of the \(s_B\) remaining primes, the formal logarithm gives \(I_{p,e}=I_p\,p^{\max(0,e-b)}\). Here the first \(b\) levels all contain a shortest vector of \(\Gamma_{p,1}\), so \(b\log p/t\ll1+(AI_p)^{2/r}\). The prime therefore contributes \(\ll(1+(AI_p)^{2/r})/I_p\ll A^{2/r}\). [All depths at one prime](cm-denominator-nets.md#bounding-the-exceptional-primes-of-one-multiplier)

Since \(A\gg1\), the last term of (3) is \(\ll_r T_1^{r-2}X\), where \(X=BL^{1/(r+1)}+s_B\).

**Step 5: the outer shells.** For \(T\ge A_1L^{1/4}\) the second-moment bound of the report gives \(|S_T|\ll_rL^{1+r/2}T^{-r-2}\), and the dyadic sum above \(T_1\) is geometric. Choose \(T_1^{2r}=L^{1+r/2}/X\). Then both \(T_1^{r-2}X\) and \(L^{1+r/2}T_1^{-r-2}\) equal the first term of (1).

If \(X\le L^{1/2}\), then \(T_1\ge L^{1/4}\cdot L^{(1/2)/(2r)}\) exceeds \(A_1L^{1/4}\) for large \(L\), so Step 5 applies. Otherwise the first term of (1) exceeds \(L^{r/4}\), and the previous bound suffices.

The intermediate terms in (3) are below \(L^{e_r}\) at the value of \(T_1\) for \(X=L^{1/(r+1)}\). They only decrease when \(X\) grows. The inner ball and bounded \(L\) contribute \(O_r(1)\). This proves (1). Taking \(X\asymp L^{1/(r+1)}\) in (1) gives the exponent \(\frac{r^2-4}{4r}+\frac{r+2}{2r(r+1)}=e_r\). \(\square\)

## An unconditional range: small primes, arbitrary exponents

**Corollary.** Suppose every good split prime dividing \(m\) is at most \(Y\), with arbitrary exponents. Then

\[
 R(dm^3)\ll_r L^{\frac{r^2-4}{4r}}\Bigl(L^{\frac1{r+1}}+\sqrt Y\,L^{\frac1{2(r+1)}}\Bigr)^{\frac{r+2}{2r}}+L^{\frac r{r+2}}\log(2L).
\]

In particular \(R(dm^3)\ll_rL^{e_r}\) if \(Y\le L^{1/(r+1)}\). The exponent is strictly below \(r/4\) whenever \(Y\le L^{4/(r+2)-1/(r+1)-\delta}\). In rank three this means \(R\ll L^{5/8}\) for \(Y\le L^{1/4}\), and a power saving over \(L^{3/4}\) for \(Y\le L^{11/20-\delta}\).

*Proof.* Two facts bound the number of large-defect primes:
- At a good split prime, \(g_p\le h_p\), because the \(\omega\)-closure lies in the \(e\)-torsion, which has order \(\gcd(e,h_p)\,e\).
- The Eisenstein lattice count (7c) of the CM note gives \(\#\{p\le Y:\ h_p>B\}\ll Y/B\), uniformly in the twist.

Hence \(s_B\ll Y/B\) in (1). If \(Y\ge L^{1/(r+1)}\), take \(B=\sqrt Y\,L^{-1/(2(r+1))}\ge1\); otherwise take \(B=1\). This makes \(BL^{1/(r+1)}+s_B\ll L^{1/(r+1)}+\sqrt YL^{1/(2(r+1))}\). The first term of (1) is below \(L^{r/4}\) exactly when \(BL^{1/(r+1)}+s_B<L^{2/(r+2)}\). \(\square\) [Counting primes with large \(h_p\)](cm-denominator-nets.md#bounding-the-exceptional-primes-of-one-multiplier)

**Corollary (square-free multipliers).** Let \(m\) be square-free, and put \(L_0=1+t^{-1}\sum_{p\mid m\text{ good split}}\log p\). Suppose every good split prime of \(m\) is at most \(L_0^{c}\), and fix \(\delta>0\). Then

\[
 R(dm^3)\ll_{r,\delta}L_0^{\,e_r+\frac{r+2}{r(r+4)}\max\left(0,\ c-\frac{r+2}{2(r+1)}\right)+\delta}.
\]

The exponent is below \(r/4\) for \(c<c_r=\frac{r+2}{2(r+1)}+\frac{r(r+4)}{2(r+1)(r+2)}\). In rank three \(c_3=23/20\), and \(c=1\) gives the exponent \(5/8+5/56=5/7\). Square-free multipliers always have \(c\ge1-o(1)\), because \(L_0\le1+Y/t\). So the range is not empty. In rank three it allows every good split prime up to \(L_0^{23/20-\delta}\).

*Proof.* At high positive points of a square-free multiplier, the good split primes carry weight \(\gg H(P)\). Hence the proof of (1) runs with only the first levels at these primes, with total weight \(L_0\). [Square-free weights](cm-denominator-nets.md#bounding-the-exceptional-primes-of-one-multiplier) Instead of counting the primes with \(h_p>B\), bound their weight by (7c) and partial summation:

\[
 W_B=\sum_{p\le Y,\ h_p>B}\frac{\log p}t\ll\frac{Y\log Y}{B}.
\]

On these levels use the real pigeonhole, which gives weight \(O(A^{2/r}U^{1+2/r})\) at index at most \(U\). Then \(\sum\mu/I\ll A^{2/(r+2)}W_B^{2/(r+2)}\), and the top term of (3) is controlled by \(X=BL_0^{1/(r+1)}+W_B^{2/(r+2)}\). Balance \(B\) to equalize the two parts, taking \(B=1\) if the balancing value is smaller. With \(Y=L_0^c\) this gives \(X\ll L_0^{\frac1{r+1}+\frac{2c-(r+2)/(r+1)}{r+4}+\delta}\). Step 5 then yields the stated exponent. \(\square\)

## Why the saving is exactly \(1/(2(r+1))\)

Without complex multiplication, a box in \(\Lambda\) alone gives weight \(O(A^{2/r}U^{1+2/r})\) at index at most \(U\). Then \(\sum\mu/I\ll L^{2/(r+2)}\), and the same balance in Step 5 returns exactly the old exponent \(r/4\). The method loses nothing relative to the second-moment argument. Its whole gain comes from replacing the real dimension \(r\) by the complex dimension \(2r\) in the pigeonhole. In rank two the same estimate is equation (6) of the CM note. There the top and intermediate terms merge, and the result is the bound \(\sqrt L\log(2L)\).

## What remains

The only obstruction to \(e_r\) for every multiplier is again a multiplier with more than \(L^{1/(r+1)}\) distinct primes of large CM defect. This is the same local phenomenon that leaves a logarithm in rank two. The CM defect is genuinely different from noncyclicity. On \(d=1729\), with the rational subgroup generated by \((1,12)\) and \((9,10)\), \(E_d(\mathbb F_p)\) is noncyclic at 33 of the 56 good split primes below 700. The image is enlarged by \(\omega\) at only 10 of them. At every one of the 56 primes, the closure order divides \(\gcd(e,h_p)\,e\), where \(e\) is the exponent of the image. [Exact check](../code/check_829_fixed_rank_cm_exponents.py)

**The local inputs alone cannot remove the condition.** At one level, write \(I\) for the index, \(e\) for the exponent of the image, \(g\) for the CM defect and \(J=gI\). The inputs used above give the following constraints.
- Real pigeonhole: the weight at \(I\le U\) is \(O(U^{1+2/r})\).
- CM pigeonhole: the weight at \(J\le V\) is \(O(V^{1+1/r})\).
- Closure bounds: \(J\mid\gcd(e,h_p)\,e\) and \(J\le e^2\).
- Two generators: \(e\le I\le e^2\).
- Exponent classes: by the common-kernel lemma, the levels whose exponent divides \(e\) weigh at most \(e^2\lambda_1(\Lambda)^2+C\).

These constraints exclude very noncyclic images. Exponent at most \(E\) forces \(J\le E^2\), hence weight \(O(E^{2+2/r})\). They do not exclude cyclic images, for which \(e=I\). Put weight \(U^{1+2/r}\) at index \(U\) on levels with cyclic image and defect \(g\ge U^{1/(r+1)}\), for each dyadic \(U\le L^{r/(r+2)}\). Every constraint above then holds. This weight profile saturates the real bound, so \(\sum\mu/I\asymp L^{2/(r+2)}\), and Step 5 returns exactly \(r/4\). Equivalently, any argument using only these inputs can gain over \(r/4\) only through the levels with \(g<I^{1/(r+1)}\).

Large defect does occur at small index. At \(p=157\) on \(d=1729\) the image has order \(4\) and defect \(4\). Removing the hypothesis therefore needs genuinely new arithmetic input. One option is a bound on how much denominator weight of short rational points can lie at primes whose reductions are \(\omega\)-defective. That is a Chebotarev statement in the Kummer extensions \(K(E[g],g^{-1}\Lambda)\), restricted to prime divisors of specified denominators.
