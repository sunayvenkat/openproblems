# Denominator intersections and the cubic characters of coordinate sums

## Which part of a primitive denominator does the genus-four cover remember?

### Takeaway

At every \(p\nmid6d\), the cube class of the rational coordinate sum records \(v_p(q)\bmod3\), including when \(p\) divides the quadratic factor of the sum of cubes. For a cube-free multiplier coprime to \(6d\), every occupied denominator therefore gives a different character on one common Galois group. No separation or rank hypothesis is needed for this assertion.

### Cited Findings

- The fixed curve \(C:y^2=x^9-1\), its degree-three map \(f(x,y)=(x^3,y)\), and the three-dimensional abelian variety \(A=\ker(f_*)^0\) give a character attached to a coordinate sum. For a primitive pair the ratio of its coordinates determines the pair. [Cube classes of the coordinate sums](../../notes/Cube%20classes%20of%20the%20coordinate%20sums.md)
- The points of the positive Fermat arc give representatives with \(a,b>0\) and \(\gcd(a,b)=1\). The exact factorization into \(a+b\) and \(a^2-ab+b^2\) also identifies which denominator primes reduce an elliptic point to the identity or to the other two points in the degree-three isogeny kernel. [Residual diffuse core refinements, §3](../../notes/Residual%20diffuse%20core%20refinements%20and%20obstruction%20analysis%20for%20Estimate%20B.md)

### Inferences

Fix a positive cube-free integer \(d\), a multiplier \(m\ge1\), and one primitive unordered pair \(a_i,b_i\) for each of \(M\) distinct occupied divisors \(q_i\mid m\). Thus \(a_i^3+b_i^3=dq_i^3\). Put \(s_i=a_i+b_i\), \(t_i=s_i/q_i\), and let \(S\) be the primes dividing \(6d\). Define the vector

\[
 w_i=(v_p(q_i)\bmod3)_{p\notin S}\in
 \bigoplus_{p\notin S}\mathbf F_3.
 \tag{1}
\]

For every \(p\notin S\),

\[
 v_p(t_i)\equiv-v_p(q_i)\pmod3.
 \tag{2}
\]

Indeed the gcd of \(s_i\) and \(a_i^2-a_i b_i+b_i^2\) divides \(3\), since the second factor is \(3b_i^2\bmod s_i\). The valuation of the product is \(3v_p(q_i)\), so \(v_p(s_i)\) is either zero or \(3v_p(q_i)\). In particular (2) holds for either local choice of factor. Positivity gives \(d<t_i^3\le4d\) and

\[
 3\left(\frac{a_i-b_i}{a_i+b_i}\right)^2=\frac{4d}{t_i^3}-1 .
\]

These identities place the actual rational points on the genus-four cover.

Write \(K=\mathbf Q(\zeta_{36})\) and

\[
 B=K\big((4d)^{1/9},p^{1/3}:p\in S\big),\qquad
 L=B(t_1^{1/3},\ldots,t_M^{1/3}),\qquad
 \rho=\dim_{\mathbf F_3}\langle w_1,\ldots,w_M\rangle .
\]

Then \([L:B]=3^\rho\). In fact \(B/\mathbf Q\) is unramified at the primes outside \(S\). A product of the positive rationals \(t_i\) with integral exponents can be a cube in \(B\) only if its valuations outside \(S\) vanish modulo three. Conversely, every positive rational with this property is a rational cube times a product of powers of primes in \(S\), each of which has a cube root in \(B\). This identifies the space of Kummer relations exactly. With \(x_i=(4d)^{1/9}/t_i^{1/3}\), the character \(\chi_i(g)=g(x_i)/x_i\) on \(G=\operatorname{Gal}(L/K)\) restricts on \(\operatorname{Gal}(L/B)\) to the inverse cubic Kummer character of \(t_i\). By (2) the labels of these inverse characters are the \(w_i\).

