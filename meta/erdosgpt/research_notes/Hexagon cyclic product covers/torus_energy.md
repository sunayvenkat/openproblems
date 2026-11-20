# Cyclic product covers: verified energy, characteristic-two feasibility, and the remaining split fibres

15 November2026. **No new complete solution of a still-open listed target has been obtained.** Both proposed multiplicity bounds are valid over every finite base field. A bounded scalar-translate construction is excluded in sufficiently large odd characteristic, but characteristic two remains a distinct possible route. Complete covering, for every required order, is not proved.

## Are the proposed product-multiplicity bounds correct, including degeneracies and priority?

### Takeaway

The positive curve has ordered r-product multiplicity at most2r!, and the inverse curve at most r!. The inverse curve is exactly a translated/inverted classical Bose–Chowla set. The Frobenius-graph shape of the positive curve also has substantial prior literature; no novelty is claimed for the energy calculation.

### Cited Findings

- The target [Erdős1192](https://conjectures.io/problems/erdos1192-erdos-1192) requires an integer basis with bounded mean-square representation count for **every** r>=2. Its [primary formal source](https://raw.githubusercontent.com/google-deepmind/formal-conjectures/7d1a8c9912747679d0093f6d1216420c33ee5ffa/FormalConjectures/ErdosProblems/1192.lean) records that r=2 is already known. Ordered tuples and repeated factors are the relevant conventions after passing to cyclic groups.
- [Bose–Chowla, Theorems in the Additive Theory of Numbers, Theorem1](https://www.cs.umd.edu/users/gasarch/COURSES/858/S13/BoseChowla.pdf) constructs a B_r set of size q modulo q^r−1 by taking logarithms of theta+lambda. [Nathanson2022, The Bose–Chowla argument for Sidon sets](https://www.theoryofnumbers.com/melnathanson/pdfs/nath2022-198.pdf) gives a modern primary treatment and extensions. This is uniqueness groundwork, not a full r-basis theorem.
- [Castello, On generalized Sidon spaces, §2](https://arxiv.org/html/2312.12245) reproduces Roth–Raviv–Tamo constructions of Frobenius graphs `V={u+u^{q0}gamma}`. Extension degree r+1 gives an r-Sidon space; the stated critical-degree-r construction assumes a minimal-polynomial constant that is not a(q0−1)-th power. In base q0=2 that nonpower hypothesis cannot hold. The paper's r-span is the **linear span** of products, not the actual r-fold product set.

### Inferences

Use q for an arbitrary prime power, r>=2, K=F_(q^r), and theta of degree exactly r over F_q. Let M(T) be its monic minimal polynomial, with m0=M(0) nonzero. Every field element has a unique representative Z(theta), deg Z<r. All following equations are in F_q[T].

For a nonzero a define `C_a={lambda(theta+a lambda):lambda in F_q*}`. No curve value is zero. If two parameters give the same value, `(lambda−mu)(theta+a(lambda+mu))=0`; degree r>=2 forces lambda=mu. Hence |C_a|=q−1.

For a represented target y=Z(theta), let `P=product_i lambda_i` and `F(T)=P product_i(T+a lambda_i)`. The equality F(theta)=Z(theta), together with its leading coefficient P, gives the exact identity

`F(T)=Z(T)+P M(T)`.

The constant term is therefore

`a^r P²−m0 P−Z(0)=0`.

Because a is nonzero, this is a genuine degree-two polynomial in P in every characteristic. It has at most two possible nonzero roots. If Z(0)=0, its zero root is inadmissible and the remaining candidate is unique. Double roots only reduce the count. For fixed P the polynomial `product_i(T+a lambda_i)=M+Z/P` is fixed, so its root multiset fixes the parameter multiset; repeated roots give at most `r!/product multiplicity!<=r!` ordered tuples. Thus the ordered product count rho(y)<=2r!, including small characteristics and r divisible by the characteristic.

Since the total number of ordered tuples is(q−1)^r, the multiplicative energy satisfies

`E_r(C_a)=sum_y rho(y)² <=2r!(q−1)^r <=2r!|K*|`.

For `C^-={lambda/(theta+lambda):lambda in F_q*}`, cross multiplication proves injectivity. If y is an r-product, let W(theta)=y^{-1}, deg W<r, and Q(T)=product_i(T+lambda_i), P=Q(0). Then Q(theta)=P W(theta), and monicity gives

`Q=M+P W`, hence `P(1−W(0))=m0`.

If W(0)=1 there is **no representation**, because m0 is nonzero. Otherwise P=m0/(1−W(0)) is uniquely determined and nonzero. The monic polynomial Q is fixed; the same root-multiset argument gives rho(y)<=r! and `E_r(C^-)<=r!(q−1)^r`.

This inverse family is classical, because with t=lambda^{-1},

`lambda/(theta+lambda)=(1+theta t)^{-1}=theta^{-1}(theta^{-1}+t)^{-1}`.

It is a multiplicative translate of an inverted Bose–Chowla set with the t=0 point omitted. Adjoining1 recovers that full translated B_r set. This priority observation does not affect the independently proved formulas.

For any fixed number s of these curves or their multiplicative translates, the Fourier L^{2r} triangle inequality on K* gives energy O_(r,s)(q^r), irrespective of mixed-product spikes. That useful bound is not a covering assertion.

### Gaps

- No priority claim is made for the exact2r! estimate. The search located the classical inverse construction and closely related Frobenius-graph literature, rather than establishing novelty of the positive modification.
- A low-energy set with a generic image of positive density is insufficient:1192 needs complete covering at the finite scales used in the gluing theorem.

## Can bounded scalar translates cover, and does characteristic two bypass the obstruction?

### Takeaway

A bounded family of base-field scalar translates of C_1 cannot cover in all sufficiently large **odd** prime-power fields, uniformly even when the scalars depend on q. In characteristic two three translates can remove this particular quadratic-feasibility obstruction. It is essential not to extrapolate the odd-characteristic exclusion to the characteristic-two path.

### Cited Findings

- The original [Bose–Chowla construction](https://www.cs.umd.edu/users/gasarch/COURSES/858/S13/BoseChowla.pdf) uses the cyclic multiplicative group F_(q^r)*. In characteristic two this group remains cyclic; it is not the additive XOR group.
- [Hexagon2610.00472v2, The Welch function is not third-order sum-free](https://hexagonmath.org/pdf/2610.00472v2), converts a Frobenius-coupled root equation to an additive degree-eight polynomial and then decides the relevant kernel dimension through two trace conditions. This is an actual framework for studying binary root spaces and trace feasibility. Its theorem concerns the specific Welch coefficients; it does not assert arbitrary split-fibre coverage for the present curves.
- The exact finite energy-to-integer bridge was independently audited in [the preceding notes](../Hexagon%20additive%20matrix%20constructions/additive.md). Its uniform finite hypothesis is retained here; no inference from one fixed finite field is valid.

### Inferences

First, `C_a=a^{-1}C_1`, by substituting mu=a lambda. Thus varying a does not produce different shapes. More generally, if `B=union_(i=1..s)d_i C_1`, then

`B^{(r)}=union_(d in D)d C_1^{(r)}`, where `D={d_(i1)...d_(ir)}` and |D|<=s^r.

Here a superscript in parentheses denotes an actual r-fold product set, not a linear span.

**Odd characteristic: a uniform family exclusion.** A target Z(theta) in d C_1^{(r)} needs a root of `P²−m0P−d^{-1}Z(0)=0`. Consequently its discriminant

`L_d(z)=m0²+4d^{-1}z`, z=Z(0),

must be a square or zero. Distinct d give distinct nonzero roots of these linear polynomials. For m=|D|, expanding `2^{-m} product_d(1−chi(L_d(z)))` and applying the standard quadratic-character Weil bound to the squarefree products gives

`#{z:chi(L_d(z))=−1 for every d}=q/2^m+O_m(sqrt(q))+O(m)`.

All implied constants are independent of the actual nonzero scalars and m0. For fixed r,s this count is positive for every sufficiently large odd prime power q. Each such z is nonzero, since at z=0 every L_d is the nonzero square m0². Every choice of the other r−1 coefficients of Z is then also unrepresented. Thus this is a positive-density generic obstruction to this bounded scalar-translate family, rather than just an isolated missing axis. It is not an exclusion of unions with genuinely different curves or a global1192 theorem.

**Characteristic two: feasibility survives with three translates.** Let q=2^m>=4. Solving `P²+m0P+d^{-1}z=0` is equivalent to

`Tr_(F_q/F_2)(d^{-1}z/m0²)=0`.

Take u outside{0,1} and `S={1,u^{-1},(1+u)^{-1}}`. Because1 is in S, the effective scalar set S^{(r)} contains S. The three trace values for these three choices are t1,t2,t1+t2, so they cannot all equal1. For every z at least one d therefore has a quadratic solution. If z is nonzero, neither solution is zero; if z=0 the solution P=m0 is nonzero. This proves exactly the nonzero-P feasibility assertion. The associated monic degree-r polynomial can still fail to split, which is the remaining obstruction.

**Prime-power scales really are usable.** Suppose full r-product bases with energy at most K_r|F_(2^{mr})*| existed for all sufficiently large m, with K_r independent of m. Taking discrete logarithms gives actual cyclic r-bases of orders `N_m=2^{mr}−1`. These orders have bounded consecutive ratios for fixed r. For any desired large dyadic modulus Q, choose N_m comparable to Q. Representatives B in[0,N_m), followed by the four shifts B+ell N_m, ell=1,...,4, cover[2rN_m,4rN_m) by r-sums. Projecting modulo Q covers every residue. There are only O_r(1) integer lifts per residue in the sum-support interval, so Cauchy–Schwarz bounds the projected cyclic energy by O_r(K_r Q). The audited dyadic gluing theorem then applies. No additive-F_2 carry embedding is being used. A bounded-gap subsequence of m would also suffice.

### Gaps

- The characteristic-two trace argument removes only the first quadratic obstruction. It proves neither full factorization nor complete unit coverage.
- A uniform energy constant over comparable growing cyclic orders remains essential. It cannot depend on m, digit depth, or the individual target.

## What genuine coverage step was attempted beyond the energy calculation?

### Takeaway

In cubic extensions of characteristic two, mixing the positive curve with two ordinary Bose–Chowla factors produces an affine additive quartic inverse equation, followed by one explicit quadratic trace test. A special base-field slice is completely covered, but general field units and every order remain unresolved.

### Cited Findings

- The binary root-space method in [Hexagon2610.00472v2, §3 and Theorems1.1–1.2](https://hexagonmath.org/pdf/2610.00472v2) motivates using additive kernels and trace orthogonality rather than treating a degree-four inverse equation as an arbitrary polynomial. Its particular kernel classification is not imported for arbitrary coefficients below.
- The elementary root-multiset framework is classical [Bose–Chowla](https://www.cs.umd.edu/users/gasarch/COURSES/858/S13/BoseChowla.pdf). None of the inspected primary sources states the full bounded-family product cover needed here.
- `verify_torus.py` is one exact checker of five fixed small quotient fields. Its output is `torus_energy_checks.json`. The coordinator reran the **same implementation** successfully; no independently implemented checker or all-scale computation is asserted.

### Inferences

Let r=3, q of characteristic two. Replacing theta by theta plus its quadratic minimal-polynomial coefficient depresses the cubic, so write `M(T)=T³+m1T+m0`. Let `L={theta+lambda:lambda in F_q}`. Seek a mixed representation

`Z(theta)=x(theta+x)(theta+y)(theta+z)`, x nonzero and y,z in F_q.

Set `Q(T)=(T+x)(T+y)(T+z)`. Monicity gives `Q=M+Z/x`, and substituting its known root x gives

`x⁴+(m1+Z2)x²+(m0+Z1)x+Z0=0`.

This is an affine additive quartic, not a generic quartic. Its homogeneous kernel has dimension0,1 or2 over F_2. A nonzero root x recovers

`y+z=S=x+Z2/x`,

`yz=T0=m1+x²+Z2+Z1/x`.

If S=0, the remaining quadratic has the repeated root sqrt(T0), available because a finite field is perfect. If S is nonzero it splits exactly when `Tr(T0/S²)=0`. These are necessary and sufficient conditions, with all zero and repeated-parameter cases allowed as specified. The checker verifies this equivalence by comparing every small-field chart output with its reconstructed roots.

For q=2^m, m>=2, put A=m1+Z2, B=m0+Z1 and `H(x)=x⁴+A x²+B x`. The additive equation H(x)=Z0 is solvable precisely when `Tr(v Z0)=0` for every v in the kernel of its trace-adjoint

`H*(v)=v^{2^(m−2)}+(Av)^{2^(m−1)}+Bv`.

That kernel has the same dimension as ker H, at most two. This gives a finite-dimensional trace interface in the spirit of the Hexagon method. The kernel depends on the target, and no fixed family of complementary conditions was proved to ensure a valid nonzero x followed by a split quadratic.

**A proved special slice.** If q=4^m and D is a noncube in F_q*, then T³+D is irreducible. Take theta³=D and a primitive cube root of unity omega in F_q. The three parameters `u,u omega,u omega²` give

`u(theta+u)(theta+u omega)(theta+u omega²)=u⁴+D u`.

The map u->u⁴+D u is F_2-linear and has zero kernel: a nonzero kernel element would satisfy u³=D. It is consequently a permutation of F_q and maps F_q* onto F_q*. Therefore `C_1 L L` covers **every base-field unit** in this family. This proves no coverage for general units of F_(q³)*. The slice has only q−1 elements inside q³−1 units and cannot count as a full1192 result.

**Finite verification scope.** The fixed cases were q=2,r=3; q=3,r=2; q=5,r=3; q=4,r=3; q=8,r=3. All nonzero elements were verified to be units in each quotient, and the subfield, degree, injectivity, polynomial identities, multiplicity bounds, energies and scalar identities were checked exactly. For the characteristic-two cases the three-scalar feasibility and the complete mixed-chart equivalence were also checked. The q=4 binomial slice permutation was checked directly.

At q=8,r=3 the observed positive-curve maximum is9, below12, and the inverse-curve maximum is6. The three-scalar trace family covers420 of511 units, leaving91; the single mixed chart covers217 units. At q=4 the trace family leaves33 of63 units. These examples distinguish feasibility from splitting. They are formula checks, not an asymptotic no-cover theorem or a blind search for a full construction.

### Gaps

- No bounded family of distinct curves was proved to cover every field unit at a suitable unbounded sequence of scales. The characteristic-two quartic/trace path remains open.
- Even a complete cubic construction would address only r=3. The listed1192 target requires every r, and no all-order construction was obtained.
- The actual Hexagon connection is the Frobenius/additive-root/trace framework; it supplies no stated theorem that closes these target-dependent conditions. No full candidate is awaiting review, and no computation remains running.
