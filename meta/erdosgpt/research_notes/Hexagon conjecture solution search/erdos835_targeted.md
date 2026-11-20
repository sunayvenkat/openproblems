# Erdős 835 targeted investigation

## Can the Witt design provide an explicit full coloring?

### Takeaway
No. The required seven disjoint small Witt systems do not exist: the known maximum is two. This completely blocks k=6, without a new search.

### Cited Findings
- Kramer and Mesner, Intersections among Steiner systems, J. Combin. Theory A 16 (1974), 273–285, explicitly prove that at most two S(5,6,12) systems can be mutually disjoint and that pairs attaining two are isomorphic. [Publisher abstract](https://www.sciencedirect.com/science/article/pii/0097316574900545).
- The same result rules out three disjoint S(4,5,11) systems and bounds disjoint S(3,4,10) systems by five. [Publisher abstract](https://www.sciencedirect.com/science/article/pii/0097316574900545).
- Brouwer's primary Johnson graph table records chi(J(8,4))=6 and 8<=chi(J(12,6))<=9. Thus neither k=4 nor k=6 attains k+1. [Brouwer](https://aeb.win.tue.nl/graphs/Johnson.html).
- A modern primary paper explicitly cites the two-Witt-system maximum and constructs a pair of disjoint systems, but its main result resolves repeated 5-designs into lower-strength designs. Such a lower-strength resolution is not the required seven-system partition. [Bluskov and James, 2017, pp. 76–78](https://luca-giuzzi.unibs.it/ICA/Volumes/80/Reprints/BICA6-Reprint.pdf).

### Inferences
A single Witt system or a pair of disjoint Witt systems is insufficient. The full coloring partitions all 924 six-subsets into seven 132-block Steiner systems, contradicting the maximum-two theorem.

### Gaps
No positive finite witness was found at another value of k.

## What do divisibility, complements, and spectral information actually prove?

### Takeaway
They leave all sufficiently large prime k+1 as viable arithmetic parameters. The standard two-point spectral conditions have an explicit feasible model, so they cannot by themselves produce the requested all-k impossibility proof.

### Cited Findings
- Ma and Tang's primary note excludes every k>2 with composite k+1. [Pinned note](https://github.com/QuanyuTang/erdos-problem-835/blob/7f131832bab5abfc903014ddb61efff21d56ae01/On_Problem_835.pdf).
- The problem statement is present in the primary formal-conjectures source. [Statement](https://github.com/google-deepmind/formal-conjectures/blob/main/FormalConjectures/ErdosProblems/835.lean).
- A separate AI research project has already examined the top-eigenspace root-of-unity formulation, exact pair intersection counts, a feasible two-point SDP model, and the global star/top parity identity. It reports no exclusion for any remaining prime p=k+1>=17 and explicitly labels these deductions author-recorded, not independently reviewed. [Failure map, not a certified theorem premise](https://erdosproblems.ai/wiki/research/erdos_835).

### Inferences
Here are elementary reconstructions, not assertions of novelty:

1. A coloring is equivalent to a partition into S(k-1,k,2k) systems. For each (k-1)-set T, its k+1 extensions form a Johnson clique; each color occurs once.
2. In one class the number of blocks through a fixed j-set is lambda_j=binomial(2k-j,k-j)/(k+1). Put m=k+1. If m is composite choose a prime divisor q<=k and j=k-q. Integrality requires q dividing binomial(m+q-1,q-1), but this binomial is 1 modulo q. Contradiction. If m is prime, every lambda_j is integral, because the numerator binomial(m+t-1,t), 1<=t<m, contains exactly one multiple of m.
3. Let n_s count blocks in one class meeting a fixed block B in s points. Binomial inversion gives n_0=(1+(-1)^k k)/(k+1). For odd k>1 it is negative, impossible. For even k it equals one, forcing complement closure. This yields no exclusion for surviving prime parameters.
4. A proper p-coloring represented by f(B)=zeta_p^{c(B)} satisfies Df=0, where D is the inclusion matrix from k-subsets to (k-1)-subsets. Indeed each star contains all p roots. Conversely vanishing of a sum of p pth roots with nonnegative integral multiplicities forces each root once, by cyclotomic minimality. Thus requiring f in the eigenvalue -k eigenspace with pth-root entries is exactly the original nonlinear problem, not an easier established criterion.
5. All pair-level counts are nonnegative integers for prime p=k+1. They are x_s=binomial(k,s)(binomial(k,s)+(-1)^s k)/p within a class, and y_s=binomial(k,s)(binomial(k,s)-(-1)^s)/p in another class. The congruence binomial(p-1,s)=(-1)^s mod p proves integrality. For 0<s<k, binomial(k,s)>=k proves nonnegativity.
6. The orthogonal projection E onto ker D has entries E(B,C)=(-1)^|B intersect C|/[p binomial(k,|B intersect C|)]. Consequently K=J/p+(p-1)E is PSD, has diagonal one, has zero entries on Johnson edges, and all entries lie in [0,1]. This is a feasible symmetric pair model at every surviving prime. A pairwise semidefinite or spectral contradiction using only these constraints is therefore unavailable.
7. Any ordinary additive p-color rule c(B)=sum_{x in B}w_x in an abelian group of order p fails: every distinct x,y can be exchanged in some Johnson edge, requiring w_x distinct from w_y for 2k>p elements. More complicated algebraic coloring rules need actual verification; a modular-sum heuristic is not a witness.

### Gaps
No higher-order compatibility inequality or root-of-unity obstruction was proved. Complement closure alone, or finding an arbitrary top-eigenspace vector, does not solve the coloring problem. No Hexagon theorem was located that closes this nonlinear gap.

## What is the smallest genuinely open finite case?

### Takeaway
After the known design exclusions, k=16 is the first remaining candidate. Even its necessary derived S(4,5,21) design remains open; a complete 17-color partition would be a much stronger object.

### Cited Findings
- The primary Östergård–Pottonen paper proves that no S(4,5,17) exists and consequently excludes every S(t,t+1,t+13) for t>=4. [Authors' PDF](https://pottonen.kapsi.fi/nonexistence.pdf).
- Cameron's combinatorics notes record the classical Mendelsohn–Hung nonexistence of S(4,5,15), deriving nonexistence of S(9,10,20). [Notes, exercise 2.6](https://cameroncounts.wordpress.com/wp-content/uploads/2016/04/acnotes1.pdf).
- The canonical 835 discussion records the derived-design exclusions at k=10 and 12, and identifies S(4,5,21) as the next open derived-design obstruction at k=16. [Discussion](https://www.erdosproblems.com/forum/thread/835?embed=1).

### Inferences
For k=10, fix five points in one hypothetical S(9,10,20) color class and derive S(4,5,15), impossible. For k=12, fix seven points in S(11,12,24) and derive S(4,5,17), impossible. For k=16, fixing eleven points derives S(4,5,21), for which the cited nonexistence results do not apply.

At k=16 the desired partition has binomial(32,16)=601080390 vertices, 17 color classes each of 35357670 blocks, with 300540195 complementary pairs. A symmetry-restricted search cannot decide unrestricted existence without a separate theorem forcing that symmetry.

### Gaps
This round did not construct a complete coloring and did not prove impossibility for all k. No unconstrained 601-million-vertex search was attempted; it would not be justified as a small finite computation.
