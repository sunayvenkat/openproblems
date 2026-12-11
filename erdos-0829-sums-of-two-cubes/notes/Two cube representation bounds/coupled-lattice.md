# A lattice realizing binary coupling and exact minimum one

For arbitrarily large \(r=2^m\), a Barnes–Wall lattice \(D\) of minimum squared length one has \(M=r^{\Omega(\log r)}\) marked shortest vectors \(v_i\), one per chosen sign pair. There is a rank-\(M\) lattice \(L\subset\mathbb R^M\) of minimum one, containing the orthonormal \(e_i\), with sign action by \(G=\mathbb F_2^{O(\log M)}\), distinct nontrivial characters, and
\[
\dim_{\mathbb F_2}(L/2L)^G\le r,\qquad
b\in2L\ \Longleftrightarrow\ \sum b_i v_i\in2D
\quad(b\in\mathbb Z^M).
\]

**Marks.** In rank \(2^m\) the kissing number is \(\prod_{j=1}^m(2^j+2)\). The recursive construction embeds the shortest vectors of a scaled rank-\(r/2\) Barnes–Wall lattice among those of \(D\). Select from this copy, and put \(D'=D\cap\operatorname{span}_{\mathbb R}\{v_i\}\). Each shortest vector is primitive. Averaging binary functionals on \(D/2D\) retains at least half the sign pairs on one level set \(\phi(v_i)=1\). Rename the retained count \(M\). [Barnes and Wall, §5](https://doi.org/10.1017/S1446788700025064) · [Nebe, Theorem 3.2 and Lemma 3.5](https://www.math.rwth-aachen.de/~Gabriele.Nebe/papers/BW.pdf#page=7)

**Characters and coupling.** Take \(b_0=\lceil\log_2(M+1)\rceil\). Identify the character group with \(\mathbb F_{2^{b_0}}^2\), and choose \(M\) labels \((x,x^3)\), \(x\ne0\). Distinct unordered pairs have distinct sums since \(s=x+y\ne0\) and \(x^3+y^3=s^3+sxy\) recover their product. Write \(Y_g=\sum c_i\chi_i(g)v_i\). Impose \(Y_g\in D'\) for every \(g\) to define \(L_1\). Fourier summation gives \(|G|c_iv_i\in D'\), hence \(\mathbb Z^M\subset L_1\subset |G|^{-1}\mathbb Z^M\). The diagonal signs preserve \(L_1\). Testing \(c=b/2\) gives the asserted equivalence since all signs coincide modulo two and \(D'\) is saturated in \(D\).

**Norm.** With \(S=\sum c_i^2\), character orthogonality gives \(\mathbb E\|Y_g\|^2=S\). The pair products are orthogonal and \(|\langle v_i,v_j\rangle|\le1/2\) because \(\|v_i\pm v_j\|^2\ge1\) for \(i\ne j\). Thus
\[
\mathbb E\|Y_g\|^4=S^2+4\sum_{i<j}c_i^2c_j^2\langle v_i,v_j\rangle^2\le3S^2/2.
\]
Nonzero lattice values have squared length at least one, hence \(S\ge2/3\) for \(c\ne0\).

**Exact minimum.** Take \(O(\log M)\) maps to 13 colors separating every 13 indices. A uniform map succeeds on a fixed 13-set with probability \(13!/13^{13}\), so independent maps suffice by a union bound. Define \(L\subset L_1\) by requiring \(Z_B=2\sum_{i\in B}c_i\chi_i(g)\in\mathbb Z\) for every color fiber \(B\) and \(g\). These tests accept every \(b/2\). For \(S_B=\sum_{i\in B}c_i^2>0\), orthogonality of pair products gives \(4S_B=\mathbb EZ_B^2\le\mathbb EZ_B^4\le3(4S_B)^2\). Support size at least 13 therefore costs \(S\ge13/12\). A smaller support is separated by one map, so \(2c_i\in\mathbb Z\). Then \(0<S<1\) requires one, two or three nonzero entries \(\pm1/2\). Odd counts contradict \(\phi\). Two contradict distinctness modulo \(2D\), since \(0<\|(v_i-v_j)/2\|<1\). Each \(e_i\) attains one.

**Invariant dimension.** The dual \(L^*\) is generated over \(\mathbb Z[G]\) by the coordinate rows from a basis of \((D')^*\) and the rows \(2\mathbf1_B\). Their integral span under signs is full and its dual is \(L\). Coinvariants of \(L^*/2L^*\) are dual to \((L/2L)^G\), so the dimension is at most \(r/2+O(\log M)\le r\) for large \(r\). Each marked binary class is fixed by the signs. The construction without the color rows also applies to all shortest sign pairs of \(D\), yielding invariant dimension at most \(r\) and minimum squared length at least \(2/3\). These are abstract lattices. Realization as elliptic height lattices remains open.
