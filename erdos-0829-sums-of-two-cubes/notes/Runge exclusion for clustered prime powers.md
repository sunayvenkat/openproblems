# Primitive sums of two cubes with clustered prime powers

Suppose all the complete prime-power factors of an integer \(N\) lie in \([t,t+B]\), where \(t\) is an integer and \(B\ge1\). Write \(h=\omega(N)\). The following conditions each force the **entire positive primitive fiber to be empty**.

* \(t>32hB+220\) and either \(3\mid N\) or \(3\nmid h\).
* \(h=3k\), \(k\ge1\), and \(t>(2000kB)^{2k}\).

The conclusion is independent of the rank of \(x^3+y^3=N\). For infinitely many square-free \(N\) covered by the second condition, all \(h\) primes split in the Eisenstein integers, \(h\asymp\sqrt{\log N/\log\log N}\), and at least \(\binom{h}{h/3}/3\) distinct integer divisors pass the real-size test for a positive representation. The argument below proves a more general exclusion for prime powers on several scales. A second theorem below gives a logarithmic bound with an unclustered cofactor, using prime divisors of the offset differences to distinguish representations. The unrestricted pointwise bound in Erdős #829 remains open.

## A polynomial criterion

Let \(q_i=p_i^{e_i}\) be all the complete prime-power factors of \(N>2\). Suppose

\[
q_i=F_i(t),\qquad F_i\in\mathbb Z[X]\text{ monic of positive degree},
\qquad m=\sum_i\deg F_i .
\]

Assume all the complex roots of all the \(F_i\) have absolute value at most \(B\ge1\), and each \(F_i\) has a real root. If \(t>32mB+220\), a primitive positive representation requires \(3\nmid N\) and \(m=3k\). In that case it also requires

\[
                         t\le(2000kB)^{2k}.
\]

Taking \(F_i(X)=X+q_i-t\) gives the interval result. For example, the criterion also permits \(q_i=t^{w_i}-a_i\) with \(1\le a_i\le B^{w_i}\), for distinct underlying primes and positive integer degrees \(w_i\).

### The integer square forced by a representation

For \(a^3+b^3=N,\ a,b>0,\ (a,b)=1\), let \(s=a+b\). Then

\[
     N<s^3<4N,\qquad (a-b)^2=\frac{4N/s-s^2}{3}.
\]

The upper inequality is strict since the only primitive diagonal pair has \(N=2\). The two factors \(s\) and \(a^2-ab+b^2\) have gcd dividing \(3\): modulo \(s\) the latter is \(3a^2\). If \(3\mid N\), then \(3\mid s,\ 3\nmid ab\) and \(a^2-ab+b^2=s^2-3ab\) has 3-adic valuation one. Thus \(s=S(t)/c\), where \(S\) is a subproduct of the \(F_i\) and \(c=1\) for \(3\nmid N\), \(c=3\) otherwise. In the latter case \(S\) includes the entire 3-power factor. Write \(T=(\prod F_i)/S\) and \(j=\deg S\).

For each root \(\alpha\) one has \(\big|\log|1-\alpha/t|\big|\le 2B/t\). Consequently

\[
\left|\log\frac{S(t)^3}{N}-(3j-m)\log t\right|
  \le 2(3j+m)B/t<1/4.
\]

If \(3j-m\ge1\) this makes \(s^3/N>t/(2\cdot27)>4\). If \(3j-m\le-1\) it gives \(s^3/N<2/t<1\). At \(3j=m\) and \(c=3\) it gives \(s^3/N<2/27<1\). We are left with \(c=1,\ j=k,\ m=3k\), and the polynomial

\[
              W(X)=\frac{4T(X)-S(X)^2}{3}
\]

is monic of degree \(2k\). An integer representation makes \(W(t)\) an integer square.

### Uniform Runge bound for every divisor choice

