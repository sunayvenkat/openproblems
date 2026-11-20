# Small square classes of pairs of individual terms in both blocks

Put \(B(n)=n(n+1)(n+2)(n+3)\). Write \(\operatorname{sf}(a)\) for the squarefree part of a positive integer and call it 17-smooth if all its prime divisors are at most 17. The integer 1 is included. Suppose \(B(n)B(m)\) is square for \(n>0,\ m\ge n+4\). The two blocks have opposite Pell index parities. Denote their starts by \(o\) for the odd index and \(b\) for the even index, independently of chronological order.

**For every pair other than \((33,1680)\), exactly one of the twelve unordered products of two terms in the same block has 17-smooth squarefree part.** That product is \((b+1)(b+2)=2V_j^2\). Every one of the other eleven products has squarefree part at least 37 and contains a prime at least 19 to odd exponent. Thus three separate terms of the odd block and both outer terms of the even block each contain such a prime. All twelve products of the known pair have 17-smooth squarefree part. The minimum squarefree part over products of two odd-block terms in all pairs is exactly 33, attained by \(33\cdot36\). [Exact certificate](nearby-pell-cert.py)

The same conclusion holds for the even block over the whole range \(|x-b|\le\sqrt b,\ 1\le k\le3\), with the same unique exception among \(x(x+k)\). For the odd block it holds over \(|x-o|\le o^{1/50},\ 1\le k\le3\) for every pair of indices. The allowed radius increases to \(\sqrt o\) whenever the odd index exceeds 1 or the even index is 2. For odd index 1 and even index greater than 2 every exception in the remaining part of that larger neighborhood would force \(2o+3<10^{200}\).

## The two logarithms