Assume \(4d\) is a rational noncube. The abelian field \(K/\mathbf Q\) cannot contain the real cube root of this positive rational, since the cubic field it generates is nonnormal. Thus all \(\chi_i\) have order nine and have the same nontrivial cube, associated to \((4d)^{1/3}\). If \(\chi_j=\chi_i^{2^a}\), equality of cubes gives \(2^a\equiv1\bmod3\). Hence \(w_j=w_i\) on restriction to \(\operatorname{Gal}(L/B)\). This proves that different outside vectors give different Frobenius orbits of ninth-order characters. The only cube-free \(d\) with \(4d\) a rational cube is \(2\). Formulae (1) and (2) apply there as well.

The number of divisors \(q\mid m\) with any fixed vector \(w(q)\) is at most

\[
 F(d,m)=
 \prod_{\substack{p^e\parallel m\\p\notin S}}
 \left(1+\left\lfloor \frac e3\right\rfloor\right)
 \prod_{\substack{p^e\parallel m\\p\in S}}(e+1).
 \tag{3}
\]

This is the exact largest fiber among *all* divisors, attained at \(w=0\). Outside \(S\) the exponent is prescribed modulo three and inside \(S\) all exponents are free. In particular \(F(d,m)=1\) for every cube-free \(m\) coprime to \(6d\), even if some prime squares divide \(m\).

For a sharper estimate at an individual collision put \(C(q)=\prod_p p^{3\lfloor v_p(q)/3\rfloor}\), the largest cube divisor. If \(w(q_i)=w(q_j)\), then

\[
 \frac{q_i}{C(q_i)}
 \mid \gcd(q_i,q_j)\operatorname{rad}(6d)^2 .
 \tag{4}
\]

At an outside prime the common residue in \(\{0,1,2\}\) is at most the smaller valuation. At every inside prime there are at most two remaining powers. Thus in a separated pair with \(q_i\ge q_j\) and \(\log\gcd(q_i,q_j)\le\eta\log q_i\), any orbit collision costs at least \((1-\eta)\log q_i-2\log\operatorname{rad}(6d)\) in \(\log C(q_i)\).

For example \((a,b,q)=(3,5,2),(1,8,3)\) both occur at \(d=19\). Their outside vectors vanish, and their normalized sums are \(4\) and \(3\). This shows why (3) retains a factor from primes in \(6d\). As a check on (2) and (4), enumerating \(1\le a\le b\le480\) gave 70,120 primitive pairs on 69,850 twists. Among 186 pairs of different denominators on the same twist, 135 had equal outside vectors and all satisfied (4).

### Gaps

Each \(w_i\) specifies the exponents outside \(S\) modulo three. Neither (2) nor the positivity interval characterizes the vectors which are occupied. The ambient number of admissible vectors can grow exponentially in the number of primes in \(m\).

## How many short relations can occur among actual denominator characters?

### Takeaway

If their pairwise gcds are small, every short list of occupied denominators with enough primes of valuation nonzero modulo three gives independent cubic characters. The resulting sphere-packing bound proves a fixed logarithmic-power estimate in a range allowing growing character rank.

### Cited Findings

- Existing small-gcd results prove a multiplicative Sidon property for the denominators and for each of their two local factors on a dyadic shell. The relation tested below permits arbitrary exponents modulo three and uses the characters of the genus-four cover. [Residual diffuse core refinements, §2](../../notes/Residual%20diffuse%20core%20refinements%20and%20obstruction%20analysis%20for%20Estimate%20B.md)

### Inferences

Define

\[
 J(q)=\sum_{\substack{p\notin S\\3\nmid v_p(q)}}\log p .
\]

For every relation \(\sum_{i\in I}u_i w_i=0\) with all \(u_i\in\mathbf F_3^\times\), and for every \(i\in I\),

\[
 J(q_i)\le\sum_{j\in I\setminus\{i\}}\log\gcd(q_i,q_j).
 \tag{5}
\]

