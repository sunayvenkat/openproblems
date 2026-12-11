# Eligibility and prime-factor bounds for Erdős problem 829

## What was checked for eligibility and prior work?

### Takeaway

On November 28, 2026, both requested sites listed problem 829 as open. The searchable public history of `sunayvenkat/openproblems` indexed the question in catalog dumps. Searches of all four reachable commits found no earlier research attempt on it. [Conjectures.io](https://conjectures.io/problems/erdos829-erdos-829) · [Erdős Problems AI](https://erdosproblems.ai/wiki/problems/diophantine_problems/E0829) · [pinned repository](https://github.com/sunayvenkat/openproblems/tree/0190ac86db932b3b5d891698cf54ef724c16cb78)

### Cited Findings

- For each positive integer \(n\), let \(R(n)\) count ordered nonnegative integer pairs \((x,y)\) with \(x^3+y^3=n\). The question asks whether absolute constants \(C,D\) exist with \(R(n)\le D(\log n)^C\) for all sufficiently large \(n\). Requiring both coordinates to be positive removes precisely two representations when \(n\) is a positive cube. [Conjectures.io formal target and statement](https://conjectures.io/problems/erdos829-erdos-829) · [Erdős Problems AI status](https://erdosproblems.ai/wiki/problems/diophantine_problems/E0829)
- Conjectures.io credits one contribution dated September 3, 2026. Its Lean source proves the discriminant criterion, the divisor window for \(x+y\), a bound by twice its cardinality, and primitive near-unitary divisor restrictions. Its theorem list contains no quantitative unit equation. [Contribution source](https://github.com/conjectures-io/conjectures-contribution/blob/main/contributions/erdos-829/9ee7db6b1010dc7616d1c18fb00a0a420f1e3f422eb3a2c566adda89f156fe7a/script.lean)
- The mirror of the public repository listed only `refs/heads/main`. I searched the complete tree of each revision for the problem number with context, the standalone number in mathematical notes, taxicab, cabtaxi, sums of two cubes or third powers, two-cube representations, Mordell curves, and cubic twists. All subject matches were full catalog files or catalog-page exports in the two most recent revisions. No subject filename occurred in the history. The four revisions were [`0190ac86db932b3b5d891698cf54ef724c16cb78`](https://github.com/sunayvenkat/openproblems/commit/0190ac86db932b3b5d891698cf54ef724c16cb78), [`ee59405917e144c3bbfeb02ebb9ccb9766c31faf`](https://github.com/sunayvenkat/openproblems/commit/ee59405917e144c3bbfeb02ebb9ccb9766c31faf), [`c1d18276f818b178805ded6ee3b7fbeb8a82ba1c`](https://github.com/sunayvenkat/openproblems/commit/c1d18276f818b178805ded6ee3b7fbeb8a82ba1c), and [`41999784bca313a944833ef4f772f95028495449`](https://github.com/sunayvenkat/openproblems/commit/41999784bca313a944833ef4f772f95028495449).

### Inferences

The publicly reachable repository history supports choosing 829 under the user's criterion. The catalog records and the external formal contribution provide prior context for the elementary divisor method.

### Gaps

I found no source stating the exact split-prime bound below for all imprimitive solutions to \(x^3+y^3=n\). The argument specializes established methods. The scope of this search does not justify a claim of priority.

## What can be proved using only primes congruent to one modulo three?

### Takeaway

Let \(h(n)=\#\{p\mid n:p\equiv1\pmod3\}\). An application of the unit-equation theorem gives \(R(n)\le 3^{h(n)+2}7^{12h(n)+12}\). This proves the requested polylogarithmic bound uniformly on every family satisfying \(h(n)\le A\log\log n\) for a fixed \(A\). The result applies to all exponents of all primes. [Evertse’s original theorem](https://doi.org/10.1007/BF01388644) · [Evertse and coauthors, Theorem 2, p. 119](https://uwaterloo.ca/pure-mathematics/sites/default/files/uploads/documents/new-adv-trans-th-1988-2.pdf)

### Cited Findings

- Evertse’s two-variable theorem for a degree-\(d\) number field and \(s\) places, including every infinite place, bounds the number of pairs of \(S\)-units satisfying \(aX+bY=1\) by \(3\cdot7^{d+2s}\). The coefficients can be arbitrary nonzero field elements. The formula and hypotheses appear in Evertse’s survey with Győry, Stewart and Tijdeman and in the research paper with Győry, Shorey and Tijdeman. [1984 original](https://doi.org/10.1007/BF01388644) · [author’s Theorem 2](https://uwaterloo.ca/pure-mathematics/sites/default/files/uploads/documents/new-adv-trans-th-1988-2.pdf) · [authors’ explicit invocation on p. 394](https://ir.cwi.nl/pub/1712/1712D.pdf)

### Inferences

#### The split-prime theorem and proof

Write \(K=\mathbb Q(\omega)\), where \(\omega^2+\omega+1=0\), and let \(S\) be the finite primes of \(K\) over the \(h=h(n)\) rational primes in question. For each representation put

\[
\alpha=x+\omega y,\qquad \beta=x+\omega^2y,\qquad z=\alpha/\beta.
\]

The factors are nonzero for \(n>0\). A prime above an inert or ramified rational prime is fixed by conjugation, so its valuations on \(\alpha\) and \(\beta\) coincide. A prime above a split rational prime outside \(n\) divides neither factor, because \((x+y)\alpha\beta=n\) and all factors are integral. Hence \(z\) is a norm-one \(S\)-unit. The group \(G\) of such elements maps by the valuations at one chosen prime above each split prime into \(\mathbb Z^h\), with kernel the six ordinary Eisenstein units. It follows that \(\lvert G/G^3\rvert\le3^{h+1}\).

Fix one representative \(z_0\) of a class in \(G/G^3\) and write \(z=z_0u^3\) with \(u\in G\). Set \(A=-\omega\) and \(B=-\omega^2\). The identities \(x+y=A\alpha+B\beta\) and \(n=\beta^3z(Az+B)\) yield

\[
L=K(c),\qquad c^3=\frac{n}{Bz_0},\qquad W=\frac{c}{\beta u},\qquad W^3=1+\frac AB z.
\]

This single field \(L\) serves the whole class. Include in \(S_L\) every archimedean place of \(L\) and every place above \(S\). Since \([L:\mathbb Q]\le6\), the field is totally imaginary, and there are \(2h\) finite places in \(S\), we have \(s=|S_L|\le3+6h\). At every finite place outside \(S_L\), the equation for \(W^3\) shows that \(W\) is integral. The three integral factors of

\[
(W-1)(W-\omega)(W-\omega^2)=W^3-1=(A/B)z
\]

have a unit product there, so each factor is an \(S_L\)-unit. Put \(X=W-1\) and \(Y=W-\omega\). They satisfy \((X-Y)/(\omega-1)=1\). Evertse’s theorem permits these coefficients even at the primes above 3. It gives at most \(3\cdot7^{12+12h}\) values of \(W\) per class. Each \(W\) determines \(z=(B/A)(W^3-1)\). The invertible linear fractional map \((x:y)\mapsto(x+\omega y)/(x+\omega^2y)\) recovers the ratio \((x:y)\), and the positive \(n\) fixes its nonnegative scale. This proves the bound after summing over the cube classes. The choices of a cubic root \(u\) can only duplicate the same \(z\), which preserves the upper bound.

#### Elementary comparison and exact endpoint

For \(a=x/\gcd(x,y), b=y/\gcd(x,y)\), the primitive Eisenstein integer \(a+\omega b\) has no inert divisor and at most one factor above 3. At each split \(p\), at most one of the two primes can divide it, with exponent at most \(v_p(n)\). Unique factorization and the six units therefore give

\[
R(n)\le12\prod_{p\mid n,\,p\equiv1\ (3)}(1+2v_p(n)).
\]

In particular, if \(h=0\) the norm \(a^2-ab+b^2\) belongs to \(\{1,3\}\). The only ordered nonnegative primitive pairs are \((0,1),(1,0),(1,1),(1,2),(2,1)\). Thus \(R(n)=2\) for positive cubes and for \(9\) times a positive cube, \(R(n)=1\) for \(2\) times a positive cube, and \(R(n)=0\) otherwise, under the assumption \(h=0\).

### Gaps

Inputs with \(h(n)/\log\log n\) unbounded still occur. For example, products of many distinct primes that split in \(K\) leave the exponential upper bound much larger than a fixed logarithmic power. Those inputs preclude obtaining the full conjecture from this bound alone. The proof gives no matching lower bound for such products.

## Which existing estimates distinguish average and pointwise behavior?

### Takeaway

The exceptional set of integers with repeated representations has a power-saving bound, and the average 2-Selmer size of the relevant elliptic curves is exactly three. Both facts allow very sparse exceptional inputs of large multiplicity. [Heath-Brown, Theorem 1 and corollary](https://matwbn.icm.edu.pl/ksiazki/aa/aa79/aa7913.pdf) · [Alpöge, Bhargava and Shnidman, Theorem 1.3](https://people.math.harvard.edu/~alpoge/papers/integers%20expressible%20as%20the%20sum%20of%20two%20rational%20cubes.pdf)

### Cited Findings

- Heath-Brown bounded the nontrivial integer quadruples on the Fermat cubic surface with coordinates of magnitude at most \(P\) by \(O_\epsilon(P^{4/3+\epsilon})\). The paper explicitly deduces that at most \(O_\epsilon(X^{4/9+\epsilon})\) positive integers up to \(X\) have two different unordered nonnegative representations. [Theorem 1, corollary and discussion of imprimitive points](https://matwbn.icm.edu.pl/ksiazki/aa/aa79/aa7913.pdf)
- For the cubic twist family \(y^2=x^3-432d^2\), the average 2-Selmer size is three, including when the parameter is restricted to cube-free integers. This bounds the frequency of large ranks. [Alpöge, Bhargava and Shnidman, Theorems 1.3 and 1.5](https://people.math.harvard.edu/~alpoge/papers/integers%20expressible%20as%20the%20sum%20of%20two%20rational%20cubes.pdf)
- Silverman gives a positive-integer lower bound of order \((\log n)^{1/3}\) for infinitely many \(n\). The stronger rank-eleven exponent \(11/13\) in Stewart and in Bhattacharjee’s explicit estimate counts signed integer representations as stated. Elkies and Rogers constructed the requisite rank-eleven twist. [Silverman, p. 337](https://sites.math.rutgers.edu/~tunnell/courses/574/574-S19/taxi.pdf) · [Stewart](https://doi.org/10.1093/imrn/rnn040) · [Bhattacharjee](https://arxiv.org/abs/2403.17955) · [Elkies and Rogers](https://arxiv.org/abs/math/0403116)

### Inferences

- With \(r_+(n)\) denoting unordered nonnegative representations, each distinct unordered pair of representations gives a nontrivial solution counted by Heath-Brown. Thus \(\#\{n\le X:r_+(n)\ge T\}\ll_\epsilon X^{4/9+\epsilon}/\binom{T}{2}\) for \(T\ge2\). This controls the number of exceptional inputs rather than the pointwise maximum.
- The standard height-lattice construction also admits a positive-sector proof. On a fixed positive twist of rank \(r\), a box of side \(T\) of distinct free Mordell–Weil combinations is equidistributed on the connected real elliptic circle. For the Weierstrass model this connectedness follows from its single real cubic root. The open arc where both Fermat coordinates are positive has positive Haar measure. The box supplies \(\gg T^r\) positive rational points, each with common denominator of logarithmic size \(O(T^2)\) by the quadratic canonical height. The product clears every denominator and has logarithm \(O(T^{r+2})\). This proves \(R(n)\gg(\log n)^{r/(r+2)}\) along a sequence, including \(r=11\). No rank bound above zero is violated by this exponent. [Silverman’s denominator argument](https://sites.math.rutgers.edu/~tunnell/courses/574/574-S19/taxi.pdf) · [rank-eleven twist](https://arxiv.org/abs/math/0403116)

### Gaps

I have no unconditional bound giving a fixed power of \(\log n\) simultaneously for every integer \(n\), and no construction violating every fixed logarithmic power.
