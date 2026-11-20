# Superpolynomial growth of an integral square at a prime exponent

## What does polynomial growth force?

### Takeaway

Fix a real number \(s>0\). For all sufficiently large primes \(p\), no odd integer \(3\le v\le p^s\) makes \(1+2v\theta+\theta^2\) a square in \(\mathbb Z[\theta]\), where \(\theta=2^{1/p}\). The first three sections exclude \(v^2\not\equiv1\pmod p\). The final section settles the other two residues. The marked-equation bound \(v<10^{120}p^{16}\) then implies that only finitely many primes admit a marked square with this integral power-basis square root. This result does not use an irrationality measure or a Pell hypothesis on the base. [Pure-field descent](prime-indices.md) · [Bennett bound](mixed-diophantine.md)

### Cited findings

- Write \(B(X)=\sum_{i=0}^{p-1}b_iX^i\) for the square root, \(m=(p+1)/2\), \(b_k^+=b_{m+k}\), \(b_k^-=b_{m-k}\), and \(N_k=b_k^-+b_k^+\). In the central range the reflection congruence gives \(d_k=(b_k^--b_k^+)/p\in\mathbb Z\). The Fourier energy estimate gives \(\lvert b_k^- e^{-kL}-b_k^+ e^{kL}\rvert\ll 1/(p\sqrt v)\), with \(L=(\log 2)/p\). These estimates include all choices of signs of the global square root. [Reflection congruence and Parseval estimate](fourier-reflection.md)

### Inferences

Take \(K=\lfloor\log p\rfloor\), so \(K\to\infty\), while every fixed power of \(K\) is \(p^{o(1)}\). The Fourier bound on \(\sum b_i^2\theta^{2i}\) gives \(\lvert N_k\rvert\ll\sqrt v\). Expanding the two exponentials in the displayed estimate gives, uniformly for \(1\le k\le K\),
\[
 |d_k|\ll K\sqrt v/p^2,qquad
 kN_k=d_k\,p k\coth(kL)+O(v^{-1/2}).                     \tag{1}
\]
Here the second error follows by multiplying the Fourier error by \(k/\sinh(kL)\ll p\). For the first one use \(pd_k=N_k\tanh(kL)+O(1/(p\sqrt v))\).

Choose an integer \(n>s+2\) and let \(F(x)\) be the Taylor polynomial in \(x=k^2\), up through degree \(n\), of \(pk\coth(kL)\). The convergent Taylor expansion of \(z\coth z\) at zero gives truncation error \(O_n(K^{2n+2}p^{-2n})\). Thus (1) yields
\[
           |kN_k-d_kF(k^2)|\ll_s p^{o(1)}/\sqrt v.        \tag{2}
\]
Choose a fixed integer \(A\ge n\) with \(2(A+1)>sn/2\), and set \(x_k=k^2\). Use the integer matrix whose columns are the \(A+1\) values \(d_k x_k^j\) for \(0\le j\le A\) and the \(A-n+1\) values \(kN_k x_k^j\) for \(0\le j\le A-n\). In any square full-column minor, subtract the column of \(d_kF(x_k)x_k^j\) from the column of \(kN_kx_k^j\). Bounds (1) and (2), followed by the determinant expansion into permutations, give
\[
 |\det|\ll_s p^{o(1)} (\sqrt v/p^2)^{A+1}v^{-(A-n+1)/2}
        =p^{-2(A+1)+o(1)}v^{n/2}<1.
\]
Every such minor is an integer and therefore is zero. There are primitive integer polynomials \(P,Q\), meaning the full list of their coefficients has gcd 1, with degrees at most \(A,A-n\) respectively and not both zero, such that
\[
                  P(k^2)d_k+kQ(k^2)N_k=0                 \tag{3}
\]
for every \(1\le k\le K\). This deduction allows \(d_k=0\) and uses neither a density hypothesis nor a common denominator for the ratios.

### Gaps

This conclusion is asymptotic in the prime. In the proof below all exceptional counts depend only on the chosen degrees, which in turn depend only on \(s\).

## What is the second congruence supplied by the square root?

### Takeaway

The reflected differences divided by \(p\) obey an inhomogeneous three-term recurrence. Its forcing term is nonzero for generic residues of \(v\). [First congruence](fourier-reflection.md)

