# Four-cycles and the distribution of prime digits

Write \(P_N(1)\) for the number of unordered coprime positive pairs \(a^3+b^3=N\) on a square-free input. There are square-free \(N\), supported on \(h=135m+3\) split primes with \(\log N\asymp m^2\), for which
\[
                         P_N(1)\le (45+o(1))m.
\]
On these same inputs at least \(12^m\) distinct divisor sums in the positive interval satisfy the full Eisenstein graph and ordinary cubic equations. Their projective ternary words already form a cap. Covering these candidates by cells that each fix digits of at least half the prime weight requires \(\exp(\Omega(m))\) cells. A single estimate on the distribution of the digits proves the upper bound.

The bound improves to \(O(m/(1+J))\) if the genuine ninth-division equations give \(J\) disjoint incompatible pairs of blocks, in the sense specified below. Conversely, if the affine higher equations of rank \(s\) admit even one word on the thirteen-state blocks at \(t=1\), at least \(12^{m-s}\) distinct candidate sums pass them and the preceding tests when \(s\le m\). On a subsequence, for \(s=o(m)\), a set of \(\gg m/(1+s)\) such sums simultaneously passes the pairwise spherical determinant bounds. Thus bounded higher rank on a feasible input is compatible with a list of linear size even after enforcing those bounds. The actual higher ranks and positive occupation on the constructed products are unknown.

## Parity enforces a product equation

Work over \(\mathbb F_3\) for digits. On a four-cycle give its two opposite pivots digit \(b\) and its other vertices digits \(b+x+y,b+x-y\). At a pivot the quadratic parity row reads
\[
            \mathbf1_{x+y\ne0}+\mathbf1_{x-y\ne0}=0\pmod2 .
\]
If both \(x,y\) are nonzero exactly one of the two forms vanishes. If either is zero their vanishing agrees. The row is therefore equivalent to \(xy=0\). The target rows always hold since their pivot neighbors agree. Several such cycles may share a pivot of digit \(b\) if each cycle retains a private pivot. The private rows enforce each product equation and their sum enforces the shared row. The same identity applies to linear forms on any joint cubic and ninth-division kernel. [Eisenstein graph parity equation](../../notes/Eisenstein%20quadratic%20graph%20of%20a%20fixed%20fiber.md)

## Square-free realization

Use a parameter \(t\) and \(m\) vectors \(x_r\in\mathbb F_3^6\). For each \(a\in\mathbb F_3\) introduce one shared pivot of digit \(at\). For each \(r\), each \(i<j\) in \(\{1,\ldots,6\}\), and each \(a\), add three prime coordinates with digits
\[
               at,\qquad at+x_{r,i}+x_{r,j},\qquad at+x_{r,i}-x_{r,j}.
\]
The first is a private pivot. Join it and the corresponding shared pivot to both targets. Prescribe these edges on marked generators, their conjugate edges, and no others. There are \(h=3+9\binom62 m\) rational prime coordinates. The displayed linear parametrization is injective, since the shared pivot with \(a=1\) gives \(t\), and the sums and differences recover \(x_r\). Its image can be prescribed as the ordinary cubic kernel. Indeed the quotient by this image embeds in the coordinate-sum-zero hyperplane, giving a matrix with zero column sums and the required kernel.

Use the project's simultaneous prime-pattern theorem for this matrix and graph, with \(m\asymp\log Y\) sufficiently small in proportion to \(\log Y\). Take the primes for \(a=0\) from the high interval and the others from the low interval. All primes are \(1\bmod72\), and the unit right side in the cubic equations vanishes. Their logarithms are \(\log Y+O((\log Y)^{-2})\). This gives the stated size of \(N\) and, for \(\lambda_p=\log p/\log N\), the uniform estimate \(\lambda_p=h^{-1}(1+O((\log Y)^{-3}))\). [Prime-pattern theorem and interval widths](residues.md#which-quadratic-graphs-and-cubic-matrices-occur-on-actual-primes) · [Smith, Theorem 5.8, the analytic input](https://arxiv.org/pdf/2207.05674#page=40)

