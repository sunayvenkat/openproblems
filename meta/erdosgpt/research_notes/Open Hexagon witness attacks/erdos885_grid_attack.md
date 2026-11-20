# Erdős 885 square-grid attack

## Exact currently open target

[Conjectures.io 885](https://conjectures.io/problems/erdos885-erdos-885) asks whether for every k>=1 there are k DISTINCT positive integers N_i sharing at least k distinct factor differences. Its posted k=2,3,4 checks are supporting pieces, not a complete solution.

A factor difference d belongs to D(N) iff d^2+4N is an integer square. Forward: if N=a(a+d), then d^2+4N=(2a+d)^2. Conversely a square s^2=d^2+4N has s and d of the same parity, and N=((s-d)/2)((s+d)/2).

Therefore a full affirmative proof requires square-additive rectangles of arbitrarily large dimensions, not a further finite k=5 computation.

## Rational scaling interface

Suppose A={a_1,...,a_k} and B={b_0,...,b_k} are distinct rational sets and every a_j+b_i is a rational square. Choose b_0 minimal and put d_j^2=a_j+b_0, x_i=b_i-b_0>0. Then d_j^2+x_i is a rational square for every i,j. After multiplying the whole grid by the square of a common denominator and an extra factor four, all d_j and corresponding factor-pair halves become integers. The positive integers N_i obtained from x_i/4 are distinct and share all the d_j. This is a valid transfer interface, but no arbitrary-size rational rectangle was constructed.

This interface exposes the limitation of the Hexagon Euler-triple framework [Slijepcevic–Dujella, 2611.00431v1](https://hexagonmath.org/2611.00431v1): the paper bounds possible irregular extensions of already specified Euler triples via simultaneous Pell sequences and logarithmic estimates. It supplies no induction increasing both sides of a square-additive rectangle.

## Attempted routes and their obstacles

1. A fixed pair of square-shift conditions gives a conic or Pell-type construction, and three conditions lead to elliptic curves. They do not remain conics as the number of common differences grows. Fixing four distinct shifts gives the genus-five curve described below.
2. Taking a full rational Diophantine tuple would be stronger than needed and does not provide an arbitrary-size construction: unbounded rational Diophantine tuples are themselves open. Integer D(1)-tuples terminate at four, so ordinary Euler-triple regular extension cannot be repeated indefinitely as a complete-clique construction.
3. Multiplicative bipartite square tuples do not give an existing full theorem either. [Tsang–Yip, arXiv:2512.03441v3](https://arxiv.org/html/2512.03441) explicitly states that an absolute upper bound for min(|A|,|B|) for BD_2(1), or BD_2(-1), remains open. The paper's full logarithmic cardinality theorems concern kth powers for k>=3, not squares. Applying them at k=2 would be invalid.
4. Rational circle chord constructions give rational distance matrices, but not additive squared-distance matrices of the required rank-two form. A matrix with entries (r_i s_j+t_i u_j)^2 generally has rank three. The trigonometric bilinear identity does not make every square split into a row term plus a column term.
5. Scaling a known fixed rectangle produces more examples of that same size; it does not increase the two cardinalities. A disjoint union introduces uncontrolled cross conditions.

## The exact genus-five boundary

Fix four DISTINCT common differences d_1,...,d_4 and let a_j=d_j^2. Consider the smooth projective model of

y_j^2=x+a_j, j=1,...,4.

The four linear factors have independent square classes in Q(x), so this is a geometrically connected degree-sixteen cover of the x-line. It branches at x=-a_j for j=1,...,4 and at infinity. Each of these five branch values has ramification index two at each of eight points. Riemann–Hurwitz gives

2g-2=16(-2)+5*8=8,

hence g=5. Each positive N_i in a common-difference configuration yields sixteen distinct rational points above x=4N_i, by independent signs of the nonzero y_j.

Thus a UNIFORM bound C on rational points of all such genus-five curves would give k<=C/16 for any configuration with at least four common differences, and would refute the full unbounded-k target. But Faltings only gives a finite number for each curve separately. It does not supply a uniform C as the d_j vary.

This is a known conditional obstruction, not a new proof: the primary paper [Dietmann–Elsholtz, Sumsets in the set of squares, QJM 75 (2024)](https://academic.oup.com/qjmath/article/75/4/1243/7749340) explicitly says that when |A|>=4, an absolute bound for |B| in A+B contained in the squares follows from Bombieri–Lang. Conversely an affirmative arbitrary-k885 result would contradict this consequence of Bombieri–Lang.

The other research agent searched Hexagon for a full uniform-Mordell or Bombieri–Lang result and found none. The closest actual inventory match, 2610.00665v1, gives a linear-in-rank bound for integral arithmetic progressions on elliptic curves; dependence on ranks cannot be suppressed. Single modular-curve point determinations likewise do not bound this entire family.

## Outcome

No arbitrary-size construction and no unconditional uniform obstruction was established. The displayed geometric reduction is useful for identifying exactly what a complete transfer would require, but it is not a solution of885 and must not be reported as one. No further fixed-case search was run: the user's all-parameter requirement rules out counting a new finite rectangle as completion.
