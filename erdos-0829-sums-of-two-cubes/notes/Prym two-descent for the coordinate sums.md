# Prym two-descent for the coordinate sums

## What does each occupied sum force in a class group?

### Takeaway

Fix \(j\ge1\). There is a number field \(F_j\), independent of the input, with the following property. If \(n>2\) is square-free and has \(M_n\) unordered positive representations as \(a^3+b^3\), then

\[
  6M_n\ \le\ \rho_{2^j}\ker\!\left(
    {\rm Cl}(\mathcal O_{F_jL_n}[1/(6n)])
       \xrightarrow{\rm N}
    {\rm Cl}(\mathcal O_{F_j(\sqrt[3]{4n})}[1/(6n)])\right).
  \tag{1}
\]

Here \(\rho_{2^j}\) counts the cyclic invariant factors of order divisible by \(2^j\). Each occupied sum already forces six such factors in the relative group of its own **cyclic cubic extension** \(F_jL_s/F_j(\sqrt[3]{4n})\), of bounded absolute degree. The constants in (1) are exact. The simpler effective bound over the original field at \(j=1\) uses the ray modulus \(24\).

### Cited Findings

- Let \(K=\mathbf Q(\zeta_9,\sqrt3)=\mathbf Q(\zeta_{36})\), \(C:y^2=x^9-1\), \(f(x,y)=(x^3,y)\) onto \(E:y^2=t^3-1\), and \(A=\ker(f_*:{\rm Jac}(C)\to E)^0\). Put \(\alpha(Z)=(3-f^*f_*)[Z-O]\) and \(\tau(x,y)=(\zeta_9 x,y)\). The Prym \(A\) has dimension three, \(\Phi_9(\tau)=0\) on \(A\), and \(\alpha\) commutes with \(\tau\). Each positive pair \(a\ge b\) yields \(s=a+b\), \(x_s=(4n/s^3)^{1/9}>0\), \(Z_s=(x_s,\sqrt3(a-b)/s)\) and \(V_s=\alpha(Z_s)\). We use \(L_s=K(x_s)\) and \(L_n=K((4n)^{1/9},p^{1/3}:p\mid n)\), so \(L_n/K\) is abelian of exponent dividing nine. [Coordinate-sum construction and identities](Cube%20classes%20of%20the%20coordinate%20sums.md)
- For an odd-degree hyperelliptic model, the functions \(x-\zeta_9^k\) calculate the Jacobian's mod-two Kummer map when the branch points are rational. All of \({\rm Jac}(C)[2]\), and thus \(A[2]\), is rational over \(K\). Over \(\mathbf F_2\), the polynomial \(\Phi_9=X^6+X^3+1\) is irreducible since \(2\) has multiplicative order six modulo nine. Thus \(A[2]\) is the one-dimensional \(\mathbf F_{64}\)-space on which \(\tau\) acts by a primitive ninth root. [Schaefer, *2-Descent on the Jacobians of Hyperelliptic Curves*](https://doi.org/10.1006/jnth.1995.1044)
- The multiplication-by-\(2^j\) map of an abelian scheme at a prime of residue characteristic different from two is finite étale. Its restriction to the kernel of reduction is bijective. Artin reciprocity identifies the characters of \({\rm Cl}(\mathcal O_B[1/S])\) with the everywhere-unramified characters of \(B\) splitting completely at primes in \(S\), for totally imaginary \(B\). [Skorobogatov, *Abelian varieties over local and global fields*](https://wwwf.imperial.ac.uk/~anskor/abel%20var%20notes.pdf) · [Milne, *Class Field Theory*, Chapters I and V](https://www.jmilne.org/math/CourseNotes/CFT.pdf)

### Inferences

**The mod-two modules.** Write \(G={\rm Gal}(L_n/K)\), \(\chi_s(g)=g(x_s)/x_s\), identifying ninth roots with powers of \(\tau\). Then \(gV_s=\chi_s(g)V_s\). For a half \(Q\) of \(V_s\), the Kummer homomorphism \(c_s(h)=hQ-Q\) on the absolute Galois group of \(L_n\) is independent of the half. Conjugation by a lift of \(g\in G\) multiplies its values by \(\chi_s(g)^{-1}\). In fact \(g^{-1}Q\) and \(\chi_s(g)^{-1}Q\) differ by rational two-torsion. Nondivisibility by two over \(L_s\) persists over \(L_n\) by the trace, as the degree is odd.

If \(\chi_s\) has order nine and \(c_s\ne0\), its image is all of \(A[2]\) by irreducibility. Its six scalar components span a simple six-dimensional \(G\)-submodule of quadratic characters of \(L_n\). Two such submodules can be isomorphic only when their Kummer characters are related by a power of the Frobenius \(x\mapsto x^2\) on \(\mathbf F_{64}\). Submodules with different isomorphism types sum directly.

**Distinctness for square-free inputs.** For \(n>2\) square-free, \(4n\) is a rational noncube and every \(\chi_s^3\) is the same nontrivial cubic character of \(\sqrt[3]{4n}\). A positive rational noncube has no cube root in the abelian field \(K\), because its positive real cube root generates a nonnormal extension. Thus \(\chi_s\) has order nine. If \(\chi_t\) belongs to the Frobenius orbit of \(\chi_s\), equality of their cubes forces \(\chi_t=\chi_s^{1+3k}\) with \(k=0,1,2\). Taking the Kummer class of \(x_t/x_s=(s/t)^{1/3}\) gives \(s/t=(4n)^k\) modulo rational cubes. For \(k=0\) the square-free divisors \(s,t\) agree. For \(n\) odd, the valuation at two rules out \(k=1,2\). For even square-free \(n\), both sums have \(v_2=1\), because both summands are odd and \(a^2-ab+b^2\) is odd. If \(k=1\) or \(2\), all odd primes of \(n\) must divide the same one of \(s,t\) and none divide the other. This would give \(\{s,t\}=\{2,n\}\), whereas \(s^3,t^3\le4n<n^3\). Finally \(s\) and \(n\) determine \((a-b)^2=(4n-s^3)/(3s)\), hence the unordered pair. The dyadic proof below makes every \(c_s\) nonzero. We obtain \(6M_n\) independent quadratic characters before changing the base field.

**Splitting at the input primes.** At \(p\ge5\) dividing a primitive input \(n\), write \(e=v_p(n)\). Since \(\gcd(a+b,a^2-ab+b^2)\mid3\), \(v_p(x_s)\) is \(e/9\) or \(-2e/9\). The point \(Z_s\) specializes to \(x=0\) in the first case and to \(O\) in the second. Both centers map to zero under \(\alpha\), since they are fixed by \(\sigma=\tau^3\) and \(3-f^*f_*=2-\sigma-\sigma^2\). The curve has good reduction outside \(2,3\), as do its Jacobian and the abelian subvariety \(A\). Thus \(V_s\) has a local \(2^j\)-division point at each place over \(p\). At the other good places every division character is unramified as soon as \(A[2^j]\) is rational over the ground field. In particular the original \(6M_n\) quadratic characters factor through the ray class group of \(L_n\) modulo \(24\mathcal O_{L_n}\), divided by the classes of primes above \(p\mid n,\ p\ge5\). Indeed \(1+8\mathcal O\) at the dyadic places and \(1+3\mathcal O\) at the triadic places consist of local squares by Hensel's lemma.

**A fixed base field removing the bad places.** Set \(F_0=K(A[2^j])\) here; this intermediate field depends on \(j\). Its Galois group over \(K\) is a two-group, since it acts trivially on \(A[2]\). For every completion \(k\) of \(F_0\) over \(2,3\), let \(D/k\) be the maximal abelian extension of exponent dividing nine, and \(U/D\) the maximal abelian extension of exponent dividing \(2^j\). Both are finite by local reciprocity and finiteness of the local multiplicative group modulo powers. Every completion of \(F_0L_n\) there embeds in \(D\). Its local \(2^j\)-division extension for \(V_s\) is abelian of exponent dividing \(2^j\), as \(A[2^j]\) is rational. Its composite with \(D\) is therefore contained in \(U\).

Choose a single Galois extension \(H/K\) with group \(S_m,\ m\ge5\), whose completions over \(2,3\) contain the local normal closures of all these \(U\) over the respective completions of \(K\). For completeness, choose \(m\) larger than their degrees. At each bad place prescribe the product of a primitive polynomial of the desired normal local extension with distinct linear factors up to degree \(m\). Sufficient coefficientwise proximity preserves its splitting field by Krasner's lemma. At three auxiliary primes of large residue size prescribe separable residue factorizations of cycle types \((m),(m-1,1),(2,1,\ldots,1)\). Weak approximation realizes them with one monic global polynomial. Its Galois group is transitive, is doubly transitive by its \((m-1)\)-cycle, and contains a transposition. This gives \(S_m\). [Local-to-global approximation by Krasner's lemma](https://wwwf.imperial.ac.uk/~anskor/abel%20var%20notes.pdf)

Put \(F_j=F_0H\). Its Galois group over \(K\) has no quotient of order three. Indeed \({\rm Gal}(F_j/F_0)\) is \(S_m\) or \(A_m\), as \(H\cap F_0\) is a two-group quotient of \(S_m\). Neither group has an abelian quotient of order three, and \({\rm Gal}(F_0/K)\) is a two-group. Hence \(F_j\cap L_n=K\) for every \(n\), and the Galois group of their composite is the direct product. Any quadratic character of \(L_n\) killed by restriction to \(F_jL_n\) factors through \({\rm Gal}(F_jL_n/L_n)\) and is \(G\)-invariant by this product structure. The span of the occupied mod-two modules has no invariant vector. All its dimensions survive restriction. The identical argument works over each \(L_s\).

**Higher powers and the relative norm.** Over \(F_jL_n\) the \(2^j\)-Kummer homomorphism of \(V_s\) takes values in the rational group \(A[2^j]\cong(\mathbf Z/2^j)^6\). Its reduction under \([2^{j-1}]\) is the mod-two Kummer homomorphism. The scalar characters at level \(2^j\) are unramified and completely split at every place over \(6n\) by the construction just proved. For a finite abelian group \(B\), the image of \({\rm Hom}(B,\mathbf Z/2^j)\to{\rm Hom}(B,\mathbf F_2)\) has dimension \(\rho_{2^j}(B)\), by cyclic decomposition. This proves the lower bound for the localized class group.

Let \(B\) now be its two-primary part and \(J={\rm Gal}(F_jL_n/F_j(\sqrt[3]{4n}))\). The character \(\chi_s\) attains a cube root of unity of exact order three on \(J\): cube an element where it has order nine. Its action on \(A[2^j]\) has no nonzero fixed vector, since \(\tau^3-1\) is invertible modulo two. Kummer equivariance at level \(2^j\) holds as above, with all torsion rational over \(F_j\). Thus the division homomorphism is zero on \(B^J\). The endomorphism \(|J|^{-1}\sum_{g\in J}g\) splits \(B\) into \(B^J\) and the kernel of the norm, since the extension degree is odd and composing ideal norm with extension gives \(\sum g\). Extension in the other direction after norming an extended ideal gives multiplication by \(|J|\); in particular it is injective on two-primary base classes. This proves (1), also with \(L_s\) in place of \(L_n\) for a single summand.

### Gaps

The class ranks in (1) have no established uniform logarithmic-power bound in \(n\) in this argument. Already \([L_n:K]\ge3^{\omega(n)}\), since the rational primes dividing \(n\) are independent modulo cubes in \(K\). The root discriminant alone supplies no such estimate. For example, it is bounded by \(C_j\,{\rm rad}(n)^{8/9}\) in \(F_jL_n\): outside the fixed bad primes the new ramification is tame, inertia is cyclic of order dividing nine, and the relative different exponent is \(e-1\). At primes of the fixed base discriminant and at \(2,3\) the possible completions of \(L_n\) embed in fixed local abelian extensions of exponent nine. The bounded-degree tests in \(F_jL_s\) give a separate restriction for each candidate divisor. Counting all divisors that pass this test remains a pointwise problem.

## Why does every square-free input survive the first descent?

### Takeaway

For every positive representation with \(v_2(n)\le1\), the Prym image \(V_s\) has no half in \(A(L_s)\). The proof uses the prime two alone and works for larger exponents at every odd prime. At \(n=1729\) both occupied labels also have a certificate at the same good prime \(1117\).

### Cited Findings

- Evaluating \(x-\zeta_9^k\) on \(V_s=(2-\sigma-\sigma^2)[Z_s-O]\) gives the square class of
  \[
      h_k(x_s)=(\zeta_9^3x_s-\zeta_9^k)(\zeta_9^6x_s-\zeta_9^k)
              =x_s^2+\zeta_9^k x_s+\zeta_9^{2k}.
  \]
  The coefficient of \(Z_s\) is even, inversion preserves square classes, and the contributions at infinity cancel. For square-free \(n>2\) we have \(a\ne b\), so none of the functions has a zero at these evaluation points. More generally the only equal primitive pair is \((1,1)\). It also has \(h_1\) nonzero, and the binary divisor evaluation uses a function regular and nonzero at the support involved. One nonsquare coordinate proves \(V_s\notin2A(L_s)\), since a half in \(A\) would be a half in the Jacobian. [Schaefer's odd-degree descent map](https://doi.org/10.1006/jnth.1995.1044)
- An exact PARI/GP check verifies every local square-class calculation below and both good-prime specializations. [Reproducible certificate](../code/check_829_prym_two_descent.gp)

### Inferences

**Odd input.** Let \(\theta^9=2\), \(T=\mathbf Q_2(\theta)\), and normalize \(v_T(\theta)=1\). For odd \(n\) the sum \(s\) is odd. Every rational dyadic odd unit has a unique ninth root in \(\mathbf Q_2\), so at a suitable place \(x_s=\theta^2u\) with \(u\in\mathbf Z_2^\times\). The completion of \(L_s\) is \(T\,\mathbf Q_2(\zeta_9,i)\), as \((\theta^2)^5/2=\theta\). The factor \(\mathbf Q_2(\zeta_9)\) is unramified of degree six and \(T\) is totally ramified of odd degree. Its composite with \(T(i)\) over \(T\) has Galois group \(C_6\times C_2\), since \(T(i)/T\) is ramified quadratic. Consequently the only square classes of \(T\) killed by this extension are those of \(1,-1,5,-5\), with \(\sqrt5\) generating the unramified quadratic extension.

The square class of \(h_0(\theta^2u)\) depends only on \(u\pmod4\). Changing \(u\) by an element of \(4\mathbf Z_2\) alters the ratio of the two units by an element of valuation at least \(20>2v_T(2)=18\), which gives a square by Hensel's lemma. It suffices to test \(h_\pm=1\pm\theta^2+\theta^4\). Starting with \(b=1\), compute \(e=v_T(b^2-\epsilon h_\pm)\) for \(\epsilon=\pm1\). When \(e<18\) is even use \(b+\theta^{e/2}\) as the next approximation. The successive valuations, using only \(\theta^9=2\), are

| \(u\) | \(\epsilon\) | Valuations |
|---:|---:|---|
| \(-1\) | \(-1\) | \(2,4,9\) |
| \(-1\) | \(1\) | \(2,4,10,12,14,16,17\) |
| \(1\) | \(-1\) | \(2,4,9\) |
| \(1\) | \(1\) | \(2,4,10,11\) |

An odd terminal value \(e<18\) rules out any square: if \(b^2-z^2\) has valuation below \(18\), then \(v_T(b-z)<9\) and \(v_T(b+z)=v_T(b-z)\), giving an even value. Multiplication of the target by \(5\) has no effect at these precisions. All four possibilities are excluded. Thus \(h_0(x_s)\) remains nonsquare in the completion of \(L_s\).

**Input with \(v_2(n)=1\).** Both summands are odd and \(v_2(s)=1\). Now \(x_s^9\) is an odd rational dyadic unit. Choose the place with \(x_s=u\in\mathbf Z_2^\times\). Its completion is \(U(i)\) with \(U=\mathbf Q_2(\zeta_9)\). Write \(z=\zeta_9\) and \(b_0=1+z^5+z\). The residue of \(b_0\) in \(\mathbf F_{64}\) is the unique square root of the reduction of either \(h_1(u)\) or \(-h_1(u)\). Both differences \(\pm h_1(u)-b_0^2\) have valuation exactly one in \(U\). Indeed \(u\equiv1,-1\pmod4\); dividing the differences by \(2\) and reducing yields the four nonzero polynomials

\[
  1+z+z^3+z^5,\quad z^2+z^3+z^5,\quad
  1+z^3+z^5,\quad z+z^2+z^3+z^5 .
\]

Here \(z^6=z^3+1\) in the residue field. Any other lift of the prescribed square-root residue has the same square modulo \(4\). Thus neither \(h_1(u)\) nor its negative is a square in \(U\), so \(h_1(u)\) stays nonsquare in \(U(i)\).

**Good-prime check.** The pairs \((12,1),(10,9)\) have \(n=1729\) and \(s=13,19\). At the prime \(1117\equiv1\bmod36\), the respective roots \(x_s=453,83\) give \(x_s^9=598,165\equiv4n/s^3\). The residues of \(h_0\) are \(135,271\), both quadratic nonresidues. The ninth-root polynomials have simple roots there. [Exact input, valuations, genus and Legendre-symbol checks](../code/check_829_prym_two_descent.gp)

### Gaps

For primitive inputs with \(v_2(n)>1\), \(x_s\) can approach infinity arbitrarily closely at two. The fixed high-genus quotient below gives a uniform finite exceptional set across all such inputs.

## How many occupied cube classes can occur at a general primitive input?

### Takeaway

Let \(D_n\) count the distinct classes in \(\mathbf Q^\times/\mathbf Q^{\times3}\) of \(a+b\) among the primitive positive representations at \(n\). Let \(r_j(n)\) denote the right-hand side of (1), with base \(F_j(\sqrt[3]{4n})\) also when this equals \(F_j\). There is an absolute constant \(c\), independent of \(j,n\), such that

\[
   2D_n\le r_j(n)+c\quad(4n\notin\mathbf Q^{\times3}),\qquad
   D_n\le r_j(n)+c\quad(4n\in\mathbf Q^{\times3}).
\]

When \(v_2(n)\le1\) one can take \(c=0\) in the first case and \(c=1\) in the second. For square-free \(n>2\), (1) improves the first coefficient from two to six and counts the pairs themselves.

### Cited Findings

- Faltings proved that a smooth projective geometrically connected curve of genus at least two over a fixed number field has finitely many rational points. [Faltings, *Endlichkeitssätze für abelsche Varietäten über Zahlkörpern*](https://doi.org/10.1007/BF01388432)
- The map \(\alpha_*:{\rm Jac}(C)\to A\) restricts to \([3]\) on \(A\) because \(f_*|_A=0\). The quotient of \(C\) by the order-nine action is the \(y\)-line. [Explicit Prym and quotient maps](Cube%20classes%20of%20the%20coordinate%20sums.md)

### Inferences

**A genus-21 quotient.** Form the étale pullback \(C_2=C\times_{\alpha,A,[2]}A\). Over \(\mathbf C\), the Abel–Jacobi map identifies \(H_1(C,\mathbf Z)\) with \(H_1({\rm Jac}(C),\mathbf Z)\); the map from the latter lattice to \(H_1(A,\mathbf Z/2)\) is surjective since its composite with inclusion of \(A\) is multiplication by three. The cover is therefore connected and has degree \(64\) and genus \(193\). The diagonal action of every nonidentity \(\tau^k\) fixes precisely three points of \(C_2\). The base fixed points are \(O,(0,i),(0,-i)\), and the difference \(\tau^k-1\) is bijective on \(A[2]\), so exactly one lift of each is fixed. Riemann–Hurwitz now gives \(g(C_2/\langle\tau\rangle)=21\), since \(384=9(2g-2)+8\cdot3\).

If \(V_s\) is twice an \(L_s\)-point, its \(64\) halves form a torsor under \(A[2]\). Under the twisted action \(Q\mapsto\chi_s(g)^{-1}gQ\) the odd group \({\rm Gal}(L_s/K)\) preserves this torsor. It has an invariant half: add the elements in the orbit of any half in the affine \(\mathbf F_2\)-space, which is well defined because the orbit size is odd. For this half the image of \((Z_s,Q)\) on the quotient is \(K\)-rational. Its \(y\)-coordinate gives \(\sqrt3(a-b)/(a+b)\), which determines the primitive positive pair. Faltings thus leaves only finitely many primitive pairs over all inputs for which the first division character vanishes.

For a fixed \(n\), two \(\chi_s\)'s agree exactly when \(s/t\) is a rational cube. If \(4n\) is a noncube, every \(\chi_s\) has order nine and each Frobenius orbit contains at most three possible labels with the prescribed cube. Choose one nonexceptional label per occupied orbit. Each supplies six independent dimensions as in (1). If \(4n\) is a cube, all nontrivial characters have order three and the Frobenius orbits have size two. A nonzero Kummer image is then a nonzero \(\mathbf F_4\)-space, contributing at least two independent dimensions per orbit. Distinct orbits contribute disjoint simple modules. The at most one trivial label and the fixed exceptional slopes account for \(c\). In this case use \(J={\rm Gal}(F_jL_n/F_j)\) in the relative norm argument. The fixed extensions \(F_j\) work for every input in both alternatives. [Division and higher-level argument](#what-does-each-occupied-sum-force-in-a-class-group)

### Gaps

For nonsquare-free inputs, several pairs can have the same occupied character. A further bound on the multiplicities within one class and a numerical pointwise estimate for the occupied relative class ranks are both needed for Erdős 829. The Faltings argument does not determine the finite exceptional list at \(v_2(n)>1\).
