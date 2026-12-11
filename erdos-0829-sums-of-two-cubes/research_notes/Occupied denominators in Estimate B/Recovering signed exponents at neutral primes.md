# Recovering signed exponents at neutral primes

For cube-free \(d>0\) let \(D_d(m)\) count the distinct \(q\mid m\) for which \(a^3+b^3=dq^3\) with \(a,b>0\) coprime. At an inert core prime one can read a linear equation on the **signed exponents** in \(a+\omega b\). Its reduction modulo two involves ordinary rational Legendre symbols. Lifting an invertible minor retains the signs even when the core has exponent two. The output of this test is the Eisenstein integer \(a+\omega b\) itself. Thus the number of surviving exponents bounds the entire occupied fiber without summing rational division classes.

## The local equation

Set \(s=a+b,\ \alpha=a+\omega b,\ \lambda=1-\omega\), with \(\omega^2+\omega+1=0\). For each split \(p\mid dm\) fix an Eisenstein generator \(\pi_p\) of norm \(p\). The signed integer \(x_p\) is zero when \(p\nmid\alpha\bar\alpha\). Otherwise it is \(v_p(d)+3v_p(q)\) or its negative, according as \(\pi_p\) or \(\bar\pi_p\) divides \(\alpha\). These factors cannot both divide \(\alpha\), by primitivity. No inert rational prime divides \(\alpha\). With a unit \(\varepsilon\) and \(\tau=\mathbf1_{3\mid dq^3}\), factorization gives
\[
 \alpha=\varepsilon\lambda^\tau
   \prod_{x_p>0}\pi_p^{x_p}\prod_{x_p<0}\bar\pi_p^{-x_p}.
 \tag{1}
\]
The exponent at \(\lambda\) follows from \(a^2-ab+b^2=(a+b)^2-3ab\). There are at most twelve choices for \((\varepsilon,\tau)\). Once (1) is known, its two integral coefficients recover the ordered pair, and its sum of cubes recovers \(q\). [Eisenstein factorization and the cubic rows at neutral primes](../../notes/neutral-thue-mahler.md)

Let \(r\ge5,\ r\equiv2\bmod3\) divide \(d\), or more generally be known to divide the denominators under consideration. Cubing is bijective modulo \(r\), so \(r\mid s\). Neither \(\alpha\) nor \(\bar\alpha\) vanishes at \(r\); their ratio reduces to \(-\omega\). Put \(a_r=v_2(r+1)\) and choose a generator of the cyclic norm-one group in \(\mathbb F_{r^2}^\times\). Let \(\chi_r\) be discrete log in this group reduced modulo \(2^{a_r}\). Applying it to (1) gives
\[
 \sum_p c_{rp}x_p=b_r(\tau)\pmod {2^{a_r}},\qquad
 c_{rp}=\chi_r(\pi_p/\bar\pi_p),\qquad
 b_r(\tau)=\chi_r(-\omega)-\tau\chi_r(\lambda/\bar\lambda).
 \tag{2}
\]
The unit ratio is a cube root of unity and has zero image. The coefficients used for rank can be computed without any discrete logs:
\[
             (-1)^{c_{rp}}=\left(\frac{p}{r}\right).
 \tag{3}
\]
Indeed \(\bar\pi_p=\pi_p^r\) in the residue field, and raising their ratio to \((r+1)/2\) gives the inverse quadratic character of \(\pi_p\) in \(\mathbb F_{r^2}\). This is the quadratic character of its norm \(p\) in \(\mathbb F_r\), which equals its inverse.

If a split \(r\mid s\) is known to be neutral in a cell of the Eisenstein graph or the cubic and ninth-order equations, (2) holds at either chosen place with \(a_r=v_2(r-1)\) and discrete log in \(\mathbb F_r^\times\). Omit the column \(r\), since \(x_r=0\) in that cell. Formula (3) again holds because \(\pi_p/\bar\pi_p=\pi_p^2/p\). This extension does require the specified neutral letter.

## A bound with mixed prime powers