The private rows impose \(x_{r,i}x_{r,j}=0\) for every \(i<j\). Thus each block has exactly the thirteen possibilities \(0,\pm e_1,\ldots,\pm e_6\). With \(t=0\), at most \(30m\) digits are nonneutral, so the product \(s\) of the neutral primes exceeds \((4N)^{1/3}\) for large \(m\). Every actual pair can therefore be oriented uniquely with \(t=1\).

In that orientation exactly \(h/3\) digits vanish. Each triple indexed by \(a\) is a translate of all three field elements. For each active block exactly ten forms \(x_{r,i}\pm x_{r,j}\) are nonzero, so at most \(10m\) of the neutral primes are low primes. To check the strict window put \(l=\log Y\). In \(l^2(\log p-l)\) take centers \(0,-2\) for high and low primes, respectively, with error at most \(0.26\) for large \(Y\). There are \(2h/3\) low primes in total. Therefore
\[
 l^2(3\log s-\log N)\ \ge\ 4h/3-60m-0.26(4h/3)>0 .
\]
The left side is \(O(h)\), and \(h/l^2=o(1)\). This proves \(1<s^3/N<4\).

Restrict to the twelve nonzero states in every block. The neutral prime in each triple determines the value of its form, so all \(12^m\) sums are distinct. A projective dependence among three distinct candidate words must, on looking at \(t=1\), have all three coefficients equal. Three signed basis vectors in a block add to zero only if all three coincide. Thus these candidates themselves form a projective cap.

For the covering claim select the twelve states independently and uniformly in each block. Only \(45m+3\) coordinates are pivots. Fixing half the prime weight must consequently fix targets in \(\Omega(m)\) blocks, since each block has just 90 targets. A specified target takes its most frequent value with probability \(2/3\). Independence across blocks bounds the mass of any such cell by \((2/3)^{\Omega(m)}\).

## The sphere bound and its equality case

