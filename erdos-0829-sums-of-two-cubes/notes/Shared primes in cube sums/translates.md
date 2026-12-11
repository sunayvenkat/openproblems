# Private primes in translates of a finite Fermat-cubic configuration

Let \(E_d:u^3+v^3=d\) for a positive cube-free integer \(d\), with identity \(O=[1:-1:0]\). For an affine rational point \(R\) put \(Y(R)=(u-v)/(u+v)\) and \(f(R)=4d/(u+v)^3=1+3Y(R)^2\). Fix a prime \(p\ge5\), and let \(Q_1,\ldots,Q_h\) be distinct rational shifts, with arbitrary rational relations among them.

## Which primes can two translated marks share?

### Takeaway

For a given row \(i\), it suffices to exclude the bad primes and the reduced Fermat denominators of \(Q_i-Q_j\) for \(j\ne i\). All remaining prime divisors of \(f(P+Q_i)\), including denominator primes, belong to that row alone.

### Cited Findings

- The infinity flexes \(C=\{O,J,-J\}\) form an order-three subgroup, and \(\operatorname{div}f=3(J)+3(-J)-6(O)\). The smooth model extends the group law at primes outside \(6d\). [Divisor computation on the Fermat cubic](<../Ranks in one cube class/slice.md>) · [Silverman, Chapter VII on good reduction](https://doi.org/10.1007/978-0-387-09494-6)

### Inferences

For a nonidentity rational point \(R=[A:B:W]\) in relatively prime integer coordinates write \(D(R)=|W|\). No other infinity flex is rational. Define
\[
 S_i=\{q:q\mid6d\}\ \cup\
      \bigcup_{j\ne i}\{q:q\mid D(Q_i-Q_j)\}.
\]
At \(q\nmid6d\), \(v_q f(R)\ne0\) exactly when \(R\) reduces into \(C\). There is no vertical divisor, since the explicit function reduces to a nonzero rational function at the generic point of the smooth special fiber. The three flexes stay separate. If two translates reduce into \(C\), subtracting in the reduction group puts \(Q_i-Q_j\) in \(C\), which is equivalent to \(q\mid D(Q_i-Q_j)\). This proves the assertion. A short-Weierstrass abscissa denominator alone can miss the two nonidentity flexes.

### Gaps

Primes in \(S_i\) can still be private at a particular translation. The difference denominators describe all possible shared good primes, without assuming that each is shared.

## How many translations lack the private valuations?

### Takeaway

Let \(b(P)\) count affine marks \(P+Q_i\) that lack a prime \(q\notin S_i\) with \(v_qf(P+Q_i)\not\equiv0\bmod p\). For a constant \(A_p\) independent of the twist, shifts and primes,
\[
 \sum_{P\in E_d(\mathbb Q)} b(P)\ \le\ \sum_{i=1}^h A_p^{\,1+|S_i|}.          \tag{1}
\]
Consequently, outside this many translations and the at most \(h\) identity exceptions, all \(h\) power classes are simultaneously linearly independent.

### Cited Findings

- A genus-\(g\) curve over \(\mathbb Q\) has at most \(C_g^{1+\operatorname{rank}J(\mathbb Q)}\) rational points. [Dimitrov, Gao and Habegger, Theorem 1.1](https://arxiv.org/pdf/2001.10276#page=2)
- Over a fixed number field containing \(\mu_p\), elementary abelian \(p\)-extensions are classified by Kummer classes. The generator rank of a pro-\(p\) group equals the dimension of its Frattini quotient. [Milne, Kummer theory, Theorem 5.30](https://www.jmilne.org/math/CourseNotes/FT.pdf#page=75) · [Survey of the pro-\(p\) basis theorem in the class-field tower setting](https://publicacions.iec.cat/repository/pdf/00000506/00000061.pdf#page=16)

### Inferences

For any finite set \(S\), at most \(A_p^{1+|S|}\) rational \(y\) have \(1+3y^2\) supported in \(S\) modulo \(p\)-th powers. Indeed there are at most \(p^{|S|}\) positive coefficient classes \(c\), represented by integers with all prime factors in \(S\). Each \(y\) lifts to a rational point on
\[
                   C_c:\ cX^p=1+3y^2,
\]
of genus \(g=(p-1)/2\ge2\). Let \(J_c\) be its Jacobian. Fix once and for all \(K=\mathbb Q(\mu_p,J_1[p])\). Over \(K(\sqrt[p]{c})\) the curve is isomorphic to \(C_1\), so the \(p\)-torsion action of \(J_c\) over \(K\) has image a \(p\)-group. Enlarge the places of \(K\) over \(S\) by those over \(6p\). The curve and its Jacobian have good reduction elsewhere, as the hyperelliptic polynomial has unit leading coefficient and nonzero discriminant there. By good reduction, every rational Jacobian point over \(K\) has Kummer cocycle unramified outside the enlarged set. The cocycle together with the torsion action factors through a \(p\)-group, the semidirect product of translations in \(J_c[p]\) with that torsion image. Hence the cocycle factors through the maximal pro-\(p\) extension of \(K\) unramified outside those places.

This latter group has \(O_p(1+|S|)\) generators. Its elementary Kummer classes have valuations divisible by \(p\) away from the enlarged set. The \(S\)-unit rank is at most \(O_p(1)+[K:\mathbb Q]|S|\) and the fixed class group of \(K\) contributes at most its \(p\)-rank, by the ideal-class exact sequence after inverting the specified primes. A cocycle with values in the \((p-1)\)-dimensional space \(J_c[p]\) is determined by its values on the generators. Thus \(\operatorname{rank}J_c(\mathbb Q)\le\operatorname{rank}J_c(K)=O_p(1+|S|)\). Apply the uniform curve theorem and sum over \(c\).

In fact the bound on the number of exceptional affine marks holds across all cube-free twists combined for fixed \(S\). Each rational \(y\) determines \(d\) uniquely as the positive cube-free representative of \((1+3y^2)/4\) modulo cubes. Then \(u+v\) and the ordered pair are uniquely recovered. For each row, translation by \(Q_i\) is bijective on \(E_d(\mathbb Q)\), so summing the single-row result proves (1). Its private primes give distinct nonzero coordinate pivots on the \(h\) classes. Among translations at which every mark is affine, rank deficiency at least \(k\ge1\) therefore occurs at most \(k^{-1}\sum_i A_p^{1+|S_i|}\) times. One can add any fixed outside primes to the \(S_i\), for instance all the support of a subspace of classes against which independence is required.

**Maximum rank for conjugate pairs on a fixed twist.** Let \(k=\mathbb Q(\sqrt{-3})\), \(z=(1+\sqrt{-3}Y)/2\), and \(g=z/\bar z\). For any fixed prime \(p\ne3\), including \(2\), all \(2h\) classes of \(z(P+Q_i),\bar z(P+Q_i)\) are independent in \(k^\times/k^{\times p}\), outside at most \(h+\sum_i A_{d,p}^{1+|S_i|}\) translations. To prove it, \(\operatorname{div} g=3(J)-3(-J)\). The normalized cover \(V^p=g(R)\) over \(E_d/k\) is geometrically connected, totally ramified at precisely those two points, and has genus \(p\). The number of \(k\)-classes supported modulo \(p\) on places over \(S_i\) is at most \(p^{O(1+|S_i|)}\), by the same \(S\)-unit and class-group sequence in the fixed field \(k\). For each such class \(c\), the Jacobian of \(V^p=g(R)/c\) splits as a twist of the original Jacobian over a cyclic \(p\)-extension after a fixed enlargement containing \(\mu_p\) and the latter's \(p\)-torsion. The pro-\(p\) proof above and the curve theorem over \(k\) now bound the total exceptional rows by \(\sum_i A_{d,p}^{1+|S_i|}\). The fixed enlargement and its bad places may depend on \(d\).

At a nonexceptional row the new place above \(q\notin S_i\) is a zero or pole of \(g\) on reduction. The translated point is rational, so it reduces to a nonidentity infinity flex only at a split rational \(q\). Write \(t\) for the depth at that flex, with \(p\nmid t\). At the two conjugate places the ordered valuations of \(z\) are \((3t,0)\) or \((0,3t)\), and \(\bar z\) has the reversed pair. Every other row is a unit at both places. These diagonal two-by-two blocks prove independence of all \(2h\) individual classes. They also give independent classes of the \(h\) rational norms \(f=4z\bar z\), including for \(p=2\), since \(q\nmid2\).

### Gaps

The constants depend on \(p\). At \(p=2,3\) the displayed slope curve has genus zero or one, respectively. The proof also supplies no upper bound on the greatest height among the exceptional translations.

## What does translation imply for the original count?

### Takeaway

For squarefree \(n=d\), the untranslated configuration of integral representations is automatically exceptional in every row. The theorem restricts repeated occurrences of a translate pattern, while the original problem can have a single exceptional occurrence.

### Cited Findings

- In a representation \(a^3+b^3=n\), \(a+b\mid n\) and \(f=4n/(a+b)^3\). For arbitrary \(n=dm^3\), the same identity holds at \((a/m,b/m)\). [Power classes on the occupied cubic](<../Ranks in one cube class/slice.md>)

### Inferences

At squarefree \(n\) take the shifts \(Q_i\) themselves to be the positive integral points. At \(P=O\), every \(f(Q_i)\) is supported on divisors of \(2n\), already in every \(S_i\). The left side of (1) can include all \(h\) missing private rows at this one translation, independently of \(h\). For a set of translates of a common configuration whose classes lie in a space of dimension \(r<h\), the rank-deficiency estimate bounds their number by \((h-r)^{-1}\sum_i A_p^{1+|S_i|}\). Applying this to a single integral input requires a separate lower bound on how often that configuration recurs in its fiber.

### Gaps

No such multiplicity of translates is forced for an arbitrary fiber. Rational translation typically introduces denominators and changes the integer after clearing them. Consequently (1) gives no unrestricted pointwise upper bound for Erdős 829.
