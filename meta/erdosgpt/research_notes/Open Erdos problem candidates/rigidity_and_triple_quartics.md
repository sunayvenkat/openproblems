# Rigidity of the marked parameter curves for Erdős 931

Fix the two target grids \(V,H\), with \(k=|V|\ge\ell=|H|\ge3\). Fix degrees \(D\le E\). There are only finitely many birational image curves \((f,g)\) of these degrees on a rational parameter line with the following properties.

* With one common pole, the symmetric difference between \(f^{-1}(V)\) and \(g^{-1}(H)\) has at most one geometric point.
* With two common poles, the two marked sets coincide, and each coordinate has equal orders at the two poles.

This is a geometric assertion over \(\mathbb C\). For the arithmetic problem these properties follow from the fixed-curve integral-point reduction. [Reduction and branch theorem](../../reports/Erdos%20931%20-%20branches%20at%20the%20grid.md)

**Proof.** For fixed degrees the maps and poles belong to a parameter space of finite type. Label the marked parameters and specify their target values and ramification indices. There are finitely many possible lists. If one list gave infinitely many distinct image curves, there would be a one-parameter algebraic family with nonconstant image in the projective space of implicit equations. After a finite base change the poles and all individual marked parameters can be followed separately. Normalize the pole to infinity in the polynomial case, and the poles to \(0,\infty\) in the Laurent case. Work at a general smooth base parameter \(s\).

In the polynomial case let
\[
 W=(\partial_s f)(\partial_t g)-(\partial_s g)(\partial_t f).
\]
At a common marked point \(t_i(s)\) of local degrees \(u_i,v_i\), the functions \(f-f(t_i)\) and \(g-g(t_i)\) have factors \((t-t_i)^{u_i}\) and \((t-t_i)^{v_i}\), times local units. Their target values are fixed. Differentiating the factors shows that the two terms in \(W\) agree in their order-\((u_i+v_i-2)\) leading contributions, so \(W\) vanishes there to order at least \(u_i+v_i-1\).

Let \(N\) be the number of common marks and let \(u_0,v_0\) be the total ramification indices at the unmatched points on the two sides, respectively, taking zero if absent. The lower bound for the number of zeros is \(kD+\ell E-u_0-v_0-N\). Since \(N\le kD-u_0\) and \(v_0\le E\), this is at least \((\ell-1)E\ge D+E\), greater than \(\deg W\le D+E-1\).

In the Laurent case use \(t\partial_t\) for the parameter derivative. The new \(W\) has total pole degree at most \(D+E\), since the pole orders are fixed throughout the family. All marks match, giving at least \(\ell E>D+E\) zeros by the same calculation. In both cases \(W=0\). Over characteristic zero this Jacobian identity implies that the map from the parameter surface \((s,t)\) to \((f,g)\) has image of dimension at most one. Every fibre already parametrizes a curve, so the image curve is fixed. This contradicts the choice of family.

The proof gives a finite algorithm over the algebraic numbers for fixed degrees. Enumerate the ramification lists and enforce the polynomial identities specifying the zeros of all \(f-v,g-h\). Require different marked parameters to be distinct and exclude common compositional factors by retaining only maps whose image has both prescribed projection degrees. Fix three distinct labelled points on the source to remove its automorphisms. The resulting reduced parameter spaces are zero-dimensional. This does not give a bound on the degrees themselves.

## A finite check for two triples and one quartic projection

For two triples no ordered infinite family has a one-pole parametrization with earlier degree \(D=4\). Center both grids at \(\{-1,0,1\}\). Riemann–Hurwitz gives \(2E\le12\) even with a single unmatched point. Equal degree four is excluded by the equal-degree theorem, so \(E=5\) or \(6\). [Equal-degree proof](additive.md)

The birational implicit polynomial \(F(X,Y)\) is monic in \(X\) of degree \(E\), with constant coefficient \(a\ne0\) on \(Y^4\). Its monomials satisfy \(4i+Ej\le4E\) for \(X^iY^j\), as follows from the pole parametrization or the resultant. For \(E=5\) its highest weighted part is \(X^5+aY^4\) and positivity gives \(a<0\). For \(E=6\) its highest part is \((X^3-hY^2)^2\) for \(h>0\). Indeed the inverse branches over a large earlier coordinate have the same positive value of \(X^3/Y^2\) to leading order, since \(f^3/g^2\) has a single limit at the common pole.

The three column specializations \(F(X,j)\) are monic split polynomials of degree \(E\). Their root sums are constant in \(j\) and their second power sums are affine, by the traces of \(f,f^2\) over \(\mathbb C(g)\). The row specializations are \(a\) times monic quartics with root sums affine in the row index, by the reverse trace. All roots are drawn from the opposite three marks except at most one root value in a single row or a single column. For a possible exceptional value, specify its multiplicity and the other roots. The first-moment condition then determines it, including when the exceptional row is an endpoint.

For every row and column multiset satisfying these conditions, evaluate the specializations on all nine cells. Their indicated values must agree after the common factor \(a\) is applied to the row data. This either rejects the data, determines \(a\), or leaves it free. The polynomial \(F\) is uniquely determined by the six specializations for fixed \(a\). In fact two possible reconstructions differ by a multiple of \((X^3-X)(Y^3-Y)\), whose leading weight exceeds \(4E\) for \(E=5,6\). Explicitly interpolate the three columns quadratically in \(Y\), then add the quadratic interpolation in \(X\) of the missing row data. In the \(E=6\) case the coefficient of \(X^3Y^2\) additionally determines \(a\) by the preceding square identity.

For \(E=5\) this gives 46 fixed equations and 102 pencils. For \(E=6\) it gives 15 fixed equations. Every irreducible fixed candidate is excluded because the odd part of its \(Y\)-discriminant has degree greater than three in \(X\). A degree-four polynomial cover can have at most three finite branch values of odd discriminant order. Its monic minimal-polynomial discriminant differs from the function-field discriminant by a square.

Separated pencils are excluded by the fixed separated-equation theorem. For every other pencil compute the product \(G(X,a)\) of distinct factors of the \(Y\)-discriminant having odd multiplicity and positive \(X\)-degree. Its generic degree exceeds three. To find exceptional \(a\), take the rational negative roots of the leading \(X\)-coefficient of \(G\) times its \(X\)-discriminant, and recompute the odd part of the original discriminant at each such value. None has degree at most three. The verifier performs all these steps using rational arithmetic. [Exact polynomial interpolation and discriminant verifier](verify_triple_quartic.py) · [Separated-equation theorem](../../reports/Erdos%20931%20-%20fixed%20multiplicities.md)
