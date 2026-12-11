# Counting diagonal Fermat twists by the number of allowed primes

Bhakta's Open Question 7.1 asks for a bound on the sum of the numbers of \(K\)-rational points on the diagonal curves \(uX^{2\ell}+vY^{2\ell}=1\), summing over pairs of classes in the group of units outside \(W_K\), modulo \(2\ell\)-th powers. Here \(K\) is fixed, \(\ell\) is a fixed prime, and \(W\) is the set of rational primes below the finite places in \(W_K\). The requested bound is \(\exp(O_{K,\ell}(|W|))\). The hypothesis in the paper includes at least one finite place. This note proves the requested bound for every prime \(\ell\ne3\). [Bhakta, Open Question 7.1](https://arxiv.org/html/2606.00466v2#S7.SS2)

## The prime-power divisor criterion

**Theorem.** Let \(N\) be a fixed positive integer having a prime-power divisor \(q=p^a\ge4\). For a fixed number field \(K\) and \(S\) a set of places containing the archimedean places, write \(s\) for its number of finite places and \(U_S=\mathcal O_{K,S}^\times\). Then

\[
 \sum_{u,v\in U_S/U_S^N}
   \#\{(x,y)\in K^2:ux^N+vy^N=1\}
       \le \exp(O_{K,N}(1+s)).                                      \tag{1}
\]

The count is invariant under the choice of representatives. For \(N=2\ell\) one may take \(q=4\) when \(\ell=2\), and \(q=\ell\) when \(\ell\ge5\). Since \(s\le[K:\mathbb Q]|W|\), (1) has the dependence in Question 7.1. The integer \(6\) has no prime-power divisor at least four.

