# Joint inert-split weights, extended Runge exclusion, and affine-hyperplane rank bounds

This note records three unconditional extensions toward bounding the number \(P_d(q)\) of unordered positive coprime pairs \(a^3+b^3=N=dq^3\) (\(d\) cube-free) at a single integer \(N>2\), extending [Large prime factors in primitive cube sums](Large%20prime%20factors%20in%20primitive%20cube%20sums.md), [Runge exclusion for clustered prime powers](Runge%20exclusion%20for%20clustered%20prime%20powers.md), and [Parity, additive energy and primitive sums of two cubes](parity%20cubes%20and%20primitive%20sums.md). It also isolates the exact remaining barrier preventing a full uniform polylogarithmic bound \(P_d(q)\ll(\log(2dq^3))^A\).

---

## 1. Joint inert–split witness threshold, endpoint bound, and subset-sum avoidance

Write \(H=\log N\) and factor \(N=N_- N_3 N_+\), where
\[
N_-=\prod_{\substack{p\mid N\\ p\equiv 2\bmod 3}} p^{v_p(N)},\qquad
N_3=3^{\max(v_3(N)-1,0)},\qquad
M_0=N_- N_3.
\]
For every primitive positive pair \(a^3+b^3=N\) with \(s=a+b\) and \(Q=a^2-ab+b^2=N/s\), one has \(\gcd(s,Q)\mid 3\), \(v_p(Q)=0\) for all \(p\equiv 2\bmod 3\), and \(v_3(Q)=1\) whenever \(3\mid N\). Thus \(M_0\mid s\) unconditionally with zero branching, and \(N_+\) consists of \(3^{\mathbf 1_{3\mid N}}\) times all full split prime powers \(p^{v_p(N)}\) (\(p\equiv 1\bmod 3\)) dividing \(N\). Put
\[
w_0=\frac{\log M_0}{H},\qquad
\lambda=\mathbf 1_{3\mid N}\log 3,\qquad
a_0=w_0+\frac{\lambda}{H},\qquad
\beta(x)=1-2x-\sqrt{\tfrac13-2x+4x^2}\quad(0\le x\le\tfrac13).
\]

### 1.1 Multi-prime forced nonneutral bound and exact joint endpoint

Let \(h\) denote the number of distinct split primes \(p\equiv 1\bmod 3\) dividing \(N\). Suppose \(q_1,\ldots,q_k\) are \(k\) distinct full split prime powers dividing \(N\) with logarithmic weights \(w_i=\log q_i/H\) and sum \(b=\sum_{i=1}^k w_i\). Put \(c_*(x)=x+\beta(x)=1-x-\sqrt{1/3-2x+4x^2}\).

**Theorem 1 (Joint inert–split threshold).**
1. *(Forced nonneutral regime)* Assume every selected split prime power satisfies \(q_i>(4N)^{1/3}/M_0\). Then each \(q_i\) divides \(Q\) for every primitive positive pair, and the following hold uniformly in \(N,k\):
   - For fixed \(\eta>0\), if \(b\ge\beta(a_0)+\eta\) (equivalently \(a_0+b\ge c_*(a_0)+\eta\)), then \(P_d(q)\ll_\eta 2^k\).
   - At the exact endpoint \(b\ge\beta(w_0)\) (without assuming \(3\nmid N\)),
     \[
     P_d(q)\le 10\cdot 2^k(2(h-k)+1)\ll 2^k(1+h-k).
     \]
   - For fixed \(A\ge 0\), if \(b\ge\beta(a_0)-A\sqrt{\log H/H}\), then \(P_d(q)\ll_A 2^k H^{C_A}\) for a constant \(C_A\) depending only on \(A\).
2. *(Variable-witness count on every \(N\))* For fixed \(k\ge 1\) and \(\eta>0\), at most \(O_{\eta,k}(2^k\binom{h}{k})\ll_{\eta,k}(1+h)^k\) primitive positive pairs have at least \(k\) full split prime powers in their \(Q=a^2-ab+b^2\) whose product reaches \(N^{\beta(a_0)+\eta}\).
3. *(Corollaries for \(N=dq^3\))* If \(N_- N_3>(4^{1/3}-1)N^{1/3}\), then \(P_d(q)\le 1\); in particular \(q_-\cdot 3^{v_3(q)}\ge 2^{2/9}d^{1/9}q^{1/3}\) gives \(P_d(q)\le 1\) (and \(P_d(q)\ll_A (\log(2dq^3))^{C_A}\) down to \(w_0\ge 1/3-A\sqrt{\log H/H}\)). Any single split prime \(p\mid q\) with \(p^3\ge N^{\beta(a_0)+\eta}\) gives \(P_d(q)\ll_\eta 1\).

*Proof.* Since \(s=a+b\le(4N)^{1/3}\) and \(M_0\mid s\), any full split prime power \(q_i>(4N)^{1/3}/M_0\) cannot divide \(s\), so \(q_i\parallel Q\) in every primitive pair. Because \(q_i\parallel (a+b\omega)(a+b\omega^2)\) and \(\gcd(a,b)=1\), fixing one of the two conjugate Eisenstein prime-power factors at each \(q_i\) partitions all primitive pairs into at most \(2^k\) orientation classes (avoiding the \(3^k\) branching of neutral-vs-nonneutral choices).

