# Additive structure and the common denominator of two-cube representations

Write \(n=dm^3\) with \(d>0\) cube-free. Each ordered representation corresponds to a point of \(F_d:u^3+v^3=d\) in the nonnegative quadrant whose reduced common denominator \(q(P)\) divides \(m\). Addition in this note is the elliptic-curve group law with origin \([1:-1:0]\). For a nonempty set \(A\) of these points, let \(M=|A|\), \(K=|A+A|/M\), and \(s\) be the affine dimension of its image in the real Mordell–Weil lattice. Thus \(s\) is the dimension of the span of the differences. Put \(t=\log(2d)\) and \(L=1+\log m/t\).

**Theorem.** There is an integer \(D\le\min(s,C\log(2K))\) for which
\[
 |A|\le (2K)^{C(1+D)} L^{D/(D+2)}.
 \tag{1}
\]
All constants denoted by \(C\) are absolute and may increase between inequalities. In particular \(|A|\le L\exp(C\log^2(2K))\), independently of the rank. For bounded \(K\) the exponent \(s/(s+2)\) is best possible on a fixed twist with at least \(s\) independent points, whenever \(s\ge1\). The proof also works with only the split-prime part of \(m\) in \(L\).

## The height and divisibility inputs

The height \(H(P)\) is the canonical height of \((-uv,u^3)\) on \(Y^2-dY=X^3\), and \(\|P\|=\sqrt{H(P)/t}\). Its free lattice has an absolute positive minimum spacing. The torsion subgroup has absolutely bounded order. For all affine points \(Q\), the height comparison gives \(\log q(Q)/t\le\|Q\|^2+C\), and for represented points it gives \(\log q(P)/t\ge\|P\|^2-C\). For a nonzero difference with nonzero free part the upper estimate strengthens to \(\log q(Q)/t\le C\|Q\|^2\) by the minimum spacing. For any finite set \(V\) of represented points, the membership conditions \(p^e\mid q(P)\), with the origin adjoined, define subgroups. At each prime-power level subtract an anchor in that subgroup. This gives
\[
 \sum_{P\in V}\log q(P)\le \log m+
 \sum_{Q\in(V-V)\setminus\{O\}}\log q(Q),
 \tag{2}
\]
where each distinct difference is counted once. The derivations are in the [manuscript](../reports/Counting%20sums%20of%20two%20cubes.md). For the split-prime variant take only prime powers above \(p\equiv1\bmod3\) on both sides of (2). The manuscript proves \(\log q_+(P)/t\gg\|P\|^2\) for represented points of sufficiently large norm and \(\log q_+(Q)\le\log q(Q)\) for every difference.

## Locating a populous cluster with few distinct differences