### Inferences

Let \(f=1+2vX+X^2\), \(Z=X^p-2\), and \(B^2=f+ZH\) in \(\mathbb Z[X]\). Write \(s_0=B(2)\bmod p\); the simple-root argument at \(X=2\) gives \(s_0\ne0\), and \(s_0^2=5+4v\). In ordinary polynomials over \(\mathbb F_p\), folding the top coefficients of \(f^m\) gives exactly
\[
                 s_0 B=f^m-Z(X+v).
\]
Since \(f^p=1+2vX^p+X^{2p}\) over this field, \((f^p-s_0^2)/Z=X^p+2+2v\). Squaring the preceding identity, subtracting \(s_0^2 f\), then dividing by \(Z\) and reducing modulo \(Z\), gives
\[
 H\equiv \frac{4+2v}{s_0^2}f-\frac{2}{s_0}B(X+v)\pmod{p,Z}.
\]
Differentiate the original integer identity, multiply by \(XB\), then reduce modulo \(Z\), using \(X^p=2\). This gives
\[
 2XfB'-Xf'B\equiv2pBH\equiv2pCfB-4ps_0^{-1}f(X+v)\pmod{p^2,Z},
  \qquad C=(4+2v)/s_0^2\in\mathbb F_p .                  \tag{4}
\]
At a middle coefficient \(i\), the last summand and the folded top terms vanish. Dividing its coefficient equation by 2 gives
\[
 (i-pC)b_i+v(2i-3-2pC)b_{i-1}+(i-3-pC)b_{i-2}\equiv0\pmod{p^2}.
\]
Put \(i=m+k+1\), \(A_k=k+3/2\), \(C_k=k-3/2\), and \(\kappa=1/2-C=-3/(2(5+4v))\ne0\). Define
\[
  (Lu)_k=A_k u_{k+1}+2vk u_k+C_k u_{k-1},\qquad
  (Ju)_k=u_{k+1}+2v u_k+u_{k-1}.
\]
Then \((L+p\kappa J)b^+\equiv0\pmod{p^2}\) and, by reflection, \((L-p\kappa J)b^-\equiv0\pmod{p^2}\). Put \(a_k=b_k^+\bmod p=b_k^-\bmod p\). The pair of recurrences implies
\[
                    La=0,\qquad Ld=2\kappa Ja\pmod p.    \tag{5}
\]

## Why is a rational relation incompatible with (5)?

### Takeaway

For \(v\not\equiv\pm1\pmod p\), equations (3) and (5) cannot both hold throughout this growing interval. For \(v\not\equiv0\) the obstruction is a half-integer that an exponent of a rational function cannot assume in large characteristic. The residue \(v\equiv0\) gives a separate finite-difference obstruction.

### Inferences

Modulo \(p\), the sequence \(s_0a_k\) consists of the coefficients of \(f^m\) at \(m+k\). The coefficient of \(X^2\) equals \((1-v^2)/2\ne0\). The first recurrence propagates any two consecutive zeros backwards to this coefficient in the index range from the center back to 2, since the backwards coefficient is nonzero until reaching that index. More explicitly, at the ordinary coefficient index \(i\) used in (4) this is the condition \(i-3\ne0\) for \(i\ge4\). Thus a run of consecutive zeros of length two is impossible in the chosen central window. As \(P,Q\) are jointly primitive, at least one of them survives modulo \(p\). If \(P\equiv0\), (3) would give \(a_k=0\) except at a bounded number of indices, which is impossible. Thus the rational function
\[
                  R(k)=-2k\,Q(k^2)/P(k^2)\in\mathbb F_p(k)
\]
is defined outside a bounded exceptional set and satisfies \(d_k=R(k)a_k\) there. This also covers the identically zero function. All functions and their shifts in what follows have degrees bounded in terms of \(s\) alone. A rational equality holding at an unbounded number of distinct arguments away from poles is consequently an identity for sufficiently large \(p\).