For \(p\equiv1\bmod3\) dividing \(dm\), put \(e_p=v_p(d)\), \(f_p=v_p(m)\). A superset of its allowable values is
\[
 {\cal A}_p=\{0\}\cup\{\pm(e_p+3j):0\le j\le f_p,\ e_p+3j>0\}.
\]
For \(j\ge1\), let \(J_j\) contain the columns for which two different allowed values have difference of 2-adic valuation exactly \(j-1\). Let \(R_j\) be the compulsory rows available to precision \(2^j\), and \(B_j\) the binary matrix in (3) on \(R_j\times J_j\), writing a nonsquare as 1. Then
\[
              D_d(m)\le 12\cdot
              2^{\sum_{j\ge1}(|J_j|-\operatorname{rank}_{\mathbb F_2} B_j)}.
 \tag{4}
\]
The same bound counts all ordered primitive positive witnesses across \(q\mid m\). The sum stops once \(2^{j-1}\) exceeds the largest difference of allowed integers. For a fixed lift modulo \(2^{j-1}\), only the coordinates in \(J_j\) can have two choices for the next bit. On all rows in \(R_j\), subtract the previous lift and divide the residual congruence by \(2^{j-1}\). The unknown bits satisfy a binary linear system with matrix \(B_j\); dropping any further restrictions on these bits only increases the count. Iteration and (1) prove (4). In particular a sum of deficiencies \(O(\log\log(3dm^3))\) proves Estimate B on the input, regardless of the number of inert multiplier primes.

Often it is simpler to choose one integer \(b\ge3\) and a set of pivot columns with a binary minor of full column rank on rows satisfying \(2^b\mid r+1\). After assigning the other columns, (2) determines all pivot exponents modulo \(2^b\): an odd minor is invertible over \(\mathbb Z/2^b\mathbb Z\). If each pivot alphabet maps injectively to that ring, its exponent is determined as an integer. A core prime outside \(m\) with exponent one **or two** always satisfies this for \(b\ge3\). For a multiplier prime outside \(d\) with exponent \(f_p\), it suffices that \(2f_p<2^b\), since 3 is odd. The cost of all nonpivot columns is at most \(\prod |{\cal A}_p|\) over those columns.

