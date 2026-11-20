# Erdős 677: exact interval-LCM audit

Checked 15 November 2026. **No complete solution or counterexample was obtained.** No computation remains running. The bounded experiments below are not a resolution of the universal statement.

## Exact open target

[Conjectures.io](https://conjectures.io/problems/erdos677-erdos-677) still lists the target as open, with no proof or counterexample attempts. Its pinned source type, SHA-256 `d8b4d613ce4725ad35aa8fcd437a819ff7a65c62b0e6b2d4c7d4d7e6f3790f22`, is

\[
\forall m,n,k\in\mathbb N,\quad k>0,\ m\ge n+k
\Longrightarrow M(m,k)\ne M(n,k),
\qquad M(n,k)=\operatorname{lcm}_{1\le i\le k}(n+i).
\]

[Pinned Lean source](https://github.com/google-deepmind/formal-conjectures/blob/7d1a8c9912747679d0093f6d1216420c33ee5ffa/FormalConjectures/ErdosProblems/677.lean). The supplied examples have different lengths: `[5,6,7]` versus `[14,15]`, and `[4,5,6,7]` versus `[20,21]`. Their common LCMs are 210 and 420. They do not refute this target. Adding endpoints is legitimate only if every added integer divides the common LCM; the nearest extensions of these examples do not do so.

## The 2024 resolution concerns problem 678

[Cambie, arXiv:2410.09138](https://arxiv.org/html/2410.09138v1), Theorem 1, proves that for every fixed `C>=1` and all sufficiently large `k`, there exist `0<x<y`, `y>x+k`, for which

\[
\operatorname{lcm}(x,\ldots,x+k-1)
>C\operatorname{lcm}(y,\ldots,y+k).
\]

This compares lengths `k` and `k+1` and gives an inequality. It supplies no equality collision of the same length. Its stronger additive-length conclusion is conditional on its Question 3 about short intervals meeting thin CRT boxes. Question 3 is not established by the paper.

## Hexagon frameworks actually read

The saved 999-work metadata archive was searched for LCMs, consecutive integers, valuations, squarefree kernels, block products and covering systems. No exact interval-LCM injectivity theorem was found. Two closest primary PDFs were read directly:

* [2611.00310v1, Joint distribution of factorial units and valuations in translated intervals](https://hexagonmath.org/abs/2611.00310v1), [PDF](https://hexagonmath.org/pdf/2611.00310v1). Theorem 1.1 fixes a finite prime set `P`, positive valuation moduli `r_p`, unit moduli `p^{b_p}`, and an index modulus `Q`. It counts simultaneous factorial valuation and unit residues in every translated interval, with `O(N^{1-delta})` error and constants depending on those fixed parameters. It concerns factorial residues, not equality of maximal prime valuations in two intervals. The paper explicitly forbids allowing its local parameters to grow with the counting interval. Local copy: `hexagon-factorial-distribution.pdf`, SHA-256 `2aa26070ded31fb12712d6f9af7ff4e1984430baf27c2f88cfb4b596a68857f8`.
* [2610.00660v1, Computing Jacobsthal's Function on Primorials](https://hexagonmath.org/abs/2610.00660v1), [PDF](https://hexagonmath.org/pdf/2610.00660v1). Its exact residue-cover methods, parity compression, canonical survivor boards and descending endpoint pruning are suitable for finite arithmetic searches. Theorem 2.1 requires that a longer covering has already been excluded; endpoint pruning without that premise would discard possible coverings. A CRT covering forces selected divisibilities but does not constrain every new prime divisor of the resulting integers. Its primorial-specific upper bounds cannot be applied to arbitrary prime sets. Local copy: `hexagon-jacobsthal.pdf`, SHA-256 `dc23e42664a8f524cb6773013244ac134c6efcb52a0418b68370de22ad5bad36`.

The finite digit and residue-covering machinery is a genuine methodological connection, but **there is currently no proved Hexagon implication to the full target**. In particular, satisfying all conditions at a fixed set of primes is insufficient: if `A_p=floor(log_p k)` and `Q` is divisible by each `p^{A_p+1}`, choose both starts to be multiples of `Q`. Every selected prime then has exactly the same maximum valuation `A_p` in both length-`k` blocks, regardless of the new primes outside the selected set. Disjoint such blocks exist arbitrarily far out. This observation excludes a proposed proof based solely on finitely many fixed-prime congruence obstructions; it is not an LCM collision.

## Exact periodic defect

[Farhi--Kane, New results on the least common multiple of consecutive integers](https://cseweb.ucsd.edu/~dakane/lcm.pdf), [arXiv:0808.1507](https://arxiv.org/abs/0808.1507), studies

\[
g_j(a)=\frac{a(a+1)\cdots(a+j)}{\operatorname{lcm}(a,\ldots,a+j)}.
\]

For our target the defect is `g_{k-1}(n+1)`. The paper proves exact periodicity; its least period is the product over `p<=j` of `p^{floor(log_p j)}`, omitting a factor precisely when `v_p(j+1)>=floor(log_p j)`. Periodicity gives finitely many coefficient ratios for each fixed `k`, but the corresponding equations in two starts remain Diophantine curves. It does not imply injectivity across different residue classes.

## The precise remaining three-site system

[Danesh--Bianchetti, Prime-Power Transport and a Three-Site Reduction, 2026](https://ijmttjournal.org/archive/IJMTT-V72I9P101), [PDF](https://ijmttjournal.org/public/assets/volume-72/issue-9/IJMTT-V72I9P101.pdf), explicitly states that 677 remains open. Local copy `prime-power-transport.pdf`, 33 pages, SHA-256 `99f3db586d45c66f87280a78466b191892a030ef4577309297acd6061aab5f3f`. The exact algebraic reductions below were checked from its displayed identities; its separate computational certificates for complete small-length subcases were not independently rerun here.

Suppose a collision exists. Write

\[
P_k(n)=\prod_{i=1}^k(n+i),\quad
\lambda_k=\operatorname{lcm}(1,\ldots,k),\quad
B_k=k!/\lambda_k,\quad Q_k=\lambda_k/k.
\]

The defect is `P_k(n)/M(n,k)=B_k E_k(n)` with `E_k(n)|Q_k`. Cancelling the two defects produces coprime integers `1<=a<b`, `ab|Q_k`, satisfying

\[
aP_k(m)=bP_k(n).
\]

Put `d=m-n`, `h=gcd(d,b-a)`, `d0=d/h`, `D=(b-a)/h`, and

\[
\mu_i=D(n+i)-a d_0.
\]

The paper's Proposition 11 proves

\[
0<\mu_i<b(k-1)d_0,\quad
\mu_j-\mu_i=D(j-i),\quad
\gcd(\mu_i,D)=1,\quad
\gcd(\mu_i,\mu_j)\mid |j-i|,
\]

and the **exact**, not merely divisibility, condition

\[
\prod_i\mu_i
=ab d_0^2\sum_{s=0}^{k-2}
\left(\sum_{\nu=0}^s a^\nu b^{s-\nu}\right)
d_0^s e_{k-2-s}(\mu_1,\ldots,\mu_k).
\]

For each prime dividing `ab d0^2`, choose an index where `v_p(mu_i)` is maximal. Let `nu_p=v_p(ab d0^2)`, `alpha_p=v_p((i-1)!(k-i)!)` for that owner, and extract

\[
J_i=\prod_{p\text{ assigned to }i}p^{\max(0,\nu_p-\alpha_p)},
\qquad C=\prod_p p^{\min(\nu_p,\alpha_p)}.
\]

Then `J_i|mu_i`, the nontrivial `J_i` are pairwise coprime, and

\[
ab d_0^2=C\prod_iJ_i,\qquad C\mid(k-1)!.
\]

An active site means **`J_i>1`**, not merely a nontrivial diagonal packet in the original transport. These counts must not be interchanged.

At two active sites `r,s`, writing `mu_r=J_r x`, `mu_s=J_s y` gives the bounded integer cofactor

\[
xy<\frac{Cb(k-1)^2}{a}.
\]

Consequently `sqrt(mu_r mu_s)/d0` lies in a fixed finite square-root spectrum. The slope limit `zeta`, uniquely defined by `a(zeta+b)^k=b(zeta+a)^k`, has irrational square for `k>=3`. Their positive separation bounds `d0` effectively. The source's exact certificates eliminate the at-most-two-site regime for `k=5,6`.

At **three** active sites, with cofactor product `xyz`, the same argument gives only

\[
xyz<\frac{Cb^2(k-1)^3}{a}\,d_0.
\]

Thus the integer cofactor spectrum grows with the gap. The finite-spectrum proof cannot simply be iterated. Even replacing it by rational approximation to `zeta^3` gives a moving denominator; irrationality alone supplies no contradiction.

The active-site constraints must also coexist with the **original transport**. Each maximal prime power `p^{v_p(L)}` is assigned to one lower owner `i` and one upper owner `j`; their pairwise coprime packets satisfy `W_ij|(d+j-i)` and

\[
n+i=x_i\prod_jW_{ij},\quad
m+j=y_j\prod_iW_{ij},\quad
x_i,y_i\mid(i-1)!(k-i)!.
\]

At least one occupied packet has `i!=j`; otherwise the common LCM would divide `d`, while `m+1>d` divides that LCM. For the subpacket `H_ij` of maximal prime powers greater than `k`, the quadratic lift is

\[
H_{ij}^2\mid bA_i(n+i)-aA_j(m+j),
\qquad A_i=(-1)^{i-1}(i-1)!(k-i)!.
\]

The source further gives exact valuation saturation after fixed factorial charges. These necessary conditions alone do not certify equality: both full block LCMs must still agree. The remaining universal task is precisely the coupled **three-or-more active sites plus moved transport** regime, for arbitrary `k`. Resolving seven genus-two curves would settle only `k=5`, not the complete listed target.

## Actual bounded experiments

`lcm_scan.py` first self-checks its exact two-stack aggregate-LCM queue against direct LCMs. It checked all interval starts `1..50000` for lengths `1..64`: 3,200,000 exact windows in about 4.4 seconds, with no disjoint equal-length collision. Some equal values belong to overlapping windows. `lcm_scan_results.json` records the complete run. Stronger public scans exist; this was an immediate independent sanity check and was not extended.

A second, genuinely different finite enumeration covers **all starting points** for a bounded gap. Write `a=n+k`. A collision requires

\[
a\mid\operatorname{lcm}(d-k+1,\ldots,d),\qquad
a+d\mid\operatorname{lcm}(d,\ldots,d+k-1).
\]

For each prime power of an endpoint, an owner in the opposite block forces that power to divide one of the displayed positive differences. Enumerating every divisor of the first LCM and testing the second divisibility is therefore complete for fixed `(k,d)`. Every survivor is then tested using the **original** two LCMs. This is an endpoint specialization of the paper's Proposition 16; no novelty is claimed for the lemma.

`lcm_endpoint_search.py` self-checks its factorization/divisor enumeration and caps time only **between complete gap cases**. The actual completed ranges and exact original-LCM checks are:

| k | All gaps covered | Original pairs tested | Largest second endpoint tested |
|---|---:|---:|---:|
| 5 | 5..11729 | 406857 | 41920454513 |
| 6 | 6..5251 | 277018 | 56347902198 |
| 7 | 7..2707 | 221650 | 117415863840 |
| 8 | 8..1424 | 156464 | 2960183503498 |

No equality occurred. `lcm_endpoint_results.json` is the machine-readable record. The pass took about 32 seconds and finished. This excludes every start for those gaps, including some starts beyond the published raw scans, but remains a bounded-gap partial result.

## Decision and exact next threshold

No more raw or endpoint scans were launched after the source audit. The currently read Hexagon theorems do not control the unbounded prime support required by the three-site system. A viable new step must either (1) prove a uniform incompatibility of that exact active-site system with the moved-packet identities, retaining all carry conditions; or (2) construct and verify a complete same-length LCM equality. Merely completing the seven `k=5` curves, extending a bounded gap range, finding unequal lengths, or solving finitely many prime congruences would not complete the user's goal.
