# Erdős295: bounded-excess attack and the remaining height gap

## Exact objective

For N>=1, let k(N) be the minimum number of distinct denominators n_i>=N with sum_i1/n_i=1. The target is the full assertion

    k(N)-(e-1)N -> infinity.

An unbounded subsequence, an improvement of the upper bound, or a theorem restricting the largest denominator does not settle it. [Original problem](https://www.erdosproblems.com/295); [catalogue target](https://conjectures.io/problems/erdos295-erdos-295)

## Published Hexagon framework actually read

Bloom and van Doorn, *Optimal bounds for the length and number of unit fraction representations*, Hexagon2610.00407v1, Theorem1, proves that every rational a/b in(0,1) is a sum of O(loglog b) distinct unit fractions. Its proof uses relaxed practical-number representations, finite-field sum-product arguments, and Vinogradov's theorem. This is a directly relevant full theorem, rather than a title-only connection. [Work](https://hexagonmath.org/2610.00407v1); [full paper](https://hexagonmath.org/pdf/2610.00407v1)

The theorem yields k(N)<=(e-1)N+O(log N): take the longest initial interval N,...,M whose harmonic sum is strictly below1. The missing positive rational delta is at most1/(M+1), with reduced denominator dividing lcm(1,...,M), hence log denominator=O(N). The theorem fills delta with O(log N) distinct unit fractions. Every new denominator is at least1/delta>=M+1, so no collision with the initial interval occurs. Equality at the endpoint is harmless. The interval length is(e-1)N+O(1). This upper bound does not imply the requested lower divergence.

## Actual attempted contradiction from bounded excess

Suppose for some fixed C and unbounded N there are representations of length

    k <= (e-1)N+C.

Set M=N+k-1 and I={N,...,M}. The maximal reciprocal sum among k distinct denominators>=N is

    H=sum_(n=N)^M 1/n.

As the representation sums to1, H>=1. Integral comparison gives H-1=O_C(1/N) and M=eN+O_C(1).

Write U=I\A and V=A\I for the omissions and outliers; their cardinalities agree. Then

    H-1=sum_(u in U)1/u-sum_(v in V)1/v.

Pair U and V arbitrarily. Every paired difference is positive because u<=M<v. Consequently:

1. For each fixed beta<e, only O_(C,beta)(1) omitted denominators satisfy u<=beta*N: each costs at least1/(beta*N)-1/(M+1), which is a positive constant times1/N.
2. For each fixed gamma>e, only O_(C,gamma)(1) outliers satisfy v>=gamma*N: each costs at least1/M-1/(gamma*N), again a positive constant times1/N.

These are genuinely uniform constant-count restrictions away from the endpoint. They do not restrict the total number of omissions to a constant. For example, exchanging w=floor(sqrt N) denominators immediately belowM for w immediately aboveM changes the sum by O(w²/N²)=O(1/N), while making an unbounded number of omissions. Thus an argument that assumes the whole representation is a consecutive interval with only finitely many changes is invalid.

## Prime cancellation forces exponential outliers, not a contradiction

Consider primes p in[1.5N,2.5N]. Apart from O_C(1) omissions, these primes lie in A. For large N,2p>M, so p is the only denominator in I divisible by p. If no outlier were divisible by p, the reciprocal sum would have p-adic valuation-1 and could not be the integer1. Therefore some outlier is divisible by each such p. That outlier is at least2p>=3N.

Only s=O_C(1) outliers are>=3N by the preceding archimedean bound. Their product is therefore divisible by all but O_C(1) primes in[1.5N,2.5N]. By the prime number theorem,

    product_(large outliers v) v >= exp((1+o(1))*N).

At least one of them is at least exp((1+o(1))*N/s). This is an actual consequence of bounded excess. It does not establish a lower bound on s that grows with N.

The required next step would be a theorem excluding exponentially large outliers in a representation of bounded excess. No such theorem was established. Standard recursive bounds for a fixed number of unit fractions representing a rational with denominator dividing lcm(1,...,O(N)) allow exponential, or larger C-dependent, heights. They do not give polynomial bounds in N.

For one residual unit fraction, reduced residual a/b=1/q implies a=1. That imposes a numerator-one condition on a sparse perturbation of a long harmonic interval, but proving it impossible for all large N would itself be substantial. It cannot be inferred from a generic denominator-size argument.

## Why the transcendence attempt did not close

Euler–Maclaurin approximates the harmonic interval by log(M/N) plus rational corrections. With finitely many omitted or moderate outlier denominators, a complete argument would need a uniform lower bound for its distance from1 that dominates the exponentially tiny contribution of the forced huge outliers. Taking only finitely many Euler–Maclaurin terms leaves polynomial-size errors. Taking linearly many terms introduces rational coefficients of rapidly growing height. Neither ordinary irrationality of e nor a general lower bound for logarithmic forms supplies the needed uniform estimate for this moving family.

The unresolved statement can be phrased as a sparse perturbation problem: a harmonic interval of length(e-1)N+O_C(1), modified by boundedly many macroscopic exceptions and a possibly unbounded narrow endpoint layer, must not approach1 by exactly the reciprocal sum of a fixed number of exponentially large denominators. That is the gap, not a theorem proved here.

## Verdict

This attack did not prove or disprove Erdős295. It found a direct Hexagon framework and derived a useful upper bound and necessary structure, but neither is counted as success under the user's requirement of a new complete solution. No finite search was run because it cannot settle this asymptotic target and no particular finite computation emerged that would resolve the remaining height problem.
