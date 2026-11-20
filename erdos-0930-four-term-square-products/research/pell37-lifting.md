# Square values of \(5+4T_{37}(V_j)\)

Write \((3+\sqrt8)^j=U_j+V_j\sqrt8\), and let \(T_m\) be the Chebyshev polynomial of the first kind.

**Theorem.** The integer solutions of \(5+4T_{37}(V_j)=y^2\) have \((j,|y|)=(-1,1)\) or \((1,3)\). In particular, two positive four-term blocks with square joint product cannot have Pell indices \(2h\) and \(37h\), for any \(h\ge1\).

Indeed, put \(H(n)=n^2+3n+1\). The product of the block starting at \(n\) is \(H(n)^2-1\), and \(4H(n)+5=(2n+3)^2\). Blocks with square joint product therefore have \(H\)-values \(T_i(t)\) in the Pell sequence of their common squarefree part, where \(t\ge2\). If one index is \(2h\), the identity \(4T_{2h}(t)+5=8T_h(t)^2+1\) gives \(T_h(t)=V_j>1\) for a positive \(j\). An index \(37h\) would give the square in the theorem by composition. This covers either chronological order. [Luca and Walsh, pp. 281–283](https://hrcak.srce.hr/file/27924)

## An upper bound for the Pell index

Assume \(j\ge1\) and \(4T_m(V_j)+5=y^2\), initially for any odd \(m\ge37\). Let
\[
 \theta=2^{1/m},\quad K=\mathbb Q(\theta),\quad
 \gamma=2(\theta+\theta^{-1}),\quad b=\sqrt{4V_j+\gamma},\quad L=K(b).
\]
Use positive real radicals. All conjugates of \(\gamma\) are \(2(\theta\zeta^i+\theta^{-1}\zeta^{-i})\), for \(\zeta\) a primitive \(m\)-th root of unity. The monic polynomial with negatives of these roots is \(2^{m-1}(4T_m(W/4)+5)\), by the Chebyshev trace formula. Consequently \(N_{K/\mathbb Q}(4V_j+\gamma)=2^{m-1}y^2\) is a square.

We use \([K:\mathbb Q]=m\), \([L:K]\le2\), and \(\operatorname{rd}(L)\le\sqrt{96m^3}\), where \(\operatorname{rd}\) denotes the absolute root discriminant. The discriminant of \(X^m-2\) gives \(|D_K|\le2^{m-1}m^m\). Outside the rational primes dividing \(6m\), the conjugates of \(\gamma\) are distinct modulo every prime of the splitting field. For \(i\ne k\) their difference is \(2\theta(\zeta^i-\zeta^k)(1-\theta^{-2}\zeta^{-i-k})\). If the last factor vanished, taking \(m\)-th powers would give \(4=1\) in the residue field. The splitting field of \(X^m-2\) is unramified at these primes. The square norm forces even valuations for \(4V_j+\gamma\), since at most one conjugate factor vanishes. Thus \(L/K\) is unramified there. Its relative discriminant at the odd primes above \(3m\) divides the product of those primes, by tameness. At a prime above 2, take an integral representative of the quadratic square class with valuation zero or one. The discriminant exponent of the corresponding quadratic order is at most \(2v(2)+1\). The tower formula gives \(|D_L|\le(96m^3)^m\) when \([L:K]=2\). When \(L=K\), the bound on \(D_K\) already suffices. [Quadratic ramification and discriminant formulas, Lemmas 3.5–3.7](https://arxiv.org/pdf/2310.09704#page=8)

Set \(x=(1+\sqrt2)^j\), \(a=1/\sqrt2\), and \(\mu=\sqrt{-2}\). Work in the field
\[
 F=K(\sqrt2,\mu,\sqrt a\,b),\qquad d=[F:\mathbb Q]\le8m .
\]
It is a subfield of \(L(2^{1/4},\mu)\). The root discriminant of a subfield is at most that of its extension, and the root discriminant of a compositum is bounded by the product of the root discriminants. The polynomials \(X^4-2\) and \(X^2+2\) therefore give
\[
 \operatorname{rd}(F)\le \sqrt{96m^3}\,2^{11/4}\sqrt8 .
 \tag{1}
\]
The field is totally imaginary and has \(d/2\) archimedean places. [Compositum inequality, Bérczes et al., Lemma 3.6(ii)](https://arxiv.org/pdf/2310.09704#page=9)

The identity \(4V_j=a(x^2-x^{-2})\) yields
\[
 C=2ax^2+\gamma,\qquad E=C+2\sqrt a\,b x,\qquad
 E(C-2\sqrt a\,b x)=\gamma^2+2 .
\]
Take \(S\) to consist of the archimedean places and the primes of \(F\) dividing \(2(\gamma^2+2)\). All displayed quantities are integral outside \(S\), and \(x,a,E\) are \(S\)-units. Since
\[
   (E-\gamma+\mu)(E-\gamma-\mu)=4ax^2E ,
\]
both factors are \(S\)-units. Hence \(u=(E-\gamma+\mu)/(2\mu)\) and \(1-u\) are \(S\)-units. At the embedding with positive real radicals, \(|u|>x^2/2\). The absolute logarithmic Weil height thus satisfies
\[
                j < d\,\mathrm h(u)+1 .
 \tag{2}
\]
This follows from \(d\,\mathrm h(u)\ge\log |u|\), \(2\log(1+\sqrt2)>1\) and \(\log2<1\).

For \(m=37\), at most eight primes of \(K\) lie beneath the finite places in \(S\). Indeed,
\[
 \gamma^2+2=2(2\theta^2+1)(\theta^2+2)/\theta^2 .
\]
The two factor norms are \(2^{39}+1=3^2\cdot2731\cdot22366891\) and \(2^{37}+4=4(2^{35}+1)=4\cdot3\cdot11\cdot43\cdot281\cdot86171\). An odd prime dividing either factor fixes \(\theta^2\), hence also \(\theta=2/(\theta^2)^{18}\), in its prime field. All seven odd rational primes are prime to the discriminant of \(X^{37}-2\). A specified linear root gives exactly one prime of \(K\), with residue degree one. At 3 both factors give the same root. At 2 the defining polynomial is Eisenstein, hence there is one prime of residue degree one. It follows that \(t=|S_{\rm fin}|\le64\), \(s=|S|\le212\), and \(\log P_S<136\), where \(P_S\) is the maximum norm of a prime in \(S_{\rm fin}\). Here \([F:K]\le8\) also bounds the relative residue degrees. Inequality (1) gives \(\log |D_F|<3160\).

By the class-number–regulator bound and the \(S\)-regulator inequality,
\[
 \log^*R_S \ \le\ 1580+295\log3160+64\log136 < 4275,\qquad
 \log^* z=\max(1,\log z).
\]
Győry–Yu's bound for \(u+(1-u)=1\) is
\[
 \mathrm h(u)<(16ds)^{2(s+3)} P_S
 \left(1+\frac{\log^*R_S}{\log^*P_S}\right)R_S .
\]
The logarithm of the right side is less than \(5950+136+9+4275=10370\). Equation (2) now gives \(\log j<10380\). [Class-number–regulator bound, Lemma 3.1](https://arxiv.org/pdf/2310.09704#page=7) · [Győry, Theorem A and Lemma 1](https://publi.math.unideb.hu/paper/2308/download/10_5486_PMD_2019_8557.pdf)

## Lower bound from congruences

For an even \(j\), \(V_j\) and \(T_{37}(V_j)\) are even, so the mark is \(5\bmod8\). Thus \(j\) is odd. Starting with period 2520, enumerate the residues of \((U_j,V_j)\) by multiplication by \(3+\sqrt8\) in finite fields. Keep indices for which \(5+4T_{37}(V_j)\) is zero or a quadratic residue. The first row of the checker leaves exactly \(1,1259,1261,2519\bmod2520\), giving \(j\equiv\pm1\bmod1260\). For \(q=3,5,11,13,17,19,23,29,31,37\), the same test at period \(2520q\), starting with this necessary condition, leaves exactly \(\pm1\bmod1260q\). The signs agree since all these moduli share 1260. Denote their least common multiple by \(M_0\). [Elementary residue checks and exact test primes](pell37-lifting.py)

Suppose already \(j\equiv\sigma\bmod M\) with \(\sigma\in\{1,-1\}\) and \(M_0\mid M\). To adjoin one factor of an odd prime \(q\), write \(A=q^{v_q(M)}\) and \(D=(\sigma j-1)/A\bmod q\). For each recorded cofactor \(k\mid M_0\) coprime to \(q\), put \(n=kAq+1\). The certificate supplies \(s_0^2\equiv8\bmod n\) and verifies \(g^q=1\) for \(g=(3+s_0)^{kA}\bmod n\). Because \(k\mid \sigma j-1\), writing \(\sigma j=1+kAi\) gives \(i\equiv D/k\bmod q\). Thus
\[
 w=(3+s_0)\bigl(g^{\,k^{-1}\bmod q}\bigr)^D,\qquad
 V_j\equiv\sigma\,\frac{w-w^{-1}}{2s_0}\pmod n .
\]
For every \(1\le D<q\) and each sign separately, at least one witness has Jacobi symbol \(-1\) for the proposed square. This forces \(D=0\) and \(j\equiv\sigma\bmod Mq\). The integer checker proves the necessary periods and uses only that a square at an odd modulus has Jacobi symbol zero or one.

The certificate comprises **2,006 lifts and 18,030 auxiliary-modulus witnesses**. Their final modulus \(M\) has **15,501 binary digits**, with \(M>2^{15500}\). A separate PARI/GP audit proves primality of every listed auxiliary modulus, uses the full indices \(\sigma(1+Mi)\) at each lift, and tests Euler's criterion with PARI's Chebyshev polynomial. It obtains the same counts and modulus. The lower bound \(M-1>e^{10380}\) conflicts with the upper bound for every positive \(j>1\). At \(j=1\) the value is 9. At \(j=0\) it is 5, at \(j=-1\) it is 1, and it is negative for \(j\le-2\). This establishes the theorem. [Certificate](pell37-lifting.jsonl.gz) · [Standard-library verifier](pell37-lifting.py) · [Independent PARI/GP audit](pell37-audit.gp)

## A bound for the remaining odd exponents

The same \(S\)-unit equation gives
\[
    5+4T_m(V_j)=y^2,\quad m\ge37\text{ odd},\ j\ge1
        \quad\Longrightarrow\quad \log(2j)<175m\log(2m).
\]
For details, put \(\lambda=\log(2m)>4\). The norms of the two factors before specialization are \(2^{m+2}+1\) and \(2^m+4\), since \(\theta^2\) has minimal polynomial \(X^m-4\). Counting prime-ideal divisors with their norms gives \(t\le8(1+(2m+4)\log2/\log3)\le11m\), including the single dyadic prime of \(K\). No monogenicity at odd primes is needed in this count. We have \(s\le15m\), \(\log P_S\le8(m+3)\log2<7m\), and (1) gives \(\log|D_F|<24m\lambda\). Since \(\log(24m\lambda)\le2\lambda\) and \(\log(7m)<1.5\lambda\), the two regulator bounds give \(\log^*R_S<45m\lambda\). Finally \(\log(16ds)<4\lambda\), whence \(2(s+3)\log(16ds)<122m\lambda\). Substitution in the same height inequality and then (2) gives the stated bound. It applies in particular to any integer ratio \(m\) of the odd index to the even half-index. [Previous quartic height estimate](mixed-quartic-height.md)

## Scope and literature

Luca and Walsh formulate the marked Pell-index question for four consecutive factors. Bauer and Bennett record the pair starting at \(33,1680\). Tengely proves uniqueness for bounded gaps, and Bugeaud, Mignotte and Siksek use congruences together with logarithmic bounds on other recurrence sequences. The sources checked give no earlier classification of \(5+4T_{37}(V_j)\). This is a literature-search finding. The theorem concerns the exact index ratio \(37/2\). Arbitrary odd multiples of 37 in one index and arbitrary even half-indices require further arguments. [Luca and Walsh](https://hrcak.srce.hr/file/27924) · [Bauer and Bennett](https://www.math.ubc.ca/~bennett/Erdos-Graham.pdf) · [Tengely](https://shrek.unideb.hu/~tengely/ErdosGraham-I.pdf) · [Bugeaud, Mignotte and Siksek](https://annals.math.princeton.edu/2006/163-3/p05)
