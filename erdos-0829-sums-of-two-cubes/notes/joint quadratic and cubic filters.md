# How many divisors survive the quadratic and cubic tests?

Write \(R_*(N)=\#\{(x,y)\in\mathbb Z_{>0}^2:x^3+y^3=N,\ \gcd(x,y)=1\}\). The open target is \(R_*(N)\ll(\log(2N))^C\) for one absolute \(C\). Two contrasting results below locate what the prime-factor tests can prove on a single square-free input. Square-freeness makes every integral representation primitive.

## Simultaneous failure of the quadratic and cubic filters

**Theorem.** For some absolute \(c>0\) there are infinitely many square-free \(N\), all of whose prime factors are \(1\bmod72\), with \(R_*(N)=0\) and at least \(\exp(c\sqrt{\log N})\) **distinct divisors** \(s\mid N\) having all the following properties.

* \(N<s^3<4N\), the real interval for a distinct positive pair with sum \(s\).
* The equation with that exact \(s\) and \(N\) has a primitive integral solution over \(\mathbb Z_\ell\) at every \(\ell\mid N\) and every prime \(\ell\le c\sqrt{\log N}\).
* Every orientation of the prime factors of \(N/s\) passes both the entire [Eisenstein quadratic graph](Eisenstein%20quadratic%20graph%20of%20a%20fixed%20fiber.md) and the [cubic matrix](cubic-residue-matrix.md). In fact both matrices vanish on these inputs.

Here the divisors of \(N\) are ordinary integers and the residue symbols are those of their actual prime factors. In the construction \(\omega(N)\asymp\sqrt{\log N}\), with primes of size \(\exp(\Theta(\sqrt{\log N}))\). This leaves open the denser case in which the largest prime factor is a fixed power of \(\log N\).

### A joint pair of sixth-power tests

Let \(K=\mathbb Q(\omega)\), \(\omega^2+\omega+1=0\). At a split rational prime \(q\) choose an Eisenstein prime generator \(\pi_q\), so \(q=\pi_q\bar\pi_q\). For distinct primes \(p,q\equiv1\bmod36\), declare \(p\sim q\) when \(\pi_q,\bar\pi_q\) are both sixth powers in the residue field at one prime above \(p\). Conjugation gives the same condition at the other prime. All six Eisenstein units are sixth powers modulo \(p\), making the edge independent of the chosen generators. The edge condition is symmetric. For its quadratic part use generators \(1\bmod4\) and quadratic reciprocity in \(K\), as established in the graph note. For its cubic part use primary generators and cubic reciprocity in \(K\). The changes of generators between the two normalizations have no effect. [Selmer, §9.1](https://archive.ymsc.tsinghua.edu.cn/pacm_download/117/5734-11511_2006_Article_BF02395746.pdf)

For arbitrary subsets \(A,B\) of such primes up to \(Y\), including overlapping sets, the number \(E(A,B)\) of ordered edges satisfies
\[
 \left|E(A,B)-\frac{|A||B|}{36}\right|\ll Y^{2-1/8}. \tag{1}
\]
Here is a direct application of Smith's bilinear theorem with \(F=\mathbb Q\), \(K=\mathbb Q(\omega)\), \(e_0=6\) and \(V_0=\{2,3,\infty\}\). In Smith's notation \(K(V_0)\) is the maximal exponent-six abelian extension of \(K\) unramified outside \(V_0\). Set
\[
 T_q=K(\pi_q^{1/6},\bar\pi_q^{1/6}).
\]
This field is Galois over \(\mathbb Q\). The valuations at the two primes over \(q\) prove that its Kummer group over \(K\) is \((\mathbb Z/6)^2\). They also give \(T_q\cap K(V_0)=K\). Indeed inertia at \((\pi_q)\) acts through all six roots of \(\pi_q^{1/6}\) and fixes \(\bar\pi_q^{1/6}\), since adjoining a prime-to-\(q\) root of a local unit is unramified. Conjugate inertia supplies the other coordinate. Thus every nontrivial quotient of this group ramifies above \(q\).

The extension \(T_q\) is contained in \(K(V_0\cup\{q\})\). On the Galois group of the latter over \(\mathbb Q\), define a real class function to be zero outside the subgroup fixing \(K\). Inside that subgroup take \(\mathbf 1_{\{\sigma|_{T_q}=1\}}-1/36\). Its mean on every coset of the group fixing \(K(V_0)\) is zero by the intersection calculation, so it is tempered in Smith's terminology. For \(q\in B\) use this function, and use the zero function at all other primes. On \(p\in A,\ p\ne q\), its Frobenius value is \(\mathbf1_{p\sim q}-1/36\). Smith's Theorem 5.8 bounds the sum over \(p\le Y\) of the absolute inner sums by \(O(Y^{2-1/8})\), since \([K:F]=2\). Omitting \(p=q\) costs at most \(O(Y)\). This proves (1) uniformly in the subsets. [Alexander Smith, Definition 5.7 and Theorem 5.8, pp. 40–41](https://arxiv.org/pdf/2207.05674#page=40)

### Many mutually compatible primes of comparable size

Let \(z=b\log Y\) for a sufficiently small absolute \(b>0\) and put \(H=\operatorname{lcm}(72,\prod_{\ell\le z}\ell)\), the product being over primes. The prime number theorem gives \(H\le Y^{2b}\) for large \(Y\). In \([Y/2,Y]\) there are \(\gg Y/\log Y\) primes splitting completely in the fixed Galois field \(\mathbb Q(\zeta_{72},\sqrt[4]{-3})\), by Chebotarev. Retain one common residue class \(r\bmod H\) by pigeonhole, then partition \([Y/2,Y]\) into \(O(\log^2Y)\) intervals of multiplicative width at most \(1+1/\log^2Y\). For small \(b\), some subinterval contains a pool \(S_0\) of size \(\ge Y^{1-1/128}\). The residue \(r\) is a unit modulo \(H\). Every member is \(1\bmod72\) and \(-3\) is a fourth power modulo \(p\). The quadratic diagonal entry from \(\bar\pi_p\bmod\pi_p\) vanishes by the spin identity in the quadratic graph note. The cubic self-symbol vanishes by cubic reciprocity with the conjugate, as in the matrix note. [Thorner and Zaman, Theorem 1.1, applied to a fixed field](https://msp.org/ant/2019/13-5/ant-v13-n5-p02-s.pdf)

If a current pool \(S\subseteq S_0\) has \(|S|\ge Y^{31/32}\), at least half of its members have \(\ge |S|/72\) neighbors within \(S\), for sufficiently large \(Y\). In fact taking \(B=S\) and \(A\) equal to the bad members in (1) gives \(|A||S|/72\ll Y^{2-1/8}\), hence \(|A|/|S|=o(1)\). Choose such a vertex and retain its neighbors. For fixed sufficiently small absolute \(c_0>0\), e.g. \(c_0=1/(128\log72)\), this can be repeated \(h=3\lfloor c_0\log Y/3\rfloor\) times, always retaining at least \(Y^{31/32}\) candidates before choosing a vertex. It gives at least \((Y^{31/32}/2)^h/h!\ge Y^{9h/10}\) distinct \(h\)-cliques for all sufficiently large \(Y\).

Each clique gives a distinct square-free product \(N\) between \((Y/2)^h\) and \(Y^h\). At most \(Y^{2h/3}\) positive integers up to \(Y^h\) are positive cube sums, by counting the possible coordinate pairs. Their proportion among these clique products tends to zero. In particular the construction produces infinitely many \(N\) with \(R_*(N)=0\).

### Exponentially many distinct candidate sums on each product

All off-diagonal Eisenstein quadratic and cubic residue symbols between the prime generators of a clique are trivial. The self-symbols, units and \(\gamma_i=(p_i-1)/3\bmod3\) also have the required trivial values. Thus the quadratic and cubic tests allow every ternary prime word.

Write \(m=h/3\). For each \(m\)-element subset \(S\) of the primes use \(s=\prod_{p\in S}p\). In every partition into three equal sets, the product of the three candidate sums is \(N\), so at least one exceeds \(N^{1/3}\) strictly since \(N\) is not a cube. Every subset occurs equally often in those partitions. Therefore at least \(\binom hm/3\) distinct \(s\) satisfy \(s^3>N\). Each satisfies \(s^3/N\le(1+1/\log^2Y)^h<4\). Since \(h\asymp\log Y\) and \(\log N\asymp h\log Y\), the lower bound is \(\exp(\Omega(\sqrt{\log N}))\).

The exact discriminant for this \(s\) is \(\Delta_s=(4N/s-s^2)/3\), an integer. At \(p\mid s\) it reduces to \(4(N/s)/3\), a unit square since \(3\) is square and the other primes are sixth powers modulo \(p\). At \(p\mid N/s\), it reduces to the unit square \(-s^2/3\) since \(-3\) is square. Hensel's lemma gives roots at those primes. For \(\ell\le z\), common residues \(p\equiv r\bmod H\) and \(h=3m\) give \(N\equiv r^{3m}\equiv s^3\bmod H\). Hence \(\Delta_s\equiv s^2\bmod H/3\), where \(H/3\) is divisible by 8, by 3 and by every \(5\le\ell\le z\). Thus \((s\pm\sqrt{\Delta_s})/2\) are integral locally, including at two. Primitivity follows from \(v_\ell(N)\le1\). Since \(\log N\asymp(\log Y)^2\), this covers all \(\ell\le c\sqrt{\log N}\) for some absolute \(c>0\).

The multiquadratic field generated by the square roots of all these \(\Delta_s\) is totally real and splits completely at every prime just tested. On the unrepresented clique products none of the generators \(\Delta_s\) has trivial rational squareclass. This conclusion makes no assertion about linear independence among those squareclasses.

**Tradeoff with the local search range.** The same proof works for any multiple of three \(h\) with \(3\le h\le c_0\log Y\). There are unrepresented products with \(\log N\asymp h\log Y\), at least \(\binom{h}{h/3}/3\) candidate sums, and local solubility for all \(\ell\le c_1\log N/h\) as well as for \(\ell\mid N\). The clique count and the estimate for the proportion represented are uniform in this range. In particular, for every fixed \(A>0\), choosing \(h\) to be a sufficiently large \(A\)-dependent multiple of \(\log\log Y\) (rounded to a multiple of three) leaves at least \((\log N)^A\) distinct candidates even after testing all \(\ell\le c_A\log N/\log\log N\), where \(c_A>0\) can depend on \(A\). The two full prime-factor character tests continue to allow every orientation.

**A numerical instance of the character obstruction.** Take \(N=386671044746017=71209\cdot72937\cdot74449\). Eisenstein generators \(a+b\omega\) and their roots \(r=-a/b\bmod p\) are \((303,103,11750)\), \((296,63,61355)\), \((315,152,40651)\), respectively. For each prime, replace \(\omega\) by \(r\) and evaluate each generator of the other primes and each of their conjugates. All twelve values have \((p-1)/6\)-th power \(1\bmod p\); the three conjugate self values are \(503,529,478\) and also have this power equal to one. The only divisors in the positive real interval are \(72937\) and \(74449\). Their discriminants \(5295316465\) and \(5077476577\) have integer square roots rounded down \(72768\) and \(71256\), respectively, and neither is a square. Thus every orientation passes the two character systems and \(R_*(N)=0\).

## Ordered asymmetric cubic symbols can force a unique candidate

Let \(p_1<\cdots<p_h\) all be \(1\bmod9\), and \(N=\prod p_i\). Suppose the primary primes above the \(p_i\) can be chosen so the rational cubic-character exponents \(c_i(p_j)\) are constant \(a\) for \(i<j\), and constant \(b\ne a\) for \(i>j\). Then for \(3\mid h\),
\[
 R_*(N)\le 2\left\lfloor(4p_h/p_1)^{1/3}\right\rfloor. \tag{2}
\]
In particular, if \(p_h<2p_1\) then at most one unordered positive pair exists, even though the cubic kernel has dimension \(h/3\).

Every primitive word \(w\) satisfies \(Mw=0\) because \(\gamma=0\). The transpose convention is important here. With indices starting at 1,
\[
 (Mw)_i=a\sum_{j<i}w_j+b\sum_{j>i}w_j-[(h-i)a+(i-1)b]w_i.
\]
Put \(c=b-a\). Subtract consecutive equations to get
\[
 [ha+(i-1)c]w_i=[ha+(i+1)c]w_{i+1}. \tag{3}
\]
For \(3\mid h\) this forces \(w_{3j+2}=0\) for \(0\le j<h/3\), and \(w_{3j+1}=-w_{3j}\) for \(1\le j<h/3\). The remaining boundary relation is \(a w_1+b w_h=0\), from the first row. These conditions suffice by (3), giving the asserted dimension. Hence \(D_0=\prod_{0\le j<h/3}p_{3j+2}\) divides every \(s=x+y\). The disjoint intervals containing the consecutive triples give
\[
 \frac{N}{D_0^3}
 =\prod_j\frac{p_{3j+1}p_{3j+3}}{p_{3j+2}^2}
 \le\prod_j\frac{p_{3j+3}}{p_{3j+1}}\le\frac{p_h}{p_1}.
\]
Therefore \(s/D_0\le(4p_h/p_1)^{1/3}\); each integer \(s\) determines at most one unordered pair by the discriminant formula. If \(h\ge2\) is arbitrary, (3) always forces \(w_i=0\) at every \(i\equiv 2-ha/c\bmod3\), using the preceding or following difference at the endpoints. For this \(D_0\), each full consecutive triple contributes at most \((p_{3j+3}/p_{3j+1})^2\) to \(N/D_0^3\), and the at most two remaining primes contribute at most \(p_h^2\). Thus smooth inputs in this ordered asymmetric class satisfy a pointwise logarithmic power bound for all \(h\) whenever \(p_h\le(\log(2N))^A\) with fixed \(A\).