Fix a splitting of the finitely generated group into its free and torsion parts. Retain a most populous torsion component of \(A\). This costs an absolute factor and makes projection to the free part injective on this subset and its differences. Its doubling constant is \(O(K)\). The weak polynomial Freiman–Ruzsa theorem over the integers supplies a subset \(A_0\) of size \(\ge (2K)^{-C}M\) in an affine flat of dimension \(D\le C\log(2K)\). Take its actual dimension so \(D\le s\). If \(D=0\), (1) follows already. Plünnecke–Ruzsa for the original \(A\) gives \(|A-A|\le K^2M\) and \(|2A-A|\le K^3 M\). [Gowers, Green, Manners and Tao, Theorem 1.3](https://ora.ox.ac.uk/objects/uuid%3Ab9008ecd-9716-491e-9365-eee8d47d12e7/files/sdr26z060n) · [Petridis on the Plünnecke–Ruzsa inequalities](https://arxiv.org/abs/1101.3507)

Let \(t_0\) be a median of the norms in \(A_0\). If \(t_0=0\), projection injectivity gives \(|A_0|\le2\), which proves (1). Otherwise take a maximal \(2t_0\)-separated subset of the upper half, using strictly greater distances. Translates by its centers of the lower half with sign reversed are disjoint subsets of \(A-A\). Their number is at most \(2|A-A|/|A_0|\le(2K)^C\). The closed balls of radius \(2t_0\) about the centers cover the upper half. Pick the most populous ball on that half. If its center has norm at most \(4t_0\), all retained norms are in \([t_0,6t_0]\). Otherwise they are between half and three halves of the center norm. Thus there is a subset \(B\subset A_0\) of at least \((2K)^{-C}M\) points with all norms in \([T,6T]\) for some \(T>0\).

Fix \(0<\delta<1\) for the moment and take a maximal \(2\delta T\)-separated subset \(Z\) of \(B\). Form the actual group differences \(D_\delta=\{Q\in B-B:\|Q\|\le\delta T\}\). The translates \(z+D_\delta\) for \(z\in Z\) are disjoint and lie in \(2A-A\). Hence \(|Z|\,|D_\delta|\le K^3M\). The \(2\delta T\)-balls about \(Z\) cover \(B\), and the largest contains at least \(|B|/|Z|\) points. In the \(D\)-dimensional flat this ball can be covered by at most \(9^D\) balls of radius \(\delta T/2\), by packing disjoint balls of radius \(\delta T/4\). The points in the most populous smaller ball give a subset \(V\) with
\[
 |V|\ge \frac{|B|}{9^D|Z|},\qquad
 V-V\subset D_\delta,\qquad
 |V-V|\le (2K)^C |V|.
 \tag{3}
\]
Crucially the last constant is independent of \(\delta\). Also \(|Z|\le(C/\delta)^D\), by packing in the same flat inside a ball of radius \(O(T)\).

## Paying for the points in the cluster

For \(T\) above an absolute constant, the left side of (2) is at least \(c t |V|T^2\). Each nonzero difference of two members of \(V\) has nonzero free part, norm at most \(\delta T\), and \(\log q(Q)\le C t\delta^2T^2\). By (3), choosing \(\delta=(2K)^{-C_0}\) for a sufficiently large absolute \(C_0\) absorbs their whole contribution. We obtain
\[
  M T^2\le (2K)^{C(1+D)}L.
\]
Minimum spacing also gives \(M\le(2K)^C(C T)^D\) since \(|B|\ge(2K)^{-C}M\) and \(B\) lies in a ball of radius \(6T\) in its flat. Raising the first bound to \(D/(D+2)\) and the second to \(2/(D+2)\) cancels \(T\) and proves (1). For bounded \(T\), minimum spacing alone gives (1). At rank zero all represented points are torsion and their number is absolutely bounded.

For sharpness, on a fixed twist choose \(s\) independent directions and the positive-arc points in their coefficient box \([1,J]^s\). Equidistribution on the real elliptic curve gives \(\gg_d J^s\) positive points and the sumset has size at most \((2J)^s\). Clearing the denominators of the whole box costs \(\log m\ll_{d,\mathrm{basis}} J^{s+2}\) by quadraticity of canonical height. For large \(J\) the positive subset spans dimension \(s\), since a proper affine hyperplane contains only \(O_s(J^{s-1})\) box points. This family attains the exponent \(s/(s+2)\) up to constants on the fixed twist. The [translated-box calculation](cm-denominator-nets.md) also gives a matching lower bound for the denominator cost.

## Energy and the remaining case

Let \(E(A)\) count quadruples in \(A^4\) with \(P_1+P_2=P_3+P_4\), and write \(J=M^3/E(A)\). The Balog–Szemerédi–Gowers theorem gives a subset of size at least \(M/(2\sqrt J)\) with difference constant \(O(J^4)\). Its sumset constant is at most a fixed power of \(2J\) by Plünnecke–Ruzsa. Applying (1) and restoring the size factor yields
\[
 M\le L\exp(C\log^2(2J)).
 \tag{4}
\]
This applies to the full set of representations as well as to individual subsets. In particular, for \(R(n)\) to exceed every fixed logarithmic power along a sequence, its normalized energy \(E(A)/|A|^3\) must fall faster than \(\exp(-b\sqrt{\log\log n})\) for every fixed \(b>0\) along a subsequence of such violations. The theorem handles arbitrary ranks when \(\log(2J)=O(\sqrt{\log\log n})\). A full proof still has to control the low-energy case. [Reiher and Schoen, quantitative Balog–Szemerédi–Gowers theorem](https://arxiv.org/abs/2308.10245)

## Low energy in a flat of known dimension

For every \(s\ge1\), the opposite energy regime admits the estimate
\[
 M\ll_s L_+^{\,s(s+2)/(4(s+1))}\,
                J^{-(s+2)/(2(s+1))},\qquad
 L_+=1+\frac{\log m_+}{\log(2d)}.
 \tag{5}
\]
Here \(s\) is the affine dimension of the represented set, even if the ambient twist has higher rank. For example, if \(E(A)\le bM^2\) with fixed \(b\), then
\[
 M\ll_{s,b}L_+^{\,s(s+2)/(2(3s+4))}.
\]
This gives \(L_+^{2/5}\) when \(s=2\). The [separate rank-one moment law](full-fiber-energy.md) gives the sharper, attained exponent \(1/5\) in rank one.

To prove (5), take a median \(T\) of the norms in \(A\). The sums of the lower half lie in a ball of radius \(2T\) in a translate of an \(s\)-dimensional subspace. Minimum spacing and bounded torsion give \(O_s((1+T)^s)\) such sums. By Cauchy–Schwarz on their multiplicities,
\[
 MJ=\frac{M^4}{E(A)}\ll_s(1+T)^s.
\]
If \(T\le C_0L_+^{1/4}\), this yields \(M\ll_s L_+^{s/4}/J\), which implies (5) since \(L_+,J\ge1\). Otherwise consider the upper half. In a shell \(U\le\|P\|<2U\), the [second-moment covering estimate](geometry.md) gives \(O_s(L_+^{(s+2)/2} U^{-s-2})\) represented points for \(U\ge C_0L_+^{1/4}\). Indeed the proof pays only for the split levels, and its radius-\(cU^2/\sqrt{L_+}\) balls need cover only the part of the shell in the affine flat. Summing over \(U=2^iT\) gives \(M\ll_s L_+^{(s+2)/2}T^{-s-2}\). Substituting \(T\gg_s(MJ)^{1/s}\) and rearranging proves (5).

## At what order must additive coincidences become frequent?

For \(h\ge2\) let \(E_h(A)\) count ordered pairs of \(h\)-tuples having the same elliptic sum, so \(E_2=E\). Define \(U_h=(E_h(A)/M^h)^{1/h}\). For every \(h\) and every nonempty represented set,
\[
 M\le C U_h\,[C(1+\sqrt{hL_+})]^{s/h}.
 \tag{6}
\]
The points have squared normalized norm \(O(L_+)\). Choose \(h\) points independently and uniformly from \(A\), with replacement. After subtracting the mean in the real lattice their centered sum has expected squared norm at most \(C h L_+\), by independence. At least half of the \(M^h\) tuples therefore sum to points in one ball of radius \(C\sqrt{hL_+}\) in a translate of the \(s\)-dimensional difference space. Minimum spacing and bounded torsion give at most \(C[C(1+\sqrt{hL_+})]^s\) distinct sums in that ball. Cauchy–Schwarz on their multiplicities proves (6).

For clarity, the elementary estimate \(s\le r_d\ll1+\omega(3d)\ll\log(2d)\) suffices here. Over \(K=\mathbb Q(\zeta_3)\) the model \(E_d:Y^2-dY=X^3\) has the degree-three endomorphism \(\lambda=1-\zeta_3\). Its kernel has three \(K\)-rational points, including \((0,0)\) and \((0,d)\), and is isomorphic to \(\mu_3\) over \(K\). Kummer descent embeds \(E_d(K)/\lambda E_d(K)\) into \(K^\times/K^{\times3}\). The classes are unramified outside \(3d\) by good reduction and the degree of the isogeny. Their valuations away from \(3d\) are multiples of three. The Eisenstein integers have class number one and six units, so these classes have dimension at most \(1+2\omega(3d)\). Since \(\lambda^2\) equals 3 times a unit endomorphism, the dimension for reduction modulo 3 is at most twice this. The rational rank of \(F_d\) is bounded by the rank over \(K\) of its isogenous curve \(E_d\). [Silverman, Chapters VIII and X on Kummer descent](https://www.math.ens.psl.eu/~obenoist/refs/Silverman.pdf) · [Alpöge, Bhargava and Shnidman on this cubic-twist isogeny descent](https://arxiv.org/abs/2210.10730)

At \(h=s\ge2\) this yields, with an absolute implied constant,
\[
 M\ll \sqrt{\log(2n)}\,\big(E_s(A)/M^s\big)^{1/s},
 \tag{7}
\]
because \(sL_+\ll\log(2d)+\log m_+\ll\log(2n)\). Thus if \(E_s(A)\le (B s^b M)^s\) for fixed \(B,b\ge1\), then \(M\ll_{B,b}(\log(2n))^{b+1/2}\) in arbitrary rank. In particular any sequence violating all fixed logarithmic powers must have sparse two-term coincidences as in (4), while its normalized counts \(U_s\) of coincidences at order \(s\) must grow faster than every fixed power of \(\log n\). The arguments leave open the transition between the two orders.