Every prime on the left has a nonzero coordinate at \(i\). At least one other nonzero coordinate at that prime is needed for a relation. That prime therefore contributes to at least one gcd on the right. This also proves a version with the gcds replaced by the radicals of the common supports of \(w_i,w_j\).

Suppose \(q_i>1\), \(J(q_i)\ge\beta\log q_i\), and \(\log\gcd(q_i,q_j)\le\eta\max(\log q_i,\log q_j)\) for all distinct \(i,j\), with \(\beta,\eta>0\). If \((k-1)\eta<\beta\), then every subset of at most \(k\) vectors is independent. Otherwise use the largest \(q_i\) in a relation in (5). The shell can have arbitrary width. Two explicit lower bounds for \(J\) are

\[
 \begin{split}
 J(q)&\ge \log q-
        \sum_{p^e\parallel q,\ e\ge2}e\log p-
        \log\operatorname{rad}(6d),\\
 J(q)&\ge \tfrac12(\log q-\log C(q))-\log\operatorname{rad}(6d).
 \end{split}
 \tag{6}
\]

The first retains primes of valuation one. For the second, the surviving exponents of \(q/C(q)\) are at most two. Both bounds include all primes dividing \(d\).

For \(1\le u\le M\) with \((2u-1)\eta<\beta\), the map taking a coefficient vector to its linear combination of the \(w_i\) is injective on vectors of Hamming weight at most \(u\). A collision would give a nonzero relation on at most \(2u\) indices. Thus

\[
 \sum_{j=0}^{u}2^j{M\choose j}\le 3^\rho,\qquad
 M\le \tfrac u2\,3^{\rho/u}.
 \tag{7}
\]

The second bound follows from \(\binom Mu\ge(M/u)^u\). Write \(H=\log(2dm^3)\). For example, if \(\rho/u\le A\log(2+H)\) for a fixed \(A\), then \(M\ll_A(2+H)^{1+A\log3}\). Indeed \(u\le\rho\) by independence and \(\rho\le\omega(m)\le\log m/\log2\). This is an unconditional result for the specified collection of actual denominators and permits unbounded Mordell–Weil rank. The assumption can also be tested directly on their smaller field by \(\rho=\log_3[L:B]\).

### Gaps

The parameter \(\rho\) concerns cube classes of multiplicative coordinates. In a general diffuse family it may be comparable to \(\omega(m)\), and for fixed \(\eta,\beta\) the permitted \(u\) is bounded. The estimates on short relations then allow more than any fixed power of \(H\).

## What global class-group obstruction survives across different denominators?

### Takeaway

At every fixed level \(2^j\), each new outside vector, apart from an absolute finite exceptional set, forces six independent cyclic factors in a single relative class group. This gives a class-group upper bound on the number of occupied denominators valid also for cube-full multipliers. A pointwise bound of the required strength for these varying class groups remains open here.

### Cited Findings

