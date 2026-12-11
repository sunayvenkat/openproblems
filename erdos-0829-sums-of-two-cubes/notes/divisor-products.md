# Divisor products and elliptic sums

Let \(A\) consist of \(M\ge1\) distinct ordered nonnegative integer points on \(a^3+b^3=n>0\). Write \(D=\{a+b:(a,b)\in A\}\), and let \(E(A)\) count ordered quadruples with the same elliptic pair sum, using the flex at infinity as origin. Then

\[
 E(A)\ll M^{3/2}\min\{|DD|,|D/D|\}. \tag{1}
\]

The constant is absolute. Put \(J=M^3/E(A)\) and \(K_\times=\min(|DD|,|D/D|)/|D|\). Consequently \(M\ll(JK_\times)^2\). Both parameters can grow like a fixed power of \(\log n\) and still give the requested logarithmic power. The earlier [height and additive-energy bound](additive-structure.md) allows arbitrary divisor growth but has an exponential dependence on \(\log^2(2J)\).

## Curvature of the real cubic

The real projective curve is a circle. Its affine part is the graph \(b=\sqrt[3]{n-a^3}\), and it has one real point at infinity. The flexes \((0,\sqrt[3]n)\) and \((\sqrt[3]n,0)\) are the two nonidentity real 3-torsion points. Hence the closed nonnegative arc, which omits the origin, has normalized group parameter \(1/3\le t\le2/3\). We orient this parameter so that \(a\) increases on the arc. The regular differential \(da/(3b^2)=-db/(3a^2)\) gives

\[
a'=c b^2,\qquad b'=-c a^2,\qquad
f'(t)=c(b-a),\qquad f''(t)=-c^2(a^2+b^2)<0,\qquad f(t)=\log(a+b),
\]

where \(c>0\) depends on the normalization. These identities extend to the endpoints. The scale of \(c\) plays no role in (1). Elliptic sums of two points agree exactly when their lifted real parameter sums agree, since all the sums lie in an interval of length \(2/3<1\). The same holds for differences.

In particular **the elliptic sum \(P+Q\) and the integer \((a_P+b_P)(a_Q+b_Q)\) determine the unordered pair \(\{P,Q\}\)**. Indeed, fix the lifted sum \(2t_0\). Strict concavity makes \(f(t_0-h)+f(t_0+h)\) strictly decreasing in \(h\ge0\) within the arc. The argument covers tangents, transposes, and zero coordinates. Equivalently an ordered nonzero elliptic difference and the quotient \((a_P+b_P)/(a_Q+b_Q)\) determine the ordered pair. Inverting \(Q\) interchanges its two coordinates, so the ordered quotient also distinguishes decompositions of a fixed *nonzero sum*. These assertions require neither coprimality nor a rank bound.

## Incidence proof of (1)

Each \(s=a+b\) occurs for at most two ordered points since \(3sab=s^3-n\). Thus \(M/2\le d_0=|D|\le M\). Cut the arc at the diagonal and assign the diagonal point to just one half. On each half \(f\) is strictly monotone. Its inverse \(g\) is strictly convex on the increasing half and strictly concave on the decreasing half. Strictness extends to the endpoint corresponding to the maximum of \(f\).

Take a nonempty half-set \(B\) of lifted parameters, of size \(b_0\), and put \(X=f(B)\). Use \(C=\log D\) for the product bound, or \(C=-\log D\) for the quotient bound. Write \(P_0=|(\log D)+C|\). For \(u\ge1\) let \(U\) be the real differences with at least \(u\) ordered representations in \(B-B\). Consider the points \((X+C)\times U\) and the \(d_0 b_0\) translated graphs

\[
y=g(x-h)-t,\qquad (h,t)\in C\times B .
\]

Two different graphs meet at most once. For unequal horizontal shifts this follows from strict monotonicity of \(g(v+\Delta)-g(v)\) for each fixed \(\Delta>0\) on the common domain. The same argument shows that two distinct points belong to at most one graph. For the incidence count restrict each graph to the interval where \(g\) is defined. Each representation \(y=t_1-t_2\), together with \(h\in C\), contributes a distinct incidence at \((f(t_1)+h,y)\) on the graph indexed by \((h,t_2)\). The crossing-number incidence bound for such graphs gives

