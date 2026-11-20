\\ The published degree-specific bounds are recorded in the class-number notes.
\\ Each output row is a prime followed by the integer power-basis coefficients.
primewitnesses(n, cap) = {
  my(poly = x^n-2, field = bnfinit(poly, 1));
  forprime(q = 2, cap,
    if(q % n == 1, next);
    my(pr = idealprimedec(field, q, 1)[1]);
    my(gen = lift(nfbasistoalg(field, bnfisprincipal(field, pr)[2])));
    my(c = vector(n, i, polcoef(gen, i-1)));
    if(denominator(c) != 1 || abs(polresultant(poly, gen)) != q,
      error("invalid proposed principal generator at ", q));
    print(concat([q], c));
  );
};

\\ Additional principal ideals at the split and higher-degree factors.
extrawitnesses(n, cap) = {
  my(poly = x^n-2, field = bnfinit(poly, 1));
  forprime(q = 2, cap,
    if(q == 2 || q == n, next);
    if(q*q > cap && (q % n != 1 || Mod(2,q)^((q-1)/n) != 1), next);
    foreach(idealprimedec(field,q), pr,
      my(f = pr.f);
      if((f == 1 && q % n != 1) || q^f > cap, next);
      my(fac = liftall(minpoly(nfmodpr(field,x,pr))));
      my(gen = lift(nfbasistoalg(field,bnfisprincipal(field,pr)[2])));
      my(c = vector(n,i,polcoef(gen,i-1)));
      if(denominator(c) != 1 || abs(polresultant(poly,gen)) != q^f ||
         Mod(gen,Mod(1,q)*fac) != 0, error("invalid extra witness at ", q));
      print([q, vector(f+1,i,polcoef(fac,i-1)), c]);
    );
  );
};