- The existing proof constructs six-dimensional simple mod-two modules for the Prym, lifts them to level \(2^j\) after a base change \(F_j\) independent of the input, and proves an absolute finite exceptional set of primitive pairs by a genus-21 quotient. It proves local divisibility at primes \(p\ge5\) dividing the primitive input. [Prym two-descent for the coordinate sums](../../notes/Prym%20two-descent%20for%20the%20coordinate%20sums.md)
- The higher-dimensional elliptic net correspondence gives recurrences for combinations of several points. The published number-field inequality for the gcd of denominators of two elliptic points uses Vojta's conjecture for a blowup. The unconditional isotrivial result for common divisors of two elliptic divisibility sequences is over a function field. [Stange](https://arxiv.org/abs/0710.1316) · [Silverman, number fields, Theorem 3](https://arxiv.org/abs/math/0407415) · [Silverman, function fields](https://arxiv.org/abs/math/0402016)
- Uniform Mordell–Lang supplies an exponential-in-rank bound for a fixed curve in an abelian variety outside its cosets. The coordinate-sum construction already applies this to a single Prym character. [Gao, Ge and Kühne](https://pmihes.centre-mersenne.org/articles/10.5802/pmihes.26/) · [Application to the coordinate sums](../../notes/Cube%20classes%20of%20the%20coordinate%20sums.md)

### Inferences

Take \(4d\) a rational noncube, \(M>0\), \(g=\gcd(q_1,\ldots,q_M)\), and the field \(L\) from the first section. For \(j\ge1\) let \(F_j\supset K\) be the fixed field of the cited two-descent construction, and put \(L_0=F_j((4d)^{1/3})\). Let \(\rho_{2^j}\) count cyclic invariant factors divisible by \(2^j\). With an absolute constant \(C_*\) independent of \(j,d,m\), let

\[
 R_j=\rho_{2^j}\ker\!\left(
 \mathrm{Cl}(\mathcal O_{F_jL}[1/(6dg)])
 \xrightarrow{\mathrm N}
 \mathrm{Cl}(\mathcal O_{L_0}[1/(6dg)])\right).
\]

Then

\[
 \#\{w_1,\ldots,w_M\}\le C_*+R_j/6,\qquad
 M\le F(d,m)(C_*+R_j/6).
 \tag{8}
\]

The same \(C_*\) works at every level. It bounds the number of primitive positive pairs whose *first* division character vanishes over \(K(x_i)\), across all inputs. If \(v_2(dq_i^3)\le1\) for every chosen representative, the dyadic argument in the cited proof allows \(C_*=0\).

Here are the changes needed when the primitive input varies with \(i\). Choose one primitive pair for each outside vector. The point \(Z_i=(x_i,\sqrt3(a_i-b_i)/(a_i+b_i))\) on \(C\) and its Prym image \((3-f^*f_*)[Z_i-O]\) are exactly those for the primitive input \(n_i=d q_i^3\), because \(x_i^9=4n_i/s_i^3\). By the genus-21 quotient in the cited proof, all but \(C_*\) primitive pairs over *all* inputs have a nonzero first division character. The odd extension \(L/K(x_i)\) preserves nondivisibility by two by the trace argument. The order-nine character acts on the two-torsion through the irreducible degree-six factor \(\Phi_9\) over \(\mathbf F_2\). Distinct outside vectors give distinct Frobenius orbits by the first section, so their six-dimensional simple modules have different isomorphism types and their sum is direct.

Every \(p\ge5\) dividing \(dg\) divides *each* \(n_i\). At such a prime \(v_p(x_i)\) is \(v_p(n_i)/9\) or \(-2v_p(n_i)/9\). The reductions of \(Z_i\) lie over \(x=0\) or at infinity, where the Prym map vanishes, giving local divisibility by \(2^j\). All other good primes give unramified characters. At \(2,3\) the construction of \(F_j\) only uses that \(L/K\) is abelian of exponent dividing nine, which holds for the displayed \(L\). The same disjointness and relative norm argument in the cited proof applies with \(J=\operatorname{Gal}(F_jL/L_0)\). In particular, if \(\chi_i(\sigma)\) has order nine, \(\sigma^3\) fixes \((4d)^{1/3}\) and its order-three action on \(A[2^j]\) has no fixed vector. This places the six components in the relative summand. These facts give the first bound in (8), and the exact divisor fiber (3) gives the second. If one prime divides only some of the \(q_i\) and does not divide \(6d\), this argument only gives unramifiedness there for the remaining modules.

### Gaps

For square-free or cube-free \(m\) coprime to \(6d\), (8) removes the full divisor-fiber cost. It leaves the problem of bounding \(R_j\) in a field whose degree over \(B\) is \(3^\rho\). Per-character descent, short independence, and uniform Mordell–Lang supply no such upper bound for arbitrary \(d,m\). In particular these results do not close the growing-rank, diffuse part of Estimate B.
