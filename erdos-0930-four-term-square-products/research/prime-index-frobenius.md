# Frobenius at a prime balancing index

Let \(B(n)=n(n+1)(n+2)(n+3)\) and \((3+\sqrt8)^j=U_j+V_j\sqrt8\). On the fundamental even branch \(h=1\), a second disjoint pair would give an odd integer \(r>1\) and an integer \(Y\) with
\[
                       Y^2=4T_r(V_j)+5 .
\]
Here \(T_n\) is the Chebyshev polynomial of the first kind. Fix a prime divisor \(p\) of \(r\). The known exclusions give \(p\ge37\). This note gives one finite extension depending only on \(p\) in which every candidate with this divisor must pass a Frobenius test. In particular, when \(j=q\) is prime, \(q\) itself is a test prime, even though the displayed integer is always a square in \(\mathbb Z_q\) for \(q\ge5\). [Pell reduction](evenindex.md) · [Prime-index valuation calculation](prime-balancing-indices.md) · [Descent and global nonsquareness](fourier-denominators.md)

## The finite space of possible quadratic extensions

Put \(\theta=2^{1/p}\), \(K=\mathbb Q(\theta)\), \(F=K(\zeta_p)\), and \(G=\operatorname{Gal}(F/\mathbb Q)\). Label the roots \(\theta_i=\theta\zeta_p^i\) by \(i\in\mathbb F_p\). The group \(G\) is the full affine group on these \(p\) labels. This follows from the Eisenstein polynomial \(X^p-2\), the relative primality of \(p\) and \(p-1\), and the action on its roots.

Let \(\mathcal B_p\subset K^\times/K^{\times2}\) consist of classes \(c\) satisfying the following conditions.

- \(N_{K/\mathbb Q}(c)\) is a rational square, and \(c\) is positive at the real embedding.
- \(c\) is a square at all places above 2.
- \(v_{\mathfrak l}(c)\) is even for each finite place \(\mathfrak l\nmid 2p\).

Write \(b=\dim_{\mathbb F_2}\mathcal B_p\). This is a space defined independently of \(j,r,Y\). If \(v=T_{r/p}(V_j)\), the class
\[
                       c=[1+2v\theta+\theta^2]                         \tag{1}
\]
belongs to \(\mathcal B_p\) and is nonzero for every second pair on the branch under consideration. To recall the inputs, the product of its conjugates is \(4T_p(v)+5=Y^2\). At primes away from \(2,3,p\) distinct roots in the monic descent for \(4v+2(\theta+\theta^{-1})\) have distinct reductions. Any factor of its norm at such a rational prime occurs at one prime of residue degree one, so its valuation is even. At 3 only the degree-one place with \(\theta\equiv-1\) could divide that element, and the same norm argument applies. The two elements differ by the square factor \(\theta^{p-1}\). At 2 the identity \(1+2v\theta+\theta^2=(1+\theta)^2+2(v-1)\theta\) gives a local square since \(v\) is odd. The cited global-square bound and the lower bound for \(V_j\) give the nonzero assertion. [Prime-index descent](prime-indices.md) · [Global-square exclusion](fourier-denominators.md) · [Mixed search bound](mixed-search.md)

