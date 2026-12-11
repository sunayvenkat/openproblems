# Neutral prime divisors and stability of sums of two cubes

Write \(n=dm^3\), where \(d>1\) is cube-free. A positive ordered representation of \(n\) uniquely determines a primitive pair \(a,b\) with \(a^3+b^3=dv^3,\ v\mid m\). Put \(s=a+b,\ \alpha=a+\omega b,\ \beta=\bar\alpha,\ \omega^2+\omega+1=0\). We have \(s\alpha\beta=dv^3\). Away from three, a prime dividing \(dv^3\) divides exactly one of \(s\) and \(\alpha\beta\). Call it neutral when it divides \(s\).

## An extra equation at every inert prime, including two

For the split primes \(q\mid d\), write \(t_q=v_q(d)\) and choose a primary prime \(\pi_q\equiv1\bmod3\) above \(q\). Define \(c_q(z)\in\mathbb F_3\) by \((z/\pi_q)_3=\omega^{c_q(z)}\). The word \(w_q=0,1,-1\) records whether \(\pi_q\) divides \(s,\alpha,\beta\), respectively. The [split-prime calculation](cubic-residue-matrix.md) fixes the unit exponent \(k\) by

\[
 [f]=[-\omega^2\alpha/\beta]
 =\left[\omega^{2k}\prod_{q\mid d,\ q\equiv1(3)}
             (\pi_q/\bar\pi_q)^{t_qw_q}\right]
 \quad\text{in } \mathbb Q(\omega)^\times/\mathbb Q(\omega)^{\times3}.
\]

Let \(\gamma_9(p)=(p-1)/3\bmod3\) for \(p\equiv1\bmod3\), and \(\gamma_9(p)=(-p-1)/3\bmod3\) for \(p\equiv2\bmod3\). These are the values of one additive cubic Dirichlet character modulo nine. For \(p\ne3\) away from the active primes with \(w_p\ne0\), put

\[
 L_p(w,k)=\sum_{q\ne p}t_qw_q c_q(p)-k\gamma_9(p).
\]

**Proposition.** Every \(p\ne3\) dividing \(s\) satisfies \(L_p(w,k)=0\). Hence every inert \(p\mid d\) imposes this linear equation on *all* words, for every reduced denominator. An inert \(p\mid m\) outside \(d\) with \(L_p(w,k)\ne0\) cannot occur in \(v\).

For a split \(p\), substitute its neutral letter zero into the split-prime matrix row. At an inert \(p\mid dv^3\), cubing is a bijection on \(\mathbb F_p\), so \(a\equiv-b\bmod p\). Both coordinates are units. The identity \(s+\omega\alpha+\omega^2\beta=0\) therefore gives \(f\equiv1\bmod p\) in \(\mathbb F_{p^2}\). Write \(c_{(p)}\) for the exponent of the cubic character in this residue field. Conjugation acts on \(\omega\) as inversion. Cubic reciprocity between the primary primes \(-p\) and \(\pi_q\), together with the fact that \(-1\) is a cube, gives

\[
 c_{(p)}(\pi_q/\bar\pi_q)=2c_q(p),\qquad
 c_{(p)}(\omega)=(p^2-1)/3=-\gamma_9(p)\pmod3.
\]

