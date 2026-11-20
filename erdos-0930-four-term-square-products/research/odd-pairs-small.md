# All-height certificate for normalized pairs of odd Pell indices

## What exactly does the finite set of first starts require?

### Takeaway

For every \(1\le n\le6000\), set \(M=((2n+3)^2-1)/8\), \(\alpha=\sqrt M+\sqrt{M-1}\), and \(\beta=\sqrt{8M+1}+\sqrt{8M}\). The equation
\[
\frac{\alpha^t+\alpha^{-t}}{\alpha+\alpha^{-1}}
=\frac{\beta^s-\beta^{-s}}{\beta-\beta^{-1}}
\]
has **no solution in odd integers \(t>s>1\)**. This holds with no upper bound on the second block's size. [Reproducible certificate](odd-pairs-small.py)

### Cited findings

- Luca and Walsh derive exactly this equation from a second odd-index block, with their \(M=r y_1^2\), \(X_1^2-8r y_1^2=1\), and earlier coordinate \(X_1=2n+3\). They also give \(t>s\). The case \(r=1\) already gives at most one positive solution by the theorem of Yuan they cite. [Luca–Walsh, pp. 283, 287–288](https://hrcak.srce.hr/file/27924)
- The real-field form of Matveev's inequality and the modified-height hypotheses appear as Theorem 9.4 in Bugeaud, Mignotte and Siksek. [Original statement, p. 989](https://annals.math.princeton.edu/wp-content/uploads/annals-v163-n3-p05.pdf#page=21)

### Inferences

Write \(c=\sqrt8\). The two denominators in the displayed equation have ratio \(c\), so
\[
\Gamma=\frac{\beta^s}{c\alpha^t}-1
=\alpha^{-2t}+\frac{\beta^{-s}}{c\alpha^t}.
\]
In particular \(0<\Gamma<(9/8)\alpha^{-2t}<\alpha^{-t}\). With natural logarithms,
\[
0<s\log\beta-t\log\alpha-\log c=\log(1+\Gamma)<\alpha^{-t}.
\]
All quantities lie in the real field \(\mathbb Q(\sqrt M,\sqrt{M-1},\sqrt2)\), of degree at most 8, since \(\sqrt{8M+1}=2n+3\). The three numbers are algebraic integers and every conjugate has absolute value at most \(25000\) throughout the stated range. Consequently their absolute logarithmic heights, and the absolute values of their real logarithms, are less than 11. Apply Theorem 9.4 to \((\beta,\alpha,c)\) with coefficients \((s,-t,-1)\), \(B=t\) and \(A_i=100\). Its coefficient
\[
1.4\cdot30^6\cdot3^{4.5}\cdot D^2(1+\log D)\cdot100^3
\]
is below \(10^{21}\). Since \(\alpha\ge\sqrt3+\sqrt2>3\), it follows that \(t<10^{21}(1+\log t)\). The function \(t/(1+\log t)\) increases for \(t>1\), and at \(t=10^{40}\) exceeds \(10^{21}\). Hence \(t<10^{40}\). [Matveev inequality in the real-field formulation](https://annals.math.princeton.edu/wp-content/uploads/annals-v163-n3-p05.pdf#page=21)

### Gaps

This certificate covers all later heights for the specified earlier starts. The proof for every larger first start is a separate large-parameter argument.

## How are the logarithm bounds certified?

### Takeaway

Every logarithm enclosure uses integer square roots, integer division directed outward, and a geometric remainder. The continued fraction proposes an integer pair \(p,q\). The program certifies the needed inequalities against rational endpoints independently of that choice of integers. [Certificate](odd-pairs-small.py)

### Cited findings

- The executable checks all 6,000 first starts with scale \(S=2^{480}\). Its largest accepted denominator is \(3470125344992527611169952610787240351346127\). The smallest certified separation exceeds \(0.001037\), up to the stated downward reporting to millionths. [Certificate](odd-pairs-small.py)

### Inferences

For an integer-scaled number \(x\ge1\), divide it by a suitable power of 2 so its mantissa \(y\) belongs to \([1,2]\). Write \(u=(y-1)/(y+1)\). To enclose \(\log y\), sum the first 161 terms of
\[
2\sum_{j\ge0}\frac{u^{2j+1}}{2j+1}.
\]
All \(0\le u\le1/3\). The tail is at most \((3/4)9^{-161}<1/S\). Products and divisions in each term are bounded below and above on the grid of step \(1/S\). The same series at \(u=1/3\) encloses \(\log2\). The scaled \(\alpha\) is bounded by adding the two integer square roots of \(MS^2\) and \((M-1)S^2\), with an upper error of two grid units. For \(\beta\) only the second summand needs a square root and the error is at most one unit. Since \((\log x)'=1/x\le1\), these errors give valid upper errors for the logarithms. Finally \(\log c=\tfrac32\log2\). [Integer interval implementation](odd-pairs-small.py)

Let \(\gamma=\log\beta/\log\alpha\), \(\eta=\log c/\log\alpha\), and \(B=10^{40}\). For each \(n\) the program exhibits integers \(p,q\), with \(q>0\), such that
\[
\|q\eta\|-B|q\gamma-p|>1/1000.
\]
Here \(\|x\|\) denotes distance to the nearest integer. The bound on \(\|q\eta\|\) uses the interval midpoint minus its radius, by the distance function's Lipschitz inequality. The bound on \(|q\gamma-p|\) uses the more distant endpoint. The exact rational midpoint of the interval enclosing \(\gamma\) supplies continued-fraction candidates. No theorem about its convergents is required for the verified inequality. The special case \(n=1\) has \(\beta=\alpha^2\). It succeeds with \((p,q)=(2,1)\). [Integer separation check](odd-pairs-small.py)

For a hypothetical solution let \(\delta=s\gamma-t-\eta\). The first section gives \(0<\delta<\alpha^{-t}/\log\alpha\). Since \(sp-qt\) is integral,
\[
\|q\eta\|\le s|q\gamma-p|+q\delta.
\]
The certified separation and \(s<B\) now give \(\alpha^t<1000q/\log\alpha<1000q\). In the final integer calculation use \(\alpha>\sqrt{4M-3}\), which follows from \(\sqrt{M(M-1)}>M-1\). This yields a separate upper bound on \(t\) for each \(n\), with maximum 71. [Exact exponent bounds](odd-pairs-small.py)

### Gaps

The numerical checklist alone records the extrema of 6,000 inequalities. The accompanying program regenerates and verifies every inequality.

## How are all remaining exponents checked?

### Takeaway

Comparing the two integer recurrence sequences at every allowed index produced zero solutions with \(t>s>1\). Each side contributed 32,427 nontrivial terms across the 6,000 systems. [Exact recurrence comparison](odd-pairs-small.py)

### Cited findings

- The odd-power expression for the first sequence uses the symmetric sum of \(\alpha^t\) and its reciprocal. The second uses the antisymmetric sum of \(\beta^s\) and its reciprocal. [Luca–Walsh, equation (8)](https://hrcak.srce.hr/file/27924)

### Inferences

On odd positive subscripts the first sequence satisfies
\[
A_1=1,\qquad A_3=4M-3,\qquad
A_{j+2}=(4M-2)A_j-A_{j-2}.
\]
The second satisfies
\[
B_1=1,\qquad B_3=32M+3,\qquad
B_{j+2}=(32M+2)B_j-B_{j-2}.
\]
These follow directly by multiplying by \(\alpha^2+\alpha^{-2}\) or \(\beta^2+\beta^{-2}\). Both sequences are strictly increasing. The program includes the index-one control, compares the integer values at every remaining admissible odd subscript, and checks the requisite ordering \(1<s<t\). Independent binomial expansions test both recurrences at six sample values of \(M\) and every odd subscript through 13. Run \(\texttt{python odd-pairs-small.py}\) with the standard library to reproduce the certificate. [Executable certificate](odd-pairs-small.py)

### Gaps

The argument concerns pairs with two odd Pell indices. A mixed-parity pair gives a different equation. [Luca–Walsh](https://hrcak.srce.hr/file/27924)