Let \(\rho=\dim_{\mathbb F_2}\operatorname{Cl}(K)/2\operatorname{Cl}(K)\). Then \(b\le\rho\) when \(p^2\nmid 2^{p-1}-1\), and \(b\le\rho+1\) in all cases. In the first case \(p\) is totally ramified of residue degree one. In the second possible local decomposition, \(K\otimes\mathbb Q_p=\mathbb Q_p\times\mathbb Q_p(\zeta_p)\), both residue degrees are one. The square norm allows at most one independent parity at the primes over \(p\). In the kernel of this parity map each quadratic extension is unramified at every finite place and split at the real place. Ordinary class field theory gives dimension at most \(\rho\) for that kernel. In particular \(b\) is finite. The map \(\mathcal B_p\to F^\times/F^{\times2}\) is injective. The only quadratic subfield of \(F/K\) is \(K(\sqrt{p^*})\), where \(p^*=(-1)^{(p-1)/2}p\). The norm of \(p^*\) from the odd-degree field \(K\) has odd \(p\)-valuation. [Local decomposition](fourier-denominators.md) · [Milne, class field theory](https://www.jmilne.org/math/CourseNotes/CFT.pdf)

## An exact Frobenius count

Take all the conjugates of a basis of \(\mathcal B_p\) and adjoin their square roots to \(F\), obtaining \(N_p\). Write \(W=\{(x_i)\in\mathbb F_2^p:\sum_i x_i=0\}\). Then
\[
             \operatorname{Gal}(N_p/\mathbb Q)\simeq W^b\rtimes G.       \tag{2}
\]
To see this, a norm-square class defines a \(G\)-map from the permutation module modulo its constant line to \(F^\times/F^{\times2}\), by sending a coordinate to the corresponding conjugate class. The source identifies with \(W\), since \(p\) is odd. Over an algebraic closure of \(\mathbb F_2\), translation by 1 has the \(p-1\) distinct nontrivial \(p\)-th roots of unity as eigenvalues on \(W\), and the dilations permute the eigenlines transitively. Hence \(W\) is absolutely irreducible and its \(G\)-endomorphisms are the scalars in \(\mathbb F_2\). The maps attached to a basis are independent, by evaluation on the coordinate \(i=0\) and the injection from \(K\). Their combined image is isomorphic to \(W^b\). Indeed a nonzero kernel in the direct sum of these simple modules would contain a simple copy of \(W\), giving a scalar relation among the maps by projection to the summands. Kummer theory now gives degree \(2^{b(p-1)}\) over \(F\). For each basis element choose the signs of its conjugate square roots so that their product is a rational square root of its norm. Every Galois element then acts by a permutation in \(G\) and an even number of sign changes in every row. This embeds the group in (2), and the degrees give equality.

For an unramified rational prime \(\ell\), let \(g\) be its Frobenius in \(G\), up to conjugacy, and \(d=\operatorname{ord}(g)\). Over a prime of \(F\) above \(\ell\), Frobenius for (2) has coordinates
\[
            \bigl(S_gw_1,\ldots,S_gw_b\bigr),\qquad
                       S_g=1+g+\cdots+g^{d-1}.
\]
This is the \(d\)-th power of a lift \(((w_i),g)\). It gives a linear map \(L_\ell:\mathcal B_p\longrightarrow S_gW\) relative to the chosen basis and prime. Replacing that prime conjugates the sign vectors and preserves the kernel. A class lies in the kernel precisely when all primes of \(F\) above \(\ell\) split in the field obtained by adjoining square roots of all its conjugates. Indeed splitting in that normal field can be checked at any one prime of \(F\) above \(\ell\). Conditional on the conjugacy class of \(g\), Chebotarev gives the rank distribution of a uniformly random \(k\)-by-\(b\) binary matrix, with \(k=\dim S_g W\) as follows. [Chebotarev's theorem](https://math.mit.edu/classes/18.785/2018fa/LectureNotes28.pdf)

| Action of \(g\) on the \(p\) roots | \(k\) |
|---|---:|
| Identity | \(p-1\) |
| Nonidentity translation | \(0\) |
| \(i\mapsto ai+c\), \(a\ne1\) of order \(d\) | \((p-1)/d\) |

A translation sums one \(p\)-cycle, giving zero on even vectors. A nontranslation with \(a\ne1\) has one fixed point and \(k\) cycles of length \(d\). The \(k\) sums on those cycles can be prescribed arbitrarily. The fixed input coordinate can enforce even parity, and its output is either zero or the sum of the prescribed cycle sums according as \(d\) is even or odd. This proves the table. In (2) each \(w_i\) varies independently, so the image columns are uniform in the indicated space. The events used here are invariant under conjugacy, even for the identity fibre, where individual sign vectors need not be single-element conjugacy classes.

**Prime-index consequence.** Suppose the balancing index \(j=q\ge5\) is prime, \(q\ne p\). Arithmetic Frobenius in the quadratic ring at \(q\) gives \(V_q\equiv(2/q)\pmod q\). Hence \(v\equiv\epsilon=\pm1\bmod q\). Formula (1) reduces to \((1+\epsilon\theta)^2\), which is a unit at every prime above \(q\), since \(N(1+\theta)=3\) and \(N(1-\theta)=-1\). Hensel's lemma puts (1) in \(\ker L_q\). These primes are unramified in \(N_p\) by its construction. Thus **a second pair with \(p\mid r\) requires \(\ker L_q\ne0\)**. For a fixed fibre in the table, the exact relative natural density of primes ruled out by this test alone is
\[
 \begin{cases}
       \prod_{i=0}^{b-1}(1-2^{i-k}),& b\le k,\\
       0,& b>k .
 \end{cases}                                                        \tag{3}
\]
The empty product is one, including \(b=k=0\). For \(b\ge1\) the quantity in (3) is the probability the columns are independent, so this count allows the candidate class to vary with \(q\). A prime in a nonidentity translation fibre cannot detect any nonzero class by this test. For \(q\equiv-1\bmod p\), \(k=(p-1)/2\). The same test applies whenever \(\ell\ge5\), \(\ell\ne p\), and \(\ell\mid V_j^2-1\), using \(V_j\equiv\pm1\bmod\ell\).

## Arithmetic progressions that exclude any specified finite list of partner primes

Fix a finite nonempty set \(P\) of primes \(p\ge37\). There is a modulus \(L\) such that **every** \(j\equiv1\bmod L\) excludes every \(p\in P\) as a divisor of \(r\) for a second pair with \(h=1\). This has a direct construction from the preceding splitting tests, using at most
\[
                      m=\max_{p\in P}\left\lceil b_p/(p-1)\right\rceil
\]
auxiliary rational primes. The same primes serve the whole finite list. Moreover \(L\) can be chosen coprime to any prescribed integer \(M\ge1\). Thus the construction gives a subprogression inside **every** reduced progression of prime balancing indices. A finite list of original modular square tests can also be made to pass throughout a progression by requiring \(j\equiv1\) modulo their Pell periods. [Direct modular square tests](smooth-parameters.md)

Write \(F_*=\prod_{p\in P}F_p\) for the compositum. It is metabelian over \(\mathbb Q\), since each affine group is metabelian. In (2) the second commutator subgroup is exactly \(W^{b_p}\). The first commutator contains all translations, using commutators of translations and dilations, and all of \(W^{b_p}\), since translation minus the identity is invertible on \(W\). Commuting the latter two subgroups puts all of \(W^{b_p}\) in the second commutator. The quotient \(G\) is metabelian, giving equality. In particular \(N_p\cap F_*=F_p\). Over \(F_*\), the extensions \(N_pF_*\) are jointly linearly disjoint. Each Galois module is a direct sum of absolutely irreducible modules of dimension \(p-1\) for \(\operatorname{Gal}(F_*/\mathbb Q)\), via its surjection onto \(G\). For distinct \(p\) the simple dimensions differ. A nontrivial intersection of one field with the compositum of the preceding ones would give a common nonzero quotient of such modules, which is impossible. This also proves independence over any larger finite metabelian Galois field containing \(F_*\), by the same intersection and induction argument.

For primes splitting completely in \(F_*\), every column of \(L_\ell\) lies in \(W\) and can be prescribed by choosing a representative of Frobenius. For each \(p\) choose \(m\) matrices with \(p-1\) rows and \(b_p\) columns whose stacked matrix has rank \(b_p\). Independence across \(p\) and Chebotarev supply \(m\) distinct primes \(\ell_s\) with these data, up to conjugation. Conjugation changes a matrix by an invertible operation on the rows and preserves its kernel. Let \(L\) be the lcm of the orders of \(\beta=3+\sqrt8\) modulo the \(\ell_s\) in the quadratic rings. For \(j\equiv1\bmod L\), every \(\ell_s\) divides \(V_j-1\), so (1) must be in every kernel for its \(p\). The full stacked rank forces the class to be zero, a contradiction. If \(m=0\), take \(L=1\).

Here are the field compatibility details for \(\gcd(L,M)=1\). Let \(D_0=\mathbb Q(\sqrt2,\zeta_{\prod_{p\in P}p})\) and adjoin to \(D_0\) a \(p\)-th root of 2 and a \(p\)-th root of \(\beta\) for each \(p\in P\), giving \(D\). This field is normal since the conjugates of \(\beta\) are \(\beta^{\pm1}\). Its group over \(D_0\) is a subgroup of \(\prod_{p\in P}(\mathbb Z/p)^2\). For each \(p\), an automorphism of \(D_0\) fixing \(\sqrt2\) and acting nontrivially on \(\zeta_p\) acts by the same nonidentity scalar on both \(p\)-coordinates. All the kernel therefore belongs to the commutator of \(\operatorname{Gal}(D/\mathbb Q)\). In particular \(D\) is metabelian and its maximal abelian subfield is \(D_0\).

Require \(\ell\equiv7\bmod8\), \(\ell\equiv1+p\bmod p^2\) for each \(p\in P\), and \(\ell\equiv-1\bmod s\) for each odd prime \(s\mid M\) outside \(P\). These residue classes define an automorphism of the indicated cyclotomic field \(C\) fixing \(D_0\). Since \(D\cap C=D_0\), it extends to \(DC\) while fixing \(D\). The compositum \(DC\) is metabelian. The prescribed sign matrices over \(F_*\) remain available together with this automorphism by the preceding independence, or equivalently by the fibre-product description of Galois groups of composita. Such an \(\ell\) splits in \(\mathbb Q(\sqrt2)\). In \(\mathbb F_\ell^\times\), \(\beta=(1+\sqrt2)^2\) is a square and is also a \(p\)-th power for every \(p\in P\). As \(v_2(\ell-1)=v_p(\ell-1)=1\) for these \(p\), its order avoids \(2\prod_{p\in P}p\). The other odd primes dividing \(M\) do not divide \(\ell-1\). This gives the claimed coprimality.

The number \(m\) is \(O(\log\max P)\) unconditionally. Minkowski gives an ideal of norm at most \(\sqrt{|\operatorname{disc}K|}\) in every class. The number of ideals up to this bound is at most \(|\operatorname{disc}K|\zeta_K(2)\), with \(\zeta_K(2)\le\zeta(2)^p\) and \(|\operatorname{disc}K|\le 2^{p-1}p^p\). Thus \(b_p\le p\log_2(2p\zeta(2))\). For example, at most eight auxiliary primes suffice for \(P=\{37\}\) even without a class-number computation. This bound counts the primes in the construction. It supplies no numerical bound of comparable size for their values. [Minkowski and the discriminant bound](https://www.jmilne.org/math/CourseNotes/ANT.pdf)

## What can a prime divisor of the balancing number test?

For \(\ell\mid V_j\), the marked equation requires \((5/\ell)=1\) whenever \(\ell\nmid 10\). There is information beyond this rational quadratic character. For each \(p\in P\) put \(a_p=5(1+\theta^2)\). Its norm is \(5^{p+1}\), a square, because \(\prod_i(1+\theta_i^2)=5\). Its class in \(F\) is independent of \(\mathcal B_p\). Indeed \(F/\mathbb Q\) is unramified at 5. At every prime of \(F\) above 5 exactly one \(1+\theta_i^2\) has valuation one, by their norm product and injectivity of the distinct root reductions there. As the prime varies every index is singled out. Thus \(a_p\) has odd valuation at some primes over 5, whereas every class in \(\mathcal B_p\) has even valuation there.

Adjoin this one extra class to the construction (2), increasing \(b_p\) by one. If \(\ell\nmid 30p\) splits in \(\mathbb Q(\sqrt5)\) and divides \(V_j\), then \(v\equiv0\bmod\ell\) by oddness of \(r/p\). At every prime above \(\ell\) the quotient \((1+2v\theta+\theta^2)/a_p\) is a local square because it reduces to \(1/5\), a nonzero square. Thus a necessary condition is
\[
                           L_\ell(a_p)\in L_\ell(\mathcal B_p).       \tag{4}
\]
There are primes \(\ell\) violating (4) for **every** \(p\) in any given finite \(P\) simultaneously, while splitting in \(\mathbb Q(\sqrt5)\). Choose primes splitting completely in \(F_*(\sqrt5)\), a metabelian field, and choose all \(b_p\) original Frobenius columns zero and the extra column nonzero in each summand. The Galois and Chebotarev arguments above give positive natural density for that prescription with the columns allowed to vary by conjugacy. In fact the relative density of this sufficient prescription among primes splitting completely in \(F_*(\sqrt5)\) is
\[
                    \prod_{p\in P}2^{-b_p(p-1)}(1-2^{-(p-1)}).
\]
The resulting explicit *condition* is stronger than splitting in \(\mathbb Q(\sqrt5)\). Establishing that such a prime actually divides \(V_q\) for each sufficiently large prime \(q\) is a further arithmetic problem.

## Counterchecks and scope

The density computation depends on the actual dimension \(b_p\). Counting the Frobenius of a single selected quadratic extension would overstate the exclusion when several classes are possible. The translation fibre and the case \(b_p>k\) both give a zero exclusion rate in (3) for \(b_p>0\). The index \(q=p\) is ramified in \(F\) and is outside the moving-prime test. For an odd \(r>1\) with unspecified prime divisors, excluding a prescribed finite list still leaves all other divisors to consider. The proofs concern the fundamental even branch only. These points prevent a deduction of unconditional uniqueness from the counting formulas.

An independent enumeration applied each affine permutation to every even sign vector for \(p=3,5,7,11\). It checked 115,672 signed lifts, including the two different fibres at slope one, and recovered the predicted size and uniform multiplicity of each image. A separate enumeration of all 74,963 binary matrices with at most four rows and at most four columns recovered (3), including zero-dimensional spaces. These finite checks test the group calculations. The arithmetic application also uses the descent and the global-square bound cited above. [Finite verification](prime-index-checks.py)

Schoof proves the \(p-1\)-fold multiplicity of the prime-to-\(p\) part of the class-group norm kernel in the same family of pure normal closures. Duan, Ma, O’Connor and Wang study densities for Frobenius lifts in Hilbert class fields in general. Here the explicit matrix test applies at the balancing prime itself, and one set of auxiliary primes tests any specified finite list of partner exponents. The literature comparison establishes these related precedents and leaves priority open. [Schoof](https://doi.org/10.1016/j.jnt.2020.04.004) · [Principal Chebotarev density theorem](https://doi.org/10.1007/s11139-025-01251-y) · [Bauer and Bennett on products of blocks](https://www.math.ubc.ca/~bennett/Erdos-Graham.pdf)
