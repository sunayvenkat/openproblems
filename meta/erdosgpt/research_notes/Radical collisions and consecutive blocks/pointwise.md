# Pointwise radical collisions in neighboring integers

## Which published question would a new pair answer?

### Takeaway

The 1963 problem of finding one pair outside the standard family already has Makowski's 1968 solution. The modern existence question for three positions, Erdős #850, remains open.

### Cited findings

- Hercher records the family \(x=2^k-2,\ y=2^k x\), \(k\ge2\), and the additional pair \(x=75,y=1215\). His exhaustive search through \(1.4\cdot10^{12}\) found no further pair. He also treats the crossed condition \(\operatorname{rad}x=\operatorname{rad}(y+1)\), \(\operatorname{rad}(x+1)=\operatorname{rad}y\). [Hercher, *Journal of Integer Sequences*, 2025](https://cs.uwaterloo.ca/journals/JIS/VOL28/Hercher3/hercher15.html)
- Lebowitz-Lockard explicitly identifies the two-position question as Erdős's 1963 Problème 60 and attributes the additional pair to Makowski. The three-position question uses positive integers. The catalog records it as open, with a negative answer conditional on Baker's explicit \(abc\) conjecture. [Lebowitz-Lockard, introduction](https://arxiv.org/html/2507.09899v1#S1) · [Makowski, 1968](https://selfranga-prod11.ethz.ch/cntmng?pid=ens-001%3A1968%3A14%3A%3A86) · [ErdősProblems.ai #850](https://erdosproblems.ai/wiki/problems/primes/E0850) · [Shorey and Tijdeman](https://arxiv.org/abs/1612.05438)
- A November 2026 author-run draft reports no new two-position pairs for \(y\le10^{16}\), or for \(x\le10^7,y\le10^{38}\). Its three-position search reports no candidates through \(10^{19}\). The author's account documents corrections to the computation. [Dated computation and methodology](https://research.muzz.in/erdos-woods/)

### Inferences

For the exceptional first-kind pair,
\[
75=3\cdot5^2,\quad1215=3^5\cdot5,\quad
76=2^2\cdot19,\quad1216=2^6\cdot19.
\]
This pair and every member of the classical family fail to extend to three positions. For the family, \(x+2=2^k\) while \(y+2=2(2^{2k-1}-2^k+1)\), whose odd factor exceeds one. For the exceptional pair \(77=7\cdot11\), while \(1217\) is coprime to 7. The Pell identity for equal *products'* prime supports in the accompanying report concerns a different condition.

### Gaps

I did not find a previously unknown two-position pair or a solution to #850. The author-run November bounds were not reproduced in this investigation.

## Can a solution contain two multiplicatively dependent coordinates?

### Takeaway

If a first-kind two-position solution has \(x,y\) multiplicatively dependent, or \(x+1,y+1\) multiplicatively dependent, it lies in the classical family. Every nonclassical solution therefore has multiplicatively independent coordinates in each corresponding pair.

### Cited findings

- For coprime positive integers \(a>b\) and \(s>1\), Zsigmondy's theorem supplies a prime dividing \(a^s-b^s\) but no earlier \(a^j-b^j\), apart from \(s=2\) with \(a+b\) a power of two, and \((a,b,s)=(2,1,6)\). [Zsigmondy, 1892](https://zenodo.org/records/2131326) · [Statement of the theorem](https://nntdm.net/papers/nntdm-29/NNTDM-29-4-724-736.pdf)

### Inferences

Two multiplicatively dependent integers greater than one have the form \(a^r,a^s\) for integers \(a\ge2\), \(1\le r<s\). This follows by dividing the common rational exponent vector of their prime factorizations by the greatest common divisor of its integer coordinates.

First suppose \(x+1=a^r\), \(y+1=a^s\). Equal radicals of \(a^r-1,a^s-1\) contradict a primitive prime at exponent \(s\). In the exceptional case \(s=2\), one has \(r=1\), \(a+1=2^k\) and hence \(x=2^k-2\), \(y=(x+1)^2-1=2^k x\). In the remaining case \(a=2,s=6\), both 3 and 7 divide \(2^r-1\). Their respective orders 2 and 3 require \(6\mid r\), impossible.

Next suppose \(x=a^r,y=a^s\). A primitive divisor at exponent \(2s\) can divide neither \(a^s-1\) nor \(a^{2r}-1\). It thus divides \(a^s+1\) without dividing \(a^r+1\). The only possible exceptional case is \(a=2,s=3\), where \(r=1\) gives the standard pair \((2,8)\) and \(r=2\) gives differing radicals at \(5,9\). Finally a first-kind pair has \(\gcd(x,y+1)=\gcd(x+1,y)=1\), so crossed multiplicative dependence of numbers larger than one cannot occur here.

### Gaps

I did not locate a priority attribution for this direct corollary of Zsigmondy's theorem. Multiplicative independence alone does not preclude additional pairs.

## What does an integral multiplier force?

### Takeaway

There is a finite enumeration at any specified height for solutions where either \(y/x\) or \((y+1)/(x+1)\) is an integer. An exact-arithmetic run through multiplier 3,000 and \(y\le10^{80}\) found only the classical family and Makowski's pair.

### Cited findings

- An unrestricted pair satisfies \(\operatorname{rad}(y)\operatorname{rad}(y+1)\mid y-x\). This observation supports previous searches that bound \(y\) or \(x\). The integral-multiplier calculation below uses a different restriction. [2026 computation](https://research.muzz.in/erdos-woods/) · [Hercher's unrestricted method](https://cs.uwaterloo.ca/journals/JIS/VOL28/Hercher3/hercher15.html)

### Inferences

Fix an integer \(H\ge2\). For \((y+1)/(x+1)=H\) put \(\sigma=1\), \(g=\gcd(x,y)\), and \(x=gB,\ y=gA\). For \(y/x=H\) put \(\sigma=-1\), \(g=\gcd(x+1,y+1)\), and \(x=gB-1,\ y=gA-1\). In both cases \(g\mid H-1\), and with \(E=(H-1)/g\) the complete conditions are
\[
 A=HB+\sigma E,\qquad \gcd(A,B)=1,\qquad
 \operatorname{rad}(AB)\mid g,\qquad \operatorname{rad}(H)\mid gB+\sigma,
\]
in addition to positivity and the height bound. The linear relation follows by substituting the definitions. Since \(A,B\) are coprime, equality of the radicals of \(gA,gB\) is equivalent to every prime of \(AB\) dividing \(g\). The other two coordinates are in ratio \(H\), so their radicals match precisely when every prime of \(H\) already divides the smaller one. These implications reverse.

For each \(2\le H\le3000\), each \(g\mid H-1\), and each sign, enumerate integers through \(10^{80}\) supported on at most \(\lfloor\omega(g)/2\rfloor\) primes of \(g\). Generate them by multiplication by powers of distinct primes in increasing prime order, including 1. Try each integer as \(B\), deriving \(A\), and as \(A\), deriving \(B\) when integral. Apply the conditions above and test \(x<y\le10^{80}\). This enumeration is exhaustive because \(\gcd(A,B)=1\) makes their supports disjoint and both lie among the \(\omega(g)\) primes of \(g\). Although \(A=(y+1)/g\) in the negative-sign case, \(A\le10^{80}\) unless \(g=1,\ y=10^{80}\). When \(g=1\), both smooth supports are empty and only \(A=B=1\) is possible.

The reported pairs were \((75,1215)\) and \((2^k-2,2^k(2^k-2))\) for \(2\le k\le11\), eleven distinct pairs in all. As examples of the parameter reconstruction, the exceptional solution has \((\sigma,H,g,B,A)=(1,16,15,5,81)\), and the classical solutions appear at \(H=2^k-1\) or \(2^k\).

### Gaps

The integral-multiplier region has a restricted ratio and arbitrary prime supports only within that restriction. A new pair could have both ratios nonintegral, exceed the height bound, or have both possible integral multipliers larger than 3,000. The enumeration gives no assertion for those cases.
