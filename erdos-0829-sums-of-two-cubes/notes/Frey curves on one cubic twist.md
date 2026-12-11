# Frey curves from a single cubic twist are pairwise nonisogenous

Let \(d>0\) be cube-free and let \(x,y\in\mathbb Q^\times\) satisfy \(x^3+y^3=d\). Mixed signs are allowed. Write \(x=a/q,\ y=b/q\) with \(q>0\) minimal and put \(M=a^3+b^3=dq^3\). Then \(\gcd(a,b)=1\), since a common prime would have to divide \(d\) to at least its third power. Attach the Kraus–Frey curve

$$
 E_{a,b}:\quad Y^2=X^3+3abX+a^3-b^3 .
$$

**Theorem 1.** Distinct unordered rational pairs on this one twist give elliptic curves in distinct \(\overline{\mathbb Q}\)-isogeny classes. This includes pairs with different reduced denominators. Interchanging \(a,b\) gives a quadratic twist and preserves the geometric isomorphism class. [Kraus’s Frey curve for sums of cubes](https://projecteuclid.org/journals/experimental-mathematics/volume-7/issue-1/Sur-l%C3%A9quation-asp-3bsp-3csp-p/em/1047674269.full)

**Theorem 2.** For a fixed positive integer \(N\), all its unordered coprime representations by two nonzero signed cubes can be oriented so that their Frey curves have identical global minimal discriminant and conductor:

$$
 \Delta_{\min}=-432N^2,\qquad
 C(N)=2^{\,4+\mathbf1_{v_2(N)=1}}\;3^2
             \prod_{\substack{p\mid N\\p\ge5}}p .
 \tag{1}
$$

In particular, \(k\) distinct positive primitive pairs give \(k\) mutually geometrically nonisogenous curves at these same two invariants. This is a pointwise restriction on the entire fiber. A bound by a fixed power of \(\log N\) for its cardinality remains open.

## Two modular exclusions

The displayed model has

$$
 c_4=-144ab,\quad \Delta=-432M^2,\quad
 j=6912\frac{(ab)^3}{M^2}.
 \tag{2}
$$

Its cubic has the root \(b-a\). The other two roots are \((a-b\pm(a+b)\sqrt{-3})/2\). Hence it has exactly one rational point of order two and full two-torsion over \(K=\mathbb Q(\sqrt{-3})\). A curve with full two-torsion over \(K\) and a \(K\)-rational cyclic subgroup of odd order \(n\) produces a noncuspidal \(K\)-point of \(X_0(4n)\). To see this, take a two-isogeny \(\pi:E\to E'=E/G\). For another line \(T\subset E[2]\), the kernel preimage \(\widehat\pi^{-1}(T)\) is cyclic of order four, since \(\widehat\pi(E'[2])=G\ne T\). Combine it with the image of the odd-order subgroup in \(E'\).

It follows that \(E_{a,b}\) never admits a \(K\)-rational cyclic subgroup of order nine. Indeed \(X_0(36)(K)\) consists of its twelve cusps. Its model with origin at infinity is \(y^2=x^3+1\). [Cai, Shu and Tian, Proposition 2.2](https://arxiv.org/pdf/1412.1950#page=7)

It never admits a \(K\)-rational cyclic subgroup of order five either. The modular curve \(X_0(20)\) has six rational cusps and model \(y^2=(x+1)(x^2+4)\). We verify that these exhaust \(X_0(20)(K)\). After shifting \(x\), this model and its \(-3\) twist have forms \(Y^2=X(X^2+AX+B)\) with \((A,B)=(-2,5),(6,45)\). For the usual two-isogeny descent the companion has \((A',B')=(-2A,A^2-4B)\). The square-class images of each curve and its companion have product of sizes \(2^{2+\mathrm{rank}}\). A square-free divisor \(b_1\) of \(B\) in the image must satisfy \(v^2=b_1u^4+A u^2w^2+(B/b_1)w^4\) with coprime \(u,w\). [Model of \(X_0(20)\)](https://www.lmfdb.org/EllipticCurve/Q/20/a/4) · [Najman on the cusps and torsion of \(X_0(20)\)](https://www.cambridge.org/core/services/aop-cambridge-core/content/view/296890DFDA9DD33492AE2505A4715738/S0017089514000421a.pdf/on_the_number_of_elliptic_curves_with_prescribed_isogeny_or_torsion_group_over_number_fields_of_prime_degree.pdf#page=8)

For either curve \(X\ge0\), and \(5\) is in its image. On the twist, \(b_1=3\) fails because \(u^4+2u^2w^2+5w^4\) is nonzero modulo three for every primitive pair. Thus the two original images both have size two. For the companions \(B'=-16,-144\), so \(-1\) is always in the image. In the first case \(b_1=2\) fails modulo eight for odd \(u\) and modulo sixteen for even \(u\). In the second case the same argument excludes \(2,6\), while \(b_1=3\) would give \(v^2=3(u^4-4u^2w^2-16w^4)\) with the bracket nonzero modulo three. The companion images likewise have size two. Both ranks are zero, and their sum is the rank of \(X_0(20)(K)\). At the split good primes \(7,13\) the original curve has respectively \(6,12\) points by direct counting. Injectivity of prime-to-residue-characteristic torsion under reduction bounds \(K\)-torsion by six. This proves the assertion about \(X_0(20)(K)\).

## The local obstruction to an isogeny

For distinct unordered rational pairs the \(j\)-invariants are distinct. In slope \(t=a/b\), equation (2) is \(j=6912t^3/(1+t^3)^2\). Equality of two such values gives equal or reciprocal slopes, and a fixed nonzero sum fixes the rational scale. Nonintegral \(j\) rules out complex multiplication. Since \(\gcd(ab,M)=1\), an integral \(j\) would imply \(M^2\mid6912=2^8 3^3\), hence \(M\mid48\). The only positive primitive pair of nonzero entries at a divisor of \(48\) is \((1,1)\). The mixed-sign positive differences of coprime nonzero cubes up to \(48\) are \(7,19,26,37\), none dividing \(48\).

Suppose two of the non-CM curves are geometrically isogenous. Their geometric homomorphisms form a free rank-one group, whose generator has cyclic kernel: a noncyclic kernel would contain the full \(\ell\)-torsion for some prime and the map would factor by multiplication by \(\ell\). Galois acts by signs on the generator, so its kernel is defined over \(\mathbb Q\). Write \(m>1\) for the cyclic degree. By the Mazur–Kenku list, a rational prime-degree subgroup of odd order \(\ell\) on a curve with rational two-torsion requires \(\ell=3,5,7\), since degree \(2\ell\) is also available. The preceding two exclusions rule out \(\ell=5\) and \(9\mid m\). Degree seven would give a rational \(14\)-isogeny, and both noncuspidal rational points of \(X_0(14)\) have CM. We conclude

$$
 m=2^a3^b,\qquad 0\le b\le1,\qquad 2^a\le16.
$$

[Mazur–Kenku classification, Theorem 1.1](https://par.nsf.gov/servlets/purl/10563321) · [The rational points of \(X_0(14)\), §18](https://web.mat.upc.edu/joan.carles.lario/types.pdf)

We use the following local consequence of the modular polynomial. Suppose \(j_1,j_2\) are linked by a cyclic \(m\)-isogeny and \(w_i=-v_p(j_i)>0\). There are positive integers \(A,D\) and \(0\le B<D\) with \(AD=m,\ (A,B,D)=1\), such that \(w_2/w_1=A/D\). If \(w_1=w_2\) then \(m=t^2\) and \(j_2/j_1\) has residue \(\overline{\zeta_t}^{-B}\) for some \(B\) coprime to \(t\). In particular the residue has order exactly \(t\) when \(p\nmid t\). Indeed invert the integral series \(1/j(q)=q+O(q^2)\) at \(1/j_1\) to obtain \(q\in p\mathbb Z_p\). The product formula for \(\Phi_m\) gives \(j_2=j(\zeta_D^B q^{A/D})\) after fixing a root in the algebraic closure. The leading term \(j(q)=q^{-1}+744+O(q)\) proves both assertions. This argument also applies when \(p\mid m\). [Breuer and Pazuki, modular-polynomial product](https://arxiv.org/pdf/2211.06019#page=4)

Suppose that \(p\ge3\) divides the cube-free part \(d\). For \(p\ge5\), the pole orders are \(w_i=2v_p(M_i)\). For \(p=3\) they are \(w_i=2v_3(M_i)-3\), positive since a primitive cube sum divisible by three has \(v_3(M_i)=v_3(a_i+b_i)+1\ge2\). In both cases the two positive integers \(w_i\) are congruent to the same **nonzero** residue \(2v_p(d)\bmod3\). Thus \(Dw_2=Aw_1\) implies \(v_3(A)=v_3(D)\). Since \(v_3(m)\le1\), neither is divisible by three, and reduction modulo three gives \(A\equiv D\), hence \(m=AD\equiv1\bmod3\). Only \(m=4,16\) remain.

Both the original kernel and its dual now provide rational cyclic order-four subgroups on their respective curves. Translation of their rational two-torsion point to zero gives

$$
 Y^2=X\bigl(X^2+3(b-a)X+3Q\bigr),\qquad Q=a^2-ab+b^2.
$$

For any rational cyclic order-four subgroup, the two order-four generators have the same rational \(X\)-coordinate, since they are negatives. The doubling formula for this model gives \(X^2=3Q\) for such a generator. This forces \(3\mid Q\), hence \(3\mid a+b\), and \(ab\equiv-1\bmod3\) on both curves. In particular \(w_i=2v_3(M_i)-3\) are positive and odd. At three the valuation ratio \(A/D\) is a power of two, and a ratio of two odd numbers can equal a power of two only if it equals one. The two normalized primitive right-hand sides therefore have equal 3-adic valuation. Yet

$$
 \frac{j_2}{j_1}=
 \left(\frac{a_2b_2}{a_1b_1}\right)^3
 \left(\frac{M_1}{M_2}\right)^2
 \equiv1\pmod3 .
$$

The first factor is one modulo three and the second is a unit square. The local modular calculation requires a primitive root of order \(2\) or \(4\) in the algebraic residue field. This contradiction rules out the final degrees.

The remaining cube-free parts are \(d=1,2,4\). Their Weierstrass models obtained from \(Y^2=X^3-432d^2\) have rank zero and rational torsion of orders \(3,2,1\), respectively. The torsion on \(F_1\) consists of the origin and the two points with a zero coordinate. \(F_2\) has just the affine pair \((1,1)\), and \(F_4\) has only the origin. For \(d=2\) one may also use the three-isogeny from \(y^2=x^3+1\) already treated above. This completes Theorem 1. [Elkies on the Fermat cubic and its twists](https://people.math.harvard.edu/~elkies/sel_p.html) · [Rank and torsion of the minimal model for \(d=4\)](https://www.lmfdb.org/EllipticCurve/Q/108/a/1)

## The common conductor and discriminant

For Theorem 2 put \(N=a^3+b^3\) with \(\gcd(a,b)=1\), \(s=a+b\), \(e=v_2(N)\). When \(e=0\) order \(a,b\) so \(a^3-b^3\equiv3\bmod4\). When \(e=1\) either order works. When \(e\ge2\) order them so \(a\equiv1\bmod4\), possible since \(a,b\) are odd and opposite modulo four. At \(p\ge5\) dividing \(N\), \(c_4\) is a unit, so the model is minimal and multiplicative. At every \(p\ge5\) outside \(N\) it has good reduction.

At three the model is always minimal: if \(3\nmid N\) then \(v_3(\Delta)=3\), while if \(3\mid N\) then \(v_3(c_4)=2<4\). In the first case the translated two-torsion model above has \(v_3(3Q)=1\), \(a_6=0\), \(v_3(b_8)=2\). Its type is III and the conductor exponent is two. In the second case \(v_3(j)<0\) with additive reduction since \(v_3(c_4)>0\). It becomes multiplicative over a ramified quadratic extension, which is tame at three. The inertia action consequently has no fixed vectors on the quadratic twist of the Tate representation and no wild contribution, so again the conductor exponent is two.

For \(e=0\), \(v_2(\Delta)=4\). Translating \(Y\) by one gives \(v_2(a_6)=1\) at the singular point, hence type II and conductor exponent four. For \(e\ge1\), \(Q\) is odd and \(v_2(s)=e\). The integral translation \(X\mapsto X+a,\ Y\mapsto Y+X\) gives the five coefficients

$$
 (2,\;3a-1,\;0,\;3as,\;s^2(2a-b)).
 \tag{3}
$$

For \(e=1\), \(v_2(a_6)=2\), and \(b_8=3as^2(5a-4b)\) has valuation two. This gives type III and conductor exponent \(v_2(\Delta)-1=5\).

For \(e\ge2\), the chosen orientation gives \(v_2(a_2)=1,\ v_2(a_4)=e,\ v_2(a_6)=2e\). The auxiliary cubic in Tate's algorithm is \(T(T^2+T+1)\) for \(e=2\), giving \(I_0^*\). For \(e>2\) it is \(T^2(T+1)\), with double root zero. In the \(I_n^*\) loop the odd-index quadratic has linear coefficient \(a_3/2^{(n+3)/2}=0\), the even-index quadratic has linear coefficient \(a_4/2^{(n+4)/2}\), and the constant term in both is zero modulo two until \(n=2e-4\), because \(v_2(a_6)=2e\). Every preceding test has double root zero, so no further translation is made. At the terminal even index \(n=2e-4\) the linear coefficient is odd. Thus the given model is minimal of type \(I_{2e-4}^*\) for all \(e\ge2\), and its conductor exponent is \(v_2(\Delta)-(2e-4)-4=4\). This proves (1). [Cremona, Tate’s algorithm, §3.2](https://johncremona.github.io/book/fulltext/chapter3.pdf) · [Explicit substep quadratics in the \(I_n^*\) loop, §1.5](https://research.vu.nl/ws/portalfiles/portal/149169942/J%20M%20%20van%20Langen%20-%20thesis.pdf#page=27)

There is an elementary converse for positive pairs. Take an integral short equation \(Y^2=X^3+AX+B\) with \(A>0\), discriminant \(-432N^2\), and \(\gcd(A/3,N)=1\). The discriminant first implies \(3\mid A\) and \(4(A/3)^3+B^2=N^2\). The two numbers \((N+B)/2,(N-B)/2\) are positive integers, with product \((A/3)^3\). Their sum is \(N\), so they are coprime and hence are cubes. This recovers the unique unordered primitive pair up to \(B\mapsto-B\). By modularity, in particular \(P(N)\) is at most the number of distinct rational weight-two newforms at the *single* level \(C(N)\) whose elliptic isogeny class has a representative of the indicated minimal discriminant. An upper bound by a logarithmic power for that multiplicity has not been established here.

## Other fixed algebraic relations

Let \(F(X,Y)\in\mathbb Z[X,Y]\) be absolutely irreducible of total degree \(D\) and of positive degrees \(u,v\) in \(X,Y\), respectively. If positive primitive pairs at \(M_1,M_2\) give \(F(j_1,j_2)=0\), put \(A=\operatorname{lcm}(M_1,M_2)\). Then

$$
 \log M_1=\frac vD\log A+O_F(\sqrt{\log(2A)}),\qquad
 \log M_2=\frac uD\log A+O_F(\sqrt{\log(2A)}).
$$

Indeed each real \(j_i\) lies in \((0,1728]\), with denominator \(M_i^2/\gcd(M_i^2,6912)\). The exact common denominator is \(A^2/\gcd(A^2,6912)\). The heights of the two individual coordinates are therefore \(2\log M_i+O(1)\), while that of \([1:j_1:j_2]\) is \(2\log A+O(1)\). On the normalization of \(F=0\) these height functions correspond to divisors of degrees \(v,u,D\), respectively. The height of a degree-zero divisor on a fixed curve is \(O_F(\sqrt{1+h})\) against an ample height \(h\), giving both estimates. In particular, if \(u<D\) or \(v<D\), only finitely many \(N\) can occur with \(M_1=M_2=N\). [Silverman, height comparison on curves](https://swc-math.github.io/aws/2024/2024SilvermanNotes.pdf)

If the coefficient \(c\) of \(X^uY^v\) is nonzero, there is a simpler explicit restriction, valid also for mixed signs:

$$
                     \gcd(M_1,M_2)^2\mid6912c .
$$

For a shared denominator prime \(p\), divide \(F(j_1,j_2)=0\) by \(j_1^u j_2^v\). Every term apart from \(c\) has valuation at least the smaller denominator valuation of \(j_1,j_2\). Hence the gcd of their reduced denominators divides \(c\); equation (2) gives the stated divisibility. Both fixed-relation tests require the same polynomial \(F\) across the integers being compared.

## A pointwise bound from one Hecke ideal

Fix \(p\ge5\) dividing \(N\), and put \(L=C(N)\). In the rational newspace of weight two, trivial character and level \(L\), take the reduced \(\mathbb Z_2\)-algebra \(T\) generated by \(T_\ell\) for primes \(\ell\nmid L\) and \(U_p\). Here the newspace is the full \(\mathbb Q\)-space, including forms with larger coefficient fields. In characteristic zero its Hecke algebra embeds into a product of fields. Put

$$
 I=(T_\ell-(1+\ell)\ :\ \ell\nmid L,\quad U_p-p).
$$

For clarity the first generators range only over primes. Whenever \(P(N)>0\), there is a unique maximal ideal \(\mathfrak m=(2,I)\) above this system. If \(I_{\mathfrak m}\) is principal, then

$$
                 P(N)\le v_2(p^2-1).
 \tag{4}
$$

Indeed reduction at every good prime preserves a nonzero point of order two, so \(a_\ell\equiv1+\ell\bmod2\). At \(p\) every newform in this space has \(U_p=\pm1\), whence \(U_p^2=1\) in \(T\) and \(U_p\equiv p\bmod2\) on every rational Frey form. Thus \(T/I\) is a cyclic quotient of \(\mathbb Z_2/(p^2-1)\), since the indicated operators generate \(T\) and all become integer scalars. Localizing at \(\mathfrak m\) preserves this quotient. If \(I_{\mathfrak m}=(t)\), the 2-adic length of the quotient is the valuation of the determinant of multiplication by \(t\) on the free lattice \(T_{\mathfrak m}\). This follows by Smith normal form. Each distinct rational Frey eigencharacter is a separate \(\mathbb Q_2\)-factor after extending scalars, by multiplicity one and Theorem 1. Its \(t\)-eigenvalue lies in \(2\mathbb Z_2\). The other factors contribute nonnegative valuations. This proves (4). [Local congruence ideals and determinants, §2](https://jtnb.centre-mersenne.org/item/10.5802/jtnb.1092.pdf)

There is also a version that counts the common factors in the original Erdős question. Suppose \(n=dm^3\) with \(p\ge5\) dividing the cube-free \(d\). Use the same algebra on the direct sum of newspaces of levels dividing \(2^5 3^2\prod_{\ell\mid n,\ \ell\ge5}\ell\) and having \(p\)-adic conductor exponent one. Use \(T_\ell\) only away from \(6n\), together with \(U_p\). Every unordered positive pair at \(n\), after removing its gcd, supplies a distinct rational eigencharacter in this algebra by Theorems 1 and 2. The same proof gives \(R(n)\le2v_2(p^2-1)\) when its localized ideal is principal. No axis or diagonal pair occurs here because \(p\mid d\).

Principality is a genuine restriction. If \(p\equiv3,5\bmod8\), the right side of (4) is three. Four primitive pairs force nonprincipality of this specified ideal. The family below can preserve \(v_{19}(N)=1\) at its square-free seed by restricting to a fixed local neighborhood. It gives infinitely many such levels: bounded levels would yield finitely many rational newforms, whereas the increasing minimal discriminants and distinct positive rational slopes give infinitely many \(j\)-invariants. The index computation alone cannot bound the number of cusp-form factors for a nonprincipal ideal.

## A five-curve example and a finite audit

At \(N=2724248230569896697541\) the four positive primitive pairs in the table below have a fifth signed primitive companion. This \(N\) is square-free and prime to six. The oriented curves all have conductor \(144N\) and minimal discriminant \(-432N^2\). Their traces at the two good primes \(5,11\) already distinguish their rational isogeny classes. Theorem 1 gives geometric nonisogeny. [Source of the integer representations](https://oeis.org/A003825/a003825.html)

| Unordered signed pair | \(a_5(E)\) | \(a_{11}(E)\) |
|---|---:|---:|
| \((-41039550,41571781)\) | 0 | 0 |
| \((10230894,11824693)\) | 2 | −6 |
| \((8518752,12818077)\) | 4 | 0 |
| \((3515718,13891669)\) | 2 | 0 |
| \((13039368,7975069)\) | 2 | 6 |

The existing parameter count supplies \(\gg(\log X)^3\) distinct \(N\le X\) with four such curves from positive pairs, and \(\gg(\log X)^{3/2}\) with a fifth from a mixed-sign primitive pair. Since \(-432N^2\) determines \(N>0\), these are also lower bounds for the number of distinct minimal discriminants of these quadruples and quintuples. The construction permits \(N\) with square factors. These curves have additive reduction at both two and three. [Four- and five-pair parameter count](counting%20the%20four-pair%20parameters.md) · [Definition and context of discriminant twins](https://arxiv.org/abs/2402.19183)

PARI/GP 2.17.4 verified the conductor and minimal discriminant for all 2,203 unordered nonzero coprime signed pairs with \(|a|,|b|\le60\) and \(a^3+b^3>0\), as well as for the five displayed models. The following GP expression reproduces the small-box audit and returns \([2203,0]\). The universal assertions use the local and modular proofs above.

~~~gp
{
  ok=0; bad=0;
  for(a0=-60,60,for(b0=max(a0,1),60,
    if(a0!=0 && gcd(a0,b0)==1 && a0^3+b0^3>0,
      my(a=a0,b=b0,N=a^3+b^3,e=valuation(N,2),t);
      if((e==0 && (a^3-b^3)%4!=3) || (e>=2 && a%4!=1),t=a;a=b;b=t);
      my(E=ellinit([3*a*b,a^3-b^3]),pr=factor(N)[,1]);
      my(C=2^(4+(e==1))*9*prod(i=1,#pr,if(pr[i]>3,pr[i],1)));
      if(ellminimalmodel(E).disc==-432*N^2 && ellglobalred(E)[1]==C,ok++,bad++)
    )
  ));
  print([ok,bad])
}
~~~