The polynomials \(S,T\) are coprime over \(\mathbb Q\). Any common factor of two distinct \(F_i\) can be taken monic and integral, but its value at \(t\) has absolute value at least \((t-B)^{\deg F}>1\) and would divide coprime prime powers. Choose any real root \(\beta\) of \(T\). Then \(W(\beta)=-S(\beta)^2/3<0\). In particular \(W\) cannot be a polynomial square. This sign is valid even if \(W\) has repeated roots.

Put \(L=16kB\), \(S^*(z)=z^kS(1/z)\), \(T^*(z)=z^{2k}T(1/z)\). On \(|z|\le1/L\) both \(T^*\) and \((S^*)^2\) are within \(e^{1/8}-1<1/7\) of 1, by expanding their \(2k\) root factors. Thus \(W^*=(4T^*-(S^*)^2)/3\) is within \(5/21\) of 1. Its square root with value 1 at zero has a convergent expansion \(\sum b_jz^j\). Cauchy's inequality gives \(|b_j|\le2L^j\). In addition \(12^jb_j\in\mathbb Z\). Indeed, \(W^*=1+U(z)/3\) with \(U\) an integral polynomial of zero constant term, and \(4^\ell\binom{1/2}{\ell}\in\mathbb Z\) by the Catalan-number formula.

Take \(E(X)=\sum_{j=0}^{k} b_j X^{k-j}\). For \(t\ge2L\),

\[
 12^k E\in\mathbb Z[X],\qquad
       \big|\sqrt{W(t)}-E(t)\big|\le 4L^{k+1}/t.
\]

Under \(t>(2000kB)^{2k}\), the right side is \(<12^{-k}\), so an integral square value forces \(\sqrt{W(t)}=E(t)\). At such a \(t\) the nonzero integral polynomial

\[
       R=12^{2k}\big(4T-S^2-3E^2\big)
\]

must vanish. Its coefficient of \(X^{2k-j}\), for \(0\le j\le2k\), has absolute value at most

\[
  12^{2k}\!\left(5\binom{2k}{j}B^j+12(j+1)L^j\right)
    \le (24k+17)(192kB)^{2k}
    \le (2000kB)^{2k}.
\]

Since a nonzero integer root divides the lowest nonzero coefficient of an integral polynomial, this is impossible. The polynomial-square approximation is a classical instance of Runge's method. The coefficient bound makes it simultaneous over all the divisor choices in a moving integer \(N\). [Gajović and Müller, Appendix A](https://doi.org/10.1007/s11856-025-2812-4)

## Dense square-free examples