Subtract \(R(k)(La)_k\) from \((L(Ra))_k\). As \(k(Ja)_k=(3/2)(a_{k-1}-a_{k+1})\), this gives
\[
 U(k)a_{k+1}+V(k)a_{k-1}=0,
\]
where \(U=A_k(R(k+1)-R(k))+3\kappa/k\) and \(V=C_k(R(k-1)-R(k))-3\kappa/k\). Both functions cannot vanish identically. The two claimed vanishing identities would give respectively
\[
  R(k+1)-R(k)=\frac{-3\kappa}{k(k+3/2)}
     =\frac{-3\kappa}{(k+1)(k-1/2)},
\]
whose denominators differ and \(p>3\).

Suppose first that \(v\not\equiv0\pmod p\). Neither \(U\) nor \(V\) can vanish identically alone, since the other would force almost all \(a_k\) to vanish. If \(A_kV-C_kU\) vanished identically, the last recurrence would be a nonzero rational multiple of \(A_ka_{k+1}+C_ka_{k-1}=0\), contradicting \(La=0\) at the unboundedly many nonzero \(2vka_k\). Solving the two relations gives a nonzero rational \(H(k)\) of bounded degree with \(a_{k+1}=H(k)a_k\) outside a bounded exceptional set. Applying this also at \(k-1\), at the unboundedly many indices where \(a_k\ne0\) away from exceptional points and their shifts, shows that
\[
        (k+3/2)H(k)+2vk+(k-3/2)/H(k-1)=0                 \tag{6}
\]
is a rational identity.

At infinity the degree of the numerator of \(H\) minus that of its denominator is zero, since otherwise one summand of (6) dominates both others. Write \(H=\lambda P_1/Q_1\), with coprime monic polynomials of degree \(e\). Write also \(H=\lambda(1+b/k+O(k^{-2}))\). The first two terms of (6) in powers of \(k\) give \(\lambda+\lambda^{-1}=-2v\) and \((\lambda-\lambda^{-1})(b+3/2)=0\). Our hypothesis \(v^2\ne1\) gives \(b=-3/2\). Clearing denominators in (6), then using coprimality, yields
\[
 Q_1(k)\mid (k+3/2)P_1(k-1),\qquad
 P_1(k-1)\mid(k-3/2)Q_1(k).
\]
Cancel \(G=\gcd(Q_1(k),P_1(k-1))\). The two residual monic factors have equal degree and are either both 1, or \(Q_1/G=k+3/2\) and \(P_1(k-1)/G=k-3/2\). The first case gives \(H=\lambda G(k+1)/G(k)\) and \(b=e\). The second gives \(H=\lambda G(k+1)(k-1/2)/(G(k)(k+3/2))\) and \(b=e-3\). Neither equals \(-3/2\) when \(p>2e+3\).

Finally, take \(v\equiv0\pmod p\). The coefficients of \((1+X^2)^m\) at even indices \(0\le 2i\le2m\) are \(\binom mi\ne0\bmod p\); all odd-index coefficients vanish. At each central index \(k\) with the opposite parity to a nonzero neighbor, (5) gives \(a_{k-1}=-A_ka_{k+1}/C_k\). Substituting in the inhomogeneous equation yields the rational identity
\[
          R(k+1)-R(k-1)=-6\kappa/[(k+3/2)(k-3/2)].         \tag{7}
\]
There are unboundedly many such indices. Put \(T(k)=R(k-1)\). If a pole of \(T\) lies at an element of the prime field, its consecutive translates by 2 form a cycle of length \(p\). A proper consecutive run of \(t\) poles in this cycle contributes poles to \(T(k+2)-T(k)\) at its two endpoints, distance \(2t\) in the additive field, since precisely one summand has a pole at either endpoint. The right side has its only two poles at \(\pm3/2\). It follows that a run of poles on this orbit must have \(2t=3\) or \(-3\) modulo \(p\), so \(t\ge(p-3)/2\). Such a run exists since the right side has poles in the orbit. This contradicts the fixed bound on the degree of \(R\). This proves the stated theorem.

### Gaps

When \(v\equiv\pm1\pmod p\), all the middle \(a_k\) vanish. A different polynomial identity settles these cases.

## Why do the two exceptional residues also fail?

### Takeaway

For \(v\equiv\epsilon\pmod p\), \(\epsilon\in\{1,-1\}\), a fixed truncation of the local binomial series forces an exact square in \(\mathbb Q[X]\) once \(p\) is large in terms of \(s\). This is the separate argument supplied in the joint audit.

