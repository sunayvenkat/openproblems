SetSeed(20261118);
R<x> := PolynomialRing(Rationals());
for p in [7, 11, 13] do
    K<h> := NumberField(x^p - 2);
    C := ClassGroup(K);
    assert #C eq 1;
    print p, "class number", #C;
end for;

