# Power classes of coordinate sums

## At what exponent must every represented coordinate sum occupy its own class?

### Takeaway

Let \(\mathcal S(n)=\{u+v:u^3+v^3=n,\ u,v\in\mathbb Z_{>0}\}\). For each \(\epsilon>0\) and sufficiently large \(n\), the map from \(\mathcal S(n)\) to \(\mathbb Q^\times/\mathbb Q^{\times m}\) is injective whenever \(m>(1/3+\epsilon)\log n/\log\log n\). At the other end, for every exponent \(m\ge2\) there is an integer with \(\log n=6m\log m+O(m)\) having two distinct coordinate sums that are themselves perfect \(m\)th powers.

### Cited Findings

- In a fixed integer fiber \(s=u+v\) determines an unordered representation and satisfies \(4n=s^3+3s(u-v)^2\). The prior project obtained separation at multiplicative distances depending on the number of split prime factors. [Separation of the coordinate sums](../Separation%20of%20the%20coordinate%20sums.md)
- Earlier prescribed-ratio estimates address occurrences of a given shape of primitive sums. The large-exponent construction below allows gcds and fixes the trivial \(m\)th-power class for both sums. [Prescribed ratios of primitive coordinate sums](../Prescribed%20ratios%20of%20primitive%20coordinate%20sums.md)

### Inferences

The identity gives \(n<s^3\le4n\) for positive coordinates. For nonnegative coordinates \(n\le s^3\le4n\); equality in the ratio bound at two distinct sums would require \(4^{1/3}\) rational, so \(s/t<4^{1/3}\) also holds there. Suppose \(s>t\) and the two classes coincide, with \(s=kA^m,\ t=kB^m\) for coprime integers \(A>B>0\), \(k\in\mathbb Z_{>0}\). Put \(c=(\log4)/3\) and \(j=A-B\). Then
\[
 A>\frac{j}{1-e^{-c/m}}>\frac{mj}{c},\qquad
       4n\ge k^3 A^{3m}>k^3(3mj/\log4)^{3m}.                          \tag{1}
\]
In particular \(m<\log(4n)/[3W(\log(4n)/\log4)]\), where \(W(x)e^{W(x)}=x\), and (1) implies the stated asymptotic separation. The positive linear correction \(3m\log(3/\log4)\) in \(\log(4n)>3m\log m+3m\log(3/\log4)\) is uniform. For the multiplicity within any one class, write all sums in it as \(c_0 w_i^m\) using the same \(m\)th-power-free positive integer \(c_0\). The integers \(w_i\) occupy an interval of length less than \((1-e^{-c/m})((4n)^{1/3}/c_0)^{1/m}\). Hence that class contains at most
\[
                1+(1-e^{-c/m})((4n)^{1/3}/c_0)^{1/m}
\]
unordered pairs. In particular the per-class multiplicity is already a fixed power of \(\log n\) whenever \(m\ge\lambda\log n/\log\log n\) for fixed \(\lambda>0\).

For \(K=\mathbb Q(\zeta_m)\) and \(s/t\in K^{\times m}\), its positive real \(m\)th root \(\alpha\) belongs to \(K\) by a root-of-unity rotation. The extension \(\mathbb Q(\alpha)/\mathbb Q\) is Galois since it is a subfield of an abelian extension. Its conjugates lie in \(\mathbb R\) and are among \(\pm\alpha\). Thus \(\alpha^2\in\mathbb Q\), and for odd \(m\) already \(\alpha\in\mathbb Q\). For even \(m\), apply (1) to \(m/2\) to get separation over \(K\) for \(m>(2/3+\epsilon)\log n/\log\log n\). The constructions below give actual colliding sums over \(K\) up to the scale with leading constant \(1/3\).

There are further local restrictions in (1). At any prime \(p\equiv2\bmod3\) dividing \(AB\), put \(e=m v_p(AB)>0\). Then \(e\) is even and \(v_p(k)\ge e/2\). At \(p=3\) with \(e=m v_3(AB)>0\), one has \(v_3(k)\ge\lfloor e/2\rfloor+1\). Indeed, with \(h=\gcd(u,v)\) the reduced norm \((u/h)^2-(u/h)(v/h)+(v/h)^2\) is prime to every inert \(p\). This follows from the lack of nonidentity cube roots modulo \(p\), including the direct binary check at \(2\). Thus \(v_p(n)=v_p(s)+2v_p(h)\). Comparing the larger and smaller valuations of the two sums gives \(e/2\) as a nonnegative difference of gcd valuations, bounded by the smaller sum valuation \(v_p(k)\).

