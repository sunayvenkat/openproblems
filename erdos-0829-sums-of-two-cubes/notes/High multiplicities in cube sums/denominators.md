# Joint ramification of the two differences of cube representations

Write \(n=dm^3\), with \(d>0\) cube-free. A positive representation \((A_j,B_j)\) gives the rational point \(P_j=(a_j/W_j,b_j/W_j)\) of \(F_d:x^3+y^3=d\), where \(g_j=\gcd(A_j,B_j)\), \(a_j=A_j/g_j,\ b_j=B_j/g_j,\ W_j=m/g_j\). The three last integers are pairwise coprime. Negation interchanges the affine coordinates. For distinct unordered representations the two points \(R_\pm=P_i\pm P_j\) are affine. In primitive coordinates write \(R_\pm=(u_\pm/w_\pm,v_\pm/w_\pm)\) with \(w_\pm>0\), \(q_\pm=u_\pm^2-u_\pm v_\pm+v_\pm^2\), and let \(B_\pm\) be the positive squarefree part of \(q_\pm\). Thus \(q_\pm=B_\pm k_\pm^2\). These \(B_\pm\) label the two complementary genus-two curves in the previous report. The subscripted \(B_\pm\) are squareclasses, while \(B_j\) denotes an original summand.

## What can the two complementary squareclasses say together?

### Takeaway

On a squarefree input the primes in the symmetric difference of the coordinate-sum divisors must ramify in at least one complementary squareclass. A prime that ramifies in both must be in that symmetric difference. This bounds actual leaves at one anchor across arbitrarily many complementary curves and arbitrarily many external primes.

### Cited Findings