Let \(r\) and \(2h\) be the odd and even indices, \(t\ge2\) the common fundamental Pell coordinate, \(\eta=1+\sqrt2\), and \(z=(t+\sqrt{t^2-1})^{1/2}\). From \((3+\sqrt8)^j=U_j+V_j\sqrt8\) we have
\[
 2b+3=U_j,\qquad T_h(t)=V_j,\qquad
 y=2o+3,\qquad y^2=2z^{2r}+5+2z^{-2r}.
\]
The existing all-partner certificates give \(o>10^8,\ b>10^8,\ j>10^8\) for a second example. We also use \(h<2.7\cdot10^{13}\). [All-partner certificate](mixed-search.md) · [Explicit half-index bound](common-pell-exponents.md) · [Pell parametrization of Luca and Walsh](https://hrcak.srce.hr/file/27924#page=2)

Let \(\mathcal D\) consist of the positive squarefree divisors of \(2\cdot3\cdot5\cdot7\cdot11\cdot13\cdot17\), together with all positive squarefree integers through 32. Consider \(D=\operatorname{sf}(x(x+k))\in\mathcal D\), \(1\le k\le3\), \(|x-o|\le\sqrt o\). For \(D=1\) the positive integer factors of
\[
 (2x+k-2\sqrt{x(x+k)})(2x+k+2\sqrt{x(x+k)})=k^2
\]
give \(2x+k\le k^2\), impossible here. For \(D>1\), put
\[
 \delta=2x+k+2\sqrt{x(x+k)}=\gamma\varepsilon_D^L,\quad L\ge0.
\]
Here \(\varepsilon_D=A+B\sqrt D>1\) is the smallest positive norm-one unit greater than 1 in the order \(\mathbb Z[\sqrt D]\). Its positive norm-one units are its integral powers, by dividing into a single fundamental interval. For \(k=1,2\) take \(\gamma=k\), since \(\delta/k\) is an integral norm-one unit in this order. For \(k=3\), reduce the positive element \(\delta\) of norm 9 into \(3\le\gamma<3\varepsilon_D\). Its coefficients satisfy
\[
 \gamma=u+v\sqrt D,\qquad u^2-Dv^2=9,\quad 0\le v<3B.
\]
The inequality on \(v\) follows by applying the increasing function \(w-w^{-1}\) to \(1\le\gamma/3<\varepsilon_D\). The finite enumeration below proves \(\varepsilon_D<2^{51}\) and \(\gamma<3\cdot2^{51}\) in all the fields used.

Let \(\Delta=\log\delta-\log\sqrt8-r\log z\). Writing \(s=2x+k\), one has \(|s-y|\le2\sqrt y\), \(0<2s-\delta=k^2/\delta<10/y\), and \(0<y-\sqrt2 z^r<7/y\). It follows that
\[
   |e^\Delta-1|<5/\sqrt y,\qquad |\Delta|<10/\sqrt y.                 \tag{1}
\]
This form is nonzero. In a common field the absolute norm to the reciprocal of its degree equals \(k\) on \(\delta\) and \(\sqrt8\) on \(\sqrt8 z^r\), since \(z\) is an algebraic unit.

The even mark gives \(\eta^{2j}=\sqrt8(z^{2h}+z^{-2h})+\eta^{-2j}\). In particular
\[
 h\log z=j\log\eta-\tfrac34\log2-e,\qquad
 0< e< (9/16)z^{-4h}<30\eta^{-4j},\qquad
 0.8j<h\log z<j.                                                     \tag{2}
\]
For the first bound divide by \(\sqrt8\,z^{2h}\) and use \(\log(1+a)<a\). For the second use \(\eta^{2j}<7z^{2h}\). The last two inequalities use \(j>10^8\) and \(0.88<\log\eta<1\). Define
\[
 \Omega=4hL\log\varepsilon_D-4jr\log\eta
              +(3r-6h)\log2+4h\log\gamma.
\]
Equations (1)–(2) give
\[
          |\Omega|<40h/\sqrt y+120r\eta^{-4j}.                       \tag{3}
\]
If \(\Omega=0\), normalized absolute norms give \(k^{4h}=2^{6h-3r}\), impossible since \(r\) is odd. This norm calculation also applies if the two quadratic fields coincide.

### Preliminary bounds for the coefficients

We use the real-field form of Matveev's bound. For \(s\) positive numbers in a real number field of degree \(d\), set \(B_0=\max |b_i|\) and \(A_i\ge\max(dh(\alpha_i),|\log\alpha_i|,0.16)\), using absolute logarithmic height. If \(\Lambda=\prod\alpha_i^{b_i}-1\ne0\), then
\[
 \log|\Lambda|>
 -1.4\,30^{s+3}s^{4.5}d^2(1+\log d)(1+\log B_0)\prod_i A_i .
\]
No multiplicative independence is required. [Bugeaud, Mignotte and Siksek, Theorem 9.4](https://annals.math.princeton.edu/wp-content/uploads/annals-v163-n3-p05.pdf#page=21)

For \(e^\Delta-1\) use the bases \(\gamma,\varepsilon_D,\sqrt8,z\) in degree at most 16. The first three modified heights are at most 1000 and the last is at most \(16\log z\), since the conjugates of \(z\) lie among \(\pm z,\pm z^{-1}\). Also \(\log z>1/2\). Equation (2) gives \(h<2j\). Since \(\delta<3y\), \(y<3z^r\), and \(\log\varepsilon_D>\log2\), we have \(hL<8jr\). Thus \(B_0\le10jr\), and the coefficient multiplying \((1+\log B_0)\log z\) is less than \(3\cdot10^{26}\). The comparison with (1) and \(\log y>r\log z\) gives
\[
                  r<10^{28}(1+\log(100jr)).
\]
For \(e^\Omega-1\), the at most four bases are in \(\mathbb Q(\sqrt2,\sqrt D)\) of degree at most four. Their modified heights are at most 200, their coefficients at most \(50jr\), and the coefficient multiplying \(1+\log B_0\) is less than \(10^{25}\). On the other hand (2), \(\log y>r\log z\), and (3) give
\[
          |\Omega|<200(h+r)\exp(-0.4j/h).
\]
If the right-hand side is at least \(1/2\), take its logarithm directly. Otherwise use \(|e^\Omega-1|\le2|\Omega|\) and the logarithmic lower bound. In either case
\[
                  j<10^{28}h(1+\log(100jr)).
\]
Consequently \(Z=\max(j,r)<10^{42}(1+\log(100Z^2))\), whence \(Z<10^{48}\) by monotonicity, and the first inequality now gives \(r<10^{31}\).

### Exact reduction of the fixed logarithms

For each norm-nine representative \(\gamma_3\) use the list \(\eta,2,\varepsilon_D,\gamma_3\). At \(D=2\) drop \(\varepsilon_2=\eta^2\) and combine its coefficient with that of \(\eta\). When \(k=1,2\), use \(\gamma_3=3\) with coefficient zero, absorbing \(\gamma=2\) into the coefficient of \(\log2\) where appropriate. After these operations every coefficient in \(\Omega\) has absolute value \(<10^{82}\), since \(jr<10^{79}\) and \(hL<8jr\).

The certificate proves for each list of \(s\le4\) bases and each of
\[
                 (C,M)=(10^{450},10^{82}),\ (10^{82},10^{18})
\]
that any nonzero integer vector with coefficients bounded by \(M\) satisfies \(|\sum b_i\log\alpha_i|\ge C^{-1}\). For this, choose integers \(a_i\) with \(|a_i-C\log\alpha_i|<1\), and form the integer lattice generated by \((\mathbf e_i,a_i)\). A smaller logarithm would yield a nonzero lattice vector of length at most \(\sqrt{sM^2+(1+sM)^2}<10M\). The program verifies an integral unimodular basis change and computes the successive leading Gram determinants \(G_i\), with \(G_0=1\). Each \(G_i/G_{i-1}\) exceeds \((10M)^2\). In a nonzero lattice combination, projection along the last participating Gram–Schmidt vector proves the same lower bound on squared length. Thus the argument checks the output of lattice reduction independently of its approximation choices. The logarithms are enclosed by integer square roots at 510 decimal places and correctly rounded natural logarithms with an outward step on each endpoint. [Certificate](nearby-pell-cert.py) · [Correct rounding of the natural logarithm](https://docs.python.org/3/library/decimal.html#decimal.Decimal.ln)

Since \(j>10^8\) and \(r<10^{31}\), the second term in (3) is less than \(\tfrac12\,10^{-450}\). The first lattice bound gives \(\sqrt y<80h\,10^{450}\), hence \(y<10^{940}\). Now \(4jr<5h\log y\), and \(8hL<8h\log(3y)/\log2\); both are less than \(10^{18}\). At \(D=2\) the combined coefficient is the difference \(8hL-4jr\) of two nonnegative numbers. The coefficients \(4h\), \(3r-6h\), and \(3r-2h\) where needed are also below \(10^{18}\) in absolute value. The second lattice bound gives \(\sqrt y<80h\,10^{82}\), so \(y<10^{200}\).

On \(h=1\), (2) gives \(y>e^{0.8j}\), a contradiction. If \(r>1\), the known index exclusions give \(r\ge41\). Since \(T_r(t)\ge t^r\) for \(t\ge1\), we obtain \(t^r<y^2<10^{400}\) and hence \(t<10^{10}\). The all-base theorem excludes \(h>1\) at every \(2\le t\le10^{12}\). This proves the larger-neighborhood assertions for the odd block. [Index exclusions through 31](prime-indices.md) · [Degree 37](class37.md) · [All-base theorem](imprimitive-even.md)

## Finite orbit enumeration for the actual odd block

For each \(D\), the positive norm-one solution with smallest denominator occurs among the convergents to \(\sqrt D\), by Legendre's criterion \(|a/b-\sqrt D|<1/(2b^2)\). For norm 9, a common factor of \(u,v\) must be 3. Dividing by 3 then gives a norm-one unit, so \(0\le v<3B\) leaves only \((u,v)=(3,0)\) in this case. When \(D\equiv0,2\bmod3\), the equation forces \(3\mid u,v\) using squarefreeness in the ramified case. For the other fields with \(D<82\), the program directly tries every \(1\le v<3B\). For \(D\ge82\) and \((u,v)=1\), the identity
\[
       |u/v-\sqrt D|=\frac9{v^2(u/v+\sqrt D)}<\frac1{2v^2}
\]
again makes \(u/v\) a convergent. This enumerates every representative.

For each representative and \(k=1,2,3\), iterate \(U+W\sqrt D=\gamma\varepsilon_D^L\) by multiplication by \(\varepsilon_D\). Whenever \(U-k\) and \(W\) are even, \(x=(U-k)/2\) is a possible smaller factor. For an actual pair of positions in the block, \(o=x-i\) with \(0\le i\le3-k\). The proven cutoff \(y<10^{200}\) implies \(U\le2\cdot10^{200}+9\); all eligible starts exceeding \(10^8\) are collected.

The established unrestricted odd-start test applies to each candidate. At a prime \(\ell\), the eigenvalues of \(T_h(t)\) and \(T_r(t)\) are powers \(h,r\) of the same element of one of the cyclic groups of orders \(\ell-1,\ell+1\). As \(h,r\) are prime to 6, their orders have identical 2- and 3-parts in that group. The allowed half-traces on the even side are all \(V_j\bmod\ell\) for odd \(j\), enumerated by their second-order recurrence. A candidate \(o\) can be removed if neither group has the needed order parts at \(H(o)=o^2+3o+1\). All 52,495 odd starts in the finite list fail by the prime 19,841. The enumeration gives 131 fields and 185 norm-nine representatives; the least certified lattice bounds over all these lists are \(2^{371}\) and \(2^{67}\), respectively. [Unrestricted residue test and proof](mixed-search.md) · [Reproducible calculation](nearby-pell-cert.py)

For \(|x-o|\le o^{1/50}\) the same calculation gives \(|s-y|\le4y^{1/50}\). It strengthens (1) to \(|\Delta|<20y^{-49/50}\), and the first term in (3) to \(80h y^{-49/50}\). The second lattice therefore gives \(y^{49/50}<160h\,10^{82}<10^{98}\). Thus \(y<10^{100}\) and \(|x-o|<100\). There are 13,029 candidate centers \(10^8-100<x<10^{100}+101\), using all three gaps and all qualifying \(D\). The four prime tests at 7, 11, 13 and 17 leave 121,289 distinct starts within 100 of them. None survives the same sieve through 19,841. Every admissible exponent is included, proving the uniform growing-window assertion.

## The even block

For \(|x-b|\le\sqrt b\) write \(Y=2b+3=U_j=(\eta^{2j}+\eta^{-2j})/2\). The same algebra gives \(\delta=2Y+O(\sqrt Y)\), explicitly \(|\delta/\eta^{2j}-1|<10/\sqrt Y\) as above. In the nonzero case use Matveev in degree at most four for \(\log\delta-2j\log\eta\), with at most three bases of modified heights at most 200 and coefficients at most \(10j\). We have \(L\le\log(3Y)/\log2<4j\). The coefficient in Matveev's bound is less than \(10^{25}\), so comparison with \(\sqrt Y>\eta^j/\sqrt2\) gives \(j<10^{28}(1+\log(10j))\), hence \(j<10^{40}\). The first fixed-log lattice, with the same conventions for \(D=2\) and \(k=1,2\), would give
\[
      10^{-450}\le|\log\delta-2j\log\eta|<20/\sqrt Y.
\]
This is impossible for \(j>10^8\). In the zero case \(\delta=\eta^{2j}\), so normalized norms give \(k=1\). Taking traces gives \(2x+1=U_j\), hence \(x=b+1\), and \(x(x+1)=(U_j^2-1)/4=2V_j^2\). Since these two integers are coprime, neither can have a prime greater than 2 in its squarefree part. Applying the theorem to their neighbors gives the assertion about the two outer even-block terms.

At the known pair the individual squarefree parts are \(33,34,35,1\) and \(105,1,2,187\). These give all claimed exceptional products directly. For any other pair, the excluded set \(\mathcal D\) contains all squarefree integers below 37, and every 17-smooth squarefree integer. A possible new pair could satisfy these restrictions at both blocks; uniqueness for the unrestricted square product remains open.

The Pell parametrization, the linear-form bound and the residue test are established inputs. The finite computation here concerns two individual positions and applies with the other block unrestricted. Rouse and Yang previously studied consecutive triples with three prescribed small squarefree parts. [Rouse and Yang, Theorems 1–2](https://users.wfu.edu/rouseja/cv/almostsquare.pdf#page=1)