At \(3\) the formula is \(v_3(n)=v_3(s)+2v_3(h)+\delta\), where \(\delta=1\) if \(v_3(s)>v_3(h)\) and \(0\) otherwise. Indeed the reduced norm has valuation exactly one when its coordinate sum is divisible by three, and zero otherwise. In particular \(v_3(n)\le3v_3(s)\). If the larger sum valuation is \(v_3(k)+e\), its \(\delta\) must be one, since \(\delta=0\) would force \(v_3(n)=3(v_3(k)+e)>3v_3(k)\) from the smaller sum. Thus \(3v_3(k)\ge v_3(n)\ge v_3(k)+e+1\). For example, writing \(I\) for the part of \(AB\) supported on \(p\equiv2\bmod3\), (1) gains a factor \(I^{3m/2}\) from \(k^3\). If \(I\ge A^\alpha\) this gives \(\log(4n)\ge(3+3\alpha/2)m\log A\). The ramified prime supplies its extra divisibility independently.

### Gaps

The unconditional universal leading constant in the separation test is \(1/3\) from (1). The example below reaches \(1/6\) and leaves the interval between them. Counting all occupied power classes is a further requirement for the original [Erdős problem 829](https://www.erdosproblems.com/829).

## Do the proposed basic families work with the explicit size constants?

### Takeaway

Both proposed constructions work. When \(m\) is even, their smaller version has a ratio of exact exponent \(m\) as a displayed rational power and \(\log n=6m\log m+O(m)\). For all \(m\), their larger version gives two exact \(m\)th powers with \(\log n=12m\log m+O(m)\).

### Cited Findings

- The model \(z=(1+i\sqrt3(v-u)/(u+v))/2\), with \(\operatorname{Nm}z=n/(u+v)^3\), was used in the project to reconstruct positive primitive rays from an Eisenstein quotient. [Prime switches between two occupied divisor masks](../Prime%20switches%20between%20two%20occupied%20divisor%20masks.md)

### Inferences

For positive \(u>v\) with \(U=u^3,V=v^3,\ U<2V\), the pairs
\[
 (v(U+V),\,v(2U-V)),\qquad (u(U+V),\,u(2V-U))
\]
have sums \(3u^3v,3uv^3\). Their common cube sum, by expanding the two expressions, is \(9UV(U^2-UV+V^2)\). With \(m\) even, \(b=3m,\ a=b+1,\ u=a^{m/2},\ v=b^{m/2}\) gives \(1<U/V<e^{1/2}<2\), ratio \((a/b)^m\), and logarithm \(6m\log m+O(m)\). Positivity is strict and unequal sums distinguish the unordered representations. For all \(m\ge2\), \(b=6m,\ a=b+1,\ u=a^m,\ v=b^m\) still gives \(U/V<e^{1/2}\). Scaling both rows by \(3^{m-1}\) makes their sums \((3a^3b)^m,(3ab^3)^m\). The logarithm of the integer becomes \(12m\log m+O(m)\). The ratio in this second family is \((a/b)^{2m}\).

### Gaps

The basic family with even exponent gives a common rational \(m\)th-power class. Its unscaled sums need not be perfect \(m\)th powers, which motivates the following choice of parameters.

## Can both sums be exact powers at the smaller \(6m\log m\) scale for every exponent?

### Takeaway

Yes. For every \(m\ge2\) the following construction produces two such sums with consecutive reduced bases \(a,b\), including every odd exponent. All constants in the logarithmic size estimate are absolute.

### Cited Findings

- Powers of \(2+\sqrt3\) generate positive integral solutions of \(x^2-3y^2=1\); our proof needs only the displayed elementary recurrence. [Stevenhagen, *Number Rings*, opening examples](https://kconrad.math.uconn.edu/math5230f08/stevenhagen.pdf#page=5)
- A quadratic field of discriminant \(\Delta\) lies in \(\mathbb Q(\zeta_{|\Delta|})\). In particular \(\sqrt d,\sqrt{2d}\in\mathbb Q(\zeta_{8d})\) for squarefree \(d\ge1\). [Conrad, *Quadratic characters associated to quadratic fields*](https://math.stanford.edu/~conrad/248APage/handouts/quadchar.pdf)
- The independent integer script checks the two basic families and both parities of the Pell family at 103 exponents through 1024. It also checks cyclotomic collisions, the example with two individual cyclotomic powers at \(m=7648\), and the local restrictions on 199 equal-sum comparisons among all positive cube bases at most 250. [Exact verifier](<../../code/verify-power-classes.mjs>)

### Inferences

Start with \((x,y)=(2,1)\) and repeat \((x,y)\mapsto(2x+3y,x+2y)\) until \(b=3y^2\ge8m\). Put \(a=x^2=b+1\). The recurrence preserves the Pell equation \(x^2-3y^2=1\); \(y\) increases and its growth factor is \(2+x/y\le4\). Thus \(8m\le b<128m\).

For **even \(m\)** put \(u=x^m=a^{m/2}\), \(v=3^{m/2}y^m=b^{m/2}\) in the first construction. It applies since \(U/V=(a/b)^{3m/2}<e^{3/16}<2\). Scale the coordinates by \(3^{m/2-1}\). The two sums become exactly \((3xya)^m,(3xyb)^m\).

For **odd \(m\)** put
\[
 d=(3m-1)/2,\quad L=7x^{3m},\quad B=3^d y^{3m},\qquad
 s=(6xya)^m,\quad t=(6xyb)^m.
\]
Prescribe the coordinate differences by
\[
 D_s=s\,\frac{12L-147B}{3L}=6^m y^m(4x^{3m}-7B),\quad
 D_t=t\,\frac{L-12B}{3B}=2^m3^{(m-1)/2}x^m(L-12B).
\]
The expressions on the right are even integers. Write \(\rho=(a/b)^{3m/2}\). Since \(\log(1+1/b)\ge1/(b+1)\),
\[
 \tfrac12\log(49/48)<1/96<1/86\le\log\rho<3/16.
\]
On the right \(e^{3/16}<16/13<15/(7\sqrt3)\); the last inequality can be checked by squaring. Therefore \(49/4<L/B=7\sqrt3\,\rho<15\), which gives \(0<D_s<s\) and \(0<D_t<t\). The pairs \(((s+D_s)/2,(s-D_s)/2)\) and \(((t+D_t)/2,(t-D_t)/2)\) have positive integral coordinates.

Their cubics agree. Direct expansion gives
\[
 \frac{1+3(D_t/t)^2}{1+3(D_s/s)^2}
      =\frac{L^2}{147B^2}=(a/b)^{3m}=(s/t)^3.
\]
The common quadratic factor in the expansion is \(L^2-24LB+147B^2=(L-12B)^2+3B^2\). Multiplying the identity by \(t^3[1+3(D_s/s)^2]/4\) gives equality of the two cube sums. The construction comes from the Eisenstein quotient \(L(12+\sqrt{-3})/(147B)\). Its norm is \(L^2/(147B^2)\), and the two trace-one elements on its real line give the displayed differences.

In each parity the two exact powers have reduced ratio \((a/b)^m\) with consecutive \(a,b\). The larger sum is \((C xya)^m\) with \(C=3\) or \(6\); \(a,b\asymp m,\ x,y\asymp\sqrt m\) with absolute constants. Positivity bounds \(s^3/4\le n<s^3\), so
\[
                            \log n=6m\log m+O(m).
\]
In particular for every sufficiently large budget \(X\) one can attain an exponent \(m\ge(1/6-o(1))\log X/\log\log X\) on an integer \(n\le X\) even if both sums must themselves be perfect \(m\)th powers. Choose \(m\) just below the inverse of \(6m\log m+Cm\), where \(C\) is an absolute upper error constant supplied above.

**Cyclotomic collisions at twice this exponent scale.** For any \(8\mid m\) take the first negative Pell solution from
\[
 b+a\sqrt2=(1+\sqrt2)(3+2\sqrt2)^j,\qquad j\ge0
\]
with \(b\ge2\sqrt m\). Then \(2a^2=b^2+1\), \(b\) is odd, and \(2\sqrt m\le b<14\sqrt m\) since the ratio of successive \(b\)'s is \(3+4a/b\le7\). Set \(u=2^{m/4}a^{m/2}, v=b^{m/2}\). Now \(1<(u/v)^3=(1+b^{-2})^{3m/4}\le e^{3/16}<2\). The integral pairs in the second section are positive, with their distinct sums in ratio
\[
              (u/v)^2=(\sqrt2\,a/b)^m.
\]
Its positive \(m\)th root is irrational and belongs to \(\mathbb Q(\zeta_m)\) since \(\sqrt2=\zeta_8+\zeta_8^{-1}\). Thus the two rational power classes are different while their cyclotomic classes coincide. As \(a,b\asymp\sqrt m\) we have \(\log u,\log v=(m/4)\log m+O(m)\), and the explicit cube sum gives \(\log n=3m\log m+O(m)\). This proves the scale for all multiples of eight.

**Two individual cyclotomic powers at the same scale.** For infinitely many such \(m\) one can choose both sums in the trivial cyclotomic class. Let
\[
 b+a\sqrt2=(239+169\sqrt2)^{2j+1},\qquad j\ge0.
\]
Here \(239+169\sqrt2=(1+\sqrt2)^7\) has norm \(-1\), and \(13^2\mid a\) by the binomial theorem. Write \(ab=d w^2\) with squarefree \(d>0\), so \(d\le ab/169\). Take the first multiple \(m\) of \(8d\) with \(m\ge b^2/8\). Since \(a\le b\), one has \(8d\le(8/169)b^2<b^2/8\); hence \(b^2/8\le m<b^2/4\). This supplies unbounded \(m\), comparable to \(b^2\), and the preceding positivity proof applies. Scale both pairs by \(3^{m-1}2^{m/4}\). Their sums are now
\[
                  (6a\sqrt{ab})^m,\qquad (3b\sqrt{2ab})^m .
\]
Both displayed roots belong to \(\mathbb Q(\zeta_m)\), as \(8d\mid m\); their quotient is still \(\sqrt2 a/b\). The logarithm of the rescaled \(n\) gains only \(O(m)\), so \(\log n=3m\log m+O(m)\) holds here too. For \(j=0\), \(a=169,b=d=239,m=7648\). 

### Gaps

The construction controls the collision of two power classes and guarantees two distinct unordered representations. It supplies no growing fiber cardinality.