**Reduction of the exponent.** The coordinate map \((x,y)\mapsto(x^{N/q},y^{N/q})\) to the diagonal degree-\(q\) Fermat curve with the same coefficients has fibers of size at most \((N/q)^2\). Let \(C\) denote the smooth projective curve \(uX^q+vY^q=Z^q\), of genus \(g=(q-1)(q-2)/2\ge3\), and let \(J\) be its Jacobian. It suffices to give an estimate for \(\#C(K)\) uniform in \(u,v\).

**A fixed ground field for descent.** Let \(C_0\) be \(X^q+Y^q=Z^q\) and \(J_0=\operatorname{Jac}(C_0)\). Pass to the fixed number field \(L=K(\mu_q,J_0[p])\). The extension \(L(\sqrt[q]{u},\sqrt[q]{v})/L\) is Galois with abelian group a subgroup of \(\mu_q^2\), a \(p\)-group. It trivializes \(C\) and its Jacobian twist by scaling the two coordinates. In particular the Galois action on \(V=J[p](\overline L)\) factors through a finite \(p\)-group. This step works equally for \(q=4,p=2\), even though \(J[2]\) can vary with the coefficients.

Let \(T\) consist of the archimedean places of \(L\), its places over \(p\), and those over the finite places of \(S\). It has \(O_{K,N}(1+s)\) finite places. At any place outside \(T\) the diagonal projective equation is a smooth proper model, since \(q,u,v\) are units and the three partial derivatives cannot vanish at a projective point in the special fiber. Thus \(J\) has good reduction there, and the multiplication-by-\(p\) Kummer class of any \(L\)-rational point is unramified there. Indeed the pullback of \([p]\) along its section in the abelian scheme is finite étale over the valuation ring. Writing \(G_{L,T}\) for the Galois group of the maximal extension unramified outside \(T\), one obtains

\[
 J(L)/pJ(L)\ \lhook\joinrel\longrightarrow\ H^1(G_{L,T},V).          \tag{2}
\]

**Cohomology with a filtration.** Every representation of a finite \(p\)-group on a nonzero finite-dimensional \(\mathbb F_p\)-vector space contains an invariant line on which the group acts trivially. The orbit count on the underlying set shows that its fixed-point space has cardinality divisible by \(p\), and induction applies to the quotient by a fixed line. Hence \(V\) has a filtration of length \(2g\) with trivial one-dimensional quotients. The cohomology exact sequence gives

\[
 \dim_{\mathbb F_p}H^1(G_{L,T},V)
   \le 2g\,\dim_{\mathbb F_p}H^1(G_{L,T},\mathbb F_p).               \tag{3}
\]

The field \(L\) contains \(\mu_p\), so Kummer theory identifies the latter group with the classes in \(L^\times/L^{\times p}\) having valuations divisible by \(p\) outside \(T\). Its dimension is at most

\[
 \dim_{\mathbb F_p}\bigl(\mathcal O_{L,T}^\times/
       \mathcal O_{L,T}^{\times p}\bigr)
       +\dim_{\mathbb F_p}\mathrm{Cl}(\mathcal O_{L,T})[p]
       \ \ll_{L,p}\ 1+|T_{\mathrm{fin}}|.
\]

Here the localized class group is a quotient of the fixed class group of \(L\), so its \(p\)-rank is uniformly bounded. The unit term follows directly from the \(S\)-unit theorem. Combining (2) and (3) proves

\[
  \operatorname{rank}J(K)\le\operatorname{rank}J(L)
          \ll_{K,N}1+s.                                             \tag{4}
\]

Uniform Mordell–Lang gives \(\#C(K)\le c(g,[K:\mathbb Q])^{\,1+\operatorname{rank} J(K)}\). Finally \(|U_S/U_S^N|\le N^{r_1(K)+r_2(K)+s}\), so multiplying by the number of pairs of coefficient classes and the bounded fiber size proves (1). This proof uses the unconditional uniformity theorem with its explicit dependence on the *rank* in the exponent. The \(p\)-group descent is what supplies the dependence on \(s\). [Dimitrov, Gao and Habegger, Theorem 1.1](https://annals.math.princeton.edu/2021/194-1/p04)

## Consequence for denominators on a fixed elliptic curve

Fix an elliptic curve \(E/\mathbb Q\) in integral short Weierstrass form. For \(P\ne O\), write \(x(P)=a_P/d_P^2\) in lowest terms. For a finite set of rational primes \(W\) and any fixed prime \(\ell\ne3\), (1) gives

\[
 \#\{P\in E(\mathbb Q)\setminus\{O\}:\
       \ell\mid v_p(d_P)\text{ for every }p\notin W\}
       \le\exp(O_{E,\ell}(1+|W|)).                                  \tag{5}
\]

Bhakta's proof of Lemma 2.3 reduces this count with bounded multiplicity to exactly the families in (1) over a field depending on \(E\). Its descent starts from the splitting field of the cubic of \(E\), enlarges its fixed bad set to a principal ideal ring, and adjoins square roots of the fixed unit group. These choices are independent of \(W\). Adding the places above \(W\) costs \(O_E(1+|W|)\) finite places. His Lemma 2.2 estimates the resulting sum by \(\exp(O(\sum_{p\in W}\log p))\). Replacing that lemma by (1) proves (5). For a fixed empty exceptional set the finiteness already follows from Everest, Reynolds and Stevens. [Bhakta, proof of Lemma 2.3](https://arxiv.org/html/2606.00466v2#S2.SS2) · [Everest, Reynolds and Stevens](https://doi.org/10.1112/blms/bdm061)

For \(\ell=3\), reducing to exponent three gives a genus-one curve, while reducing to exponent two gives genus zero. The exponent-six covering itself has both quadratic and cubic twisting characters. Its torsion need not have the trivial filtration in (3) at either prime. Holding the quadratic coefficient classes fixed does give a \(3\)-group twist of a fixed Fermat sextic, so the argument applies with a constant depending on those fixed classes. The analogous observation holds for fixed cubic coefficient classes and \(p=2\). This does not establish (1) for general sixth powers.

None of (1), (4) or (5) bounds arbitrary denominators on variable twists by a fixed power of the height of a clearing multiplier. A separate specialized genus-two descent on cubic twists handles square exponents with explicit twist dependence and unrestricted inert primes. [Cubic-twist estimate](denominator-squareclasses.md)
