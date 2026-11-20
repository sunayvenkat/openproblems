# Fresh number-theory transfer: Erdős 770 and an all-level order obstruction

15 November 2026. **No new complete solution was obtained, and no defensible complete unused-theorem transfer survived this round.** The selected fresh target was Erdős 770's infinite-\(h=3\) variant. The work below gives exact reductions, an elementary uniform size bound, and concrete tests of a proposed cyclotomic construction. None proves the required infinite assertion. All supporting calculations are recorded in this file only; no search process remains active.

## 1. What is the exact eligible target, and what does the unused Hexagon ingredient actually prove?

### Takeaway

The target is exactly an infinitude assertion about two unscaled exponential integers being coprime. Hexagon 2610.00361 supplies finite power-class certification and densities for fixed algebraic residue windows; it does not supply the growing-level order exclusion needed below.

### Cited Findings

- The current [live card](https://conjectures.io/problems/erdos770-erdos-770-variants-three) displays an active bounty and no accepted published piece. It reports one old submitted proof; that is not an accepted solution. Its target is \(\{n:h(n)=3\}\) infinite, task id fc-v2-variants-three-978b15b0226da6ac448e5dea-formalized. The [pinned source](https://github.com/google-deepmind/formal-conjectures/blob/7d1a8c9912747679d0093f6d1216420c33ee5ffa/FormalConjectures/ErdosProblems/770.lean) defines \(h(n)\) as the infimum over \(m>2\) such that the integers \(2^n-1,\ldots,m^n-1\) have gcd one.
- The unused [Pouly, Hexagon 2610.00361v1, Lemma 6.1](https://hexagonmath.org/pdf/2610.00361v1) certifies the order of a specified finite power-class group when explicit relations give an upper bound matching finite-place character lower bounds. Its Proposition 7.1 computes a prime density for at least one rational root satisfying a fixed residue-window condition, using fixed Kummer extensions and inclusion–exclusion. Proposition 9.1 is a uniform sign law for prime/root pairs of one fixed cubic window. Neither is a uniform assertion over increasing character orders or arbitrary tower levels. The relevant statements and their proofs were read.
- The archive and previous round states were inspected before selection. The exhausted binomial, series, factorial, matrix, covering and Sidon routes were not rerun. A tempting unused title, [Iwai's Guy-mex paper 2610.00735](https://hexagonmath.org/pdf/2610.00735v1), concerns sums \(a_i+a_{n-i}\); this is a different recurrence from the consecutive-interval sums in [Erdős 359](https://conjectures.io/problems/erdos359-erdos-359-parts-i). Its periodicity theorem cannot be transferred by identifying the word “mex.”

### Inferences

With the catalogue convention \(m>2\), the smallest possible \(h(n)\) is three. Consequently
\[
 h(n)=3\quad\Longleftrightarrow\quad
 \gcd(2^n-1,\,3^n-1)=1.
 \tag{1}
\]
This uses the literal integers \(2^n-1\) and \(3^n-1\), not a normalized cyclotomic quotient, and it is an infinitude statement over natural exponents \(n\). A finite successful list is insufficient.

The possible framework transfer is to encode exact multiplicative-order obstructions by power-residue conditions, then use finite power-class identities to remove all obstructions in an explicit infinite exponent family. This is a proposed use of the method, not a consequence of the published theorem. Its essential quantifier upgrade is described in Sections 2–3.

### Gaps

- The active card and absence of an accepted public piece establish current public eligibility, not a new historical priority theorem. The submitted proof's unpublished content was not available from the inspected card.
- No theorem in the inspected unused paper closes (1). No claim of a new solution, formalization defect or settled target is made.

## 2. Can an explicit infinite exponent family eliminate every common prime?

### Takeaway

The obstruction is completely described by multiplicative orders. The natural powers-of-three family demands one strong all-level assertion; the nine successful levels checked do not establish it. Elementary reciprocity and multiplicative packing impose restrictions, but leave possible common primes.

### Cited Findings

- The meaning of the desired infinite family is fixed by [the exact source](https://github.com/google-deepmind/formal-conjectures/blob/7d1a8c9912747679d0093f6d1216420c33ee5ffa/FormalConjectures/ErdosProblems/770.lean).
- The power-class certification framework being tested is [Hexagon 2610.00361v1, Sections 6–7](https://hexagonmath.org/pdf/2610.00361v1). The following reductions and packing argument are this round's mathematical analysis; their novelty is not asserted.

### Inferences

For each prime \(p>3\), define
\[
 m_p=\operatorname{lcm}(\operatorname{ord}_p(2),\operatorname{ord}_p(3)).
\]
Neither 2 nor 3 can divide the gcd in (1). Therefore
\[
 \gcd(2^n-1,3^n-1)=1
 \quad\Longleftrightarrow\quad
 \text{no }m_p\text{ divides }n.
 \tag{2}
\]
Here \(m_p\ge2\). The good exponents are downward closed under divisibility; the bad ones form a union of sets of multiples.

**A uniform rank-two bound.** The subgroup of \(\mathbb F_p^\times\) generated by 2 and 3 has order \(m_p\). Let \(L=\lfloor\sqrt{m_p}\rfloor\). The \((L+1)^2>m_p\) distinct integers \(2^a3^b\), \(0\le a,b\le L\), take values in that subgroup, so two are congruent modulo \(p\). Their nonzero difference has magnitude below \(6^L\). Hence
\[
 p<6^{\lfloor\sqrt{m_p}\rfloor},\qquad
 m_p>\left(\frac{\log p}{\log6}\right)^2.
 \tag{3}
\]
In particular, every common prime at exponent \(n\) is below \(6^{\lfloor\sqrt n\rfloor}\). This is stronger than the immediate exponential-in-\(n\) bound, but remains far too large to establish coprimality for an infinite family.

**Powers of three.** Put
\[
 G_k=\gcd(2^{3^k}-1,\,3^{3^k}-1).
\]
A common prime has
\[
 \operatorname{ord}_p(2)=3^a,\quad
 \operatorname{ord}_p(3)=3^b,\qquad 1\le a,b\le k.
 \tag{4}
\]
Both orders are odd, so 2 and 3 are quadratic residues modulo \(p\). Quadratic reciprocity restricts \(p\) to \(1\) or \(23\pmod{24}\). Since \(3\mid p-1\), only
\[
 p\equiv1\pmod{24}
 \tag{5}
\]
remains.

The sequence has \(G_k\mid G_{k+1}\). Thus infinitely many successful exponents \(3^k\) would actually require \(G_k=1\) for **every** \(k\). Equivalently, there must be no prime whose two orders in (4) are both pure three-powers. A single obstruction at any level kills this particular family at every later level. It would not refute the original infinitude conjecture, which allows other exponents.

The exact bounded calculation gave
\[
 (G_1,\ldots,G_9)=(1,1,1,1,1,1,1,1,1),
\]
covering exponents only through \(3^9=19683\). A separate bounded prime test found no pure-three-order obstruction at primes \(p\le2{,}000{,}000\). These finite negative searches are diagnostics only.

The reciprocity restriction is not a general prohibition on odd orders: at the prime 601,
\[
 \operatorname{ord}_{601}(2)=25,\qquad
 \operatorname{ord}_{601}(3)=75.
\]
Primality follows by trial division through 24. Exact controls are
\(2^{25}=1,\ 2^5=32,\ 3^{75}=1,\ 3^{25}=24,\ 3^{15}=32\pmod{601}\).
Thus parity arguments cannot eliminate all odd-order common subgroups; the absence of the factor 5 is essential to the proposed three-power construction.

### Gaps

- Neither emptiness nor nonemptiness of the all-level pure-three-order obstruction set was proved.
- A finite list of obstructing primes cannot settle the tail: any sufficiently large prime exponent avoids every modulus in that finite list, while new common primes may appear. Formula (3) still permits these new obstructions.
- No bounded result here proves the required infinitude.

## 3. Do cyclotomic norms or the fixed Kummer theorem remove the all-level obstruction?

### Takeaway

The attempted norm exclusion fails at its simplest general form: consecutive elements can both have three-power order in a finite field. The fixed-template Kummer theorem does not distinguish the literal integers 2 and 3 uniformly through the required tower.

### Cited Findings

- [Hexagon 2610.00361v1, Lemma 6.1 and Proposition 7.1](https://hexagonmath.org/pdf/2610.00361v1) hold for specified finite presentations and fixed extensions. The paper explicitly distinguishes such limiting template laws from finite-range or global-maximum conclusions.
- The exact calculations below were performed using integer gcds, modular powers, cyclotomic polynomials and exact resultants. They are small checks of the proposed mechanism, not imported claims about a completed scan.

### Inferences

If (4) holds, then \(p\) divides both
\(\Phi_{3^a}(2)\) and \(\Phi_{3^b}(3)\). In particular it divides
\[
 R_{a,b}=\operatorname{Res}_X
 \bigl(\Phi_{3^a}(X),\,\Phi_{3^b}(X+1)\bigr).
 \tag{6}
\]
The shifted resultants test the hoped-for universal norm obstruction. Exact examples are
\[
 R_{1,1}=4,\qquad R_{1,2}=1,\qquad
 R_{2,1}=19\cdot37,\qquad R_{2,2}=19^3\cdot37.
\]
All nine pairs \(1\le a,b\le3\) were evaluated; nonunit odd factors occur, so no blanket “these shifted cyclotomic classes have unit resultant” lemma is available.

The obstruction is visible without a resultant computation. In \(\mathbb F_{19}\), the consecutive elements 4 and 5 both have exact order nine:
\[
 4^9=5^9=1,\qquad4^3=7,\qquad5^3=11\pmod{19}.
\]
Thus an abstract assertion that a three-power subgroup cannot contain \(x,x+1\) is false. This does **not** obstruct the candidate exponents themselves: \(2^9=3^9=-1\pmod{19}\), so the literal pair 2,3 has order eighteen there. The required arithmetic is precisely the specialization at 2, not merely a relation between unspecified roots of unity.

There are two simultaneous moving parameters in the Kummer formulation. Write
\[
 p-1=d\,3^s,\qquad3\nmid d.
\]
Both orders are pure three-powers exactly when 2 and 3 belong to the subgroup of order \(3^s\), equivalently both are \(d\)-th powers in \(\mathbb F_p^\times\). Here \(d\) varies with \(p\). If instead \(d\) is frozen to use a fixed Kummer extension, the primes must also have the thin form \(p=d3^s+1\). Proposition 7.1 neither controls increasing \(d\) nor supplies a uniform theorem on that thin prime population. Computing separate fixed degrees and passing to an infinite union would be an unjustified exchange of quantifiers.

For reproducibility, the central finite controls require no saved support file:

    from math import gcd
    import sympy as S
    x = S.symbols("x")
    assert [gcd(2**(3**k)-1, 3**(3**k)-1) for k in range(1,10)] == [1]*9
    assert S.resultant(S.cyclotomic_poly(9,x),
                       S.cyclotomic_poly(9,x+1),x) == 19**3*37
    assert (pow(4,9,19),pow(4,3,19),pow(5,9,19),pow(5,3,19)) == (1,7,1,11)

### Gaps

- A full construction still needs infinitely many exponents escaping **all** order moduli in (2), or a uniform tower argument proving the much stronger three-power-family assertion. Neither was obtained.
- The finite power-class certificates, rank-two bound, congruence condition and norm counterexample identify the obstacle; they do not close it.
- **No full-solution or new-priority claim is made.** The broad catalogue screen has stopped, all calculations are terminal, and no further numerical menu was launched.