Applying \(c_{(p)}\) to the displayed cube class yields \(2L_p(w,k)=0\). All quantities whose characters are taken are units at \(p\). The same proof applies in \(\mathbb F_4\). [Selmer, §9.1 on cubic reciprocity](https://archive.ymsc.tsinghua.edu.cn/pacm_download/117/5734-11511_2006_Article_BF02395746.pdf)

For example \(730=1^3+9^3=2\cdot5\cdot73\). Choose \(8\) as the image of \(\omega\) modulo \(73\). Here \(\gamma_9(73)=c_{73}(10)=0\), so the split row does not constrain \((w_{73},k)\). The inert rows both give \(w_{73}=k\), because \(c_{73}(2)=-1,c_{73}(5)=1\). The two-dimensional matrix space drops to dimension one. The pair realizes \(w_{73}=k=1\). Direct computation of the residue equations on the 6,087 coprime pairs \(1\le a,b\le100\) gave 5,701 inert-prime occurrences, including 2,007 at two. Adding the compulsory inert-core rows reduced the dimension on 857 of those ordered inputs.

## A uniform bound from the primes allowed to divide the sum

Fix a class \(h=(w,k)\). Let \(S_0(h)\) consist of three, the split primes \(q\mid d\) where \(w_q=0\), and the primes \(p\mid dm\) outside the split prime divisors of \(d\) with \(p\ne3,\ L_p(h)=0\). By the proposition every prime of \(s\) belongs to \(S_0(h)\). The inclusion of three may be omitted if \(3\nmid dm\).

**Theorem.** For an absolute \(C\), the number of ordered positive pairs on this branch across all \(v\mid m\) is at most \(C^{1+|S_0(h)|}\). The same bound holds for the union over arbitrary denominators if the primes in \(s\) are restricted to any given finite set \(S_0\). The bound is uniform in \(d\), the Eisenstein coefficient, and all the primes and exponents on the norm side.

Put \(\lambda=1-\omega,\ \tau=\mathbf1_{3\mid dv^3}\) and

\[
 A_w=\prod_{w_q=1}\pi_q^{t_q}
       \prod_{w_q=-1}\bar\pi_q^{t_q}.
\]

At three, primitivity gives \(v_{1-\omega}(\alpha)=1\) when \(3\mid dv^3\), and zero otherwise. Unique factorization gives \(\alpha=\varepsilon\lambda^\tau A_w Z^3\) for an Eisenstein unit \(\varepsilon\) and \(Z=U+\omega V\) in \(\mathbb Z[\omega]\). Indeed the remaining exponent at each split prime is a multiple of three. An inert prime cannot divide \(\alpha\), and at most one of the primes above a split prime divides it. Thus \(\gcd(U,V)=1\), since a rational prime dividing both would divide \(Z\) itself. There are at most twelve choices of \((\tau,\varepsilon)\).

For each choice put \(c=-\omega\varepsilon\lambda^\tau A_w\). The trace identity gives

\[
 s=F(U,V),\qquad F(U,V)=c(U+\omega V)^3+\bar c(U+\omega^2 V)^3.
\]

The coefficients are rational algebraic integers and hence integers. The binary discriminant is \((27c\bar c)^2\), as follows by applying the change of variables of determinant \(\omega^2-\omega\) to \(cX^3+\bar cY^3\). Each integer solution \((U,V)\) gives at most one pair \(a,b\) and hence at most one representation at the prescribed ambient \(n\). The primitive solutions with \(|F(U,V)|\) an \(S_0\)-unit satisfy the stated uniform Thue–Mahler bound. One can use Evertse’s decomposable-form theorem for binary forms with three distinct linear factors. Alternatively the square discriminant makes \(F\) irreducible or a product of three rational linear forms. In the latter case take primitive integral linear factors by Gauss’s lemma. Each factor value is an \(S_0\)-unit, and their linear relation gives a two-variable unit equation with arbitrary fixed coefficients. Its solution ratios determine the primitive pair up to sign. [Evertse, *The number of solutions of decomposable form equations*, §1](https://gdz.sub.uni-goettingen.de/download/pdf/PPN356556735_0122/LOG_0037.pdf) · [Evertse, Győry and Stewart, explicit irreducible and unit-equation bounds following (13) and (14)](https://ems.press/content/book-chapter-files/27397)

This estimate can be minimized with the [norm-side unit equation](catalogue.md) separately on every class. In that argument \(\alpha/\beta\) is a unit outside the split primes allowed to divide the norm on this class. The explicit field of degree at most six is fixed by \(d,h\): scaling the pair to the rational twist \(a^3/v^3+b^3/v^3=d\) gives the same ratio. Thus the per-class estimate \(C^{1+\min(|S_0(h)|,|S_1(h)|)}\) holds, where \(S_1(h)\) consists of all split primes allowed on the norm side by the matrix, including the active \(q\mid d\) with \(w_q\ne0\). In particular neither side's exponents enter this estimate.

## Exact stability on each nonzero projective class of primes

Fix \(N=dm_0^3\) and let \(V\) be the \(\mathbb F_3\)-space of \((w,k)\) cut out by the split-core matrix and the compulsory inert-core equations. Write \(t=\dim V\). Suppose \(t\ge1\). Fix a nonzero linear functional \(\ell\) on \(V\). Keep the primes \(p\nmid3N,\ p>N^{2/3}\) such that \(L_p|_V\in\{\ell,-\ell\}\), where all inert primes with that property qualify, and split primes must additionally satisfy \(d^{(p-1)/3}\not\equiv1\bmod p\).

**Theorem.** For every multiplier \(m\) supported on these primes, scaling gives a bijection between the positive representations of \(N\) and of \(Nm^3\). The prime set for each projective class \(\{\ell,-\ell\}\) has natural density \(5/3^{t+1}\).

In a primitive representation on the larger integer write the reduced denominator \(v_0u\) with \(v_0\mid m_0,\ u\mid m\) and \(N'=dv_0^3\le N\). If \(\ell(h)=0\), every prime dividing \(u\) is neutral. This follows for split primes from \(c_p(d)w_p=L_p(h)\) since \(c_p(d)\ne0\), and it always holds at inert primes. Thus \(u^3\mid s\), say \(s=u^3b_0\), and \(b_0\alpha\beta=N'\). From \(4\alpha\beta=s^2+3(a-b)^2\) one obtains \(u^6b_0^3\le4N'\). In particular \(u\le(4N')^{1/6}\).

If \(\ell(h)\ne0\), none of the inert primes divides \(u\). Every split prime dividing \(u\) has nonzero letter, and lies wholly on the norm side. Hence \(s\mid N'\) and \(N'u^3=a^3+b^3\le s^3\le (N')^3\), which gives \(u\le (N')^{2/3}\). Since \(N\ge2\), both cases give \(u\le N^{2/3}\). The prime cutoff forces \(u=1\); dividing the ambient pair by \(m\) gives the asserted bijection.

The cubic Dirichlet characters associated to a basis of \(V\) are independent. Indeed the unit coordinate \(k\) is read modulo nine, and the other coordinates are read at the distinct conductors \(q\) with nonzero weights \(t_q\bmod3\). The Chinese remainder theorem gives an abelian field \(A/\mathbb Q\) with Galois group \(V^*\), in which Frobenius evaluates to \(L_p|_V\). The quadratic field \(\mathbb Q(\omega)\) is disjoint from \(A\), so the inert primes in either of the two classes have total density \(1/3^t\). The splitting field \(D=\mathbb Q(\omega,\sqrt[3]d)\) has group \(S_3\). Its only nontrivial abelian quotient is quadratic, hence \(A\cap D=\mathbb Q\). The split primes with \(d\) a noncube are precisely those with Frobenius a three-cycle in \(D\), of density \(1/3\). Prescribing either value of \(L_p|_V\) contributes density \(2/3^t\) independently, giving \(2/3^{t+1}\) from split primes. The two densities add. [Chebotarev density theorem](https://msp.org/ant/2019/13-5/ant-v13-n5-p02-s.pdf)

At \(N=1729\), a basis for \(V\) consists of \((-1,0,-1;1)\) and \((-1,1,0;2)\), with split primes \(7,13,19\) and roots \(2,3,7\). Take \(\ell=(1,0)\) on this basis. The inert prime \(179\) gives \(-\ell\), and \(181,241\) give \(\ell\) and pass the split noncube check. Consequently \(1729\cdot179^{3i}181^{3j}241^{3k}\) has two unordered positive representations for all \(i,j,k\ge0\). At \(i=j=k=1\), direct enumeration of divisors \(s\) using \(3(a-b)^2=4n/s-s^2\) gives exactly \((7808159,93697908)\) and \((70273431,78081590)\).

## Where the pointwise argument stops

On an all-split, square-free core there are no additional inert rows. The trace form bound permits exponential growth if many words survive and both supports grow. Replacing the three-point CRT cap by a four-point Sidon condition is already impossible on a genuine positive fiber. At the [Hollerbach–Boyer example and its two chords](secants.md), use the orientations in that note and put \(D=a_1a_2b_3b_4-b_1b_2a_3a_4\). Direct integer arithmetic gives

\[
 N=2724248230569896697541,\quad D=993744\,N,\quad \gcd(993744,N)=1.
\]

Thus every local root product agrees for the two pairs of words, and none of these prime congruences lifts automatically by another power. All four positive primitive pairs are distinct even up to ordering. At three points positivity and Hölder force equality of primitive pairs. That forcing step fails at four, including for point sets coming from actual integral solutions. The unrestricted logarithmic-power bound remains unresolved.
