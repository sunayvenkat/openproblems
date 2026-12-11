# Lifting the spherical Gram matrix at three

At one input \(N=dq^3\), impose the Eisenstein graph, cubic residue rows and genuine ninth-division ideal rows on the **same** oriented prime words. For the project's sign-vector family, let \(m\) be the sign length and \(k\) the dimension over \(\mathbb F_3\) spanned by the surviving signs. The spherical determinant forces an integer Gram matrix \(XX^{\mathsf T}=mI_n\) for the \(n=P_N(1)\) represented rows. This was previously used to give \(n\le k\) if \(3\nmid m\) and \(n\le2k\) if \(3\parallel m\). The following bound also uses the higher rows when \(9\mid m\). [Arithmetic construction and determinant identity](Orthogonal%20sign%20vectors%20from%20prime%20digits.md#an-exact-distance-test-on-the-sign-vectors)

Put \(a=v_3(m)\), \(j=\lfloor(a+1)/2\rfloor\), \(j'=a+1-j\), \(D_0(k)=0\), and
\[
 D_i(k)=\sum_{\substack{1\le b\le 2i-1\\ b\ {\rm odd}}}\binom{k}{b}\qquad (i\ge1).
\]
Then
\[
                 P_N(1)\le \min\{m,\ D_j(k)+D_{j'}(k)\}.
\]
For \(v_3(m)=2\) this gives \(2k+\binom{k}{3}\). The bound is polynomial in \(k\) at every fixed valuation. It also applies with \(m,k\) replaced by the transferred sign length and dimension in the project's construction with blocks of projective points. The higher row ranks at those prime products need not be prescribed for this conclusion. [Transfer of orthogonality to the block signs](Orthogonal%20sign%20vectors%20from%20prime%20digits.md#a-prime-family-with-at-most-one-pair-and-full-real-span-of-the-candidate-signs)

## Two spaces of relations at complementary precisions

For any integer matrix \(X\) with \(n\) rows let \(K_i\subset\mathbb F_3^n\) consist of the reductions of integer vectors \(c\) such that \(X^{\mathsf T}c=0\bmod 3^i\), and put \(r_i=n-\dim K_i\). Thus \(r_0=0\). A Smith form gives \(r_i\) as the number of invariant factors with valuation strictly less than \(i\), with infinite valuation assigned to zeros. If modulo \(3^i\) the columns of \(X\) factor through \(d\) features, \(r_i\le d\). Indeed \(X=AB\bmod3^i\) gives \(K_i(A)\subseteq K_i(X)\) and \(A\) has at most \(d\) nonzero invariant factors.

More generally, suppose \(G=XWX^{\mathsf T}\) for an integral symmetric matrix \(W\), \(3^a\mid G\) entrywise, and \(H=3^{-a}G\bmod3\). Then
\[
                   \operatorname{rank}_{\mathbb F_3}H\le r_i+r_{a+1-i}
                 \qquad(0\le i\le a+1).
\]
Indeed \(c^{\mathsf T}Gd\) is divisible by \(3^{a+1}\) when \(c,d\) are suitable lifts from the two relation spaces. Those spaces are thus orthogonal for \(H\). The image of the first space under \(H\) has dimension at least \(\dim K_i-\dim\ker H\) and lies in the annihilator of the second. This proves the inequality even for singular \(H\).

## Lifting signs with low-degree polynomials

Use pivot coordinates on the ternary span of surviving signs, so the \(k\) parameters of an actual row are themselves signs \(v_1,\ldots,v_k\). Every other coordinate is the unique sign congruent to an integer linear form \(z\) in those parameters modulo three. For \(i\ge1\), the odd polynomial
\[
 P_i(z)=z\sum_{b=0}^{i-1}\binom{-1/2}{b}(z^2-1)^b
\]
recovers that sign modulo \(3^i\). The coefficients have only powers of two as denominators. For \(z\) prime to three the truncated inverse-square-root series satisfies \(P_i(z)^2=1\bmod3^i\) and \(P_i(z)=z\bmod3\). The roots of \(T^2=1\bmod3^i\) are precisely the two signs, distinguished modulo three. On multilinearizing with \(v_l^2=1\), the only surviving monomials have odd degree at most \(2i-1\). Hence \(r_i\le D_i(k)\). The sphere supplies \(H=(m/3^a)I_n\bmod3\), of full rank. The preceding inequality proves the sign bound.

## How a genuine ninth-order row saves dimension at modulus nine

There is a sharper bound when \(a=2\) that can use the equations even if they do not shrink \(k\). Substitute the ternary pivot coordinates \(v\) into the surviving signs. Each genuine ninth-order row becomes a homogeneous quadratic \(q_\nu(v)\) over \(\mathbb F_3\), since its prime digits are linear combinations of the edge products \(x_i x_j\) and of the normalizing coordinate \(x_1^2=1\). Products \(v_i q_\nu(v)\), reduced using \(v_i^2=1\), consist of linear and square-free cubic terms. Let \(e\) be the rank over \(\mathbb F_3\) of their **cubic coefficient vectors**, with one column per triple of distinct pivots. Then
\[
             P_N(1)\le\min\{m,\ 2k+\tbinom{k}{3}-e\}
             \qquad(v_3(m)=2).
\]
One may add any proved quadratic consequence of the graph or ordinary rows. The rank \(e\) only requires linear algebra once those equations and pivot coordinates are known.

Indeed \(P_2(z)=(3z-z^3)/2\). After substituting an integral linear form for \(z\), every square-free cubic term has a coefficient divisible by three, from the \(3!\) permutations. All other terms reduce to linear ones on the sign cube. Thus modulo nine the feature matrix needs the linear columns \(v_i\) and the columns \(3v_i v_j v_l\). Every relation \(v_iq_\nu(v)=0\bmod3\) is an exact relation modulo nine among the latter columns and three times the linear columns. Row reduction modulo three eliminates \(e\) cubic features. This gives \(r_2\le k+\binom{k}{3}-e\); combine with \(r_1\le k\). For \(v_3(m)=3\) the same proof instead gives \(P_N(1)\le2(k+\binom{k}{3}-e)\) by using \(r_2\) on both sides.

For example, a row \(v_1v_2-v_3v_4=0\) on \(k\ge4\) otherwise free signs leaves their ternary span unchanged before projective normalization. Its solutions on the first four signs are the even-parity sign words. Four mutually orthogonal rows of length four lie in this set and are independent over \(\mathbb F_3\). The cubic coefficient vectors of its \(k\) multiples are independent: the first four select different triples in the first four indices, and each remaining multiple has its own outside index. That single row therefore saves \(k\) features in the bound. This illustrates the effect of a row of the stated shape; whether it occurs on a specified prime family requires computing the genuine ideal rows there.

## A family with many first-order sums and full real span

There are infinitely many square-free products \(N\) of split primes for which
\[
 P_N(1)\ll(\log\log N)^7 .
\]
At each such input the joint quadratic graph and ordinary cubic equations admit at least \(\exp(c(\log\log N)^2)\) **distinct sums** in the positive interval. At least \(c\log\log N\) of these are pairwise compatible for both signed spherical determinant inequalities. The first-order sign candidates span the full real space, and \(v_3(m)=2\). All genuine higher rows may be imposed in the upper bound. The two lower bounds concern candidates before those higher rows.

Here is the construction. In projective dimension \(t-1\) over \(\mathbb F_3\) there are \(L=(3^t-1)/2\) points. Choose a length \(l=36u\) with \(3\nmid u\) and \(l=L/2+O(1)\). For a projective index \(f\) let \(H_f(v)\) be \(+1\) on its hyperplane and \(-1\) elsewhere. Over \(\mathbb F_3\) this sign is \(1+(f\cdot v)^2\). Two distinct such templates disagree in \(2\cdot3^{t-2}\) coordinates, by counting points where precisely one of the two linear forms vanishes. Their numbers of agreements and disagreements both exceed \(l/2\) for sufficiently large \(t\). Choose \(l/2\) of each to form a set \(T\) of \(l\) coordinates. The two restricted templates are exactly orthogonal and both have constant coefficient \(+1\) in the displayed quadratic representation.

The full real matrix of the \(H_f\)'s is invertible. Its row Gram matrix has diagonal \(L\) and off-diagonal \(L-4\cdot3^{t-2}=(3^{t-2}-1)/2\), so both eigenvalues are positive. The restriction to \(T\) thus has rank \(l\), giving at least \(l\) choices up to sign. Let \(V\) be the ternary space of restrictions to \(T\) of constants plus homogeneous quadratic forms, of dimension \(k_0\le1+\binom{t+1}{2}\).

Take \(b=2^{\lfloor\log_2 t\rfloor}\) blocks with \(m=bl\). In the sign construction impose \(x\in V^{\oplus b}\) by linear rows on the homogeneous coordinates \((t_0,y_{12},\ldots,y_{1m})\) before prescribing the cubic matrix. Here \(t_0=1\) in normalized words and \(y_{1j}=x_j\). Constants belong to \(V\), so the constrained parameter image is nonzero. The same simultaneous prime prescription, triangular graph predicates and prime intervals apply. In particular \(\log N\asymp m^4\), different normalized sign vectors give different sums in \(N<s^3<4N\), and distinct represented rows are orthogonal over the integers. [Prime prescription, normalization and construction with extra linear rows](Orthogonal%20sign%20vectors%20from%20prime%20digits.md)

Choose independently a signed template in each block and normalize globally. This gives at least \((2l)^b/2\) distinct first-order candidates. Their real span is all \(m\) dimensions, since allowing the global sign preserves the span and reversing one block isolates its template by subtraction. Using a fixed template in all blocks and multiplying the block signs by the \(b\) rows of the Walsh matrix gives \(b\) pairwise orthogonal candidates. The matrix entries \((-1)^{i\cdot j}\), for binary indices of length \(\log_2 b\), have row Gram \(bI\). There is also an orthogonal pair obtained by taking the two distinguished templates on every block with the same block signs. Thus the particular transfer to orthogonality of the shorter block signs used for unpunctured projective sets would fail here.

Finally \(v_3(m)=2\). Each block's columns modulo \(3\) factor through at most \(k_0\) features and modulo \(9\) through \(D_2(k_0)=k_0+\binom{k_0}{3}\), by the sign lift above. Concatenating these factorizations and applying \(n\le r_1+r_2\) gives \(n\le b(2k_0+\binom{k_0}{3})=O(t^7)\). Since \(b\asymp t\) and \(\log\log N\asymp t\), this proves all the claims. Intersecting with the actual ninth-order rows before taking the dimension in each block can only reduce this bound. The construction supplies no positive lower bound on \(P_N(1)\).

## A test on general ternary prime words

There is a version that uses the original ternary digits directly. Use any list of words containing one choice for each represented sum, for example all surviving orientations. Suppose the words lie in an affine ternary space of dimension \(k\); coordinates on it make every prime digit \(\ell_p(v)\) affine linear. Use the two signed spherical determinant inequalities to decide which words for **distinct** sums are compatible. It suffices to use any necessary compatibility test for which actual choices are pairwise compatible.

Choose integer weights \(b_p\) and an integer \(t\). Write
\[
 B(v,w)=\sum_p b_p\,\mathbf1_{\ell_p(v)=\ell_p(w)},\qquad B_0=\sum_p b_p .
\]
Suppose \(B_0-t\ne0\), \(a=v_3(B_0-t)\), and \(B(v,w)\equiv t\bmod3^{a+1}\) for every compatible pair of different sums. Then every represented list has size at most
\[
 T_j(k)+T_{j'}(k),\qquad
 T_0(k)=0,\quad T_i(k)=\sum_{b=0}^{2i}2^b\binom{k}{b}\quad(i\ge1)
\]
with \(j,j'\) as above. Thus fixed precision gives a logarithmic power even when the joint list is very large, since \(k\) is at most the number of retained prime digits. Neither the weights nor the auxiliary congruence is assumed to exist on every input.

To prove it take as columns of \(X\) all the digit indicators and the constant one. With diagonal weights \(b_p\) repeated for each color and \(-t\) for the constant feature, the Gram matrix is \(B-t\). On a represented list its scaled reduction has nonzero diagonal and zero off-diagonal. It remains to prove \(r_i\le T_i(k)\). Write \(\omega^2+\omega+1=0\) and \(\pi=1-\omega\). For \(\ell(v)=c+\sum_l c_lv_l\), the exact identity
\[
 3\mathbf1_{\ell(v)=t_0}=1+\operatorname{Tr}_{\mathbb Q(\omega)/\mathbb Q}
 \left(\omega^{c-t_0}\prod_l
 [1+(\omega^{c_l}-1)\mathbf1_{v_l=1}
     +(\omega^{2c_l}-1)\mathbf1_{v_l=2}]\right)
\]
expands in monomials using at most one nonzero-state indicator per parameter. Every coefficient after division by three is an integer: it is the corresponding mixed finite difference of the integer-valued indicator at the zero parameter. A degree \(b>0\) coefficient before division by three belongs to \((\pi)^b\), since each factor and its conjugate contribute one \(\pi\). For a rational integer this entails divisibility by \(3^{\lceil b/2\rceil}\), as \(3\) ramifies with index two. All terms of degree \(b\ge2i+1\) therefore disappear modulo \(3^i\). Counting the remaining features proves the claim. The same low-degree assertion holds when the three labels have been translated independently at the primes.

The hypothesis on \(B\) is appreciably stronger than the real spherical inequality for a general fiber. In particular the large pairwise compatible lists in the existing construction rule out any such certificate of bounded precision on their full candidate lists: the proof would bound those lists themselves. For those inputs one must distinguish the occupied sums by additional arithmetic. [Large lists after simultaneous graph, residue and spherical tests](Orthogonal%20sign%20vectors%20from%20prime%20digits.md#what-happens-on-an-unrestricted-multiplier)
