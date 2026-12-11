# A sieve for products of represented divisors

## How often can a collection of divisor sums occur again at the same integer?

### Takeaway

Write \(H=\log(2N)\) and \(D_N=\{a+b:a,b>0,\ a^3+b^3=N\}\). Each sum determines the unordered pair, since \(3(a+b)ab=(a+b)^3-N\). Put \(k=\lceil\log_2(100H)\rceil\). For any \(k\) different positive rational numbers \(r_i\), the number of positive rational \(z\) with **every** \(r_i z\in D_N\) is
\[
                         O\big(H(\log(2H))^2\big).                       \tag{1}
\]
The implied constant is absolute. The rank, the gcds of the summands and the prime factors of \(N\) are unrestricted.

### Cited findings

The relevant general sieve is Croot and Yip's theorem on bipartite Diophantine tuples in bounded intervals. Their Theorem 2.7 includes square values with an unspecified absolute exponent. A square specialization of their underlying Weil and larger-sieve argument gives the explicit exponent in (1). For a multiplicative grid of norms \(n_{ij}=N/(a_{ij}+b_{ij})\), the connection is exact. Write \(n_{ij}=u_i v_j\) in positive integers by making the first row primitive and absorbing its gcd into its row factor. The other row factors are integers by Bézout's identity. Then \(12u_i^3v_j^3-3N^2=(3n_{ij}(a_{ij}-b_{ij}))^2\). [Croot and Yip, Theorems 2.6–2.7 and §6.2](https://doi.org/10.1112/jlms.70499) · [Finite-field bound and Gallagher's inequality, Lemmas 2.5–2.6](https://link.springer.com/article/10.1007/s40993-026-00709-2)

### Inferences

Normalize by one row so that \(r_1=1\), rescaling \(z\). If even one column exists, all reduced \(r_i\) have numerator and denominator at most \((4N)^{1/3}\), since they are ratios of actual integer sums. Every successful \(z\) is an integer in \([1,(4N)^{1/3}]\), and each of the following numbers is a rational square:
\[
                 3\big(4N/(r_i z)^3-1\big)
                    =\big(3(a_i-b_i)/(a_i+b_i)\big)^2.                  \tag{2}
\]
Exclude primes dividing \(6N\), numerators or denominators of the \(r_i\), or the nonzero numerators of \(r_i^3-r_j^3\). The sum of logarithms of excluded primes is \(O(k^2H)\). For any remaining prime \(p\) the three finite nonzero branch roots of each expression (2) are simple and disjoint from those of all others. In particular any nonempty subproduct of the expressions is a nonsquare in \(\overline{\mathbb F}_p(z)\).

Let \(\nu_p\) be the number of allowed residues. Expand the product of the \(k\) quadratic-character indicators. At most \(3k+1\) exceptional residues include zero or one of the roots. For a subproduct of \(j\) functions, multiplication by a square replaces it on nonzero residues by a constant times \(z^{j\bmod2}\prod(4N-r_i^3z^3)\), a square-free polynomial of degree at most \(3j+1\). The complete Weil bound therefore gives
\[
                    \nu_p\le p/2^k+O(k\sqrt p).
\]
Choose \(P=Ck^2H^2\), with a large absolute \(C\), so \(\nu_p\le p/(10H)\) on \([P,2P]\). The excluded primes cost \(O(k^2H/P)=o(1)\) in the sum of \((\log p)/p\) on this interval. The prime number theorem gives total \(\log2+o(1)\). Gallagher's denominator \(\sum(\log p)/\nu_p-\log((4N)^{1/3})\) is therefore \(\gg H\), whereas its numerator is \(O(P)\). This proves (1), absorbing bounded \(N\) into the constant. [Tsang and Yip, §2.2](https://link.springer.com/article/10.1007/s40993-026-00709-2)

For just two multipliers, the product of the two square conditions also gives a genus-two curve after clearing a square denominator. With \(x=N/s\) and a distinct ratio \(r\) of norms, its equation is
\[
 y^2=(12x^3-3N^2)(12r^3x^3-3N^2).
\]
The six roots are simple and disjoint. Each pair of norms in ratio \(r\) gives one distinct rational abscissa. Thus the usual uniformity conjecture for rational points on genus-two curves would give an absolute upper bound for each nontrivial ratio multiplicity. [Caporaso, Harris and Mazur, *Uniformity of rational points*](https://doi.org/10.1090/S0894-0347-97-00195-1) · [Authors' corrections](https://arxiv.org/abs/2012.14461)

### Gaps

An arbitrary large family of represented divisors need not contain many translations of a fixed collection merely by virtue of its cardinality. The last section gives actual smooth inputs on which this combinatorial gap already appears among the locally admissible divisors.

## How many representations can occupy a multiplicative cube?

### Takeaway

A proper multiplicative cube is a set \(T=\{t_0\prod_{j=1}^d t_j^{\epsilon_j}:\epsilon_j\in\{0,1\}\}\) of \(2^d\) distinct positive rationals. If \(T\subseteq D_N\), then
\[
                     2^d\ll H(\log(2H))^3.                               \tag{3}
\]
More generally, if \(D_N\) occupies a fixed fraction \(\delta>0\) of such a cube, then
\[
                |T|\ll_\delta H^{1+\log_2(1/\delta)}(\log(2H))^4.       \tag{4}
\]
This bounds the entire count whenever it is contained in one, or a specified union, of such positively occupied cubes.

### Cited findings

Bipartite shifted-power sieves also apply to ordinary integer multiplicative cubes. Here the independent switches are rational, including swaps of disjoint sets of prime divisors. The height of each row ratio is controlled by the existence of a single occupied column. [Croot and Yip](https://doi.org/10.1112/jlms.70499) · [Bipartite Diophantine tuples and their applications, §1.3](https://link.springer.com/article/10.1007/s40993-026-00709-2)

### Inferences

Split the switches into a row set \(U\) and a column set \(V\). Properness makes all \(|U||V|\) products distinct. In a completely occupied cube, choose \(k\le |U|<2k\); a smaller cube already satisfies (3). The first \(k\) rows constrain all columns by (1), proving (3).

For (4), take \(k^2\le L=|U|<2k^2\), again disposing of smaller cubes directly. Let \(e_v\) be the number of actual rows at column \(v\). If the occupied proportion is at least \(\delta\) then \(\sum_v e_v\ge\delta L|V|\). By discrete convexity, at least \(|V|\binom{\lfloor\delta L\rfloor}{k}\) incidences occur between columns and \(k\)-subsets of occupied rows. Each row set contributes at most the bound in (1). For fixed \(\delta\), the ratio \(\binom{L}{k}/\binom{\lfloor\delta L\rfloor}{k}\) is \(O_\delta(\delta^{-k})\), by taking logarithms of its \(k\) factors and using \(k^2/L\le1\). Multiplying by \(L\) proves (4). This incidence argument also applies to a rectangle with unrelated row and column sets whenever its products are distinct.

### Gaps

The unrestricted problem requires a reason for the *actual* divisors to populate a small number of such rectangles or some different control on the sparse part. Small sets in a high-dimensional cube can have all their nontrivial ordered ratios distinct.

## Which smooth square-free inputs survive the local square test?

### Takeaway

Two unconditional statements apply even when every prime factor splits in the Eisenstein integers.

* If \(A>1\) is fixed and \(Y=(\log X)^A\), among square-free \(N\le X\) with all prime factors at most \(Y\) and congruent to \(1\bmod72\), the mean number of actual positive unordered representations is at most \(X^{-(1-1/A)/3+o(1)}\).
* For any fixed finite set of auxiliary primes there are infinitely many square-free \(N\) with no positive representation, all prime factors \(1\bmod72\), and \(P^+(N)\ll (\log N)^2/\log\log N\), for which at least \(\exp(c\log N/\log\log N)\) distinct \(s\mid N\) pass the real and the full \(\mathbb Z_p\) square test at **every** \(p\mid N\) and every prescribed auxiliary prime. A subfamily of the same exponential order has no repeated nontrivial quotient. If \(A>2\) is fixed, one can instead require all auxiliary \(p\le c_A\log\log N\), with \(P^+(N)\le(\log N)^A\).

### Cited findings

The discriminant test is \(N<s^3<4N\) and \(\Delta_s=(4N/s-s^2)/3=(a-b)^2\). Every split prime in a square-free norm \(a^2-ab+b^2\) can be assigned to one of two conjugate Eisenstein primes. The resulting element determines \(a,b\) up to at most six unit choices. On the selected congruence class, every quadratic transfer elliptic curve \(y^2=x^3+108Ns^3\), even for a false divisor, has negative root number. [Eisenstein factorization and the sign calculation](Occupied%20quadratic%20characters%20on%20square-free%20cube%20sums.md) · [Desjardins on local root numbers](https://doi.org/10.5802/jtnb.1112)

### Inferences

For the first assertion each possible norm \(Q=N/s\) is at most \(X^{2/3}\) and gives at most \(6\cdot2^{\omega(Q)}\) pairs. With \(\sigma=1-1/A>0\), their total number is at most
\[
 6X^{2\sigma/3}\prod_{p\le Y}(1+2p^{-\sigma})=X^{2\sigma/3+o(1)}.
\]
The logarithm of the product is \(O_A(Y^{1-\sigma}/\log Y)=o(\log X)\). Conversely choose \(\lfloor\log X/\log Y\rfloor\) primes in \([Y/2,Y]\) in the indicated fixed progression. The prime number theorem and the elementary binomial coefficient bounds give \(X^{\sigma+o(1)}\) distinct products \(\le X\), proving the claimed mean bound.

Here is a stronger average estimate at the borderline scale \(P^+(N)\asymp\log N\). From any pool of \(m\) split primes in \([Y,2Y]\), take products of exactly \(n\) primes, with \(n/m\to\rho\in(0,1)\), \(n,Y\to\infty\). Any realized norm uses \(j=2n/3+O(n/\log Y+1)\) primes. With \(b(u)=-u\log u-(1-u)\log(1-u)\), its orientation choices give the upper bound
\[
 \frac{\sum_N |D_N|}{\binom mn}\le \exp\{-[b(\rho)-b(2\rho/3)-(2\rho/3)\log2+o(1)]m\}.             \tag{5}
\]
Indeed sum \(6\binom mj2^j\) over the possible \(j\). The exponent in square brackets is positive for \(0<\rho<0.24121688\ldots\). Its second derivative is \(-1/[3\rho(1-\rho)(1-2\rho/3)]\), so the positive zero is unique. Taking the full progression pool makes \(\omega(N)\sim\log N/\log\log N\) and \(P^+(N)\ll_\rho\log N\).

**A parity-counting lemma.** Let \(n\) be even. Given \(m\) labeled vectors in \(\mathbb F_2^n\), choose \(n\) distinct indices uniformly. At a character taking the value \(-1\) on \(w\) of the vectors, its expected value on their sum is
\[
 T(w)=\binom mn^{-1}[u^n](1+u)^{m-w}(1-u)^w.
\]
For every \(w\), one has \(T(w)\ge-(e^{5/2}\sqrt{n/m})^n\). To see this, denote the degree-\(j\) coefficient by \(K_j\) and put \(z=m-2w\). Differentiating the generating function gives \(J_j=zJ_{j-1}-(j-1)(m-j+2)J_{j-2}\), with \(J_j=j!K_j, J_0=1,J_1=z\). Thus \(J_n\) is the characteristic polynomial of a symmetric tridiagonal matrix with zero diagonal and off-diagonal entries \(\sqrt{i(m-i+1)}\). All its zeros lie in \([-2\sqrt{mn},2\sqrt{mn}]\) by the row-sum bound. Since \(n\) is even, a negative coefficient value forces \(|z|\le2\sqrt{mn}\). On the complex circle \(|u|=\sqrt{n/m}\), factor the generating function into \((1-u^2)^{\min(w,m-w)}(1\pm u)^{|z|}\). Its absolute value is at most \(\exp(n/2+2n)\). Cauchy's estimate and \(\binom mn\ge(m/n)^n\) give the assertion.

In particular take two disjoint pools of at least \(10^5 n\) labeled vectors each. Choose \(n\) indices in each pool independently. At every character the product of the two real expected values is at least \(-4^{-n}\): a negative product has a negative factor and the other factor has magnitude at most one. Fourier inversion on \(\mathbb F_2^n\), including the trivial character, shows the two chosen sums coincide with probability at least \((1-2^{-n})2^{-n}\). This holds for every labeling.

**Selecting the prime pools.** Fix a modulus \(M_0\) divisible by 72 and all prescribed auxiliary primes. Given a large even \(n\), take \(Y=C_0 n^2\log n\), where \(C_0\) is a sufficiently large constant depending only on \(M_0\). Partition \([Y,2Y]\) into intervals of length \(W\asymp Y/(20n)\), with \(W\le Y/(10n)\). By the prime number theorem for the fixed progression, one interval contains \(t\gg_{M_0} W/\log Y\) primes \(1\bmod M_0\). The top and bottom quarters of these primes are separated by \(\gg_{M_0} W\): an interval of sufficiently small fixed relative width \(\eta W\) contains at most \(2\eta W/\log(\eta W)\) primes by Brun–Titchmarsh, and \(\log W\sim\tfrac12\log Y\). Subdivide the top quarter into a bounded number of intervals so its most populated part has width less than half this separation. Obtain high and low pools \(\mathcal H,\mathcal L\), each trimmed to \(m=Cn\) primes for a fixed \(C\ge10^6\), by increasing \(C_0\). They satisfy \((\min\mathcal H)^2>(\max\mathcal H)(\max\mathcal L)\). [Montgomery and Vaughan, *The large sieve*, Theorem 2](https://doi.org/10.1112/S0025579300004708)

Each input now has \(2n\) high primes and \(n\) low primes. For a candidate neutral product take \(n\) of its high primes, with product \(s\). The complementary active product \(T=N/s\) has \(n\) high and \(n\) low primes. The separation of pools and the upper width give \(1<s^2/T<4\) for every choice. At \(p\mid T\), \(\Delta_s\equiv-s^2/3\) is a nonzero square since \(p\equiv1\bmod3\). At \(p\mid s\) it is a nonzero square exactly when \((T/p)=1\), because \((3/p)=1\). Fix the \(n\) neutral primes. Label each remaining high or low prime \(q\) by the \(n\) bits of its Legendre symbols \((q/p)\) over those neutral primes. The lemma proves local success for at least \((1-2^{-n})2^{-n}\) of the active choices. At auxiliary primes \(N\equiv s^3\bmod M_0\), so \(\Delta_s\equiv s^2\bmod M_0/3\). The modulus contains 72 and the relevant odd primes. Hensel's criterion therefore supplies integral square roots in every requested completion, including two. The points \((s\pm\sqrt{\Delta_s})/2\) are primitive there.

Summing first over the possible neutral sets and then over all \(\binom m{2n}\binom mn\) inputs, the mean number of true local successes *per input* is at least \((1-2^{-n})2^{-n}\binom{2n}{n}\). In this narrow interval any genuinely represented norm must use exactly \(2n\) primes. In fact \(\log(N/s)=(2/3)\log N+O(1)\), while the logarithm of a product of \(j\le3n\) primes differs from \(j\log(\min(\mathcal L\cup\mathcal H))\) by \(O(1)\). Thus at most \(6\cdot 4^n\binom{2m}{2n}\) inputs have a representation, counting all orientations of all possible norms. Their fraction is at most \(6(16e^2/C)^n\), using \((m/j)^j\le\binom mj\le(em/j)^j\). Deleting those inputs costs at most this fraction times \(\binom{2n}{n}\) in the mean. Some remaining input therefore has \(\gg 2^n/\sqrt n\) locally admissible sums. Here \(\log N\sim3n\log Y\sim6n\log n\). In particular \(P^+(N)\ll_{M_0}(\log N)^2/\log\log N\), and \(\omega(N)\sim\tfrac12\log N/\log\log N\).

For the growing auxiliary range choose a fixed \(2<B<A\) and take \(Y=n^B\). Set \(D=\operatorname{lcm}(72,\prod_{p\le c\log Y}p)\) with \(c>0\) sufficiently small that \(D\le Y^\eta\) for some \(\eta<1-2/B\). Start with primes \(1\bmod72\). Pigeonholing by the narrow interval and by residues modulo \(D\) gives a cell with \(t\gg W/(D\log Y)\) primes in a single unit class. Its middle half creates a gap at least \(D(t/2-O(1))\gg W/\log Y\), since the selected primes are congruent. The extra subdivision of the upper quarter costs \(O(\log Y)\), leaving \(\gg Y/(nD(\log Y)^2)\gg n\) in each pool. If their common residue is \(r\), then \(N\equiv r^{3n}\equiv s^3\bmod D\). All the same arguments apply with \(M_0\) replaced by \(D\); \(2Y\le H^A\) and the auxiliary range exceeds \(c_A\log H\) for large \(n\).

Finally a set of \(L\) positive rationals has a subset of size \(\gg L^{1/3}\) with no repeated nontrivial ordered ratio. Greedily scan in increasing order and adjoin a new value if it introduces no repetition. A rejected \(x\) satisfies \(x/a=b/c\) with three previously accepted elements (the new ratios are distinct and exceed one). If the final size is \(t\), then \(L\le t+t^3\). Applying this to the successful sums proves the simultaneous ratio assertion, even with the stronger genus-two conjectural test above.

In one exact check take the first 24 primes greater than four million congruent to one modulo 2520, and let \(N\) be their product. It has 159 digits. The size interval requires exactly eight neutral primes. There are 367,892 candidates in the real interval, 1,957 pass the local tests at every prime of \(N\) and at \(2,3,5,7\), and the actual count is zero. Greedy selection in increasing order gives 459 local candidates with all 105,111 positive ordered quotients greater than one distinct. [Exact enumeration](../code/check_829_smooth_neutral_patterns.gp)

### Gaps

The examples satisfy the full local square test for the *specified divisor* at every marked prime. They do not impose a global Eisenstein orientation that simultaneously meets unit-ratio character tests at every Eisenstein prime. The earlier construction imposes such orientation tests for many character orders at larger prime factors. The new estimate (1) constrains actual configurations on every input, and (5) controls mean counts on smooth populations. Neither gives a uniform polylogarithmic bound on the exceptional square-free integers. [Complementary orientation construction](growing%20character%20orders%20on%20one%20primitive%20fiber.md)