There is also a version in which split multiplier exponents are unrestricted. Take rows at \(r\equiv23\bmod24,\ r\mid d\), let \(s_+=\#\{p\equiv1\bmod3:p\mid m\}\), and let \(\kappa\) be the binary column nullity in (3) on the split primes of \(d\) outside \(m\). At the split multiplier primes record the residue of \(x_p\bmod8\) and its role (zero or either orientation). At each of the \(\kappa\) nonpivot core primes record its role. Solving on the pivots gives the full oriented core word. Thus at most \(24^{s_+}3^\kappa\) such words occur for each \(\tau\). On each apply the existing bound for a fixed word, using all split multiplier primes for the tracked set. The result is
\[
                 D_d(m)\ll C^{1+s_++\kappa}(1+\log(2d)).
 \tag{5}
\]
This gives an arithmetic sufficient condition for the entire fiber using just rational Legendre symbols. [Counting on a complete oriented core word](Cubic%20lifts%20and%20concentrated%20denominator%20primes.md)

## Using split rows without prescribing the neutral primes

There is a second criterion when the neutral primes vary between points. Give a chosen set \(R\) of primes \(r\ge5\) positive weights of total one. Put \(x_r=0\) identically on inert rows. At a split row omit its own column when evaluating \(C_r z=\sum_{p\ne r}c_{rp}z_p\). Fix \(\tau\) and a unit. Suppose each point under consideration has neutral primes in \(R\) of weight at least \(\alpha\). For a difference \(z\) of allowable signed vectors put
\[
 B(z)=\sum_{\substack{r\in R:\ z_r=0\\C_r z=0\bmod 2^{a_r}}}w_r .
\]
Include \(z=0\) among the exceptions. If at most \(K\) differences have \(B(z)>\beta\), where \(\beta<\alpha^2\), the number of points is at most
\[
                       \frac{(1-\beta)K}{\alpha^2-\beta}.           \tag{7}
\]
For two independent uniform points the expected weight neutral in both is at least \(\alpha^2\) by weighted Cauchy–Schwarz. Every common neutral row satisfies the two displayed tests by subtraction in (2). A specific difference occurs in at most \(M\) ordered pairs of \(M\) points since (1) is injective at the fixed unit and \(\tau\). This proves (7). Candidate difference sets may be restricted using genuine necessary graph, cubic or higher residue equations before applying this argument.

For example take \(R\) entirely in the core, with \(A=\log d\), \(A_R=\sum_{r\in R}v_r(d)\log r>0\), and weights \(v_r(d)\log r/A_R\). One may use
\[
       \alpha=\max\{0,(A/3-2\log m-(A-A_R))/A_R\}.
\]
Indeed \(s^3>dq^3\), and the multiplier accounts for at most \(3\log q\) of \(\log s\). This version can be used on an all-split input. Its effectiveness there depends on the measured differences; there is no uniform bound for their exceptional set here.

## A populated family with a bounded whole fiber

For each sufficiently large \(h\) there are a cube-free \(d\) and an occupied \(q_0\) with the following properties, all constants absolute.

* The core contains \(h\) distinct split primes to exponent two and \(2h\) distinct inert primes to exponent two. The split primes all occur on the norm side of the exhibited solution.
* There are a further \(h\) split primes, outside \(d\), each having exponent \(2h\) in \(q_0\). In particular \(\tau(q_0)\ge(2h+1)^h\), although \(\log(3dq_0^3)\ll h^3\log(2h)\).
* For **every** positive integer \(u_-\) supported on primes \(2\bmod3\),
\[
          1\ \le\ D_d(q_0u_-)\ \le\
          \#\{\text{ordered primitive positive pairs over }q\mid q_0u_-\}
          \ \le\ C .                                                 \tag{6}
\]
At \(u_-=1\) the multiplier itself is occupied. All \(h\) large split prime powers actually occur together. At general \(u_-\), neither the number nor the exponents of its prime factors enter the bound.

**Prime choices.** Choose \(b\ge3\) minimal with \(2^b>4h\). Take \(2h\) distinct inert primes \(r_i\equiv-1\bmod 3\cdot2^b\) of size \(h^{O(1)}\). For instance impose distinct nonzero residues modulo one auxiliary prime between \(2h\) and \(4h+O(1)\) and apply Linnik's polynomial bound. Choose \(2h\) primes \(p_j\equiv1\bmod24\) for which \((p_j/r_i)=-1\) exactly when \(i=j\). CRT and the same least-prime bound give \(\log p_j=O(h\log(2h))\). The prescribed columns make them distinct. Thus (3) on these primes is the identity. [Xylouris, Linnik's theorem](https://arxiv.org/abs/0906.2749)

**A positive square sum with these divisors.** For an even integer \(z\ge4,\ 3\nmid z\), put
\[
 x=z^2-2z+3,\quad y=2z,\quad S=z^2-3,\quad V=x^2-xy+y^2,\quad K=SV.
\]
With \(a=x^2-y^2,\ b'=2xy-y^2\), one has \(a+\omega b'=(x+\omega y)^2\), \(a+b'=S^2\), \(a^2-ab'+b'^2=V^2\), and \(a^3+b'^3=K^2\). Both numerators are positive. The integers \(x,y\) are coprime since \(x\) is odd and \(\gcd(x,z)\mid3\). No unramified rational prime divides both coordinates of the square of \(x+\omega y\); at three \(x+y=z^2+3\) is a unit. Hence \(a,b'\) are coprime.

Impose \(v_{r_i}(S)=1\), \(v_{p_j}(V)=1\) for \(1\le j\le h\), and \(v_{p_j}(V)=3h\) for \(h<j\le2h\). These are simultaneous congruences. The polynomial \(S\) has simple roots modulo \(r_i\), since \(r_i\equiv-1\bmod12\). At each \(p_j\), take a root \(w^2-w+1=0\). The factor \(x-wy=z^2-2(1+w)z+3\) has discriminant \(12w^2\), a nonzero square since \(p_j\equiv1\bmod12\). The two factors for the two \(w\)'s have no common root, as such a root would give \(y=x=0\). Their roots are therefore simple roots of \(V\). A simple root lifts to every power and one can prescribe its valuation exactly by choosing the next digit. The primes dividing \(S\) and \(V\) are disjoint away from three by primitivity. Fix \(z\equiv4\bmod 6\), and if necessary choose a residue avoiding \(K=0\bmod5\) (zero works). The resulting progression \(z=z_0+Mj\), \(0\le z_0<M\), has \(\log M=O(h^3\log(2h))\).

**Keeping the remaining prime factors bounded in number.** Let \(X=M\) and take \(X\le j<2X\). Sieve out all primes \(\ell\le X^\eta,\ \ell\nmid M\) dividing \(K(z_0+Mj)\), with a sufficiently small fixed absolute \(\eta>0\). For square-free \(l\) coprime to \(M\), the count divisible by \(l\) is \(X\nu(l)/l+O(\nu(l))\) where \(\nu\) is multiplicative and \(\nu(\ell)\le6\), the degree of the fixed polynomial \(K\). Every sieved prime is at least seven, so \(\nu(\ell)<\ell\). The usual sieve product bound has dimension at most six, uniformly on omitting any primes of \(M\), by Mertens' estimate and the convergence of \(\sum_\ell\ell^{-2}\). At level \(X^{1/2}\) the total elementary remainder is \(O(X^{1/2}(1+\log X)^5)\), using \(6^{\omega(l)}\le\tau_6(l)\). The lower-bound fundamental lemma therefore leaves \(\gg X/(\log X)^6\) choices for sufficiently small absolute \(\eta\). For one such choice \(K(z)\ll X^{12}\). After its **prescribed exact valuations** are removed it has only \(O(1)\) remaining prime factors, counted with multiplicity, since each exceeds \(X^\eta\). No constants in this step depend on the progression. [Fundamental lemma of sieve theory, Lemma 10.2.2](https://pub.math.leidenuniv.nl/~evertsejh/Fundamental%20Lemma.pdf)

**Recovering the fiber.** Extract \(K^2=dq_0^3\) with \(d\) cube-free. The \(r_i\) and the first \(h\) split primes have core exponent two and do not divide \(q_0\). The last \(h\) split primes are outside the core and occur with exponent \(2h\) in \(q_0\). Outside the prescribed primes the total exponents in \(dq_0^3\) are bounded absolutely. For \(m=q_0u_-\) the possible signed exponents at these other *split* primes have only \(O(1)\) assignments in total, because \(u_-\) is inert-supported. After fixing those exponents and \(\tau\), the odd minor determines the \(2h\) pivot entries modulo \(2^b\). Both the alphabets \(\{0,\pm2\}\) and \(\{3j:-2h\le j\le2h\}\) inject into this ring. Formula (1) proves (6). The seed proves its lower bound.

## An exact infinite-multiplier example

The polynomial at \(z=1934\) gives
\[
 d=563796190285195979528088175932289=(191\cdot19583\cdot6348168961)^2,\quad
 q_0=169,\quad (a,b)=(13961350031657,28890532952).
\]
For **every** \(u_-\) supported at primes \(2\bmod3\), the only occupied divisor of \(169u_-\) is \(169\). Here \(S=191\cdot19583\), \(V=13^3\cdot6348168961\). Take generators \(\pi=3-\omega,\ \Pi=90075+61256\omega\) for the two split primes. Enumerate \(e=0,\pm3,\pm6,\ f=0,\pm2\), the possible signed exponents of \(\pi,\Pi\). At \(r=191,19583\) check (2) by raising the two sides before taking the character to the odd part of \(r+1\). Exactly \((e,f)=(6,2),(-6,-2)\) pass both tests. Here \(\tau=0\). The six unit rotations give, up to interchange, the displayed positive pair and \((13932459498705,13961350031657)\). The second sum of cubes has remainder \(117278914085793358960108590069383\) modulo \(d\). For the first the quotient is \(4826809=169^3\). This enumeration covers all exponents at all inert primes through (1).

The argument supplies no compulsory inert rows when \(dm\) has only split primes. Neutral split rows can be used on cells where their letters are known, or through (7) across cells. Their ranks and agreement weights are not controlled uniformly. In particular the general Estimate B remains open.