### Inferences

Put \(h=v-\epsilon\) and \(W=1+\epsilon X\). In the complete ring \(\mathbb Z_p[X]/(X^p-2)\), the polynomial \(W\) is a unit, since \(1+2\epsilon\ne0\bmod p\). The reduction ring \(\mathbb F_p[X]/(X-2)^p\) is local, and its only square roots of 1 are \(\pm1\). Therefore for one global sign the binomial expansion in this ring gives
\[
              B=\pm W\sum_{i\ge0}\binom{1/2}{i}(2hX/W^2)^i.
\]
The coefficients \(\binom{1/2}{i}\) are \(p\)-integral for odd \(p\), by continuity from ordinary binomial coefficients on nonnegative integers approximating \(1/2\) in \(\mathbb Z_p\). The expansion thus converges and is the unique root of the prescribed sign, by invertibility of the sum of two roots of the same sign.

Choose a fixed integer \(t>s/2\). Multiplying by \(W^{2t-1}\) gives, modulo \(p^{t+1}\), the polynomial of degree at most \(2t\)
\[
               \pm\sum_{i=0}^{t}\binom{1/2}{i}(2h)^iX^i W^{2t-2i}.
\]
The reduced representative \(H\in\mathbb Z[X]\) of \(W^{2t-1}B\) modulo \(X^p-2\) has individual coefficients bounded by \(2^{2t}\max|b_i|\ll_t\sqrt v\) for \(p>4t\). At most one wraparound occurs in each coefficient contribution. Each coefficient above degree \(2t\) is divisible by \(p^{t+1}\), hence exactly zero since \(v\le p^s\) and \(p\) is sufficiently large. Thus \(H^2\equiv W^{4t-2}f\pmod{X^p-2}\) is an equality of ordinary polynomials, since both sides have degree at most \(4t<p\). It forces \(f=1+2vX+X^2\) to be a square in \(\mathbb Q(X)\), contrary to its two simple zeros for integer \(v\ge3\). This completes the superpolynomial-growth proof for all residues.

### Gaps

The marked norm equation need not produce a square root in the integral power basis. The obstruction includes a possible nontrivial unramified quadratic extension of \(\mathbb Q(2^{1/p})\), or a denominator at a Wieferich prime. The present proof leaves these cases and the finite set of smaller primes. [Local and class-group alternatives](mixed-diophantine.md)

## An explicit cutoff and an all-height consequence for the main Pell family

**Theorem.** If \(p\ge19\) is prime, \(v\ge3\) is odd, \(4T_p(v)+5\) is a square, and \(1+2v\theta+\theta^2\) is a square in \(\mathbb Z[\theta]\), then
\[
                         p<10^{100000},\qquad v<10^{1600120}.       \tag{8}
\]
These deliberately coarse constants are small enough to exclude the entire case on the main Pell family. Here are the choices establishing them.

Suppose \(p\ge10^{100000}\). The independently proved Bennett bound gives \(v<10^{120}p^{16}\le p^{17}\). Fix \(K=10^5,\ n=9,\ A=45\) in the interpolation argument. All coefficients used are strictly between 2 and \(p-2\). Write \(\ell=\log 2\), \(u=k\ell/p\), \(1\le k\le K\). In the notation of the Fourier proof, its equation (2) gives \(\sqrt E<1/(p\sqrt v)\), since \(\theta<1.04\), \(\theta-\theta^{-1}<1.4/p\), and \(2v-(\theta+\theta^{-1})>v\). Also \(\max |b_i|<2\sqrt v\). Hence
\[
 |b_k^--e^{2u}b_k^+|<1/(p\sqrt v),\quad
 |d_k|\le 10K\sqrt v/p^2,\quad
 |kN_k-d_k p k\coth u|<2/\sqrt v .
\]
For the last inequality the coefficient multiplying the first error is \(2k/(e^{2u}-1)\le p/\ell\). On the complex disk \(|z|\le1\), \(|\sinh z/z-1|\le\sinh(1)-1<0.18\) and \(|\cosh z|<1.55\). Thus the Taylor coefficients of \(z\coth z\) have absolute value at most 2 by Cauchy's estimate. It is even. Truncating after its degree-18 term with \(u<0.01\) gives an error at most \(3u^{20}\). As \(pk\coth u=(p^2/\ell)u\coth u\), the polynomial \(F(k^2)\) has error at most \(5K^{20}p^{-18}\). Multiplication by \(|d_k|\) costs at most \(50K^{21}\sqrt v/p^{20}\le1/\sqrt v\), using \(v\le p^{17}\). Thus the last column bound before multiplying by \(x_k^j\) is \(3/\sqrt v\).

