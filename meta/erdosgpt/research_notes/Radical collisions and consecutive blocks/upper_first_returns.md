# Short divisibility returns at widths six through twenty-one

Erdős and Straus ask whether, for \(k>5\) and some \(\delta>0\), the first later product of \(k\) consecutive integers divisible by \((n+1)\cdots(n+k)\) starts below \(n^{k-\delta}\) for all, or almost all, sufficiently large \(n\). This note proves the uniform-in-\(n\) upper bound \(O_k(n^{k-1})\) for each of the sixteen widths between 6 and 21. [Erdős and Straus, 1977, p. 64](https://www.renyi.hu/~p_erdos/1977-18.pdf#page=2)

## An interpolation criterion

Write \(A(x,k)=\prod_{\ell=1}^k(x+\ell)\), \(M=(k-1)!\), \(D_i=(i-1)!(k-i)!\), \(C_i=M/D_i\), and
\[
 L_i(x)=\frac{\prod_{\ell\ne i}(x+\ell)}{(-1)^{i-1}D_i},\qquad 1\le i\le k.
\]
The values \(L_i(-\ell)\) are zero except for \(L_i(-i)=1\). At \(n\ge1\), integrality follows directly from
\[
 L_i(n)=(-1)^{i-1}\binom{n+i-1}{i-1}\binom{n+k}{k-i}.
\]

Choose \(F_i=-k+L_i\) for odd \(i\) and \(F_i=-1-L_i\) for even \(i\). Each \(F_i\) maps the points \(-1,\ldots,-k\) into the same set and has positive leading coefficient \(1/D_i\). For fixed \(k\ge3\), all these polynomials are larger than \(n\) and \(O_k(n^{k-1})\) at all sufficiently large \(n\).

**Lemma.** If \(v_p(n+i)\le v_p(C_i)\) for every prime \(p\mid D_i\), then \(A(n,k)\mid A(F_i(n),k)\).

For \(p\nmid D_i\), \(F_i\) has \(p\)-integral coefficients. The grid property shows that \(A(x,k)\mid A(F_i(x),k)\) over \(\mathbb Q[x]\). Monic division places the quotient in \(\mathbb Z_{(p)}[x]\), so its value at \(n\) is \(p\)-integral.

For \(p\mid D_i\), the \(k\) consecutive factors of \(A(F_i(n),k)\) include the endpoint \(L_i(n)\) or \(-L_i(n)\). The other \(k-1\) factors have product divisible by \(M\). Hence
\[
 v_p(A(F_i(n),k))\ \ge\ v_p(M)+v_p(L_i(n))
 =v_p(A(n,k))+v_p(C_i)-v_p(n+i),
\]
which proves the lemma.

## Finite covering computation

For each prime \(p\le k-1\), select \(t_p\in\{1,\ldots,k\}\) maximizing \(v_p(n+t_p)\). For \(i\ne t_p\), the ultrametric inequality gives \(v_p(n+i)\le v_p(i-t_p)\). The convention \(v_p(0)=+\infty\) covers \(i=t_p\) as well. The set of indices that might fail the lemma for this prime is contained in
\[
 B_p(t_p)=\{i:p\mid D_i,\ p^{\,1+v_p(C_i)}\mid(i-t_p)\}.
\]
It remains to verify that no choice of one such set for each prime covers every index. The following maxima count indices in their union, not residue classes of \(n\).

| \(k\) | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 | 21 |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Maximum covered | 5 | 6 | 7 | 8 | 8 | 9 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |

Here is the complete Python 3 certificate. Bit \(i-1\) denotes index \(i\). The update forms every union with a possible choice at the next prime. Removing duplicate masks preserves every possible union.

~~~python
from math import comb, factorial, isqrt

def maximum_covered(k):
    denominators = [factorial(i) * factorial(k-1-i) for i in range(k)]
    binomials = [comb(k-1, i) for i in range(k)]
    possible = {0}
    for p in range(2, k):
        if any(p % d == 0 for d in range(2, isqrt(p)+1)):
            continue
        powers = []
        for coefficient in binomials:
            power = p
            while coefficient % power == 0:
                power *= p
            powers.append(power)
        masks = set()
        for t in range(k):
            bad = 0
            for i in range(k):
                if denominators[i] % p == 0 and (i-t) % powers[i] == 0:
                    bad |= 1 << i
            masks.add(bad)
        possible = {old | new for old in possible for new in masks}
    return max(mask.bit_count() for mask in possible)

expected = [5, 6, 7, 8, 8, 9, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20]
assert [maximum_covered(k) for k in range(6, 22)] == expected
~~~

The maximum is strictly less than \(k\) in every column, so one index \(i\) satisfies the lemma. As only \(k\) fixed polynomials occur at each width, the constructed return has size \(O_k(n^{k-1})\). The separate large-width argument begins at \(k=22\).

## Prior work checked

Interpolation on consecutive nodes with integer values is classical. Petrov and Volkov recall its elementary integrality property. Cégielski, Grigorieff, and Guessarian study globally congruence-preserving maps, and Doyle and Hyde construct rational polynomials compressing long integer intervals in arithmetic dynamics. These works do not state the above product-divisibility estimate. The primary Erdős–Straus source gives quadratic witnesses through width five and then poses the upper question for larger widths. A search for the chapter title together with “interpolation”, “upper bound”, and “least multiple”, and for least divisible simplicial numbers, found no explicit published proof of this upper estimate. This does not certify priority. [Petrov and Volkov](https://arxiv.org/abs/1108.3212) · [Cégielski, Grigorieff, and Guessarian](https://arxiv.org/abs/1506.00149) · [Doyle and Hyde](https://arxiv.org/abs/2201.11707) · [Erdős and Straus](https://old.renyi.hu/~p_erdos/1977-18.pdf#page=2)
