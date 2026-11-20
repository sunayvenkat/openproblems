SetSeed(666045542);
if assigned Fast then
    SetClassGroupBounds("GRH");
end if;
Q<W> := PolynomialRing(Rationals());
p := 13;
K<h> := NumberField(W^p-2);
C := ClassGroup(K);
assert #C eq 1;
print "Verified ordinary class number", #C;
f0 := Q!1; f1 := W/4;
for i in [2..p] do
    f0,f1 := f1,2*(W/4)*f1-f0;
end for;
f := 2^(p-1)*(4*f1+5);
assert IsMonic(f) and Evaluate(f,-2*(h+1/h)) eq 0;
S := TwoSelmerGroup(Jacobian(HyperellipticCurve(f)) : Fields:={K});
print "Exponent", p, "two-Selmer group order", #S;