There are 46 columns of the first type and 37 of the second. Their absolute entry bounds after column subtraction are \(10^{456}\sqrt v/p^2\) and \(10^{361}/\sqrt v\), respectively. Therefore every full minor has absolute value less than
\[
  83!\,10^{456\cdot83}p^{-92}v^{9/2}
              <10^{38100}p^{-31/2}<1.
\]
This proves (3) on this fixed window.

For clarity, the finite-characteristic identity arguments also fit inside the same window. Define the degree of a rational function to be the maximum of its numerator and denominator degrees, assigning 0 to the zero function. The reduced \(R\) has degree at most 90. A single shifted value of \(R\) has the same degree. Each of \(U,V\) in the proof has degree at most 182, and \(D=C_k U-A_k V\) has degree at most 366. When \(v\ne0\) and \(D,V\) are nonzero, \(H=2vkV/D\) has degree at most 549. The numerator obtained by clearing (6) has degree at most \(1100\): its three terms have common denominator \({\rm den}(H(k)){\rm num}(H(k-1))\). To count test indices, exclude both endpoints, and poles or zeros of the nonzero functions occurring in
\[
 P(k^2),\ R(k),\ U(k),\ V(k),\ D(k),\ H(k),\ k,\ A_k,\ C_k
\]
at each of the shifts \(k-2,k-1,k,k+1,k+2\). There are fewer than \(5\cdot2(90+90+182+182+366+549+3)+10<15000\) excluded positions. With \(10^5\) positions and no two consecutive zero \(a_k\), more than 34000 positions remain with a specified one of \(a_k,a_{k-1},a_{k+1}\) nonzero. The same count, omitting undefined functions, disposes of the cases in which \(U,V\), or \(D\) vanish identically. If \(P\equiv0\bmod p\), the nonzero polynomial \(kQ(k^2)\) has degree at most 73 and cannot vanish at half the positions. For \(v=0\), the active parity supplies equally many positions for (7), whose cleared numerator has degree below 400. All arguments are distinct modulo \(p\). Finally \(p>2\cdot549+3\) excludes the two integer values of the coefficient \(b\) in (6), and \(p>2\cdot90+3\) excludes the pole chain of (7).

For \(v\equiv\pm1\bmod p\), take truncation order \(t=9\) in the preceding section. The coefficients are bounded by \(2^{18}\max|b_i|<2^{19}\sqrt v<p^{10}\), and both sides of the resulting polynomial identity have degree at most 36. This closes the last residues and gives the prime bound. Substituting it into \(v<10^{120}p^{16}\) gives the bound on \(v\). [Proof of the polynomial upper bound](mixed-diophantine.md)

**Application to an actual second pair.** Write \(V_j=T_h(t)\) for the even half-index, where \(t\) is the fundamental integral Pell coordinate of its square class. On the branch \(h=1\) a second pair has \(j>10^8\), by the existing all-partner calculation, and \(t=V_j>5^{j-1}>10^{1600120}\). If \(r\) is the odd index and \(p\mid r\), set \(v=T_{r/p}(t)\ge t\). Equation (8) rules out the power-basis square root for **every** such \(p\), including \(r=p\). Consequently each \(p\) is base-2 Wieferich or the ordinary class number of \(\mathbb Q(2^{1/p})\) is even. At a non-Wieferich prime the stronger normal-closure 2-rank bound \(p-1\) holds. These assertions have no uncomputed finite exception on the branch \(h=1\). The case \(h>1\) remains an effectively finite problem, and a prime with either of these arithmetic properties can still occur on \(h=1\). [All-partner computation](mixed-search.md) · [Descent and normal-closure argument](mixed-diophantine.md) · [Finiteness for \(h>1\)](evenindex.md)
