# Split primes shared by differences of marked cubic points

## How much of a large fiber must meet a nonidentity flex?

### Takeaway

For every \(n=dm^3\) with \(d>0\) cube-free, choose any \(M\) distinct unordered positive representations and orient them arbitrarily. Write \(H=\log(2n)\). If \(r_{(\beta)}\) is the \(\lceil\beta M\rceil\)-th smallest multiplicative rank of the ordinary difference denominators, then \(M\log(2M)\ll_\beta H(1+r_{(\beta)})\). The same statement holds for the split-prime powers on the two nonidentity branches alone, including primes of \(n\). The proof weights exact local depths of a rational function on differences.

### Cited Findings

- For the reduced denominator \(W(R)\) on \(F_d:x^3+y^3=d\), the two chord denominators satisfy \(W(P_i-P_j)W(P_i+P_j)=|a_ib_iW_j^2-a_jb_jW_i^2|/\epsilon_{ij}\le n^{4/3}\), where \(P_i=(a_i/W_i,b_i/W_i)=(A_i/m,B_i/m)\) and \(\epsilon_{ij}\in\{1,3\}\). The earlier pinned estimate uses reduction of an isogeny image in a short prime interval. [Exact chord identity, equations (1) and (4)](<../../reports/Prime divisors of elliptic chords.md>)
- On a smooth elliptic curve a flex chosen as origin gives the usual collinearity group law. At good reduction the points reducing to the origin carry the elliptic formal group, whose depth subgroups are kernels of reduction modulo powers of the local uniformizer. The prime number theorem gives \(\sum_{p\le x,\,p\equiv2\bmod3}\log p/p=(1/2+o(1))\log x\). [Silverman, Chapters III, IV, VII](https://doi.org/10.1007/978-0-387-09494-6) and [Selberg, an elementary proof for arithmetic progressions](https://doi.org/10.4153/CJM-1950-007-5)
- The primitive-fiber Vandermonde argument in the original corpus uses differences of \(A_i+B_i\) and a diagonal cubic-root action. Here the relevant action is the translation \((x,y)\mapsto(\omega x,\omega^2 y)\) and the difference carries its specified sign. [Original Vandermonde argument](../Split%20primes%20forced%20by%20a%20whole%20primitive%20fiber.md)

### Inferences

Write \(R_{ij}=P_i-P_j\) and
\[
 f(R)=\frac{(x+y)^3}{d}
     =\frac{(u+v)^2}{u^2-uv+v^2},\qquad R=(u/W,v/W).
\]
The reduced integers \(u,v\) are coprime since \(d\) is cube-free. The real locus is a circle. Its two real affine flexes \((\sqrt[3]d,0),(0,\sqrt[3]d)\) have parameters \(1/3,2/3\) in the circle \(\mathbb R/\mathbb Z\). The positive arc between them avoids the origin at infinity. A difference of two positive marks lies on its complement, so \(xy\le0\). As \(x+y>0\) and \((x+y)^3=d+3xy(x+y)\), it follows that \(0<f(R_{ij})\le1\). Set \(\mathcal F=\prod_{i<j}f(R_{ij})\).

At \(3\) one has \(v_3 f=2v_3(u+v)-[3\mid u+v]\ge0\). At an inert \(p\equiv2\bmod3\), the coprime quadratic form in the denominator is a unit, giving \(v_p f=2v_p(d)+6v_pW\). For \(p\nmid d\) the reduced cubic has exactly \(p+1\) points since cubing is bijective and its only rational point at infinity is \(O\). Pairs with equal reductions pay at least six each, even when \(p\mid m\). Cauchy's inequality gives \(v_p\mathcal F\ge3(M^2/(p+1)-M)\). For an inert \(p\mid d\) every pair pays at least two, which also proves this bound. Summing over the inert primes up to \(M\), and using the cited PNT by partial summation, gives uniformly in \(n\)
\[
 \sum_{p\equiv2(3)}v_p\mathcal F\log p\ge(3/2-o(1))M^2\log M.       \tag{1}
\]

At a split prime \(p\) work on \(F_1\) over \(L=\mathbb Q_p(\sqrt[3]d)\) with ramification index \(e\). The isomorphism is \([X:Y:Z]\mapsto[X:Y:Z\sqrt[3]d]\). The infinite flexes are \(C=\{O,J,-J\}\) and \(\omega\in\mathbb Q_p\). The map \((x,y)\mapsto(\omega x,\omega^2y)\) permutes them and is their translation by a generator: it acts without fixed points on the geometric cubic, whereas any automorphism with nonidentity origin-fixing part has a fixed point by surjectivity of the difference endomorphism. Let \(E_\ell\) denote the depth-\(\ell\) subgroup over \(L\). At an infinite flex use the chart \(Y=1\) and parameter \(z=Z/Y\). The equation \(X^3+1=z^3\) gives uniformizer valuation \(v_L(X+1)=3v_L(z)\) at \(O\), while \(X+1\) is a unit at \(\pm J\). The same formal depth \(v_L(z)\) applies at each flex by translation on the smooth good model. Away from the three flexes the function is a unit. Hence
\[
 v_p f(R)=\frac3e\sum_{\ell\ge1}
 (2\,1_{R\in E_\ell}-1_{R\in J+E_\ell}-1_{R\in-J+E_\ell}).        \tag{2}
\]
This calculation also covers \(p\mid d\). All reductions in (2) refer to \(F_1(L)\).

In each orbit of translation by \(C\) modulo \(E_\ell\), let the three occupancies be \(b_0,b_1,b_2\). The score contributed by the pairs at this level is
\[
 S=2\sum_a {b_a\choose2}-\sum_{a<b}b_a b_b
  =\tfrac12\sum_{a<b}(b_a-b_b)^2-\sum_a b_a .                      \tag{3}
\]
A single occupied branch has nonnegative score. With more than one occupied branch every mark has a partner on a different branch, so \(-S\le\sum b_a\) can be charged once to each participating mark. Nesting of the congruences gives
\[
 -v_p\mathcal F\le\sum_i\max_{j\ne i}(-v_p f(R_{ij}))_+ .
\]
The expression at split \(p\) inside the maximum is exactly \(v_p(d)+3v_p W(R_{ij})\) if \(p\mid dW(R_{ij})\) and \(p\nmid u+v\), and zero otherwise. This follows from the product \((u+v)(u^2-uv+v^2)=dW^3\), whose factors are coprime away from three. Define \(W^{\rm rot}(R)\) to be the product of \(p^{v_p W(R)}\) over split \(p\nmid u+v\).

The product formula and \(\mathcal F\le1\), followed by (1), give
\[
 \frac1M\sum_i\log\mathop{\rm lcm}_{j\ne i}W^{\rm rot}(R_{ij})
 \ \ge\ (1/2-o(1))M\log M-\tfrac13\log d.                          \tag{4}
\]
To bound such an lcm from above, take the nonnegative, integral prime-valuation columns for the terms involved. If they have rank \(r\), restrict to \(r\) independent coordinate rows and choose a column basis of maximum absolute determinant. Every column is a linear combination of these basis columns with all coefficients of absolute value at most one, by Cramer's rule. Thus their entrywise maximum is bounded by the sum of the basis columns. The lcm therefore has logarithm at most \((4/3)r\log n\), using the chord identity. This works for the filtered columns themselves and for the full \(W\) columns, which dominate the filtered lcm directly. Apply (4) to just the bottom \(\lceil\beta M\rceil\) pins ranked by the chosen columns. Rank within this sublist cannot increase, giving the asserted quantile theorem. The finite \(M\) cases are absorbed by the absolute constants. Restricting to \(p\nmid6n\) and deleting any additional set of \(s\) primes costs \(O(H(\omega_1(n)+s))\) per pin because each largest denominator is at most \(n^{4/3}\). Here \(\omega_1(n)\) counts the distinct split prime divisors of \(n\).

**An integer matrix valid at every input, including bad primes.** For each \(i,j\) put \(g=\gcd(A_i,B_i,A_j,B_j)\), \(Q(X,Y)=X^2+XY+Y^2\), and form
\[
 D=\frac{\gcd\bigl(Q(A_i,A_j),Q(B_i,B_j),|A_iB_i-A_jB_j|\bigr)}{g^2},
 \qquad \kappa_{ij}=\frac{D}{\gcd(3,D)}.                              \tag{4a}
\]
Regard the four integer coordinates divided by \(g\) as the new coordinates for this paragraph, and \(N=n/g^3\) as their common sum of cubes. For every prime some coordinate is a unit. At \(p\ne3\), if \(p^\ell\mid D\), the quadratic \(Q\) on this unit coordinate forces \(p\) to split and forces the ratio of the two unit coordinates to be one of the two primitive cubic roots modulo \(p^\ell\). Equality of the products forces the other coordinate ratio in the sense of the congruence with its inverse, even when this coordinate is a nonunit. The converse follows on substituting the two congruences. At three the quadratic on a unit coordinate has valuation at most one. Therefore the prime powers in \(\kappa_{ij}\) are exactly those with
\[
 (A_j,B_j)\equiv(\omega^a A_i,\omega^{-a} B_i)\pmod{p^\ell},
 \qquad a=1\ \text{or}\ 2,
\]
on these pairwise normalized coordinates; the congruence applies even if \(p\mid N\). In particular all prime divisors of \(\kappa_{ij}\) are split. Let \((u,-t)\) be the primitive direction of the integer chord. The equality of sums of cubes gives \(uQ(A_i,A_j)=tQ(B_i,B_j)\), so \(Q(A_i,A_j)=tL,\ Q(B_i,B_j)=uL\). This proves
\[
             \kappa_{ij}\le \frac{3N^{2/3}}{\max(u,t)}.
\]

To transfer (4) directly to this matrix, work on \(F_1\) over \(\mathbb Q_p(\sqrt[3]N)\), with ramification index \(e\), \(\theta=\sqrt[3]N\), \(h=v_L(\theta)\). The marks are now \([A_i:B_i:\theta]\), and scaling by \(g\) has left \(f(R_{ij})\) unchanged. If its value has a pole, (2) implies \(P_j\equiv T^aP_i\bmod\pi^\ell\) with \(\ell=e(-v_p f)/3\) and a nonidentity rotation \(T^a\). If \(\ell>h\), both pairs' original integer coordinates after rotation agree to valuation at least \(\ell-h\). Indeed at a finite reduction use the integral affine coordinates on \(F_1\) and multiply by \(\theta\). At infinity both \(X,Y\) are units. The parameters \(z=Z/Y\) for the two points differ by a multiple of \(\pi^\ell\) and have valuations at most \(h\), since \(B_i,B_j\) are integers. Substituting \(B=\theta/z\) gives the lower bound \(h+\ell-2h=\ell-h\); using \(Z/X\) gives the same for \(A\). Consequently at all split primes
\[
  (-v_p f(R_{ij}))_+\le v_p N+3v_p\kappa_{ij}
                      \le v_p n+3v_p\kappa_{ij}.
\]
The score calculation, (1) and Cramer's rule now give
\[
 \frac1M\sum_i\log\mathop{\rm lcm}_{j\ne i}\kappa_{ij}
 \ge(1/2-o(1))M\log M-\tfrac13\log n,\qquad
 M\log(2M)\ll_\beta H(1+\rho_{(\beta)}),                               \tag{4b}
\]
where \(\rho_i\) is the multiplicative rank of the actual integers \(\kappa_{ij}\). Thus the factor \(\log M\) gain on the full integer matrix survives all common coordinate gcds and primes of the input. It can be computed on each pair by gcd alone. At an external split prime the normalization by \(g\) does not change a rotation congruence.

For \(n=1729\) the two oriented pairs \((1,12),(9,10)\) give \(\kappa=13\), and flipping the second gives \(1\). For \(n=1\,092\,728\) the oriented pairs \((64,94),(1,103)\) give \(73\), and flipping again gives \(1\). Thus the computation identifies both an input prime and an external prime. For \(n=87\,539\,319\) the pair \((228,423),(255,414)\) has \(g=3\) and yields \(13\) in either orientation.

### Gaps

Equation (4) gives a lower bound on a rank. It supplies no uniform polynomial upper bound on an occupied star rank. The contribution of split primes of \(n\) is included in (4); the external-prime version has the stated extra term. This argument applies to both primitive and imprimitive inputs.

## Which external collisions can supply the negative local mass?

### Takeaway

Away from any prescribed prime set, a large fiber forces either many distinct pairs meeting alone on different branches, or many index triples meeting all three branches simultaneously. Congruence depth, the original coordinate factorizations and the strict positivity of the representations give a common integer certificate for each triple.

### Cited Findings

- The group of three infinite flexes and the determinant bound for each marked chord give an upper bound on the weight one isolated index pair can carry. [Chord identity, equation (1)](<../../reports/Prime divisors of elliptic chords.md>)
- The previous triple analysis constrains the aggregate prime supports of three divisor choices and their exponent patterns. The argument below adds a necessary test for one *external* prime witnessing three specified represented divisors concurrently. [Earlier triple divisor products](../triples-and-divisor-products.md)

### Inferences

Call an external split prime one with \(p\equiv1\bmod3,\ p\nmid6n\). At these primes work directly on the good model \(F_n\). The smooth integral group law identifies the branches with equality mod \(p^\ell\) after applying \((A,B)\mapsto(\omega A,\omega^2B)\) zero, one or two times. Since the original coordinates are finite and integral, projective equality is ordinary coordinatewise congruence. An orbit with occupancies \((1,1,0)\) up to permutation contributes one **isolated pair** at this depth. In every three-occupied orbit select any maximum collection of disjoint triples, each containing one mark on each branch.

Sort a three-color occupancy as \((a+u,a+v,a)\) with \(u\ge v\ge0\). Equation (3) gives \(-S=3a+u+v-u^2-v^2+uv\le3a+1\). Indeed on putting \(u=v+w\), the correction is \(2v+w-v^2-vw-w^2\le1\), and it is positive only at \(v=1,w=0\). With \(a=0\) only the isolated pair can pay. With \(a\ge1\) the debit is at most \(4a\), paid by the \(a\) disjoint triples. For an additional forbidden set \(S_0\) of \(s\) primes, (1)–(3) and the preceding deletion bound give
\[
 \sum_{\substack{p\ \mathrm{external\ split}\\p\notin S_0}}\log p
  \sum_{\ell\ge1}(\#\mathrm{isolated\ pairs}+4\#\mathrm{selected\ triples})_{p,\ell}
 \ge(1/2-o(1))M^2\log M-O(MH(1+\omega_1(n)+s)).                  \tag{5}
\]
Only orbits with at least two marks count. For an isolated pair \(i,j\) at level \(\ell\), all other partners of \(i\) have \(v_pW(R_{ik})<\ell\) and \(v_pW(R_{ij})\ge\ell\): divisibility of \(W\) detects all three branches. Thus \(j\) is the unique maximizer at \(i\) for this prime. The summed weight for any fixed pair at any isolated levels and primes is at most \(\log W(R_{ij})\).

For a three-branch triple \(i,j,k\) modulo \(p^\ell\), write \(s_t=A_t+B_t\) and \(V=s_i s_j s_k\), \(U=A_iA_jA_k+B_iB_jB_k\). Each \(s_t\) divides \(n\) and \(n^{1/3}<s_t\le(4n)^{1/3}\). The upper equality requires a diagonal pair, so \(n<V<4n\) for a distinct triple. The coordinates are congruent to \((a,b),(\omega a,\omega^2 b),(\omega^2a,\omega b)\) in some order. Therefore both coordinate sums vanish modulo \(p^\ell\), \(U\equiv n\), and
\[
 V\equiv (a+b)(\omega a+\omega^2b)(\omega^2a+\omega b)=a^3+b^3=n.
\]
Strict Hölder gives \(U<n\), as equal norms and positive proportional coordinate vectors would make the integer pairs identical. Every witnessing \(p^\ell\) thus divides
\[
 G_{ijk}=\gcd\left(A_i+A_j+A_k,\ B_i+B_j+B_k,\
  \frac{V-n}{\gcd(n,V)},\ \frac{s_i+s_j+s_k}{\gcd(s_i,s_j,s_k)},\
  n-U\right)>0 .                                                    \tag{6}
\]
The divisions preserve \(p^\ell\) since \(p\nmid n\). In fact \(p^{2\ell}\mid n-U\): modulo \(p^{2\ell}\) rotate the three coordinate pairs separately back to their common residue mod \(p^\ell\). The rotations preserve each sum of cubes and the triple product in each coordinate because the three rotations multiply to one. For the new coordinates \(X_i,Y_i\), the identity \(\sum_i X_i^3-3X_iX_jX_k=\frac12(\sum_i X_i)\sum_{i<j}(X_i-X_j)^2\), and its \(Y\)-analogue, gives \(3(n-U)\equiv0\bmod p^{2\ell}\). This square-depth observation was supplied by the coordinator.

The maximum powers of the different witnessing primes have product dividing \(G_{ijk}\ll n^{1/3}\). More precisely \(G_{ijk}<3n/\gcd(n,V)\). For squarefree \(n\), \(\gcd(n,V)=\operatorname{lcm}(s_i,s_j,s_k)\). No external prime can witness a triple whose three divisor sums have lcm \(n\), since then \((V-n)/n\) is \(1\) or \(2\). At a fixed \(p,\ell\), any index triple occurs at most once. Thus the total log weight it can be charged in (5) is at most \(\log G_{ijk}\).

If \(M\log(2M)\) exceeds a sufficiently large absolute constant times \(H(1+\omega_1(n)+s)\), (5) implies that at least one of the following holds: \(\gg M^2\log(2M)/H\) distinct index pairs have an isolated witness, or \(\gg M^2\log(2M)/H\) distinct index triples have a three-color witness. All witnesses are external and avoid \(S_0\). The weighted bound (5) applies to every sublist with its own orbit occupancies; a witness isolated in a sublist can acquire further members in the full list.

### Gaps

Three small prescribed primes may recur across many different triples. Equation (6) bounds the total weight of one triple and excludes individual triples. It does not bound the sum over all realizable triples tightly enough to prove a polylogarithmic fiber bound. The same applies to the \(O(H)\) budget for each isolated pair.

## Which further exact conditions do chords impose?

### Takeaway

A three-branch witness restricts the three side slopes. If two of the marks form one chord of a pair with equal elliptic sum, the prime also divides an explicit nonzero integer depending only on those two rational directions. A two-point identity eliminates both elliptic denominators and gives a check using only the original divisor sums.

### Cited Findings

- The plane Fermat cubic has a short Weierstrass model \(Y^2=X^3-432n^2\) using \(X=12n/(A+B)\), \(Y=36n(A-B)/(A+B)\). The chord and tangent formulas hold with the flex \(O\) as origin. [Silverman, Chapter III](https://doi.org/10.1007/978-0-387-09494-6) and [prior secant calculation](../secants.md)
- All positive secants with the same nonidentity elliptic sum have slope magnitudes strictly on the same side of one. [Multiplicity of one primitive chord sum, direction lemma](../Multiplicity%20of%20one%20primitive%20chord%20sum.md)

### Inferences

Write the chord direction projectively as \([u:t]\), where coprime \(u,t>0\) specify the change \((u,-t)\). At an external three-color witness, the sides reduce modulo \(p^\ell\) to \([a:\omega^2 b],[a:b],[a:\omega b]\) in some order. This follows by subtracting the three coordinates. As \(p\nmid n\), \(a,b\) cannot both vanish mod \(p\); hence passing to the primitive direction loses no factor of \(p\). Therefore for any two of these sides,
\[
 p^\ell\mid(t_1u_2)^2+(t_1u_2)(t_2u_1)+(t_2u_1)^2.
\]
This homogeneous formula includes zero or infinite reduced slope.

Suppose \(P_1+P_2=P_3+P_4\ne O\) and \(P_1,P_2,P_3\) occupy three distinct branches at \(p^\ell\), in the respective order displayed above. The group law forces \(P_4\equiv P_3\bmod p^\ell\). For the chord \(34\) one has \([u_2:t_2]\equiv[B_3^2:A_3^2]\), since the homogeneous chord direction is given by \([B_3^2+B_3B_4+B_4^2:A_3^2+A_3A_4+A_4^2]\), with at least one coordinate a unit at \(p\). Comparing it to \([u_1:t_1]\equiv[a:\omega^2 b]\) gives \(p^\ell\mid |t_1^2t_2-u_1^2u_2|\). Either direction of the cyclic ordering produces the same formula. If chord \(34\) is the fully occupied chord, interchange the two slope indices. These signed integers are nonzero by the cited same-side direction lemma.

Finally write \(s(R)=x(R)+y(R)\) on \(F_n\). Distinct unordered positive marks have distinct \(s_i\), since the sum and \(n\) determine their product. From the Weierstrass addition formula,
\[
 X(P_i+P_j)X(P_i-P_j)
   =\frac{X_i^2X_j^2+1728n^2(X_i+X_j)}{(X_i-X_j)^2}.
\]
Substitution and cancellation give the scale-independent identity
\[
 s(P_i+P_j)s(P_i-P_j)
  =\frac{n(s_i-s_j)^2}{n+s_i s_j(s_i+s_j)},\qquad
 f(P_i+P_j)f(P_i-P_j)
  =\frac{n(s_i-s_j)^6}{(n+s_i s_j(s_i+s_j))^3}.
\]

### Gaps

The bound for two fixed chord directions applies to concurrent chords and a specified three-color incidence. An upper bound for all occupied directions, or for the total prime weight of (6) on the actual squarefree divisor triples, remains unproved.