Take \(h=3k\to\infty\) and \(Y=h^{10h}\). The fixed-progression prime number theorem gives \(\gg Y/\log Y\) primes \(1\bmod3\) in \([Y,2Y]\). Partition this interval into bins of integral length \(B=\lceil C h\log Y\rceil\). For a sufficiently large absolute \(C\), one bin contains \(h\) such primes. Put \(t=\min p_i\) and \(N=\prod p_i\). Now \(B=O(h^2\log h)\), so \(2k\log(2000kB)=(2+o(1))h\log h<\log t\). The entire fiber is empty. Since \(\log N=(10+o(1))h^2\log h\), this gives the asserted number of split primes. [Koukoulopoulos, prime number theorem for arithmetic progressions](https://doi.org/10.1112/S0010437X12000802)

For every partition of the \(3k\) primes into three \(k\)-element blocks, the three block products multiply to \(N\). At least one product exceeds \(N^{1/3}\), since \(N\) is square-free. Each block occurs equally often in these partitions, so at least \(\binom{3k}k/3\) different products \(s\) satisfy \(s^3>N\). All satisfy \(s^3/N\le(1+B/t)^{3k}<4\). The conclusion therefore removes exponentially many candidate sums on each of these inputs.

### Keeping the local square tests

A second family retains exponentially many candidate sums even after testing their exact discriminants at every prime dividing \(N\) and at every prime up to \(h\). This illustrates the polynomial criterion on inputs that survive the local tests. A separate construction gives larger numerical exponents for a related existence result. [Joint quadratic and cubic filters](joint%20quadratic%20and%20cubic%20filters.md)

Take \(h=3k\), \(Y=\lceil e^{100h^2}\rceil\) and \(M=\operatorname{lcm}(72,\prod_{\ell\le h,\ \ell\text{ prime}}\ell)\). Among the primes \(1\bmod72\) in \([Y,2Y]\), some one residue modulo \(M\) contains \(\gg Y/(M\log Y)\) primes. This uses the prime number theorem only for the fixed progression modulo \(72\). Divide the interval into bins of length \(B=\lceil C4^h M\log Y\rceil\) to obtain one bin with at least \(4^h\) primes of that residue. Color each pair by its quadratic residue symbol, which is symmetric by quadratic reciprocity. The Ramsey bound \(R(h,h)\le \binom{2h-2}{h-1}<4^h\) gives \(h\) primes \(p_i\) in the bin with a common pair color \(\sigma\in\{\pm1\}\). The prime number theorem gives \(\log M=(1+o(1))h\). Hence \(2k\log(2000kB)<(2+o(1))h^2\), whereas \(\log t\ge100h^2\). The same deterministic criterion applies. [Erdős and Szekeres, elementary Ramsey bound](https://archive.numdam.org/item/CM_1935__2__463_0/)

For each of the size-admissible \(k\)-block products \(s\), put \(\Delta=(4N/s-s^2)/3\). Each exact-sum system \(a+b=s,\ a^3+b^3=N\) is solvable with primitive coordinates over \(\mathbb Z_p\) for all \(p\mid N\) and all \(p\le h\).

* If \(p\mid N/s\), then \(\Delta\equiv-s^2/3\bmod p\) is a nonzero square since \(p\equiv1\bmod3\).
* If \(p\mid s\), the Legendre symbol of \(\Delta\) equals that of \(3(N/s)\), hence is \(\sigma^{2k}=1\). Here \(p\equiv1\bmod12\).
* Modulo \(M\), the chosen primes have a common unit residue, so \(N\equiv s^3\bmod M\). The identity \(\Delta-s^2=4(N-s^3)/(3s)\) then gives a unit square at every \(p\le h\). At \(p=3\) use \(9\mid M\), and at \(p=2\) use \(8\mid M\).

At odd primes Hensel's lemma lifts the nonzero squares. At 2 the two odd elements \(s\) and \(\sqrt\Delta\) have integral half-sum and half-difference. These coordinates are primitive locally because \(N\) is square-free. Thus on these inputs at least \(\exp(c(\log N)^{1/3})\) distinct candidate sums pass the indicated tests, yet the fiber is empty by the Runge bound.

### A six-prime check

Let \(p_i=10^{50}+c_i\) for

\[
             (c_i)=(1521,\ 3177,\ 15129,\ 17721,\ 50193,\ 53361).
\]

These six numbers are primes \(1\bmod72\), and every off-diagonal Legendre symbol is \(+1\). For \(N=\prod p_i\), exactly nine two-prime products are in the positive real interval. All nine have a local solution at \(2,3\) and at every prime dividing \(N\). The theorem gives \(R_*(N)=0\) since \(B=51840\) and \((4000B)^4<p_1\). The following PARI/GP commands also test the integer discriminants directly.

~~~gp
c = [1521,3177,15129,17721,50193,53361];
p = vector(#c,i,10^50+c[i]);
if(!prod(i=1,6,isprime(p[i]) && p[i]%72==1),error("primes"));
for(i=1,6,for(j=i+1,6,if(kronecker(p[i],p[j])!=1,error("pair"))));
if((4000*(p[6]-p[1]))^4>=p[1],error("threshold"));
N = prod(i=1,6,p[i]); nreal = 0;
for(i=1,6,for(j=i+1,6,my(s=p[i]*p[j]);if(N<s^3 && s^3<4*N, nreal++; if(issquare((4*N/s-s^2)/3),error("square")))));
if(nreal!=9,error("count"));
~~~

## A short separator with an unclustered cofactor

Let

\[
 N=M\prod_{i=1}^{3k}(t+c_i),\qquad
  0\le c_i\le B,\quad B\ge1,\quad k\ge1.
\]

Assume the \(t+c_i\) are complete powers of **distinct primes other than 3**, all coprime to \(M\). The offsets are distinct. Put \(C=M^2+4M\). Join indices \(i,j\) if some prime \(\ell\nmid6M\) divides \(c_i-c_j\) to odd order and every other \(c_i-c_v\), \(v\notin\{i,j\}\), is a unit at \(\ell\). Equivalently \(\{i,j\}\) is exactly one residue class among the offsets modulo \(\ell\), and \(v_\ell(c_i-c_j)\) is odd. Other residue classes may repeat. Write \(u\) for the number of vertices of degree \(<k\).

**Theorem.** If \(M\ne2\) and \(t>(2000kBC^4)^{4k}\), the number of unordered primitive positive representations of \(N\) is at most \(2^{\omega(M)+u}\). In particular, the bound is a fixed power of \(\log(2N)\) whenever \(\omega(M)+u=O(\log\log(3N))\), independently of \(k\). If every vertex has degree at least \(k\), the part of \(a+b\) dividing \(M\) alone distinguishes the representations.

To prove this, decompose the sum as \(s=bS(t)\), where \(b\mid M\) and \(S=\prod_{i\in I}(X+c_i)\). The earlier gcd argument gives at most \(2^{\omega(M)}\) choices of \(b\). At 3 its valuation, when present, is \(v_3(M)-1\). Since \(b^3/M\in[1/M,M^2]\), the comparison with \(t^{3|I|-3k}\) in the first proof forces \(|I|=k\). In fact its relative error factor lies between \(1/2\) and \(2\), and \(t>\max(8M,2M^2,32(3k)B+220)\).

Fix \(b\), write \(A=4M/b,\ D=b^2,\ U=A-D\), and put

\[
      V_I=A\prod_{i\notin I}(X+c_i)
                     -D\prod_{i\in I}(X+c_i)^2.
\]

Here \(U\ne0\). If \(b^3=4M\), every odd prime divisor of \(M\) would satisfy \(v_p(M)=3v_p(b)\). For \(p\ne3\) the support rule gives \(v_p(b)=v_p(M)\), and for \(p=3\) it gives \(v_3(b)=v_3(M)-1\). Both are impossible for a positive valuation. At 2 the equations give \(v_2(b)=v_2(M)=1\), forcing \(M=2\).

For two represented supports \(I,J\), both \(V_I(t)\) and \(V_J(t)\) are 3 times integer squares. We show that their product is a square in \(\mathbb Q[X]\). This step permits the separate discriminants \(V_I/3\) to have nonsquare leading coefficient. Write \(L=64kBC,\ m=2k,\ D_0=4U^2\). On \(|z|\le1/L\), the two polynomials \(z^{2k}V_I(1/z)/U,\ z^{2k}V_J(1/z)/U\) are each within \(1/16\) of 1. Indeed each error is at most

\[
       \frac{A+D}{|U|}\big(e^{2kB/L}-1\big)
       \le C\big(e^{1/(32C)}-1\big)<1/16 .
\]

Expand the square root of their product, with constant coefficient 1, as \(\sum d_jz^j\). As before \(|d_j|\le2L^j\) and \(D_0^j d_j\in\mathbb Z\), now because the normalized product has coefficient denominators dividing \(U^2\). Let \(E=|U|\sum_{j=0}^{m}d_j X^{m-j}\). Its values on integers have denominator dividing \(D_0^m\), and

\[
        |\sqrt{V_I(t)V_J(t)}-E(t)|
                    \le 4|U| L^{m+1}/t<D_0^{-m}.
\]

The square root at \(t\) is a nonnegative integer, so it equals \(E(t)\). The residual polynomial \(D_0^{2m}(V_IV_J-E^2)\) belongs to \(\mathbb Z[X]\). Its coefficient of \(X^{2m-j}\) has absolute value at most

\[
 D_0^{2m}\!\left(C^2\binom{4k}{j}B^j+
                         4|U|^2(j+1)L^j\right)
 \le (16k+5)C^2(256kBC^3)^{4k}
 \le (2000kBC^4)^{4k}.
\]

The same final bound exceeds \(4D_0^m |U|L^{m+1}\). Thus an integral root as large as \(t\) forces the residual to vanish identically. This proves the asserted polynomial-square identity.

Now suppose \(i\in I\setminus J\) has a neighbor \(j\notin I\), with witness prime \(\ell\). At \(X=-c_i\),

\[
   V_I(-c_i)=A\prod_{v\notin I}(c_v-c_i),\qquad
   V_J(-c_i)=-D\prod_{v\in J}(c_v-c_i)^2.
\]

Both values are nonzero. The first has odd \(\ell\)-adic valuation, and the second has even valuation. This contradicts the polynomial-square identity. In particular, if \(\deg(i)\ge k\) there must be such a neighbor because \(|I|=k\). Membership of every such vertex is therefore constant across all represented supports at this \(b\). The inclusion decisions at the remaining \(u\) vertices determine \(I\), then \(s\), then the unordered positive pair.

**Example.** For \(M=13\cdot97=1261\), take the three primes \(10^{155}+10449,\ 10^{155}+11673,\ 10^{155}+13689\). Taking the first prime as \(t\) gives \(B=3240\). The three edges \(12,13,23\) have witnesses \(17,5,7\), respectively. The threshold is less than \(10^{127}\). All three sums \(s=13p_i\) pass the positive real interval, and \(13\) is the only size-compatible cofactor divisor. The leading coefficient of \(V_{\{i\}}/3\) is \(73\). The theorem permits at most one representation, and direct substitution gives zero. The following check proves primality and verifies the claimed discriminant computations.

~~~gp
c = [10449,11673,13689]; p = vector(3,i,10^155+c[i]); M = 13*97;
if(!prod(i=1,3,isprime(p[i]) && p[i]%72==1),error("primes"));
w = [[1,2,3,17],[1,3,2,5],[2,3,1,7]];
for(i=1,#w,my(z=w[i],q=z[4]);if(valuation(c[z[1]]-c[z[2]],q)%2!=1 || (c[z[1]]-c[z[3]])%q==0 || (6*M)%q==0,error("edge")));
if((2000*(c[3]-c[1])*(M^2+4*M)^4)^4>=p[1],error("threshold"));
N = M*prod(i=1,3,p[i]); L = List();
for(i=1,3,fordiv(M,b,my(s=b*p[i]);if(N<s^3 && s^3<4*N,listput(L,b);if(issquare((4*N/s-s^2)/3),error("square")))));
if(Vec(L)!=[13,13,13],error("supports"));
~~~

The graph hypothesis occurs on actual square-free prime clusters of arbitrarily large fixed size for each fixed square-free \(M\ne2\). To see this, choose \(n\) large enough that the Maynard–Tao theorem gives at least \(3k\) primes among a fixed admissible \(n\)-tuple of linear forms infinitely often. For each of its \(\binom n2\) pairs choose a distinct prime \(\ell>n+3\) avoiding \(6M\). Modulo \(\ell^2\) prescribe offsets \(0,\ell\) at that pair and \(1\) at every other index. Additionally take all offsets to be \(0\) modulo each prime \(\le n+3\) and all primes dividing \(M\). The Chinese remainder theorem gives distinct fixed nonnegative offsets satisfying these conditions. The forms \(3x+1+c_i\) are admissible. Small primes other than 3 exclude at most one residue, 3 excludes none, and a prime \(>n+3\) has more residues than there are forms. Any \(3k\) primes produced by the theorem give a split-prime cluster with a complete difference graph and with the required threshold for all large centers. This construction makes no quantitative claim about the growth of its centers as \(k\) varies. [Maynard, *Dense clusters of primes in subsets*](https://doi.org/10.1112/S0010437X16007296)

## A uniform count of exceptional centers

One can also count the entire set of exceptions for arbitrary prescribed offsets. Fix \(D>0\), \(1\le h\le\log X\), an integer \(M\in[1,X^D]\), and distinct integers \(c_1,\ldots,c_h\in[0,X^D]\). Here \(M=2\) is allowed. For integer \(t\in[X,2X]\) set \(N_t=M\prod_i(t+c_i)\). Call \(t\) eligible when the \(t+c_i\) are powers of distinct primes coprime to \(3M\). If \(r_*(N)\) counts unordered positive primitive representations, then

\[
        \sum_{\substack{X\le t\le2X\\t\ {\rm eligible}}} r_*(N_t)
            \ \ll_D\ 2^{h+\omega(M)}\sqrt X\log(2X).
\]

Thus if \(h+\omega(M)\le(1/2-\epsilon)\log X/\log 2\), at most \(O_D(X^{1-\epsilon}\log(2X))\) centers are eligible and represented. The estimate permits offsets substantially larger than \(t\); it does not require a narrow cluster or a condition on the difference graph.

For each cofactor choice \(b\) and each subset \(I\) use the polynomial \(P=3V_I\) defined above with the complement now taken in \(\{1,\ldots,h\}\). A represented center gives \(P(t)=9(a-b')^2>0\) for its two coordinates \(a,b'\). If the complement of \(I\) is nonempty, \(P(-c_i)<0\) at any complementary index. If the complement is empty, \(P\) has even degree and negative leading coefficient. Thus any support which is represented at least once makes \(P\) take **both signs** on \(\mathbb R\). In a factorization \(P=G H^2\) over \(\mathbb Z[X]\) with \(G\) square-free over \(\mathbb Q\), \(G\) is nonconstant. Every represented center has \(G(t)\) a nonzero integer square.

For completeness the reduction modulo primes is uniform as the support and its degree vary. Set \(d=\deg G\le2h\). Its coefficient height satisfies

\[
 H(G)\le 2^{2h}\mathcal M(G)\le 2^{2h}\mathcal M(P)
 \le 2^{2h}\|P\|_1\le 15\cdot 2^{2h} M^2(1+X^D)^{2h}.
\]

Here \(\mathcal M\) is the Mahler measure, multiplicative and at least one for every nonzero integer polynomial. The coefficient bound follows by expanding over the roots, and the bound by the coefficient 1-norm follows by integration on the unit circle. Hadamard's inequality on the Sylvester resultant for \(G,G'\) then gives \(\log|2\,\mathrm{lc}(G)\operatorname{disc}(G)|=O_D((\log(2X))^3)\). All but \(O_D((\log(2X))^3)\) primes are consequently of good reduction for this square-free polynomial. This estimate is needed separately for each support, with the same implied constant.

Let \(Q=\sqrt X\). For every good \(p\in[Q,2Q]\), the number of residues with \(G(t)\) a square or zero is at most

\[
         \frac{p+(d-1)\sqrt p+d}{2}\le\frac{3p}{4}
\]

for sufficiently large \(X\), by the quadratic character sum bound. There are \(\gg Q/\log Q\) such primes. If \(A\) is the set of represented centers for this support, residue-class Cauchy–Schwarz and orthogonality give \(\sum_{u=1}^{p-1}|\sum_{t\in A}e^{2\pi i u t/p}|^2\ge |A|^2/3\) at each good prime. Summing and applying the additive large sieve to the fractions \(u/p\) gives \((Q/\log Q)|A|^2\ll(X+4Q^2)|A|\). This is \(O(\sqrt X\log(2X))\) centers per support. Each support determines at most one unordered pair at each center. The support count proves the estimate. [Weil, *On some exponential sums*](https://doi.org/10.1073/pnas.34.5.204) [Montgomery and Vaughan, *The large sieve*](https://doi.org/10.1112/S0025579300004708)
