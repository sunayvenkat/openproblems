# Divisibility returns for products of consecutive integers

## The fixed-length question on page 64

Let \(A(n,k)=(n+1)\cdots(n+k)\) and let \(f(n,k)\) denote the least integer \(m>n\) for which \(A(n,k)\mid A(m,k)\). The minimum exists since \(m=n+A(n,k)\) works. Following formula (1.2), Erdős and Straus ask whether, for \(k>1\), the inequality \(f(n,k)>n^{1+\delta}\) holds for infinitely many, possibly almost all, \(n\), for some \(\delta>0\). The variable in the density is the starting point \(n\). The text asks this while considering the behavior of \(f(n,k)\) for a prescribed width \(k\). The result below permits \(\delta\) to depend on \(k\). [Erdős and Straus, *On Products of Consecutive Integers*, 1977, p. 64](https://www.renyi.hu/~p_erdos/1977-18.pdf#page=2)

**Theorem.** For every fixed \(k\ge2\) and all \(N,T\ge1\),
\[
 \#\{(n,m)\in\mathbb Z^2:N\le n<2N,\ n<m\le Tn,\ A(n,k)\mid A(m,k)\}
 \ll_k T^{k+1}.
\]
In particular, for every \(0<\delta<1/(k+1)\),
\[
 \#\{1\le n\le X:f(n,k)\le n^{1+\delta}\}
 \ll_{k,\delta} X^{(k+1)\delta}.
\]
The exceptional set has natural density zero.

**Proof.** For each pair, \(q=A(m,k)/A(n,k)\) is an integer satisfying \(2\le q\le T^k\). Put \(u=2n+k+1\), \(v=2m+k+1\), and
\[
 H(z)=\prod_{i=1}^k(z+2i-k-1)=z^k+c_2z^{k-2}+\cdots,\qquad
 c_2=-\tfrac12\sum_{i=1}^k(2i-k-1)^2=-\tfrac{k(k^2-1)}6.
\]
Then \(H(v)=qH(u)\). On the positive branch \(z\ge k+3\), \(H(z)^{1/k}=z+O_k(1/z)\). With \(\theta=q^{1/k}\), this gives
\[
 |v/u-\theta|\ll_k \theta/u^2+1/(uv)\ll_k\theta/N^2.
\]
The denominators of the reduced fractions \(v/u\) are at most \(4N+k+1\). Distinct such fractions therefore differ by at least \((4N+k+1)^{-2}\). There are \(O_k(1+\theta)\) possible slopes for this \(q\).

For a reduced slope \(s/t>1\) we have \((v,u)=(sw,tw)\) with \(w\) a positive integer. The polynomial \(H(sw)-qH(tw)\) has degree at most \(k\) and is nonzero. Indeed, its coefficients in degrees \(k\) and \(k-2\) would otherwise give \(s^k=qt^k\) and \(s^{k-2}=qt^{k-2}\), forcing \(s=t\). Thus each slope gives at most \(k\) pairs. Summing \(O_k(1+q^{1/k})\) over \(2\le q\le T^k\) proves the first bound. On each dyadic interval the exceptional indices for the second bound have \(m=f(n,k)\le (2N)^\delta n\). Summing the resulting geometric series proves the claim.

## Shorter returns in widths three, four, and five

Erdős and Straus give the upper bounds \(n^2+4n+1\), \(n^2+5n+2\), and \(n^2+6n+4\) in the respective widths \(3,4,5\). They suggest that the bounds might be attained infinitely often, perhaps for almost all \(n\). The width-three bound is always strict. For the two other widths it is strict on an arithmetic progression of positive density. [Erdős and Straus, p. 64](https://old.renyi.hu/~p_erdos/1977-18.pdf#page=2)

For \(k=3\) the following stronger bound was already recorded by Charles R. Greathouse IV on 13 August 2024. With the tetrahedral index \(r=n+1\), his formula reads \(a(r)\le r^2+r-2\), where \(a(r)=f(n,3)+1\). His entry also gives a smaller bound when \(r\) is odd. [OEIS A069753, dated formula](https://oeis.org/A069753/internal)

An elementary verification uses \(Q=(n+1)(n+2)\), so \(Q-2=n(n+3)\). Then \(A(n,3)\) divides \((Q-2)(Q-1)Q=A(Q-3,3)\). For every \(n\ge1\) this gives
\[
 n<Q-3=n^2+3n-1<n^2+4n+1.
\]

For \(k=4,5\) take \(n\equiv0\pmod8\), \(n\ge8\), and let \(Y=(n+2)(n+3)/2\). We have
\[
 Y\equiv3\pmod4,\qquad Y-1=(n+1)(n+4)/2,\qquad Y-3=n(n+5)/2.
\]
Now \(A(n,4)=4(Y-1)Y\) divides \(A(Y-4,4)\), since \(4\mid Y-3\). Also \((Y-3)(Y-1)Y=(n/8)A(n,5)\) divides \(A(Y-5,5)\). Both later starts exceed \(n\) and are \(n^2/2+O(n)\), strictly below the respective proposed bounds. The density of this progression is \(1/8\). Infinitely many exact attainments in widths four and five remain compatible with these examples.

### Exact coverage by rational quadratic formulas

The full collection of rational polynomials of degree at most two that give a smaller later start infinitely often covers exactly half of the residue classes for \(k=4\), and exactly seven eighths for \(k=5\), apart from finitely many starts. More precisely, their union comprises \(n\equiv0,1,2,3\pmod8\) for \(k=4\) and \(n\not\equiv11,15\pmod{16}\) for \(k=5\).

Here is a reproducible finite certificate. Write \(B(x)=x(x-1)/2\). If \(A(n,k)\mid A(F(n),k)\) at infinitely many positive integer starts producing integers \(F(n)\), then \(A(x,k)\) divides \(A(F(x),k)\) in \(\mathbb Q[x]\). Indeed the polynomial part of their quotient has bounded denominators at integers and the proper fractional part tends to zero. Thus \(F(-i)\in\{-1,\ldots,-k\}\) for \(1\le i\le k\). An increasing affine map with this property has slope one and is the identity. For a positive-leading quadratic write \(F(x)=aB(x)+bx+c\). Three consecutive integral values force \(a,b,c\in\mathbb Z\), and comparison with the original upper bound gives \(a\in\{1,2\}\).

The differences \(F(-i)-F(-i-1)=b-a(i+1)\) bound \(ak-(k-1)\le b\le2a+k-1\). The first value gives \(b-a-k\le c\le b-a-1\). In these finite ranges retain precisely those triples whose \(k\) values lie in the grid and whose polynomial is eventually strictly below the stated bound. Write \(U(x)=2F(x)\). The monic polynomial \(A(x,k)\) divides \(\prod_{i=1}^k(U(x)+2i)\) over the integers. Thus the original divisibility holds precisely when the resulting quotient is zero modulo \(2^k\). Equivalently one can test \(A(F(r+2^k),k)\bmod A(r+2^k,k)\) at each \(0\le r<2^k\).

The nonempty results of these tests are as follows. In every row \(a=1\) and the pair shown is \((b,c)\). Each listed residue works for all sufficiently large representatives.

| Width | Coefficients | Successful residues |
|---|---|---|
| 4 | \((2,-3),(3,-1),(3,0),(3,1),(4,2)\) | \(0,1,2,3\bmod8\) for each pair |
| 5 | \((3,-2)\) | \(0,1,2,5,6,8,9,10,13,14\bmod16\) |
| 5 | \((3,-1)\) | \(0,2,3,4,8,9,10,12\bmod16\) |
| 5 | \((4,1)\) | \(0,1,2,4,5,8,9,10,12,13\bmod16\) |
| 5 | \((4,2)\) | \(0,1,2,6,7,8,10,14\bmod16\) |

## Earlier results and scope of the priority check

- **Direct gap results.** Choi, Lam, and Tarnu's Theorem 1 implies \(f(n,k)/n\to\infty\) pointwise for every \(k\ge3\). The definition gives qualitative divergence without a polynomial rate. Chan proves the stronger pointwise width-three bound \(b\gg a(\log a)^{1/6}/(\log\log a)^{1/3}\) when \(a(a+1)(a+2)\mid b(b+1)(b+2)\). He centers the cubic and approximates a cube root by a rational slope. Here the elementary spacing of slopes across a dyadic interval gives an almost-everywhere power bound. The shifted sequences \(f(n,2)+1\) and \(f(n,3)+1\) occur at index \(n+1\) in OEIS. [Choi, Lam, and Tarnu, §1](https://www.sfu.ca/~schoia/paper/gap2.pdf) · [Chan, Theorem 2 and §2](https://arxiv.org/pdf/2408.01306#page=2) · [OEIS A069752](https://oeis.org/A069752) · [OEIS A069753](https://oeis.org/A069753)
- **A weaker power bound follows from a classical theorem.** On \(N\le n<2N\) there are \(O_k(N^{k\delta})\) possible quotients if \(m\le n^{1+\delta}\). The curve \(H(v)=qH(u)\) has no complex affine line component for \(q\ge2\). Vertical lines are impossible. Substituting \(v=au+b\) and comparing the three leading coefficients yields \(a^k=q\), \(b=0\), and \(a^{k-2}=q\), which force \(q=\pm1\). Bombieri–Pila's uniform bound applied to all absolutely irreducible components of degree at least two gives \(O_{k,\varepsilon}(N^{(1+\delta)(1/2+\varepsilon)})\) integer points per quotient. Nonreal components contribute only intersections with their conjugates. Summing gives the density-one assertion for \(\delta<1/(2k+1)\). This is a deduction from their 1989 theorem. I did not find an explicit application in the cited literature, and an unqualified claim to first resolution would obscure this consequence. [Bombieri and Pila, Theorem 5](https://doi.org/10.1215/S0012-7094-89-05915-2) · [Pila's statement of the uniform estimate](https://people.maths.ox.ac.uk/pila/alcurves.pdf)
- **Related divisibility questions have different quantifiers.** Ulas fixes \(n\) and sets \(m=n+k\) in §2. The Erdős–Graham monograph also records that adjacent-block question. Zheng, Zhang, Avigad, Tetali, and Welleck take fixed \(n\) and prove that almost every later \(m\) admits some \(1\le k\le m-n\), as requested on p. 66 of the 1977 chapter. A subsequent preprint by Kripner, Rozhoň, Šámal, Šindelář, and Zámečník reports a variable \(k\) for every sufficiently large \(m\). Neither variable-width assertion supplies a bound on the first \(m\) at prescribed \(k\). [Ulas, 2013](https://doi.org/10.1142/S1793042112501497) · [Erdős and Graham, 1980](https://mathweb.ucsd.edu/~ronspubs/80_11_number_theory.pdf) · [Zheng et al., Theorem C.5.1](https://arxiv.org/pdf/2608.16977#page=46) · [Kripner et al., 2026](https://hexagonmath.org/2610.00239v1)
- **Search coverage.** The contemporaneous Zentralblatt review independently identifies the least-\(m\) function. I checked the original chapter, Ulas's §2, the later variable-width results, OEIS's triangular and tetrahedral return entries, and direct primary literature on gaps between divisible polynomial values. The zbMATH reference-text search for the words “Straus On products of consecutive integers” returned three candidates, none stating the fixed-width density bound. The chapter is indexed without a DOI in zbMATH. A Crossref query for the edited volume's ISBN 9780127763507 returned no records. The search supports attribution of the question to the 1977 chapter and comparison with the named results. It cannot establish priority across all literature. [Contemporary review](https://emis.muni.cz/classics/Erdos/cit/38610002.htm) · [zbMATH chapter record](https://zbmath.org/3600098) · [zbMATH reference search](https://api.zbmath.org/v1/document/_structured_search?Reference%20text=Straus%20On%20products%20of%20consecutive%20integers) · [Academic Press volume record](https://iucat.iu.edu/iuc/3967311)
- **Recent problem archives.** I searched the visible titles and short descriptions on all thirty pages of ProbXiv's 597-entry FAR collection for the original chapter title and the name Straus. These fields returned no match. This is a search of index snippets. The primary FAR paper itself explicitly states the variable-width result above. [FAR collection on ProbXiv](https://probxiv.com/collections/far) · [Primary FAR paper](https://arxiv.org/abs/2608.16977)
- **Uniform count for an individual quotient.** The stronger analytic estimate in the companion note counts \(O_F(\log(2q))\) solutions of \(F(m)=qF(n)\) on one dyadic interval of positive large \(n\), for the increasing real branch, when \(q>1\) and \(F\) has at least two distinct complex roots. Searches for uniform counts along asymptotes, local divisibility gaps and two-block polynomial ratios did not turn up this bound. Bombieri–Pila and the later exposition by Bloom and Lichtman supply the real determinant method. The dependence on the quotient alone comes from the near-linear Laurent expansion verified in the companion proof. For \(F(x)=x^d\) and \(q=s^d\), the line \(m=sn\) shows why the root condition is necessary. [Companion proof](counting.md) · [Bombieri and Pila](https://people.maths.ox.ac.uk/pila/Ovals.pdf) · [Exposition of the real determinant method](https://arxiv.org/abs/2312.12890)
- **Catalogue status.** The two requested catalogues list Erdős #931, which concerns equality of prime supports in ordered intervals. ErdősProblems.ai records it as Open. Searches of the catalogues located the adjacent-product problem #389 and related entries, but no independently numbered entry or live status for the 1977 p. 64 first-return question. The primary evidence of its posed status is the original chapter. [Conjectures.io #931](https://conjectures.io/problems/erdos931-erdos-931) · [ErdősProblems.ai #931](https://erdosproblems.ai/wiki/problems/diophantine_problems/E0931) · [Erdős #389](https://www.erdosproblems.com/389)