For the first and third bullets of (1), within each of the \(2^k\) classes, apply the fixed-letter embedding of [Large prime factors, eqs. (1)–(3)](Large%20prime%20factors%20in%20primitive%20cube%20sums.md#a-bound-after-specifying-some-prime-factors) with neutral fixed weight \(a_0=\log(M_0 3^{\mathbf 1_{3\mid N}})/H\) and total fixed weight \(c=a_0+b\). We have
\[
\Phi(c,a_0)=c+\frac{(c-3a_0)^2}{4(1-c)}.
\]
Substituting \(t=(c-3a_0)/(2(1-c))\) yields the exact derivative identity
\[
\frac{\partial \Phi}{\partial c}=1+t+t^2=\left(t+\frac12\right)^2+\frac34\ge\frac34
\]
valid for all \(0\le c<1\) and \(a_0\in\mathbb R\). Moreover, for \(a_0\in[0,1/3]\) and \(c\in[0,1/2]\), we have \(t\in[-1,1/2]\) and hence \(3/4\le\partial_c\Phi\le 7/4\). Solving \(4c(1-c)+(c-3a_0)^2=2(1-c)\) gives \(3c^2-6(1-a_0)c+(2-9a_0^2)=0\), whose smaller root is \(c_*(a_0)=a_0+\beta(a_0)\). Thus \(b\ge\beta(a_0)+\eta\) forces \(\Phi\ge 1/2+\frac34\eta\), giving \(O_\eta(1)\) pairs per orientation class, while \(b\ge\beta(a_0)-A\sqrt{\log H/H}\) forces \(\Phi\ge 1/2-\frac74 A\sqrt{\log H/H}\), giving \(O_A(H^{C_A})\) pairs per class by the odd symmetric tensor bound. Notice that if \(a_0>1/3\), then \(M_0>(N/3^3)^{1/3}\), leaving at most \(O(1)\) multiples of \(M_0\) in \((N^{1/3},(4N)^{1/3}]\), which already forces \(P_d(q)=O(1)\).

For the exact endpoint bound in (1), if \(M_0\ge N^{1/3}\) there are at most two multiples of \(M_0\) in \((N^{1/3},(4N)^{1/3}]\), so \(P_d(q)\le 2\). Assume therefore \(w_0<1/3\). Partition the polar angle \(\theta_i=\arctan(a_i/b_i)\in(0,\pi/4)\) of all oriented pairs inside one of the \(2^k\) orientation classes into \(10\) intervals of width \(\pi/40\). For two pairs \((a_i,b_i),(a_{i'},b_{i'})\) in the same sector, put \(r_i=\sqrt{a_i^2+b_i^2}\). From \(a_i<b_i\) and \(a_i^3+b_i^3=N\) we have \(b_i<N^{1/3}\) and \(a_i<(N/2)^{1/3}\), whence \(r_i^2<(1+2^{-2/3})N^{2/3}<1.631 N^{2/3}\). Therefore
\[
|\Delta_{i,i'}|=|a_ib_{i'}-a_{i'}b_i|=r_ir_{i'}|\sin(\theta_i-\theta_{i'})|<1.631\cdot\frac{\pi}{40}\,N^{2/3}<0.1282\,N^{2/3},
\]
so \(\log|\Delta_{i,i'}|<\frac23 H-2.054\).

Give every prime \(p\mid N\) the weight \(w_p=v_p(N)\log p\) except at \(p=3\), where we assign \(w_3=\max(v_3(N)-1,0)\log 3\). With these weights, the total neutral mass of pair \(i\) is \(S_i=\log s_i\in(H/3,(H+\log 4)/3]\), the agreeing weight of two distinct pairs is at most \(\log|\Delta_{i,i'}|\), and the residual split weight on the \(h-k\) unfixed split primes is
\[
W=H-\lambda-\log M_0-bH=(1-c)H-\lambda,\qquad c=w_0+b.
\]
Note \(bH\le \log Q<\frac23 H\), so \(b<2/3\). Set
\[
m_{\mathrm{rem}}=\frac{1/3-w_0}{1-c}\in(0,1),\qquad
u_{\mathrm{rem}}=\frac{1-m_{\mathrm{rem}}}{2}\in(0,1/2),\qquad
\mu=(m_{\mathrm{rem}},u_{\mathrm{rem}},u_{\mathrm{rem}}).
\]
Form vectors \(v_i\) on the \(h-k\) remaining split blocks with entries \(\sqrt{w_p}(e_{r_i(p)}-\mu)\). Summing over the remaining split blocks subtracts \(\log M_0+bH\) from the agreement weight, giving
\[
v_i\cdot v_{i'}\le \log|\Delta_{i,i'}|-\log M_0-bH+(\|\mu\|^2-2u_{\mathrm{rem}})W-(m_{\mathrm{rem}}-u_{\mathrm{rem}})(S_i+S_{i'}-2\log M_0).
\]
Using \(S_i,S_{i'}>H/3\) when \(m_{\mathrm{rem}}\ge 1/3\) and \(S_i,S_{i'}\le(H+\log 4)/3\) when \(m_{\mathrm{rem}}<1/3\), the total correction from \(\log 4\) and \(\lambda\) is at most
\[
\frac{\log 4}{3}+\frac{\lambda}{2}\le \frac{\log 4}{3}+\frac{\log 3}{2}<1.012<2.054.
\]
Since \(\|\mu\|^2=\frac12(3m_{\mathrm{rem}}^2-2m_{\mathrm{rem}}+1)\), \(\|\mu\|^2-2u_{\mathrm{rem}}=\frac12(3m_{\mathrm{rem}}^2-1)\), and \(m_{\mathrm{rem}}-u_{\mathrm{rem}}=\frac12(3m_{\mathrm{rem}}-1)\), the \(H\)-coefficient in \(v_i\cdot v_{i'}\) equals \(\frac23-g(b,w_0)\), where
\[
g(b,w_0)=c+(1-c)\|\mu\|^2=c+\frac{1-c}{2}-\left(\frac13-w_0\right)+\frac{(1-3w_0)^2}{6(1-c)}.
\]
The inequality \(g(b,w_0)\ge\frac23\) rearranges to \(3(1-c)^2-6w_0(1-c)-(1-3w_0)^2\le 0\), i.e. \(1-c\le w_0+\sqrt{\frac13-2w_0+4w_0^2}\), which is precisely \(b\ge\beta(w_0)\). Hence \(v_i\cdot v_{i'}<0\) for all distinct pairs in the same orientation class and angular sector. Each of the \(h-k\) centered split blocks lies in the 2-dimensional zero-sum hyperplane of \(\mathbb R^3\), so ambient dimension is \(D=2(h-k)\). Strictly pairwise negative vectors in \(\mathbb R^D\) number at most \(D+1=2(h-k)+1\). Multiplying by \(10\cdot 2^k\) proves the endpoint bound.

Part (2) follows by choosing one witnessing \(k\)-subset of split prime powers in \(Q_i\) for each such representation and applying Part (1) to each of the \(\binom{h}{k}\) subsets. Part (3): the first claim holds because \(s=M_0 s_1\) puts multiples of \(M_0\) at spacing \(M_0>(4^{1/3}-1)N^{1/3}\). The second claim is not immediate when \(3\mid q\) and \(3\nmid d\), because then \(N_3=3^{3v_3(q)-1}\) and \(M_0\) can fall below \((4^{1/3}-1)N^{1/3}\). Put \(A=q_-3^{v_3(q)}\) and \(q=Aq_+\). The hypothesis gives \(A^6\ge4dq_+^3\), with equality impossible because \(v_3\) of the two sides are \(6v_3(q)>0\) and \(0\). Since \(M_0\ge A^3/3\), the ratio \(x=N^{1/3}/M_0\) is below \(3\cdot4^{-1/3}\). Hence \((x,4^{1/3}x]\) contains at most one integer, so at most one multiple of \(M_0\) lies in \((N^{1/3},(4N)^{1/3}]\). In every other case \(M_0\ge A^3\) and the spacing argument applies directly. \(\square\)

### 1.2 Subset-sum band avoidance below \(N^{1/2}\)

Previously, multiple split primes without individual large factors required product at least \(N^{1/2+\eta}\). The quadratic form in \(\Phi\) allows arbitrary \(k\) split prime powers whose **total** combined weight with \(M_0\) is still strictly below \(1/2\), provided no divisor \(S\mid P\) entering \(s\) lands near one-third of the total weight.

**Proposition 2 (Band avoidance below \(N^{1/2}\)).** Let \(P=\prod_{i=1}^k q_i\) be a product of \(k\) full split prime powers dividing \(N\), with total weight \(w_P=\log P/H\) and \(c=a_0+w_P\in(1/3+\frac43\eta,\,1/2)\). Put
\[
\Delta(c,\eta)=\sqrt{2(1-c)(1-2c+2\eta)}.
\]
If no divisor \(S\mid P\) satisfying \(S\le(4N)^{1/3}/M_0\) has \(\sigma=\log S/H\) inside the open interval
\[
I(a_0,w_P,\eta):=\left(\frac{w_P-2a_0-\Delta(c,\eta)}{3},\ \frac{w_P-2a_0+\Delta(c,\eta)}{3}\right),
\]
then \(P_d(q)\ll_\eta 3^k\) (and \(\ll_\eta 2^{k_1}3^{k-k_1}\) when \(k_1\) of the \(q_i\) exceed \((4N)^{1/3}/M_0\)). Moreover,
\[
\frac{\partial \Phi}{\partial c}+\frac{\partial \Phi}{\partial a_0}=\left(1-\frac{c-3a_0}{2(1-c)}\right)^2\ge 0,
\]
so fixing any additional neutral prime never decreases \(\Phi\).

*Proof.* Every representation assigns \(S=\gcd(s,P)\) to letter \(0\) and \(U=P/S\) to one of \(2^{\omega(U)}\) nonneutral orientations, giving at most \(3^k\) cells (at most \(2^{k_1}3^{k-k_1}\) if \(k_1\) factors exceed \((4N)^{1/3}/M_0\)) with fixed neutral weight \(a_0+\sigma\). The inequality \(\Phi(c,a_0+\sigma)\ge\frac12+\eta\) is \((c-3(a_0+\sigma))^2\ge 2(1-c)(1-2c+2\eta)=\Delta(c,\eta)^2\), which holds whenever \(\sigma\notin I(a_0,w_P,\eta)\). (Because \(c>\frac13+\frac43\eta\), the upper endpoint of \(I\) is strictly below \(\frac13-a_0\).) Differentiating \(\Phi\) directly with respect to \(c+a_0\) gives the nonnegative square identity. \(\square\)

For example, when \(w_0=0\), two split prime powers of weights \(0.24\) and \(0.245\) (both well below \(1/3\), with sum \(0.485<1/2\)) have forbidden band \((0.1031,0.2203)\) at \(\eta\to 0^+\), which all four subset weights \(\{0,0.24,0.245,0.485\}\) avoid.

### 1.3 Pushing certified square-free density past \(50\%\)

In [Large prime factors](Large%20prime%20factors%20in%20primitive%20cube%20sums.md#frequency-of-one-large-prime), the single-prime test \(p\ge N^{\delta_*}\) (\(\delta_*=1-1/\sqrt{3}=0.42264973\ldots\)) certified the logarithmic bound on a limiting fraction \(\log(1+1/\sqrt{3})=0.45574639\ldots\) of distinct represented square-free integers up to \(X\). Theorem 1 immediately certifies an additional, pointwise disjoint family.

**Corollary 3 (Joint inert–split density gain).** Among distinct represented square-free integers \(N\le X\), the limiting fraction possessing a prime \(p\equiv 2\bmod 3\) dividing \(s\) with \((4N)^{1/6}<p\le N^{1/3}\) and a prime \(q\equiv 1\bmod 3\) dividing \(Q\) with \(N^{1/3}<q<N^{\delta_*}\), \(pq\le N^{2/3-\eta}\) and \(\log q/H\ge\beta(\log p/H)+\eta\) approaches, as \(\eta\to 0^+\),
\[
\frac12\int_{1/6}^{1/3}\frac{du}{u}\int_{1/3}^{\min(\delta_*,\,2/3-u)}\frac{dv}{v}=0.06545356\ldots
\]
Every such \(N\) has \(P_d(q)=O_\eta(1)\) and contains **no** prime factor \(\ge N^{\delta_*}\). Combining this with the single-prime set \(p\ge N^{\delta_*}\) lifts the certified fraction of distinct represented square-free integers to
\[
\log\!\left(1+\frac1{\sqrt3}\right)+0.06545356\ldots=0.52119995\ldots>52.1\%.
\]

*Proof.* Because \(p>(4N)^{1/6}\) and \(s\le(4N)^{1/3}\), at most one prime dividing \(s\) exceeds \((4N)^{1/6}\), and \(s/p<(4N)^{1/6}<N^{\delta_*}\). Because \(q>N^{1/3}\) and \(Q<N^{2/3}\), at most one prime dividing \(Q\) exceeds \(N^{1/3}\), and \(Q/q<N^{1/3}<N^{\delta_*}\). Thus \(N\) has no prime factor \(\ge N^{\delta_*}\), making the family strictly disjoint from \(\{p\ge N^{\delta_*}\}\). Furthermore, \(\beta\) is decreasing on \([0,1/3]\) and \(a_0\ge w_0\ge\log p/H\), so \(\log q/H\ge\beta(\log p/H)+\eta\ge\beta(a_0)+\eta\) and Theorem 1 gives \(P_d(q)=O_\eta(1)\). *Correction, December 1, 2026: an earlier version used only \(\beta(a_0)<1/3<\log q/H\), which gives no uniform margin near \(p\approx N^{1/6}\), \(q\approx N^{1/3}\). The added condition removes a set whose measure tends to zero with \(\eta\), so the limit below is unchanged.* For the density count, fixing \(p\equiv 2\bmod 3\) dividing \(a+b\) and one of the two conjugate ideals \(\mathfrak q\) of norm \(q\equiv 1\bmod 3\) dividing \(a+b\omega\) restricts \((a,b)\) to a sublattice of covolume \(pq\le X^{2/3-\eta}=T^{2-3\eta}\). As in [Large prime factors](Large%20prime%20factors%20in%20primitive%20cube%20sums.md#frequency-of-one-large-prime), the tiling error \(\sum_{pq\le T^{2-3\eta}}(T/\sqrt{pq}+1)=O(T^{2-3\eta/2}\log T)=o(T^2)\) is negligible, while Mertens' theorem in arithmetic progressions mod \(3\) contributes weight \(\frac12\frac1p\) from \(p\equiv 2\bmod 3\) and \(2\cdot\frac12\frac1q\) from the two ideals of norm \(q\equiv 1\bmod 3\). Sieving for squarefreeness and applying Heath-Brown's \(O_\epsilon(X^{4/9+\epsilon})\) coincidence bound transfers the limit from primitive pairs to distinct represented square-free integers. \(\square\)

---

## 2. Unconditional Runge uniqueness for \(k=1,2,3\) clustered prime powers

In [Runge exclusion for clustered prime powers](Runge%20exclusion%20for%20clustered%20prime%20powers.md#a-short-separator-with-an-unclustered-cofactor), bounding representations of \(N=M\prod_{i=1}^{3k}(t+c_i)\) relied on a difference-prime witness graph to rule out collisions among supports \(I\ne J\) at the same cofactor divisor \(b\mid M\). We eliminate that graph hypothesis completely for \(k=1,2,3\), generalize the setup to odd prime-power exponents \(e\ge 1\) (covering \(N=dq^3\) with clustered \(q\) at \(e=3\)), and establish a strong real-root/code obstruction for all \(k\ge 4\).

Let \(k\ge 1\), let \(e\ge 1\) be an **odd** integer, and suppose
\[
N=M\prod_{v=1}^{3k}(t+c_v)^e,\qquad 0\le c_1<c_2<\cdots<c_{3k}\le B,\qquad B\ge 1,
\]
where the \(t+c_v\) are distinct integers coprime to \(3M\), all underlying prime bases are distinct (equivalently, each \(t+c_v\) is a complete prime-power factor of the \(e\)-th-root block, so each \((t+c_v)^e\) is a complete prime power dividing \(N\)). Put \(C=M^2+4M\).

**Theorem 4 (Polynomial-square collision constraints and unconditional \(k\le 3\) bound).**
Assume \(M\ne 2\) and \(t>(2000 e k B C^4)^{4ek}\). Every primitive positive representation \(a^3+b_0^3=N\) has \(s=b S_I(t)^e\) for some divisor \(b\mid M\) (with \(v_3(b)=v_3(M)-1\) when \(3\mid M\)) satisfying \(b^3<4M\) and some subset \(I\subset\{1,\ldots,3k\}\) of size \(|I|=k\), where \(S_I(X)=\prod_{v\in I}(X+c_v)\) and \(R_I(X)=\prod_{v\notin I}(X+c_v)\). Setting \(A=4M/b\), \(D=b^2\) (so \(A>D\)), and
\[
V_I(X)=A\,R_I(X)^e - D\,S_I(X)^{2e},
\]
any two distinct supports \(I\ne J\) occurring at the same \(b\) satisfy \(V_I(X)V_J(X)=E(X)^2\) in \(\mathbb Q[X]\). Moreover, any such pair \(I\ne J\) obeys all of the following:
1. *(Distinctness)* \(V_I(X)\neq V_J(X)\) identically for all \(k\ge 1\) and all \(A,D>0\).
2. *(Boundary freezing and interlacing parities)* \(1\notin I\triangle J\) and \(3k\notin I\triangle J\); for every \(v\in I\setminus J\), \(\#\{u\in I^c:u<v\}\) is odd; for every \(v\in J\setminus I\), \(\#\{u\in J^c:u<v\}\) is odd; and for every \(v\in I\cap J\), \(\#\{u\in I\triangle J:u<v\}\) is even.
3. *(Cyclotomic and real-root divisor law)* Write \(V_I=(A-D)G(X)H_I(X)^2\) and \(V_J=(A-D)G(X)H_J(X)^2\) with \(G\) monic square-free in \(\mathbb Q[X]\). Put \(P_1(X)=\prod_{v\in I\setminus J}(X+c_v)\), \(P_2(X)=\prod_{v\in J\setminus I}(X+c_v)\), and \(r=|I\setminus J|\). Then
   \[
   G(X)\mid \big(P_1(X)^{3e}-P_2(X)^{3e}\big),\qquad \deg G\le 3er-1.
   \]
   Furthermore, every real root \(x_0\in\mathbb R\) of \(G\) satisfies \(P_1(x_0)=P_2(x_0)\). Since \(G\) has at least two distinct real roots (at least one above \(-c_{\min I^c}\) and at least one below \(-c_{\max I^c}\)), this forces
   \[
   r=|I\setminus J|\ge 3,\qquad |I\triangle J|=2r\ge 6.
   \]
4. *(Unconditional consequences)*
   - For **`k=1,2,3`** (up to \(9\) clustered prime powers, or \(N=dq^3\) with \(d\ne 2\) and \(q=\prod_{i=1}^{3k}(t+c_i)\) for \(k=1,2,3\)), **no** two supports \(I\ne J\) can collide at the same \(b\). Consequently, **with no difference-prime graph hypothesis whatsoever**,
     \[
     P_d(q)\le 2^{\omega(M)}\quad (k\in\{1,2,3\}).
     \]
   - For general \(k\ge 4\), let \(u'\) count indices in \(\{2,\ldots,3k-1\}\) of degree \(<k\) in the witness-prime difference graph of [Runge exclusion](Runge%20exclusion%20for%20clustered%20prime%20powers.md#a-short-separator-with-an-unclustered-cofactor). If \(u'\le 5\), then again \(P_d(q)\le 2^{\omega(M)}\); in general, the number of representations per \(b\) is at most the size \(A(u',6,k)\) of the largest weight-restricted binary code of minimum Hamming distance \(6\) on those \(u'\) coordinates.
   - When \(N=dq^3\) with \(q=\prod_{i=1}^k(t+c_i)\) and \(3\nmid k\), if \(t>4d+2kB\) then \(P_d(q)=0\).

*Proof.* First check the size and \(A>D\) conditions. Since \(\prod_{v=1}^{3k}(t+c_v)^e\) has \(3ek\) linear factors in \([t,t+B]\) and \(t>(2000ekBC^4)^{4ek}\), writing \(s=b\prod_{v\in I}(t+c_v)^e\) forces \(|I|=k\) exactly as in [Runge exclusion](Runge%20exclusion%20for%20clustered%20prime%20powers.md#a-short-separator-with-an-unclustered-cofactor). Moreover, \(b^3=4M\) is impossible for \(M\ne 2\) by valuation comparison at all primes dividing \(M\): for \(p\neq 2,3\) one gets \(3v_p(M)=v_p(M)\), at \(3\) one gets \(3(v_3(M)-1)=v_3(M)\), and at \(2\) one gets \(3v_2(M)=v_2(M)+2\implies v_2(M)=1\) and hence \(M=2\). If \(b^3\ge 4M+1\), then \(s^3/N\ge(4+1/M)(1+B/t)^{-3ek}>(4+1/M)(1-3ekB/t)>4\), contradicting \(s^3<4N\). Thus \(b^3<4M\) and \(A=4M/b>b^2=D>0\). Replacing \(k\) by \(ek\) in the Runge approximation for \(\sqrt{V_I(t)V_J(t)}\) yields the identical polynomial-square conclusion \(V_I(X)V_J(X)=E(X)^2\) under \(t>(2000ekBC^4)^{4ek}\).

Set \(\delta=D/A\in(0,1)\), \(W_I=V_I/A=R_I^e-\delta S_I^{2e}\), \(T_{IJ}=\prod_{v\in I^c\cap J^c}(X+c_v)\), and \(S_{IJ}=\prod_{v\in I\cap J}(X+c_v)\). Then \(R_I=T_{IJ}P_2\), \(R_J=T_{IJ}P_1\), \(S_I=S_{IJ}P_1\), and \(S_J=S_{IJ}P_2\).

**(1)** Factoring gives
\[
W_I-W_J = (P_2^e-P_1^e)\Big(T_{IJ}^e+\delta S_{IJ}^{2e}(P_1^e+P_2^e)\Big).
\]
Since \(P_1\ne P_2\) are distinct monic polynomials of degree \(r\ge 1\) and \(e\) is odd, \(P_2^e-P_1^e\neq 0\). Meanwhile \(\deg T_{IJ}^e = e(2k-r)\) and \(\deg(S_{IJ}^{2e}(P_1^e+P_2^e)) = 2e(k-r)+er = e(2k-r)\), both with positive leading coefficients, so the second factor has leading coefficient \(1+2\delta>0\) and cannot vanish. Hence \(V_I\neq V_J\).

**(2)** Since \(W_I W_J=(1-\delta)^2 G^2 H_I^2 H_J^2\) with \(1-\delta>0\), at every \(x\in\mathbb R\) where both \(W_I(x),W_J(x)\neq 0\), they must have the same strict sign as \(G(x)\). For every \(v\in I\setminus J\), \(W_J(-c_v)=-\delta S_J(-c_v)^{2e}<0\), while \(W_I(-c_v)=R_I(-c_v)^e\ne 0\). Thus \(W_I(-c_v)<0\); since \(e\) is odd and \(-c_1>\cdots>-c_{3k}\), the sign of \(R_I(-c_v)=\prod_{u\in I^c}(c_u-c_v)\) is \((-1)^{\#\{u\in I^c:u<v\}}\), so \(\#\{u\in I^c:u<v\}\) is odd. In particular \(v\neq 1\) (where the count is \(0\)) and \(v\neq 3k\) (where the count is \(2k\)). By symmetry the same holds for \(v\in J\setminus I\), so \(1,3k\notin I\triangle J\). For \(v\in I\cap J\), both \(W_I(-c_v)\) and \(W_J(-c_v)\) are nonzero and must share the same sign, so \(\#\{u\in I^c:u<v\}\equiv\#\{u\in J^c:u<v\}\pmod 2\), which after taking complements in \([1,v)\) is \(\#\{u\in I\triangle J:u<v\}\equiv 0\pmod 2\).

**(3)** At \(u_1=\min I^c\) and \(u_{2k}=\max I^c\), we have \(W_I(-c_{u_1})<0\) and \(W_I(-c_{u_{2k}})<0\). Because \(W_I(X)\sim(1-\delta)X^{2ek}\to+\infty\) as \(X\to\pm\infty\), \(W_I\) changes sign at least once on \((-c_{u_1},+\infty)\) and at least once on \((-\infty,-c_{u_{2k}})\). An odd-multiplicity sign change of \(W_I\) can occur only at a real root of \(G\). Since \(-c_{u_{2k}}<-c_{u_1}\), \(G\) has at least two distinct real roots.

Now let \(z_0\in\mathbb C\) be any root of \(G\). Then \(W_I(z_0)=W_J(z_0)=0\). None of \(P_1(z_0),P_2(z_0),S_{IJ}(z_0),T_{IJ}(z_0)\) can vanish, since \(S_I(z_0)=0\) would imply \(R_I(z_0)=0\), impossible as \(I\cap I^c=\emptyset\), and similarly for \(J\). Hence
\[
T_{IJ}(z_0)^e P_2(z_0)^e = \delta S_{IJ}(z_0)^{2e} P_1(z_0)^{2e},\qquad
T_{IJ}(z_0)^e P_1(z_0)^e = \delta S_{IJ}(z_0)^{2e} P_2(z_0)^{2e}.
\]
Cross-multiplying eliminates \(T_{IJ},\delta,S_{IJ}\) and yields \(P_1(z_0)^{3e}=P_2(z_0)^{3e}\). Since \(G\) is square-free, \(G(X)\mid(P_1(X)^{3e}-P_2(X)^{3e})\), which has degree at most \(3er-1\). Moreover, if \(x_0\in\mathbb R\) is a real root of \(G\), then \(P_1(x_0),P_2(x_0)\in\mathbb R\) and \(3e\) is odd, forcing \(P_1(x_0)=P_2(x_0)\). Since \(P_1-P_2\) is a nonzero polynomial of degree at most \(r-1\), \(G\) can have at most \(r-1\) real roots. Comparing with the two guaranteed real roots gives \(r-1\ge 2\), i.e. \(r\ge 3\).

**(4)** For \(k=1,2\), \(r\le k\le 2\) immediately contradicts \(r\ge 3\).

For \(k=3\), the bound \(r\ge 3\) forces \(r=3\), so \(I\cap J=\emptyset\). Enumerating all pairs of disjoint 3-element subsets of \(\{1,\ldots,9\}\) satisfying (2) leaves exactly six pairs (up to swapping \(I,J\)):
\[
\begin{array}{lll}
(\{2,3,4\},\{6,7,8\}), & (\{2,3,6\},\{4,5,8\}), & (\{2,3,6\},\{4,7,8\}),\\
(\{2,3,8\},\{4,5,6\}), & (\{2,5,6\},\{4,7,8\}), & (\{2,7,8\},\{4,5,6\}).
\end{array}
\]
In all six pairs, \(1,9\in I^c\cap J^c\), so \(u_1=1\), \(u_{2k}=9\), and \(G(-c_v)<0\) for every \(v\in\{1,\ldots,9\}\). Inside \((-c_9,-c_1)\), \(R_I(x)>0\) only on \((-c_{u_3},-c_{u_2})\cup(-c_{u_5},-c_{u_4})\) where \(I^c=\{u_1<\cdots<u_6\}\), and directly inspecting the six pairs shows that the positive sets of \(R_I\) and \(R_J\) in \((-c_9,-c_1)\) are disjoint in every case! Since \(e\) is odd, \(R_I(x)^e>0\iff R_I(x)>0\), so \(W_I\) and \(W_J\) cannot both be strictly positive at any point of \((-c_9,-c_1)\). As \(G\) is square-free and negative at all nine points \(-c_9,\ldots,-c_1\), \(G\) has no real roots in \([-c_9,-c_1]\). Hence \(G\) has only two real roots, \(\alpha_-<-c_9\) and \(\alpha_+>-c_1\). Because \(P_2(X)-P_1(X)\) has degree at most \(r-1=2\) and vanishes at both \(\alpha_-\) and \(\alpha_+\), \(P_2-P_1\) cannot vanish at any point of \((-c_9,-c_1)\), and must be strictly negative on \((\alpha_-,\alpha_+)\supset[-c_9,-c_1]\) whenever its quadratic leading coefficient \(\sum_{v\in J} c_v-\sum_{v\in I} c_v\) is positive. Yet:
- In the first pair \((\{2,3,4\},\{6,7,8\})\), the quadratic leading coefficient is \((c_6+c_7+c_8)-(c_2+c_3+c_4)>0\), while \(P_2(-c_2)-P_1(-c_2)=(c_6-c_2)(c_7-c_2)(c_8-c_2)>0\), a contradiction.
- In each of the remaining five pairs, \(P_2(-c_2)-P_1(-c_2)>0\) while \(P_2(-c_4)-P_1(-c_4)<0\) (for the second, third, fourth, and sixth pairs) or \(P_2(-c_5)-P_1(-c_5)<0\) (for the fifth pair), forcing a third real root of \(P_2-P_1\) inside \((-c_5,-c_2)\), again a contradiction.

Thus \(k=3\) also admits zero collisions per \(b\). The graph improvement for \(k\ge 4\) is immediate from (2) and (3), since membership of every vertex outside \(\{2,\ldots,3k-1\}\) of degree \(\ge k\) is fixed across all colliding supports at \(b\) by [Runge exclusion](Runge%20exclusion%20for%20clustered%20prime%20powers.md#a-short-separator-with-an-unclustered-cofactor). Finally, if \(N=dq^3\) with \(q=\prod_{i=1}^k(t+c_i)\) and \(3\nmid k\), then \(s=b\prod_{i\in I}(t+c_i)^3\) (`|I|=j`, `b\le d`) has \(s^3/N\le (d^2/t^3)(1+B/t)^{3k}\le \frac{e^{3/2}}{64}<1\) when \(3j\le k-1\), and \(s^3/N\ge (t^3/d)(1+B/t)^{-3k}\ge 64e^{-3/2}>4\) when \(3j\ge k+1\), provided \(t>4d+2kB\). \(\square\)

---

## 3. Affine-hyperplane binary bounds for \(2\mid N\) and \(N\equiv\pm 2\bmod 9\)

Retain the notation of [Parity, additive energy and primitive sums of two cubes](parity%20cubes%20and%20primitive%20sums.md): \(A\) is a set of one orientation from each of \(M\) distinct unordered positive coprime representations of \(N=dq^3>2\), viewed on \(F_d:x^3+y^3=d\), \(\Gamma=\langle A\rangle\subset F_d(\mathbb Q)\), and \(C\subset \Gamma/2\Gamma\) is the image of \(A\). Write \(m=|C\cap W|\) for a linear subspace \(W\subset \Gamma/2\Gamma\) of dimension \(s\).

**Lemma 5 (Affine hyperplane property).** If \(2\mid N\) or \(N\equiv\pm 2\bmod 9\), there exists a group homomorphism \(\psi:\Gamma\to\mathbb F_2\) taking the value \(1\) on every element of \(A\). Consequently, \(C\) is contained in the affine hyperplane \(\{\bar\psi=1\}\subset\Gamma/2\Gamma\).

*Proof.* Under the degree-3 isogeny \(\phi:F_d\to E'_d:Y^2-dY=X^3\) of [Four primitive points](Four%20primitive%20points%20and%20their%20signed%20halves.md#an-exact-height-interval),
- if \(e=v_2(q)>0\), every point in \(A\) maps into the exact depth-\(k_0\) formal-group layer \(E_{k_0}(\mathbb Q_2)\setminus E_{k_0+1}(\mathbb Q_2)\) determined by \(e\); hence \(\Gamma\subset E_{k_0}(\mathbb Q_2)\), and projection to \(E_{k_0}(\mathbb Q_2)/E_{k_0+1}(\mathbb Q_2)\cong\mathbb F_2\) maps every point of \(A\) to \(1\);
- if \(2\nmid q\) and \(2\mid d\), \(\phi(A)\) reduces modulo \(2\) to \((1,1)\) in the nonsingular group \(E_{\mathrm{ns}}(\mathbb F_2)=\{O,(1,1)\}\cong\mathbb F_2\), and \(\Gamma\subset E_0(\mathbb Q_2)\) projects onto \(E_{\mathrm{ns}}(\mathbb F_2)\) sending \(A\) to \(1\);
- if \(N\equiv\pm 2\bmod 9\), then \(3\nmid q\) and \(d\equiv\pm 2\bmod 9\), so every \(\phi(P)\) (\(P\in A\)) lies in the unique singular coset of \(E'_d(\mathbb Q_3)\) of order \(2\) modulo the \(2\)-divisible formal group \(E_1(\mathbb Q_3)\); hence \(\Gamma\subset E'_d(\mathbb Q_3)\) projects to \(E'_d(\mathbb Q_3)/2E'_d(\mathbb Q_3)\cong\mathbb F_2\) sending every \(P\in A\) to \(1\). \(\square\)

**Theorem 6 (Sharpened rank-6, rank-7, and higher-rank bounds).** Assume \(2\mid N\) or \(N\equiv\pm 2\bmod 9\), and let \(W\subset\Gamma/2\Gamma\) have dimension \(s\). Then:
1. For \(s=6\), \(|C\cap W|\le 16\) (improving \(18\)), and for \(s=7\), \(|C\cap W|\le 28\) (improving \(34\)).
2. Both \(16\) and \(28\) are **sharp** for the binary affine-hyperplane model with at most six points in every affine \(3\)-space:
   - In \(\mathbb F_2^5\), the 4-variable bent-function graph \(\{(x_1,x_2,x_3,x_4,x_1x_2+x_3x_4):x\in\mathbb F_2^4\}\) has size \(16\), at most \(10\) points in every \(4\)-flat, and at most \(6\) points in every \(3\)-flat.
   - In \(\mathbb F_2^6\), the 6-variable bent quadric \(\{x\in\mathbb F_2^6:x_1x_2+x_3x_4+x_5x_6=1\}\) has size \(28\), at most \(16\) points in every \(5\)-flat, at most \(10\) points in every \(4\)-flat, and at most \(6\) points in every \(3\)-flat.
3. For \(s\ge 8\), writing \(c_6=16\) and defining \(c_s\) recursively as the largest integer \(m\) satisfying
   \[
   2^{s-2}m(m-1)\ge (2^s-2)\,c_{s-1}(m-c_{s-1}),
   \]
   one has \(|C\cap W|\le c_s\). In particular, \(c_7=28\), \(c_8=50\), \(c_9=92\), \(c_{10}=173\), \(c_{11}=331\), \(c_{12}=641\), and \(c_s/2^{s-1}\) decreases monotonically to a limit \(<0.2884\) (compared with \(0.5\) for \(2+2^{s-2}\)).

*Proof.* By Lemma 5, choose coordinates so that \(C\cap W\subset\{x_1=1\}\cong\mathbb F_2^{s-1}\). Let \(H_0=\{x_1=0\}\). Every other linear hyperplane \(H\neq H_0\) intersects \(\{x_1=1\}\) in an affine hyperplane of \(\mathbb F_2^{s-1}\), and its complement in \(\{x_1=1\}\) is the complementary affine hyperplane \(H'\cap\{x_1=1\}\) of a second linear hyperplane \(H'\neq H_0\). Both \(H\cap\{x_1=1\}\) and \(H'\cap\{x_1=1\}\) span \((s-1)\)-dimensional linear subspaces of \(W\), so putting \(i=|C\cap W\cap H|\) gives
\[
i\le c_{s-1}\qquad\text{and}\qquad m-i\le c_{s-1}\qquad\text{for all }H\neq H_0.
\]
Hence \(i(m-i)\ge c_{s-1}(m-c_{s-1})\) for each of the \(2^s-2\) hyperplanes \(H\neq H_0\), whereas \(H_0\) has \(i=0\). On the other hand, since \(C\cap W\subset\{x_1=1\}\), no three distinct vectors can sum to zero, so the hyperplane moment identities (49)–(50) of [Parity cubes](parity%20cubes%20and%20primitive%20sums.md#how-many-signatures-can-lie-in-a-small-binary-subspace) yield
\[
\sum_H i(m-i)=(m-1)\sum_H i-\sum_H (i)_2=\big((m-1)(2^{s-1}-1)-(2^{s-2}-1)(m-1)\big)m=2^{s-2}m(m-1).
\]
This proves the recurrence inequality \(2^{s-2}m(m-1)\ge (2^s-2)c_{s-1}(m-c_{s-1})\).

Starting from \(c_5=10\) in [Parity cubes](parity%20cubes%20and%20primitive%20sums.md#how-many-signatures-can-lie-in-a-small-binary-subspace), at \(s=6,m=18\) the LHS is \(16\cdot 18\cdot 17=4896\) while the RHS is \(62\cdot 10\cdot 8=4960\), ruling out \(m\ge 18\).

To rule out \(s=6,m=17\), let \(f:\mathbb F_2^5\to\{0,1\}\) be the indicator of \(C\cap W\subset\{x_1=1\}\cong\mathbb F_2^5\), with Walsh–Hadamard transform \(\widehat f(\alpha)=\sum_{x\in\mathbb F_2^5} f(x)(-1)^{\alpha\cdot x}\). Then \(\widehat f(0)=17\) and for every \(\alpha\neq 0\), \(\widehat f(\alpha)=17-2i_\alpha\) is odd with \(7\le i_\alpha\le 10\), so \(|\widehat f(\alpha)|\in\{1,3\}\). By Parseval's identity,
\[
\sum_{\alpha\neq 0}\widehat f(\alpha)^2 = 32\cdot 17 - 17^2 = 255.
\]
Letting \(n_1,n_3\) count \(\alpha\neq 0\) with \(|\widehat f(\alpha)|=1,3\), we get \(n_1+n_3=31\) and \(n_1+9n_3=255\), forcing \(n_3=28\) and \(n_1=3\). Let \(B=\{\alpha\neq 0:|\widehat f(\alpha)|=1\}\) (\(|B|=3\)) and \(S=(\mathbb F_2^5\setminus\{0\})\setminus B\) (\(|S|=28\)). For any \(\alpha,\beta\in S\) with \(\alpha+\beta\in S\) and signs \(\epsilon_1,\epsilon_2\in\{\pm 1\}\), the affine \(3\)-flat \(\{x:\alpha\cdot x=u,\beta\cdot x=v\}\) (with \((-1)^u=\epsilon_1,(-1)^v=\epsilon_2\)) spans a \(4\)-dimensional linear subspace of \(W\), hence contains at most \(6\) points of \(C\cap W\) by [Four primitive points](Four%20primitive%20points%20and%20their%20signed%20halves.md#larger-supports-and-the-rank-four-count). That yields \(4|C\cap F|=17+\epsilon_1\widehat f(\alpha)+\epsilon_2\widehat f(\beta)+\epsilon_1\epsilon_2\widehat f(\alpha+\beta)\le 24\). Choosing \(\epsilon_1=\operatorname{sgn}\widehat f(\alpha)\) and \(\epsilon_2=\operatorname{sgn}\widehat f(\beta)\) forces \(\epsilon_1\epsilon_2\widehat f(\alpha+\beta)=-3\). Writing \(t(\alpha)\in\mathbb F_2\) for \((-1)^{t(\alpha)}=-\operatorname{sgn}\widehat f(\alpha)\), every triple \(\{\alpha,\beta,\alpha+\beta\}\subset S\) satisfies \(t(\alpha)+t(\beta)+t(\alpha+\beta)=0\).

We extend \(t\) to a linear functional \(\tilde t:\mathbb F_2^5\to\mathbb F_2\). For any \(\gamma\in B\), there are \(15\) unordered pairs in \(\mathbb F_2^5\setminus\{0\}\) summing to \(\gamma\), of which at least \(15-|B\setminus\{\gamma\}|=13\) lie in \(S\). Two such pairs \(P_1=\{\alpha_1,\beta_1\}\), \(P_2=\{\alpha_2,\beta_2\}\) give \(t(\alpha_1)+t(\beta_1)=t(\alpha_2)+t(\beta_2)\) whenever either \(\alpha_1+\alpha_2\in S\) (and hence also \(\beta_1+\beta_2=\alpha_1+\alpha_2\in S\)) or \(\alpha_1+\beta_2\in S\). Since \(|B\setminus\{\gamma\}|=2\), at most one \(P_2\) can fail both conditions with \(P_1\), so the graph on the \(\ge 13\) pairs has diameter \(\le 2\) and \(\tilde t(\gamma):=t(\alpha)+t(\beta)\) is independent of the pair. Setting \(\tilde t(0)=0\) and \(\tilde t|_S=t\), for any \(x,y\in\mathbb F_2^5\) the set \(\bigcup_{z\in\{0,x,y,x+y\}}(B\cup\{0\}+z)\) has size at most \(16<32\), so some \(u\in\mathbb F_2^5\) makes \(u,u+x,u+y,u+x+y\in S\); then \(\tilde t(x)+\tilde t(y)=t(u)+t(u+x)+t(u+x)+t(u+x+y)=t(u)+t(u+x+y)=\tilde t(x+y)\). Thus \(\tilde t(\alpha)=c\cdot\alpha\) for some \(c\in\mathbb F_2^5\), meaning \(\widehat f(\alpha)=-3(-1)^{c\cdot\alpha}\) on \(S\). Inverse Walsh–Hadamard transformation at \(c\) yields
\[
32 f(c) = 17 + \sum_{\alpha\in S}(-3) + \sum_{\gamma\in B}\widehat f(\gamma)(-1)^{c\cdot\gamma} \le 17 - 84 + 3 = -64 < 0,
\]
contradicting \(f(c)\in\{0,1\}\). Hence \(c_6\le 16\).

Now substituting \(c_6=16\) into the quadratic recurrence at \(s=7,m=29\) gives LHS \(=32\cdot 29\cdot 28=25984\) vs RHS \(=126\cdot 16\cdot 13=26208\), forcing \(c_7\le 28\) (and continuing gives \(c_8\le 50\), \(c_9\le 92\), \(c_{10}\le 173\), etc.). Exhaustive verification of the \(620\) affine \(3\)-flats in \(\mathbb F_2^5\) for the bent graph of size \(16\) and all \(11{,}160\) affine \(3\)-flats in \(\mathbb F_2^6\) for the bent quadric of size \(28\) confirms sharpness in both dimensions. \(\square\)

---

## 4. Exact remaining obstructions to \(P_d(q)\ll(\log(2dq^3))^A\)

While Theorems 1, 4, and 6 expand the unconditional polylogarithmic frontier—capturing joint inert–split inputs down past the \(N^{\delta_*}\) barrier, pushing square-free certified density above \(52.1\%\), unconditionally clearing up to \(k=3\) Runge prime-power clusters without difference-graph hypotheses, and tightening high-rank binary bounds—the full unconditional bound \(P_d(q)\ll(\log(2dq^3))^A\) remains open. Every current approach hits the same core smooth, large-rank barrier:

1. **Smooth square-free inputs (`q = 1`) with many small split primes:** Suppose \(N=p_1\cdots p_h\) is square-free with \(p_i\equiv 1\bmod 3\), \(h\asymp (\log\log N)^2\) (or \(\log N/\log\log N\)), \(p_i\approx N^{1/h}\), no large inert part (\(w_0=0\)), unclustered prime scales, and all pairwise quadratic and cubic residue symbols trivial. Every \(k=O(\log\log N)\) subset has total weight \(o(1)\ll\beta(0)=\delta_*\) and \(o(1)\ll 1/2\), escaping Theorem 1 and Proposition 2 simultaneously; prime scales are too spread out for Theorem 4.
2. **Mordell–Weil rank and height-shell models:** Theorem 6 improves binary bounds from \(2+2^{s-2}\) to \(c_s\approx 0.288\,2^{s-1}\) under \(2\mid N\) or \(N\equiv\pm 2\bmod 9\), which remains exponential in the rank \(s=\operatorname{rank}E_d(\mathbb Q)\). Unconditionally, neither an \(O(\log\log N)\) bound on \(\operatorname{rank}E_d(\mathbb Q)\) nor a polynomial-in-\(s\) bound inside the equal-height shell \(L\le H(P)\le L+D\) is known (and abstract height/local-root models still admit Barnes–Wall and Craig superpolynomial configurations).

Closing Box A unconditionally requires either a polynomial bound in the rank inside the narrow height shell \(L\le H(P)\le L+D\), a uniform \(O(\log\log N)\) bound on the relevant Selmer/rank/Hecke invariants, or a global determinant/multiplicity theorem beating \(N^{1/2}\) with \(k\asymp\log N/\log\log N\) small primes.
