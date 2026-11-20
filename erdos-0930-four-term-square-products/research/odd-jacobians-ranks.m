Q<W> := PolynomialRing(Rationals());
h0 := Q!1;
h1 := W/4;
for p in [2..19] do
    h0, h1 := h1, 2*(W/4)*h1 - h0;
    if p in [7,11,13,17,19] then
        f := 2^(p-1)*(4*h1+5);
        assert IsMonic(f) and IsIrreducible(f);
        J := Jacobian(HyperellipticCurve(f));
        S := TwoSelmerGroup(J);
        print "Exponent", p, "two-Selmer group order", #S;
    end if;
end for;