\[
 u|U|d_0\ll(P_0|U|d_0b_0)^{2/3}+P_0|U|+d_0b_0 .
\]

For \(u>C_1P_0/d_0\) with a sufficiently large absolute \(C_1\), absorb the middle term. This gives

\[
 |U|\ll {P_0^2b_0^2\over d_0 u^3}+{b_0\over u}
 \ll {P_0^2b_0^2\over d_0 u^3}.
\]

For the last inequality use \(u\le b_0\le d_0\le P_0\), or take \(U\) empty when \(u>b_0\). Set \(u_0=2C_1P_0/\sqrt{d_0}\). Differences of multiplicity at most \(u_0\) contribute at most \(u_0b_0^2\) to energy. Summing the displayed tail over \(2^j u_0\) bounds the remaining contribution by \(O(P_0^2b_0^2/(d_0u_0))\). Hence \(E(B)\ll P_0b_0^2/\sqrt{d_0}\). Finally \(E^{1/4}\) is the \(L^4\) norm of an exponential sum on the compact dual of the finitely generated group of parameters. Apply its triangle inequality to the two halves and use \(d_0\ge M/2\). This proves (1). The incidence estimates here are instances of known strictly convex translate bounds. [Székely on crossing numbers and incidences](https://doi.org/10.1017/S0963548397002976) · [Elekes, Nathanson and Ruzsa on convexity and sumsets](https://www.theoryofnumbers.com/melnathanson/pdfs/nath1999-95.pdf) · [Shkredov on rich differences](https://arxiv.org/abs/1410.5662)

Theorems 1.1 and 1.2 of Li and Roche-Newton give, for \(P_0=\min(|DD|,|D/D|)\),

\[
 P_0^6|A-A|^5\gg {M^{14}\over\log^2(2M)},\qquad
 P_0^{10}|A+A|^9\gg {M^{24}\over\log^2(2M)} .
\]

Apply their theorems directly to the lifted parameter set, \(f\), and \(\pm\log D\). Continue \(f\) beyond each endpoint by a strictly concave quadratic matching the value and first derivative. For a full fiber \(A=-A\), so both estimates concern the same elliptic sumset. In particular \(\max(P_0,|A+A|)\gg M^{14/11}/\log^{2/11}(2M)\). [Li and Roche-Newton, Theorems 1.1 and 1.2 and Corollary 3.3](https://www.impan.pl/shop/en/publication/transaction/download/product/83486#page=2)

## A multiplicative restriction visible at each prime

Put \(\omega=(-1+i\sqrt3)/2\) and \(z_P=-\omega(a+\omega b)/(a+b)\). Then \(z_P+\bar z_P=1\), \(z_P\bar z_P=n/(a+b)^3\), and \(P\mapsto z_P\) is injective. In fact \(z_P=(1+i\sqrt3(b-a)/(a+b))/2\), and the ratio \((b-a)/(a+b)\) determines the point on its ray. Writing \(z_j=(1+iu_j)/2\), the real and imaginary parts of \(4z_1z_2\) determine \(u_1u_2\) and \(u_1+u_2\). Thus the product \(z_Pz_Q\) itself determines the unordered pair. This is the quadratic coefficient comparison in the Bose–Chowla construction. [Nathanson on the Bose–Chowla argument](https://arxiv.org/abs/2104.12711)

The ring of Eisenstein integers has six units, so the fractional ideal \((z_Pz_Q)\) has at most six unordered decompositions, counted among *all* points of \(A\). On a subset where all arguments of \(z_P\) fall in an interval of length strictly less than \(\pi/6\), there is at most one. Indeed the products then occupy an angular interval of length less than the unit separation \(\pi/3\).

For a primitive fiber, label the three branches at \(p^e\Vert n,\ p\equiv1\bmod3\), by \(0,+,-\), with 0 corresponding to \(p\mid a+b\). In the two conjugate primes above \(p\), the valuation vector of \(z_P\) is respectively \((-e,-e),(e,0),(0,e)\), after choosing the order of the conjugate primes. This follows from factoring \(n=(a+b)(a+\omega b)(a+\bar\omega b)\) and pairwise coprimality away from 3. The nonsplit valuations are fixed by \(n\). At an inert prime \(p^e\Vert n\) the valuation of \(z_P\) is \(-e\). At 3 the unique prime above it gives a valuation fixed by \(n\) since \(v_3(a+b)=v_3(n)-1\) whenever \(3\mid n\). Thus the three possible vectors at each split prime are affinely independent, and adding two of them records precisely their unordered pair of symbols. Within one of the angular intervals, knowing the unordered pair of symbols at every prime determines the unordered pair of full words. This extra constraint still permits exponential-size abstract codes.

For a primitive pair with fixed nonzero elliptic sum \(S\), put \(k=|\operatorname{supp}\chi_n(S)|\), the number of split coordinates where its [local ternary character](crt-lifts.md) is nonzero. Outside the support the two endpoint labels are negatives, so they are either both zero or both nonzero. Consequently the quotient of their integer sums has valuation zero there and at the nonsplit primes. At each of the \(k\) remaining primes its exponent is one of \(0,\pm v_p(n)\). The real uniqueness for a fixed sum and ordered quotient therefore bounds the number of ordered decompositions of \(S\) into primitive nonnegative points by \(3^k\).

## Bounded multiplicity of products of every fixed length

For each \(k\ge1\) there is a constant \(C_k\) with the following property. On any \(F_d\) with \(d>0\), let \(\Gamma\subset F_d(\mathbb Q)\) have rank \(r\). For every \(w>0\), at most \(C_k^{1+r}\) ordered tuples in \(\Gamma^k\) satisfy

\[
\prod_{i=1}^{k}s(P_i)=w,\qquad s(P)=u(P)+v(P)
\]

where \(u(P),v(P)\) are the two affine Fermat coordinates and \(s(O)=0\). The result includes affine points with a negative coordinate.

Indeed \(s\) extends to a degree-two morphism \(F_d\to\mathbb P^1\), since on \(Y^2=X^3-432d^2\) it equals \(12d/X\). There is no real point with \(X=0\). Thus \(s\) is finite and bounded on the whole real circle, is positive off \(O\), and is zero at \(O\). If the product fiber contains a rational tuple, its prescribed value is rational. In \((\mathbb P^1)^k\) homogenize the equation as \(\prod x_i=w\prod y_i\). Its pullback to \(F_d^k\) is a divisor. For the ample product line bundle \(L=\boxtimes_i s^*\mathcal O(1)\) the sum of the degrees of its irreducible components, counted with their multiplicities, is \(L^k=2^k k!\). At all real tuples each \(y_i\ne0\), so every real point of the projective divisor satisfies the affine equation.

Uniform Mordell–Lang covers its intersection with \(\Gamma^k\) by at most \(c(k)^{1+kr}\) intersections with cosets contained in these components. Each coset meeting \(\Gamma^k\) at \(Q\) contains at most \(|F_d(\mathbb Q)_{\rm tors}|^k\) points of \(\Gamma^k\). Otherwise two such points differ by a vector \(T\) of infinite order, and \(Q+jT\) lies in the same coset for every integer \(j\). At least one coordinate \(T_i\) has infinite order. Some subsequence of \(Q_i+jT_i\) tends to \(O\) in the real circle. Along that subsequence its \(s\) value tends to zero while all the other factors remain bounded. This contradicts the constant positive product. The rational torsion order is uniformly bounded, giving the asserted \(C_k^{1+r}\). [Gao, Ge and Kühne, Theorem 1.1](https://pmihes.centre-mersenne.org/item/10.5802/pmihes.26.pdf#page=2) · [Garcia-Fritz and Pasten on multiplicative shifts of degree-two images](https://arxiv.org/abs/2605.14962)

For the integral fiber let \(\Gamma\) be the group generated by its points on \(F_d\). Each integer \(a+b=ms(P)\) divides \(n=dm^3\). Counting the products of \(k\) of these divisors therefore gives the unconditional inequalities

\[
 R(n)^k\le C_k^{1+\operatorname{rank}\Gamma}|D^{(k)}|
 \le C_k^{1+\operatorname{rank}\Gamma}\tau(n^k),\qquad
 D^{(k)}=\{d_1\cdots d_k:d_i\in D\}. \tag{2}
\]

The same claim applies to any subset with its own rank and cardinality. In particular the multiplicative energy of \(D\) is at most \(C_2^{1+\operatorname{rank}\Gamma}|D|^2\). For fixed \(k\), primes below \((\log n)^{1-\epsilon}\) contribute \(o(\log n/\log\log n)\) to \(\log\tau(n^k)\). At larger primes use \(1+ke\le(k+1)^e\), and then let \(\epsilon\) tend to zero. This gives the upper constant \(\log(k+1)/k\) in (2) on the \(\log n/\log\log n\) scale whenever \(\operatorname{rank}\Gamma=o(\log n/\log\log n)\). Taking \(k\) arbitrarily large gives little-o there. Height packing and the descent bound also give little-o in this regime. The product estimate supplies the additional uniform bound on *each individual* \(k\)-fold multiplicity.

The same argument applies to any prescribed sum of \(k\) reciprocals \(1/s(P_i)\) of nonzero values. The projective equation still has multidegree \((1,\dots,1)\) in the \(s\)-coordinates. One can see the real obstruction even at its boundary. For \(Q+jT\) in a coset, omit the finitely many integers \(j\) at which a varying, nontorsion coordinate hits \(O\), and choose a subsequence approaching \(O\). Any torsion coordinates repeat their initial nonzero values by restricting to multiples of their orders. The indicated reciprocals then remain positive and one tends to infinity, contradicting the prescribed finite sum. Thus a geometric progression of length \(H\) contains at most \((C_k^{1+r} kH)^{1/k}\) of the divisor sums \(a+b\). The same estimate holds for the complementary divisors \(n/(a+b)\) in an arithmetic progression of length \(H\). Indeed, its \(k\)-fold product or sum, respectively, has at most \(k(H-1)+1\) values. A more general lower bound for the *number* of iterated values under a non-group correspondence follows from the algebraic-group expansion theorem of Harrison, Mudgal and Schmidt. [Harrison, Mudgal and Schmidt, Theorem 2.1](https://arxiv.org/html/2603.06483v1#S2.SS1)

## High elliptic energy forces nearly all fixed-length divisor products to be distinct

For every fixed \(k\ge2\) there is an absolute exponent \(a_k\) such that, for every finite nonempty set \(A\) of representations and \(K=|A+A|/M\),

\[
 \max_{w>0}\#\{(P_1,\ldots,P_k)\in A^k:\textstyle\prod_i(a_i+b_i)=w\}
 \le (2K)^{a_k}.
 \tag{3}
\]

This bounds the multiplicity of each individual product in the *whole* set \(A\), even when its ambient rank grows. To prove it, project to the free quotient of the rational elliptic group. There are at most an absolute constant \(T\) points in each projection fiber. Thus the projected set \(\bar A\) still has doubling at most \(TK\). By weak polynomial Freiman–Ruzsa there is a subset \(\bar B\), of size at least \(|\bar A|(2K)^{-O(1)}\), in a translate of a subgroup of rank \(O(\log(2K))\). Here one may take the intersection of the affine direction space with the integer lattice. Take a maximal disjoint family of translates \(x+\bar B\) with \(x\in\bar A\). All are in \(\bar A+\bar A\), so there are at most \((2K)^{O(1)}\) such translates. By maximality every element of \(\bar A\) is in some \(x+(\bar B-\bar B)\). Lifting the direction subgroup and including rational torsion covers \(A\) by that many translates of a single subgroup of rank \(O(\log(2K))\). [Gowers, Green, Manners and Tao, Theorem 1.3](https://arxiv.org/pdf/2311.05762#page=2)

Specify one of the translates for each coordinate of a tuple. All its coordinates then belong to a common subgroup of rank \(O(\log(2K))+k\). The preceding rational product theorem bounds the number of tuples with a fixed product by \((2K)^{O_k(1)}\) for this selection. Summing over the at most \((2K)^{O(k)}\) selections proves (3). The same proof bounds each fixed sum of \(k\) positive reciprocal coordinates.

When only \(J=M^3/E(A)\) is given, Balog–Szemerédi–Gowers gives \(B\subset A\) of size at least \(M/(2\sqrt J)\) with difference doubling \(O(J^4)\). The sum doubling of \(B\) is at most \((2J)^{O(1)}\) by Plünnecke–Ruzsa. Apply (3) on \(B\), and enlarge \(a_k\) if needed. This proves

\[
 |D^{(k)}|\ \ge\ {M^k\over(2J)^{a_k}},\qquad
 M^k\ \le\ (2J)^{a_k}\tau(n^k).
 \tag{4}
\]

In particular \(\log M=o(\log n/\log\log n)\) whenever \(\log(2J)=o(\log n/\log\log n)\), with no condition on the rank. For (4) first hold \(k\) fixed in the divisor estimate following (2), then take \(k\) arbitrarily large. Thus along any sequence with \(\log M\ge\eta\log n/\log\log n\) for fixed \(\eta>0\), the normalized energy \(E(A)/M^3\) must be at most \(\exp(-c_\eta\log n/\log\log n)\). Values of \(J\) comparable to \(M\) are still possible for genuine fibers. [Reiher and Schoen on quantitative Balog–Szemerédi–Gowers](https://arxiv.org/abs/2308.10245) · [Petridis on Plünnecke–Ruzsa](https://arxiv.org/abs/1101.3507)

## Almost all divisor sums on a cyclic subgroup are multiplicatively independent

Write \(n=dm^3\), \(d\) cube-free, and fix any nontorsion rational point \(R\) on \(F_d\). For \(j\ge1\), let \(s_j=u(jR)+v(jR)\) in the rational coordinates of \(F_d\). Apart from at most 14 positive indices, the \(s_j\) are multiplicatively independent over the integers. More precisely, each retained index \(j\) has a different split prime \(p_j\nmid6d\) with \(v_{p_j}(s_j)<0\) and \(v_{p_j}(s_i)=0\) for every \(1\le i<j\).

Use the Mordell model \(Y^2=X^3-432d^2\), on which \(s_j=12d/X(jR)\). Write \(X(jR)=A_j/B_j^2\) in lowest terms. For every \(j>12\), the numerator \(A_j\) has a prime factor absent from all earlier numerators. Discard the first 12 indices and the first appearances of 2 and 3. A prime \(p>3\) dividing \(d\) can first appear in the numerator only at \(j=1\), by the component-group calculation of Everest, Ingram and Stevens. Thus at every remaining \(j\) a primitive numerator prime \(p_j\) is good. Its reduction has \(X=0\), hence \(Y^2=-3(12d)^2\), forcing \(p_j\equiv1\bmod3\). The two points with \(X=0\) form, with the origin, a subgroup of order three. In the cyclic group generated by the reduction of \(R\), the first hit on either nonzero point of this subgroup is at index \(j\). The order of the reduction is therefore \(3j\). In particular no earlier \(iR\) reduces to infinity either. This proves all the asserted valuations. In a putative multiplicative relation use the prime for the greatest index with nonzero exponent. [Everest, Ingram and Stevens, Theorem 2.3 and Section 3](https://www.cambridge.org/core/services/aop-cambridge-core/content/view/CC8969923369008EE487155720A6C2C7/S1461157000000024a.pdf/primitive-divisors-on-twists-of-fermats-cubic.pdf#page=6)

For represented indices \(ms_j\) is an integer, so these distinct primes all divide \(m\). Any cyclic subgroup contributes at most \(2(14+\#\{p\mid m:p\equiv1\bmod3,\ p\nmid 6d\})\) ordered representations. For a subset on this subgroup, delete at most 14 distinct values from \(D\). The remaining integer sums have distinct products for every multiset of any prescribed size \(h\), since the common factor \(m^h\) cancels. This proves almost maximal product growth on cyclic subgroups even when the elliptic sumset is small. Passing to the union of many independent directions is the unproved step for unrestricted ranks.
