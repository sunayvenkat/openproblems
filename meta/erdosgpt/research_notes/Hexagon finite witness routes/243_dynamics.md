# Erdős 243: exact rational dynamics and the moving-CRT boundary

15 November 2026. **No complete proof or rational-orbit counterexample was obtained.** The proposed dynamics is a correct reformulation, already proved equivalent to243 by Koizumi. This round identified the precise rounding and reduction rules, verified the fixed-seed obstruction, and checked why a subexponential numerator does not by itself close a growing CRT argument. No new search was launched and no computation is running.

## Target and primary priority

The [live listed target](https://conjectures.io/problems/erdos243-erdos-243) remains open: if increasing positive integers satisfy `a_(n+1)/a_n^2 ->1` and their reciprocal sum is rational, must the Sylvester recurrence `a_(n+1)=a_n^2-a_n+1` eventually hold? Its source type hash is `c02a0aba123879a2d3528458728b4b61afc85f63bc046b43fd0a71a4c419a6e1`.

[Koizumi, Irrationality of the reciprocal sum of doubly exponential sequences, arXiv:2504.05933](https://arxiv.org/html/2504.05933v1), Theorem1, derives eventual nearest-integer-plus-one selection from the quadratic growth limit. Lemma15 gives its exact integer dynamics; Theorem16 proves equivalence between243 and eventual zero gaps for rational pseudo-greedy orbits whose gaps tend to zero. Thus this is an existing exact reformulation, not a newly established easier implication. The paper reports computational termination for all `0<p<=q<=10^5`; that verification was not repeated.

Local primary PDF: `koizumi-2504.05933.pdf`, SHA-256 `b27a16281cfe52b2c76264e088f2b1c61623e1caba6b23e5506d19cfaa929190`.

## Rounding, positivity, and exact recurrences

For a positive rational remainder `r_n`, set

\[
x_n=r_n^{-1},\qquad
k_n=\left\lfloor x_n+\tfrac12\right\rfloor,\qquad
a_n=k_n+1,\qquad \varepsilon_n=x_n-k_n.
\]

**Half integers round upward**, so `-1/2<=epsilon_n<1/2`. Since `a_n-x_n=1-epsilon_n>0`, subtraction gives another strictly positive remainder:

\[
r_{n+1}=r_n-\frac1{a_n}.
\]

The remainder tends to zero, and the denominators are eventually strictly increasing. The algorithm reaches a **unit-fraction remainder**, rather than a zero remainder, in the absorbing case. If `r_n=1/b`, then `a_n=b+1` and `r_(n+1)=1/[b(b+1)]`. The resulting denominators satisfy the Sylvester recurrence forever.

For an original243 sequence, if `r_n=sum_(j>=n)1/a_j`, the growth limit gives

\[
r_n=\frac1{a_n}+\frac{1+o(1)}{a_n^2},\qquad
a_n-r_n^{-1}\longrightarrow1.
\]

Hence the original denominators eventually make exactly the rounding choice above, with `epsilon_n->0`.

For exact unreduced arithmetic, begin with `r_1=c_1/d_1` and retain

\[
d_n=d_1\prod_{j<n}a_j,\quad
r_n=c_n/d_n,\quad e_n=d_n-k_nc_n.
\]

Then

\[
-c_n/2\le e_n<c_n/2,\quad
\varepsilon_n=e_n/c_n,\quad
c_{n+1}=c_n-e_n,\quad d_{n+1}=a_nd_n,
\]

and, exactly,

\[
e_{n+1}=\operatorname{centered}_{c_n-e_n}(e_na_n^2),
\]

\[
a_{n+1}=a_n(a_n-1)+1+
\frac{e_na_n^2-e_{n+1}}{c_n-e_n}.
\]

The final quotient is an integer. Equivalently,

\[
a_{n+1}=\frac{a_n^2}{1-\varepsilon_n}-a_n+1-\varepsilon_{n+1}.
\]

For **reduced** `r_n=p_n/q_n`, write `t_n=q_n-k_np_n` and

\[
g_n=\gcd(p_n-t_n,a_nq_n)
=\gcd(p_n-t_n,a_n^2).
\]

The reduced update is

\[
p_{n+1}=(p_n-t_n)/g_n,\qquad
q_{n+1}=a_nq_n/g_n.
\]

In particular `gcd(p_n,p_(n+1))=1`. One must **not** infer `p_(n+1)/p_n->1` for reduced numerators: the divisor `g_n` can cause drops. The ratio tending to1 is the unreduced ratio `c_(n+1)/c_n=1-epsilon_n`.

Consequently the proposed lemma

> every rational orbit either reaches a unit fraction or has positive limsup distance from reciprocal integers

is exactly the missing243 assertion, because `dist(x_n,Z)=|epsilon_n|` and zero gap is absorbing.

## The quantitative numerator calculation

If `epsilon_n->0`, then

\[
\log c_n=\log c_1+\sum_{j<n}\log(1-\varepsilon_j)=o(n).
\]

Thus `c_n=exp(o(n))`; this follows by Cesàro averaging and requires no unproved cancellation of signs. In a nonabsorbed orbit, `e_n!=0`, so `1/c_n<=|epsilon_n|`; hence `c_n->infinity`. Reduced numerators also tend to infinity and have the same subexponential upper bound, since `|epsilon_n|>=1/p_n` and `p_n<=c_n`.

Meanwhile `log a_(n+1)=2log a_n+o(1)`, so `log a_n=C2^n+o(1)` for some `C>0`. Therefore

\[
\log d_n=C2^n+o(n).
\]

The numerator is extremely small compared with the denominator, but the recurrence still permits unbounded absolute numerator rises. The inequality `e_n=o(c_n)` cannot be replaced by a fixed integer bound.

## Fixed-seed numerator engineering really fails

The proposed design `c_n=n`, `e_n=-1` would give

\[
d_n=n(a_n-1)-1.
\]

Set `X_n=d_n+1=n(a_n-1)`. Exact subtraction forces

\[
X_{n+1}=\frac{X_n(X_n+n-1)}n,\qquad
a_n=1+X_n/n.
\]

For this design all `X_n` must be positive integers with `n|X_n`. No positive seed `X_1>=2` can have that property forever. Choose a prime `ell|(X_1^2-1)`. If `X_1=1 mod ell`, the recurrence fixes1 modulo `ell` at every index before `ell`; it gives `X_ell=1 mod ell`, contradicting `ell|X_ell`. If `X_1=-1 mod ell`, then `X_2=X_1^2=1 mod ell`; the same argument applies from index2. For `ell=2` the contradiction already occurs at index2.

This rules out the specified whole-index engineering scheme, not arbitrary slowly growing numerators. The first gap at `c_1=1` is outside the nearest-integer band, but allowing this finite initial exception does not save integrality. A scheme begun only at a later index needs its own argument; the general bounded-increase result below already treats constant negative gaps on arbitrary tails.

## Existing global results and CRT priority

The [August2026 working report](https://www.erdosproblemaday.com/report/243) constructs, for every fixed length and either sign of a nonzero integer `h`, rational orbits with that many consecutive errors `e_n=h`, followed by zero errors forever. Their gaps can be made arbitrarily small by increasing the scale. Thus there is no uniform finite window in which merely small gaps force zero or force a sign change. These are eventually Sylvester examples, not counterexamples.

Its elementary termination criterion is finite total negative gap mass: if `sum max(-epsilon_n,0)<infinity`, then `c_n` is bounded, only finitely many negative integer errors can occur, and subsequent integer descent forces zero.

[Will Cook's September2026 primary manuscript](https://raw.githubusercontent.com/wcook04/plectis-erdos/main/paper/243/erdos-243-reciprocal-tail-rigidity.tex), section “Bounded increases,” already proves: under the exact numerator/denominator recurrences and `E_n/C_n->0`, an eventual bound `E_n>=-B` forces eventual zero error. Its proof stabilizes `gcd(C_n,D_n)`, extracts pairwise coprime multipliers, and uses a CRT forbidden block at the first numerator crossing. Its later weighted first-crossing criteria also retain a precise additional summability hypothesis. None supplies bounded increases from the243 limit alone.

Local primary source: `cook-243-primary.tex`, SHA-256 `b393a9190d51137fb1ba6d3ba15bb1915219b468de6fe7279cbfaec46abd9b9c`. It explicitly leaves unrestricted243 open. This is a priority overlap, not a new proof claim in this round.

The stabilization hypothesis matters: `gcd(C_n,D_n)` forms a divisibility chain, but a subexponential upper bound alone does not make that chain constant. In Cook's argument, arbitrarily late negative errors in a fixed bounded interval bound that gcd; that hypothesis is not automatic here.

## Why the moving-scale CRT implication is still missing

If a prime divides one unreduced `d_n`, it divides every later denominator. At a later state where it also divides `c_t`, it divides `e_t`. Thus a prime larger than an absolute error bound forces zero whenever it divides the numerator. Several persistent coprime factors give a finite forbidden interval by CRT. This is compatible with Hexagon's [2610.00660 exact residue-cover framework](https://hexagonmath.org/abs/2610.00660v1), but that framework gives no uniform estimate relating the forbidden interval's width and location to these moving numerator jumps.

The subexponential calculation does not itself repair the scale gap. Even the abstract path

\[
u_n=n^2+n+1
\]

has all of the following properties: `u_n->infinity`, `log u_n=o(n)`, `u_(n+1)/u_n->1`, unbounded sublinear jumps, and `gcd(u_n,u_(n+1))=1`. It avoids **every** prime `p=2 mod3`: a root of `x^2+x+1` would give a nontrivial cube root of1 in such a finite field. Consequently an infinite arbitrarily large pairwise-coprime family of persistent forbidden primes can coexist with all those abstract growth and coprimality conditions.

This path is **not** asserted to be an actual rational orbit. Indeed, the full denominator coupling excludes it modulo7. At a position `n=2 mod7`, its three numerators are `3,0,6 mod7`. The two exact updates would force

\[
d_{n-1}^2\equiv-u_{n-1}u_{n+1}\equiv3\pmod7,
\]

which is impossible. This illustrates precisely why a full proof must use more than numerator speed plus accumulating CRT primes. The exact affine coupling is substantial arithmetic information, not an optional final check.

For a genuine orbit with unbounded jumps, a fixed CRT block can be skipped. Newly available multipliers may also be far larger than the current numerator, and their CRT modulus may dwarf it. No read theorem supplies forbidden blocks at a moving scale large enough to defeat every `exp(o(n))` numerator path while retaining that exact coupling.

## Hexagon00428: exact scope

[2611.00428v1](https://hexagonmath.org/abs/2611.00428v1), [PDF](https://hexagonmath.org/pdf/2611.00428v1), Theorems1.1--1.2, establishes irrationality of the **weighted** series `sum b_n/(a_n^2 a_(n+1))` under its growth condition, with positive integer `b_n` bounded by a fixed power of the index in the stated extension. The243 quadratic growth satisfies that paper's sufficient growth condition on `a_n`. The paper does not identify the rational tail sum with that weighted series or prove the pseudo-greedy orbit lemma. No such identification was obtained here; repeating that mismatch is not progress toward closure.

Local PDF: `hexagon-weighted-growth.pdf`, SHA-256 `58f4fa79024311420f7977f957ce8e570f6fa97a0d85ff9fd89effde92288fde`.

## Exact outstanding requirement

What remains is a **global coupled-orbit theorem** excluding nonabsorbed rational states with `epsilon_n->0`, or one rational seed with a rigorously proved infinite nonabsorbed orbit having that limit. Fixed nonzero-error prefixes, abstract subexponential numerator paths, constant-drift engineering, and fixed-width CRT obstructions do not provide either outcome. The full user goal remains unresolved.