- The local rotation formula writes \(q_\pm=3^{\epsilon_\pm}C_\pm\kappa_\pm^3\), where at a split prime the correction has exponent \(\min(v_p(d)+3v_pW_i,v_p(d)+3v_pW_j)\) precisely when the corresponding two nonzero boundary depths occur on different branches. [Prior report, “The squareclasses seen from one representation”](<../../reports/Divisor classes of elliptic differences.md>)
- The determinant estimate for coordinate-sum divisors bounds primitive represented sums in a ball of logarithmic radius \(A\log n/\sqrt h\) by a polynomial in \(h\), for every fixed \(A\). Here \(h\) is the number of split input primes, with at most one extra place at three. [Previous project note, “Separation of the coordinate sums”](../Separation%20of%20the%20coordinate%20sums.md)
- The two rational 3-isogeny descents on a Mordell curve take values in quadratic étale algebras and give its rational rank from the sizes of the two descent images. [Cohen and Pazuki, Propositions 2.2–2.3](https://arxiv.org/pdf/0903.4963#page=4)

### Inferences

Assume \(n\) is squarefree and admits two distinct positive unordered representations. Write \(s_i=A_i+B_i,\ s_j=A_j+B_j\) and \(D=s_i s_j/\gcd(s_i,s_j)^2\). The following are ordinary integer divisibilities:
\[
 G:=\gcd(n,B_+,B_-)\ \mid\ D\ \mid\
 U:=\operatorname{lcm}(\gcd(n,B_+),\gcd(n,B_-)),\qquad
 D/G\mid\operatorname{rad}(\gcd(n,\kappa_+\kappa_-)).                    \tag{1}
\]
Also \(\gcd(s_i,s_j)=s_i/\gcd(s_i,U)=s_j/\gcd(s_j,U)\). At every \(p\ge5\) dividing \(n\) which is prime to \(B_+B_-\), at least one of
\[
                     (3B_+/p),\qquad(3B_-/p)
\]
is \(+1\). At an input prime \(2\bmod3\) larger than three both are \(+1\).

Here is the local argument. At \(p\ge5\) dividing \(n\) both coordinates of each input row are units. On the good plane cubic \(F_1:X^3+Y^3=Z^3\) over \(\mathbb Q_p(\sqrt[3]d,\omega)\), the map \([a:b:W]\mapsto[a:b:W\sqrt[3]d]\) makes its reduction one of the three infinity flexes. Write its label \(h_i\in\mathbb Z/3\) in the elliptic group of flexes, with \(h_i=0\) precisely when \(p\mid s_i\). The signed differences reduce to \(h_i\pm h_j\). A neutral difference has \(q_\pm\) a unit. At a nonneutral flex, \(u_\pm+v_\pm\) is a unit, so \(v_pq_\pm=1+3v_pw_\pm\). If exactly one of \(h_i,h_j\) is zero, both difference labels are nonneutral. At least one difference has \(v_pw_\pm=0\), by the local depth lemma proved below. Thus at least one \(q_\pm\) has valuation exactly one. Conversely, both \(B_\pm\) ramifying requires both difference labels nonneutral, which forces exactly one of \(h_i,h_j\) to vanish. If both labels vanish, neither \(q_\pm\) is divisible by \(p\). These statements prove the first two divisibilities and the gcd identities. There is no lost prime at 3 since a primitively represented multiple of 3 is a multiple of 9. Every inert \(p\mid n\), including 2, divides both sums and neither norm. At a switched prime in \(D/G\), the other norm has even positive valuation, so its rotation modulus is divisible by \(p\) by the local rotation formula. Finally if \(p\nmid B_\pm\) and \(q_\pm\) is a unit, neutral reduction gives \(q_\pm\equiv3u_\pm^2\bmod p\), hence \((3B_\pm/p)=1\). Both symbols being \(-1\) would force both differences nonneutral and both norm valuations positive even, contradicting the exact exponent one just proved.

Given \(i\), \(D\) determines \(s_j\) as the squarefree part of \(s_iD\), and \(s_j\) determines the unordered row. Thus \(\#\{j:U\le Y\}\le \lfloor Y\rfloor\). If \(\operatorname{supp}(U)\) is contained in a fixed set \(S\) plus at most \(k\) row-specific primes, then the number of leaves is at most
\[
                 2^{|S|}\sum_{\ell=0}^{k}\binom{h}{\ell}.
\]
Here \(h\) can count only the split input primes outside \(S\). More substantially, all leaves satisfying \(\log U\le A\log n/\sqrt{\max(1,h)}\) together number \(O_A((1+h)^{C_A})\). This follows from \(D\mid U\) and the cited primitive divisor-ball theorem. No bound on the norms or the ranks of the complementary curves enters. At \(n=1729\), \((1,12),(9,10)\) give \(q_-=542659,\ q_+=5187\), \(B_-=19,\ B_+=3\cdot1729\). Thus \(G=19<D=247<U=1729\), and \(\kappa_-=13,\kappa_+=1\).

There is also a one-sign count from a different mechanism. Put \(H=\log(2n)\), \(K_+=\mathbb Q(\sqrt{3B})\) and \(K_-=\mathbb Q(\sqrt{-B})\) for \(B>0\) squarefree. Interpret \(K_+\) as the split étale algebra if \(B=3\), with class rank zero. Define
\[
 z_d(B)=\sum_{\substack{p\mid d\\p\nmid6B}}
          \bigl(\mathbf1_{(3B/p)=1}+\mathbf1_{(-B/p)=1}\bigr).
\]
The rational rank \(r_B\) of \(Y^2=X^3+108B^3/d^2\) satisfies
\[
      r_B\le O(1)+\dim_{\mathbb F_3}\mathrm{Cl}(K_+)[3]
                    +\dim_{\mathbb F_3}\mathrm{Cl}(K_-)[3]+z_d(B).       \tag{2}
\]
Indeed scale to a sixth-power-free integer coefficient \(c\) in the class of \(108B^3d^4\), and use the descent \(Y+\sqrt c\) and its analogue on the \(-27c\) isogenous model. Each has cube norm \(X^3\). At a nonsplit prime this forces valuation zero modulo three because the residue degree is one or two. At any split prime not dividing \(6dB\), a nonintegral \(X\) gives both conjugate valuations equal to \(v_p(Y)=3v_p(X)/2\), while when \(X\) is integral the conjugates differ by the unit \(2\sqrt c\). Whichever is divisible then has cube valuation by the norm condition. Each split \(p\mid d\) with \(p\nmid6B\) thus costs at most one independent valuation, and \(p\mid B,\ p\ge5\) ramifies in both quadratic algebras, so costs zero. The primes at two and three cost boundedly many dimensions. The kernel after recording valuations modulo three maps to the ideal class 3-torsion with kernel contained in the units modulo cubes, of bounded dimension. In the split algebra take the two copies of the same rational calculation and use the norm relation. The special zero-abscissa torsion values in split descent have support dividing \(2c\). The standard 3-isogeny rank formula now yields (2).

Combining (2) with the previous complementary height bound, for fixed \(A,C,\delta>0\) and \(d\ge n^\delta\), all leaves having at least one sign with \(B_\pm\le H^A,\ z_d(B_\pm)\le C\log(2H)\) total \(H^{O_{A,C,\delta}(1)}\). In fact the crude quadratic class number bound gives each 3-rank \(O_A(\log(2H))\), and \(1+\sqrt{H/(1+\log(dB))}\) is bounded in terms of \(\delta\). There are at most \(H^A\) possible \(B\). All prime factors in the other norm remain free. [Prior complementary height bound, equation (6)](<../../reports/Divisor classes of elliptic differences.md>)

### Gaps

Neither the number of complementary squareclasses nor the joint core support in (1) is uniformly small on every input. Genus-two uniformity would count points for a fixed squareclass. The established uniform Mordell–Lang theorem also includes the Jacobian rank. [Dimitrov, Gao and Habegger](https://annals.math.princeton.edu/2021/194-1/p04)

## What survives when the denominator and the summand contents vary?

### Takeaway

Joint signed denominators recover the exact denominator depth of a leaf at every prime with an anchor of greatest depth, including bad reduction at primes at least five. Combined with two norm tests they recover its full sum-divisor exponent. A sparse-exception count holds at every integer.

### Cited Findings

- Reduction on a smooth integral cubic is a group homomorphism, its kernel is a formal group, and the formal group law has linear part \(X+Y\). [Silverman, Chapters IV and VII](https://doi.org/10.1007/978-0-387-09494-6)
- The earlier joint formulas control the exact norm of one signed difference, including when two primitive Fermat denominators have different local depth. [Local proof for the prior report](<../Divisor classes of elliptic differences/denominators.md>)

### Inferences

Divide the entire list by the gcd of all summands before starting. This changes the input by a cube, preserves its count for that list, and ensures \(\operatorname{lcm}_iW_i=m\). For each \(p\ge5\) dividing \(n\) select an anchor \(i=i(p)\) with \(v_pW_i=v_pm\). Put \(e=v_pd,\ f=v_pm,\ N_p=e+3f=v_pn\). For any leaf \(j\ne i(p)\),
\[
                 v_pW_j=\min(v_pw_+,v_pw_-),                            \tag{3}
\]
using the two signed differences from the selected anchor. To see this, an input is active (reduces to a flex on \(F_1\)) exactly when \(e+3v_pW>0\). Its flex can be translated to the identity by \((X,Y,Z)\mapsto(\omega^kX,\omega^{-k}Y,Z)\). At the identity use \(Z/Y\) as a local parameter. Its normalized valuation at the translated row is \(e/3+v_pW\). For two active inputs, write their translated parameters \(t_i,t_j\). The formal parameters of their sum and difference start with \(t_i+t_j,t_i-t_j\), with errors of valuation strictly greater than \(\min(v_pt_i,v_pt_j)>0\). With unlike depths both valuations equal the minimum. With equal depths at least one equals it since 2 is a unit. Translating back preserves the parameter depth of the reduced flex, proving (3). If the leaf is inactive then \(e=0,v_pW_j=0\). Adding or subtracting an element of the three-flex subgroup preserves its affine complement upon reduction, hence both output denominators are units. The selected anchor is active since \(N_p>0\).

Write \(b=\min_\pm v_pw_\pm,\ t=e+3b\), and \(r_\pm=\mathbf1_{p\mid q_\pm}\). For \(t>0\), \(r_\pm\) is the indicator of \(h_i\pm h_j\ne0\). Thus for an active leaf its neutral label holds precisely when either (i) the anchor is neutral and both bits vanish or (ii) the anchor is nonneutral and both bits equal one. For an inactive leaf put \(z=0\). Otherwise put \(z=1\) for a neutral leaf and \(0\) for a nonneutral one. For its *raw* coordinate sum,
\[
                          v_p(A_j+B_j)=f-b+tz.                            \tag{4}
\]
Indeed the raw scale has valuation \(f-b\); in primitive coordinates the active neutral sum has the entire \(p\)-part of \(dW_j^3\), and all other sums are units. In particular at every prime dividing a cube-free core (away from 2,3), \(v_pq_\pm\not\equiv0\bmod3\) exactly when \(h_i\pm h_j\ne0\), even when denominators vary. The intersection of these two cubic supports detects exactly the switched neutral labels there.

For a power-class-only bound put \(k_p=2^{1+v_2(N_p)}\). Mark \(p\) exceptional on leaf \(j\ne i(p)\) if either
\[
        \min_\pm v_pw_\pm<f,\qquad\text{or}\qquad
                v_pq_+\not\equiv0\pmod{k_p}\quad\text{or}\quad
                v_pq_-\not\equiv0\pmod{k_p}.                            \tag{5}
\]
When \(j=i(p)\) declare no exception at that prime. At a nonexceptional prime the raw exponent in (4) equals that on the fixed local anchor. In fact \(b=f\), so both inputs have depth \(N_p/3\). If their neutral bits differed, both output labels would be nonneutral, and the formal parameter calculation gives one output of depth exactly \(N_p/3\). Its norm has valuation precisely \(N_p\), a contradiction to (5). Swapped and equal nonneutral labels do not change the raw exponent.

Consequently for each fixed \(k\) the number of actual leaves having at most \(k\) exceptional primes in (5) is \(O_k((1+\log n)^{k+2})\), for every input and any choice of locally deepest anchors. Indeed the exponent at \(p\) is known outside the exceptions; there are at most \(\sum_{p\mid n}v_pn\ll\log n\) choices for a changed prime and an alternative exponent. At two and three allow each exponent between zero and \(v_pn\). The resulting divisor of \(n\) gives at most one unordered row, by \(3(A_j+B_j)A_jB_j=(A_j+B_j)^3-n\). A fixed shared set \(S\) of unrestricted primes multiplies this bound by at most \(\prod_{p\in S}(1+v_pn)\). At squarefree inputs \(k_p=2,f=0\); each sign test then involves just the complementary squareclass.

Exact checks used \([a:b:1]\) and \([c:e:1]\) on the *original* cubic. With \(l=a^2c+b^2 e-n,\ t=ac^2+be^2-n\), their sum has coordinates \([bt-el:at-cl:m(t-l)]\) on \(F_d\) before reduction to a primitive triple. Swapping the second row gives the difference. Among all \(1\le a\le b\le320\) there are 283 pairs of distinct unordered representations (30 on squarefree inputs). The sign/support table was checked in 786 cases with \(p\ge5\) dividing the cube-free core. For (3)–(5), normalizing each pair by the common content gives 1,605 eligible prime/ordered-anchor checks, including 31 with a strict denominator drop and 43 requiring \(k_p>2\).

### Gaps

The local anchors need only attain the maximum at their own primes. No estimate above bounds how frequently (5) occurs without extra information about an input. At primes where both denominator depths are zero on a good cubic, a simultaneous collision can be caused by reduced two-torsion; the active-anchor condition in (3) avoids that inference.

## Can one genuine small fiber simultaneously defeat many of these prime restrictions?

### Takeaway

For all sufficiently large \(X\), any prescribed allocation of eligible split primes through \(c_\epsilon\log X\) to two sets can occur: primes in the first divide the input and ramify in both complementary squareclasses, while primes in the second lie outside the input and ramify in just one. The entire positive representation count is bounded independently of \(X\).

### Cited Findings

- The quadratic-form family gives \(n=7F_1F_2F_3\), coordinate sums \(F_1,F_2\), \(\kappa_-=K,\ \kappa_+=1\) on the squarefree values in its fixed small classes. The resultants and the uniform lower-bound sieve in polynomially growing progressions are proved there. [Previous report, Theorem 2 and its proof](<../../reports/Divisor classes of elliptic differences.md>)
- The sieve input is the fundamental lemma of the lower-bound sieve for a fixed sieve dimension. [Evertse's exposition](https://pub.math.leidenuniv.nl/~evertsejh/Fundamental%20Lemma.pdf#page=3)

### Inferences

Fix \(\epsilon>0\). Set \(T\asymp X^{1/6}\) small enough and \(y=c_\epsilon\log X\). Partition arbitrarily the primes \(7<p\le y,\ p\equiv1\bmod3,\ p\ne13\) into \(S_{\rm in},S_{\rm out}\). There are \(\gg_\epsilon X^{1/3-\epsilon}\) distinct squarefree \(n\asymp X\) with \(2\le U(n)=O(1)\) and a single pair such that
\[
 \begin{array}{c|ccc}
            &v_p n&v_p q_-&v_p q_+\\ \hline
 p\in S_{\rm in} &1&1&1\\
 p\in S_{\rm out}&0&3&0 .
 \end{array}                                                              \tag{6}
\]
The constants can be chosen independently of the allocation.

Use the old family at \(r,u\in[T,2T]\), retaining its classes \((0,1)\) modulo \((2\cdot3\cdot7\cdot13)^2\). The four forms are
\[
\begin{split}
 F_1&=13u^2+114ru+252r^2,\quad F_2=19u^2+138ru+252r^2,\\
 F_3&=u^2+6ru+12r^2,\qquad K=13u^2+98ru+196r^2 .
\end{split}
\]
At each \(p\in S_{\rm in}\) choose \(u=1\bmod p^2\), a simple root in \(r\) of \(F_1(r,1)\bmod p\), and a lift with \(v_pF_1=1\). For \(p\in S_{\rm out}\) do the same with \(K\) instead. Their discriminants are \(-108,-588\), whose squareclasses are \(-3\), and the resultants against the other forms are units at these primes. At inert primes through \(y\) use \((r,u)=(0,1)\bmod p^2\), avoiding all four forms. The combined modulus is \(q_0=\exp(O(y))\) in every allocation.

For clarity, the uniform squarefree step also tolerates the primes of \(S_{\rm in}\) which now divide \(n\). Sieve only primes outside \(q_0\). Each unprescribed \(p\) has at most \(1+8(p-1)\) forbidden classes modulo \(p\), the union of at most eight projective lines. At level \(T^{1/3}\) the sum of the progression errors is \(T^{o(1)}(T^{4/3}/q_0+T^{2/3})\). The fixed-dimensional lower sieve to \(T^\delta\), with \(\delta>0\) fixed small and \(q_0\le T^\eta,\ \eta<\delta/4\), leaves \(\gg(T/q_0)^2/\log^8T\). Nonprimitive parameters carrying a shared prime \(p>T^\delta\) cost \(O(T^{2-\delta}+T\log T)\). Each simple root of a form modulo \(p^2\) is an index-\(p^2\) lattice and contributes \(O(1+T^2/p^2)\) primitive vectors in the box: in a one-dimensional intersection there are at most two, and otherwise the two successive minima have product comparable to \(p^2\) and the second is \(O(T)\). Summing \(T^\delta<p\ll T\) costs \(O(T+T^{2-\delta})\). The original resultants exclude remaining shared prime factors among distinct \(F_i\). Thus \(n,K\) are squarefree, and every unprescribed prime divisor exceeds \(T^\delta\).

At \(p\in S_{\rm in}\) exactly one of the sums \(F_1,F_2\) is divisible by \(p\), neither rotation modulus is, and both nonneutral differences contribute valuation one by the exact local rotation formula. At \(p\in S_{\rm out}\), \(p\nmid n\), \(v_p\kappa_-=1,\ \kappa_+=1\). The same formula gives valuations three and zero respectively, proving (6).

It is important here that the bounded fiber does **not** follow by counting the divisors of \(n\), since \(S_{\rm in}\) can contain \(\gg\log X/\log\log X\) primes. Instead put \(L=\prod_{p\in S_{\rm in}}p\) and \(R=n/L\). On choosing \(c_\epsilon\) small, \(L<n^{1/3}\); the unprescribed factors of \(R\) are \(>T^\delta\), so \(\omega(R)=O(1)\). At every \(p\mid R\), a primitive representation has both coordinates units; its projective ratio \(A/B\) is one of at most three cube roots of \(-1\). Fix one positive ordering per unordered pair. If two rows have all these local ratios equal, \(R\) divides their determinant. The determinant is nonzero because proportional positive rows of the same cube sum are equal. Moreover \(\lvert A_i B_j-A_j B_i\rvert<n^{2/3}\), since each of the two strictly positive products is below \(n^{2/3}\). This contradicts \(R>n^{2/3}\), so the fiber has at most \(3^{\omega(R)}=O(1)\) rows. This also bounds the number of possible ordered pairs \((F_1,F_2)\) per output \(n\). At fixed positive values the two independent binary quadratics give two distinct nonsingular projective conics, with at most four common points by Bézout. Shrinking \(c_\epsilon\) gives the number of distinct inputs asserted above. Taking all the prescribed primes in \(S_{\rm in}\) attains \(\gg \log n/\log\log n\) common core factors of \(B_+,B_-\) on a single edge.

### Gaps

The jointly ramified primes in (6) may be concentrated on a single pair in a bounded fiber. The constructions and counting criteria do not decide how many such pairs can coexist at an arbitrary integer. Neither a pointwise bound for unrestricted \(U(n)\) nor a counterexample follows.
