# Round state: Hexagon fresh cross discipline routes

## Active full objective

Genuinely NEW COMPLETE solution of a live-open conjectures.io problem using published Hexagon groundwork. Known solved targets, partials, equivalent conjectures, reductions and restricted obstructions do not count. **ACTIVE / UNACHIEVED.** Previous/current turns are PROGRESS, not complete or blocked. No originality/priority audit established novelty. Live cards for 65(ii) and 873 were checked open/no accepted work; no exhaustive absence-of-later-resolution theorem is claimed.

Report: [Hexagon fresh cross discipline routes.md](../../reports/Hexagon%20fresh%20cross%20discipline%20routes.md).

## Graph target and completed reductions

- [65(ii)](https://conjectures.io/problems/erdos65-erdos-65-parts-ii): every simple n-vertex G with n>=2a and e(G)=a(n-a) has s(G)>=S_a=sum_(j=2)^a 1/(2j). s counts DISTINCT simple-cycle lengths once. a=1 trivial.
- Equivalent >= edge formulation for ALL graphs follows by surplus-edge trimming. Trimming an extracted 2-connected block may lose connectivity; use >= threshold when applying the connected reduction.
- September primary 2609.26401v1 Theorem 1.2 covers sufficiently large SMALLER PART a, not every fixed a at large n. No explicit threshold or finite order reduction extracted.
- Hexagon 2611.00028v1 Sections 2/4 supply precise classical Brandt and Erdős–Gallai statements and block weights b_i-1. Original classical proofs were not reread; relevant statements checked in the primary sources.
- Uniform small-order cap: if b<=2a-1 and s(H)<S_a, then e(H)<=a(b-1)/2. Otherwise Mantel/Brandt/circumference force lengths 3..a+1, whose harmonic sum exceeds S_a (excess D2=1/12, increasing in a).
- Join components by bridges, preserving cycle spectrum. Sum block weights n-1; potentials a(b_i-1)-m_i force a bad genuine block B with |B|>=2a and e(B)>=a(|B|-a). Never add block harmonic masses, since repeated lengths count once globally.
- Independently strengthened minimal fixed-a counterexample: n>=2a+1, delta>=a+1, 3-connected. Vertex deletion proves delta bound. General separator identity sum Delta_i=Delta+(t-1)(e(S)+a(a-|S|)) applies for |S|<=a ONLY when every augmented piece has >=2a vertices. For a 2-cut that order condition follows automatically from delta and the small cap, yielding 3-connectivity.
- No order bound N(a), full small-a harmonic theorem or deficient finite graph. The infinite 3-connected sparse class remains.
- Dense Hexagon Theorem 2 does NOT apply to exact a=2 density at any n: threshold-(2n-4)=floor((n-6)^2/4)+ell-4>0 for ell=6..10. Hamiltonicity/nonbipartiteness/order assumptions cannot repair the edge gap.
- C6 refutes only the attempted all-a extension of the September WEAKER edge threshold, not 65(ii): at n=6 a=2 it has 6 edges but true target threshold is 8.

## Algebraic cover diagnostics

- Four subdivision insertions in any simple 4-regular N-vertex graph give n=N+4,m=2N+4=2(n-2), exact a=2 comparison. At most four original edges affected.
- Abelian Cayley with four distinct generators +/-a,+/-b: N translated square representations, each edge in two; N>8 leaves a C4 after four insertions. Representation count does not assume translated cycle sets distinct.
- Nonabelian generated group ord(a)=ord(b)=5, ord(ab)=r, N>max(20,4r): left-coset alternating cycles partition all edges into N/r C_(2r), and a-edges partition into N/5 C5. For 2<=r<=10 untouched lengths give 1/5+1/(2r)>=1/4. No general cover classification.
- independent_cover_check.py/json: fresh implementation/no producer imports, PASS. Heisenberg F5 order125, edges250, generator/product orders5, 25 edge-disjoint C10, 25 a-generator C5, all125 elements generated. After four insertions129 vertices/254 edges, at least21 untouched cycles per collection, mass>=3/10. Abelian F5²:25 square representations,50 edges,two reps per edge. No enumeration of all groups or subdivision choices; uniform conclusion follows analytically.

## Arithmetic target: exact four-way equivalence, NOT solution

- [873](https://conjectures.io/problems/erdos873-erdos-873): for EVERY positive strictly increasing A and epsilon>0, exists k with F(A,X,k)<X^epsilon for EVERY real X>0. F counts consecutive starts with WHOLE k-term LCM<X. No constant/eventual-X qualifier. k=0 formally allowed but impossible witness (empty LCM1 gives infinitely many starts at X>1).
- For k,N>=1 define P_k(N): maximum number of disjoint closed numerical spans each carrying k distinct positive integers with their WHOLE LCM<=N. All witness entries<=N; finite maximum/empty packing allowed.
- Exact inequalities P_k(N)<=sup_A F(A,N+1,k)<=kP_k(N). Lower bound concatenates numerically disjoint witness blocks; upper bound splits good starts modulo k. Consecutive windows preserved; no pairwise-LCM replacement.
- beta_k=limsup_(N→infinity,N>=2) log(max(1,P_k(N)))/logN; in[0,1], nonincreasing. FULL873 iff lim_k beta_k=0.
- Converse diagonalization uses ONE sequence and fixed epsilon: if beta>0 take c=beta/2,epsilon=beta/4; stage j uses arbitrarily large P_j(N)>N^c, discards <=B spans starting at/below old prefix max B, appends remaining original blocks unchanged above B. For each fixed k, stages j>=k provide violating consecutive good k-windows in that same A. No translation/scaling of LCM witnesses.
- Forward implication handles exact all-real-X quantifiers via N=ceil(X)-1, then eventual exponent delta<epsilon. Choose larger K>=max(k,ceilX0) to kill all finite X<X0 using a_(i+K-1)>=i+K>=K; F decreases with window length. Constants/finite thresholds absorbed only AFTER a true smaller exponent estimate.
- Uniform relative assertion U_rho: exists finite C_rho for all integers L>=2 and reals u>=1, bounding divisors of L in CLOSED [u,u+u L^-rho].
- U failure gives for each fixed k arbitrarily large clusters with k divisors, first alpha/span<=alpha L^-rho. T=floor(L^rho/2) positive integer dilates have strictly disjoint spans, LCM<=TL. Thus P_k(TL)>=T and beta_k>=rho/(1+rho).
- U holding: choose k>C_rho,k>=2. Each witness span [u,v] has v-u>uN^-rho, logarithmic length>log(1+N^-rho). Summing disjoint log spans in[0,logN] gives P_k(N)<=logN/log(1+N^-rho)<=2N^rho logN. Hence beta_k<=rho.
- Exact normalization: U for every rho iff Letendre2503.12146v1 Conjecture1 for EVERY eta>0: uniform divisor cap in CLOSED [sqrtM,sqrtM+M^(.5-eta)]. Relative cluster first divisor u|L, q=L/u, M=L²; qd|M since M/(qd)=u(L/d), starts exactly sqrtM=L, width<=M^(.5-rho/2). Converse sqrt cluster width<=first divisor*L^-eta. L=1/empty clusters harmless.
- **FULL873 iff beta→0 iff all U_rho iff Letendre Conjecture1.** That source statement is UNPROVED. Proposition1 proves shorter theta²-scale intervals only; no rename/optimization supplies the conjectured cap. No exact-live886 equivalence is claimed/needed.
- Historical central-binomial/equal-degree product family is ALREADY Erdős–Szemerédi1980 printedp122, withdrawn novelty. It is not a full target counterexample.

## Prime incidence bridge and verification limits

- Hexagon2610.00349v1/00358v1 control prime-cover ADJACENCY spectrum. Exact divisor incidence is Z_N=prod_(p<=N)(I-S_p)^-1 for commuting nilpotent oriented prime shifts. Whole common-multiple tensor T_(N,k)=floor(N/LCM(a1,...,ak)); k2 Gram is Z^T Z. These identities do NOT give the missing ordered all-orders estimate.
- Extend positive columns a>N by ZERO; original windows containing such entries are bad. At N=0 no positive k>=1 window good. Logs only N>=2.
- Bounded prime-path lifts fail even for k=2 and k=6 at square-root scales; graph distance is Omega(a/gcd)+Omega(b/gcd). Diagnostic windows are not 873 counterexamples.
- verify_873_incidence.py/json PASS: shift/divisor/Gram identities N=1,2,12,30,60,120; distances N=12,30,60,120; 43,776 INCREASING DISTINCT tuples N<=18,k<=5 (not every ordered/repeated tuple). Six-term saved t=3,4,8,16 windows have LCM7920;93024;4396353024;18448432970814849024 and pair distances4,5,10,17.
- Independent arithmetic reviewer replayed the SAME checker unchanged, exit0, about0.735s. This is NOT a second independently implemented verifier/Lean build. Script distance assertion>=t is weaker than analytic>=t+1; stored outputs satisfy stronger bound. No new menus.
- 873-source-metadata.json,873-manifest.json,873-pinned-source.lean preserve pinned source; saved metadata SHA256 bc63fe633c8e1e0fbb281554240c1af323dbb45a806877cec33315ff97f73594 matches manifest. Evidence records only, no submission.

## Terminal next state

All six notes final: algebra.md,combinatorics.md,arithmetic.md,independent_graph_review.md,independent_cover_review.md,independent_arithmetic_review.md. All researchers, computations, reviews, source requests and handles TERMINAL. No candidate/process/submission. The single additional focused round is used; no new research/menu here.

Remaining full gaps: small-a distinct-cycle harmonic theorem or an exact deficient graph; uniform square-root divisor cap (equivalently full873) or its failure. No order bound or uniform divisor cap proved. Do not rerun unchanged Cayley/incidence diagnostics, call conjectural equivalence a solution, drop separator order conditions, replace whole LCM by pairwise constraints, treat bounded path lifts as true, or claim old product construction new. Goal remains ACTIVE/UNACHIEVED.