Use the unit triangle vectors \(v(0),v(1),v(-1)\), with mutual products \(-1/2\). Concatenate \(g(w)=(\sqrt{\lambda_p}v(w_p))_{p\mid N}\) on \(S^{2h-1}\). For two distinct oriented positive pairs the primes with the same digit divide the nonzero determinant \(ab'-a'b\). Its absolute value is strictly below \(N^{2/3}\), so agreement has weight below \(2/3\) and \(g(w)\cdot g(w')<1/2\). Thus the empirical mean on \(M>0\) represented words satisfies
\[
                         \|\mathbb E g\|^2\le\tfrac12+\tfrac1{2M}.
 \tag{1}
\]
This uses the actual integer lifts. The comparison with the Mordell–Weil height sphere in the project gives another form of the repulsion inequality. [Primitive roots and determinants](../../notes/crt-lifts.md)

For the lower bound first give each coordinate equal weight. In one block write \(q_i=\Pr(x=\pm e_i)\), \(d_i=\Pr(x=e_i)-\Pr(x=-e_i)\) and \(z=\Pr(x=0)\). A digit translated by \(at\) has the same mean-vector norm as the original digit. For a form \(x_i\pm x_j\) its squared norm is
\[
              \big(1-\tfrac32(q_i+q_j)\big)^2+\tfrac34(d_i\pm d_j)^2 .
\]
For one value of \(a\), the sum over all 45 coordinates, including the 15 private pivots, is \(45/2+E_r\), where
\[
 E_r=15z+\tfrac92\!\left(4\sum_i(q_i-\tfrac16)^2+z^2\right)
                 +\tfrac{15}2\sum_i d_i^2 .
 \tag{2}
\]
Indeed \(\sum_{i<j}(b_i+b_j)^2=4\sum_i b_i^2+(\sum_i b_i)^2\) in six coordinates. Equality \(E_r=0\) singles out the uniform distribution \(U\) on the twelve nonzero states. The three shared pivots each contribute one. Restoring the prime weights changes the squared mean by \(O(l^{-3})\), so
\[
             \|\mathbb E g\|^2
             =\tfrac12+\frac{3/2+3\sum_r E_r}{h}+O(l^{-3}).
 \tag{3}
\]
Since \(h\,l^{-3}=o(1)\), (1) and (3) prove \(M\le (1+o(1))h/3\). The uniform candidate measure attains the equal-weight lower bound in (3). Its support is exponentially large, whereas actual representations must also obey (1).

## What a genuine higher row adds

Restrict the span of the genuine ninth-division ideal rows to the prescribed cubic kernel and set \(t=1\). Consider any resulting equation involving two blocks, written
\[
                        f(x_r)+g(x_s)=c,\qquad r\ne s .
\]
Call the pair incompatible if the laws of \(f(X)\) and \(c-g(X)\) for \(X\sim U\) differ. This is a finite check on the actual row coefficients. A linear form with \(u\) nonzero coefficients has probabilities \((1-u/6,u/12,u/12)\) at \(0,1,-1\). Thus at \(c=0\) unequal support sizes suffice. At \(c\ne0\) the laws agree only when both support sizes are four. These tests allow row combinations, even when no row in a chosen basis has two-block support. [Construction and scope of the genuine rows](global.md#the-second-divisibility-test-for-the-ramified-ideal-classes)

The total variation distance between distinct indicated laws is at least \(1/12\). The two pushforwards of the actual block marginals agree by the row, so contraction of total variation gives
\[
             d_{\rm TV}(\mu_r,U)+d_{\rm TV}(\mu_s,U)\ge 1/12 .
\]
Equation (2) bounds \(d_{\rm TV}(\mu_r,U)^2\) by an absolute multiple of \(E_r\). Indeed the two signed probabilities are \((q_i\pm d_i)/2\), and Cauchy–Schwarz bounds the sum of their absolute deviations. Summing over \(J\) disjoint incompatible pairs gives \(\sum_r E_r\gg J\), whence \(P_N(1)\ll m/(1+J)\) by (1) and (3). The same proof accepts nonnegative weights on incompatible pairs with total incident weight at most one at each block, using their total weight in place of \(J\).

## Reserving at most one block per independent equation

Here \(s\) denotes the rank of the higher equations in the \(x_r\) after setting \(t=1\). Suppose at least one joint word on the thirteen-state blocks satisfies them and fix it as a witness. Write the equations as \(\sum_r A_rx_r=b\); take the span of all columns as the syndrome space of dimension \(s\). One can reserve at most \(s\) blocks so that **every** assignment on the others extends to a solution on the thirteen-state blocks.

To see this, if removing a set of \(j\) blocks drops the column rank by more than \(j\), fix those blocks to their witness values and subtract their contribution from \(b\). The residual right side is in the residual span. Iterate, charging the number fixed to the rank lost. Suppose the remaining rank is \(d\) on \(n\) blocks and every deletion of \(j\) blocks costs at most \(j\) dimensions. Then \(n\ge d\), and one can pick \(d\) independent columns from distinct blocks. Here is the linear Hall argument. Adjoin \(n-d\) independent dummy columns, available in every block and spanning a space complementary to the column span. Every nonempty collection of \(k\) blocks now spans at least \(k\) dimensions by the deletion condition. Such sets admit one independent representative per block. Induct on \(n\): if a nonempty proper collection spans exactly its cardinality, choose representatives there, quotient by their span, and apply induction to its complement. The dimension bound in the quotient follows by adjoining the tight collection. If there is no such collection, choose one nonzero representative from the last block and pass to its quotient. Every nonempty subset of the remaining blocks had a dimension to spare. The case of a single block is immediate. The resulting independent representatives include exactly \(d\) original columns. The assertion at \(d=0\) needs no representatives.

Reserve the blocks containing the \(d\) chosen columns. Each such block can supply **any** scalar multiple of its selected column using \(0,e_i,-e_i\). They can therefore correct any residual syndrome. The total of the frozen and correcting blocks is at most the original rank \(s\).

Choose arbitrary nonzero states in every unreserved block and one extension per choice. All neutral sums are distinct because they recover the forms. Any three collinear projective words would coincide on all free blocks by the signed-basis observation, hence would be the same chosen word. This proves the claimed projective cap of at least \(12^{m-s}\) candidate sums after the actual higher equations, whenever the feasibility hypothesis holds.

## A finite-field construction attaining linear size

Take the subsequence \(m=12\cdot 13^n\), choosing the prime scale \(Y\) accordingly. First consider \(12Q\) blocks, where \(Q=13^j\), \(j\ge1\). Label the twelve nonzero block states by the cosets of the twelfth powers in \(\mathbb F_Q^\times\). Write \(\phi(v)\) for the state of \(v\ne0\) and give \(0\) one fixed state. For each \(u\in\mathbb F_Q\) form a word with states \(\phi(au+b)\), taking one multiplier \(a\) from each of the twelve cosets and every \(b\in\mathbb F_Q\).

The Hamming distance on the 135 prime digits of a block is 30 for opposite states on the same axis and 51 for states on distinct axes. For the first, the ten forms meeting the axis change in each of three copies. For the second, the eight pairs meeting just one of the two axes contribute sixteen changed forms, and the pair of both axes contributes one more. Thus the mean distance from any fixed state to a uniform nonzero state is \((30+10\cdot51)/12=45\).

For two different rows \(u,v\), averaging over all affine maps \(z\mapsto az+b\), \(a\ne0\), gives a uniform ordered pair of distinct field elements. Our smaller collection gives the same mean because scaling both coefficients by a twelfth power preserves both states, including at zero. For independent uniform field elements, the state law at each draw is \((1-1/Q)U+Q^{-1}\delta_{\phi(0)}\). Its mean pair distance is \(45(1-Q^{-2})\). Conditioning the inputs to differ multiplies this by \(Q/(Q-1)\), since equal inputs have zero distance. Consequently every distinct pair of words has prime-digit distance \(45(12Q)+540\).

With \(s=o(m)\) take \(L\) to be the smallest power of 13 at least \(s+1\), and put \(Q=m/(12L)\). For sufficiently large \(n\), \(Q\) is a power of 13 at least 13. Repeat each block of the construction \(L\) times. Replace the states on the at most \(s\) reserved blocks using the extension above. The distance can lose at most \(51s\), so every pair still differs at no fewer than
\[
                          45m+540L-51s>h/3+1
\]
prime digits. The relative prime-weight error is \(O((\log Y)^{-3})=o(1/h)\). Thus the weighted disagreement exceeds \(1/3\), exactly the strict determinant requirement for distinct positive lifts. Against the **opposite** of another word, exactly one of the three primes over the shifts \(a=0,1,-1\) agrees in every triple, since \(a+f=-(a+g)\) has a unique solution. The same assertion holds for the shared pivots. The opposite-orientation test therefore passes as well.

There are \(Q\gg m/(s+1)\) distinct rows. They are a projective cap: outside the reserved blocks a zero sum of three nonzero signed states would force equality on every free block; two rows cannot agree there, by the original distance and the bound \(51s\). If one also models the height inequality in a formal real space with \(Q\) orthogonal unit vectors, their zero pairwise inner products satisfy the two-orientation inequality alongside these words. One may attach distinct independent binary columns in \(\mathbb F_2^{2h}\); this supplies an abstract configuration, with no assertion that these are Kummer images of rational points.

For an arbitrary fiber there is no proof that its joint equations force these block distributions or a comparable lower bound in (3). For the constructed products, feasibility of the true higher equations on the thirteen-state blocks is itself an arithmetic question. Even when feasible, lifting a surviving divisor sum to a positive integral pair requires its discriminant to be a square.
