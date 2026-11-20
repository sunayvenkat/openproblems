\\ The first file contains the seed tests [q,[primes]], the second the decompressed certificate.
balancing37audit(seedfile, liftsfile) = {
  my(pol = polchebyshev(37,1,'x), base = 46620, seed = 1, M, rows = readvec(liftsfile), witnesses = 0);
  foreach(readvec(seedfile), row,
    my(q = row[1], L = 2*base*q, goal = Set([0,1,L/2-1,L/2,L/2+1,L-1]));
    my(a = if(q == 1, vector(L,i,i-1), Set(concat(vector(2*q,i,vector(3,e,(base*(i-1)+e-2)%L))))));
    foreach(row[2], p,
      my(A = Mod(1,p)*[3,8;1,3]);
      if (!isprime(p) || A^L!=matid(2), error("invalid seed field"));
      my(ok = vector(p));
      for(t=0,p-1, ok[lift(subst(pol,'x,Mod(t,p)))+1] = 1);
      a = select(j -> ok[lift((A^j)[2,1])+1], a);
    );
    if (a != goal, error("seed classes at ",q));
    seed = lcm(seed,L/2);
  );
  M = seed;
  foreach(rows, row,
    my(q = row[1], previous = row[2], ks = row[3], flags = matrix(2,q-1,i,j,1));
    if (!isprime(q) || q^valuation(M,q) != previous, error("incorrect lift order"));
    foreach(ks, k,
      my(p = 1+k*q*previous, s, beta, step, bar, denom);
      if (seed%k || !isprime(p) || p%37!=1, error("invalid lift prime"));
      s = sqrt(Mod(8,p)); beta = 3+s;
      step = beta^(M%(p-1)); bar = 1/step; denom = 1/(2*s);
      if (step^q != 1, error("invalid period"));
      for(e=0,1,
        my(w = beta^e, wi = 1/w);
        for(i=1,q-1,
          w *= step; wi *= bar;
          if (!flags[1+e,i], next);
          my(v = (w-wi)*denom);
          if (kronecker(lift(v^2-1),p) != 1, next);
          my(A = Mod(1,p)*[2*v,-1;1,0]);
          if (A^((p-1)/37) != matid(2), flags[1+e,i] = 0);
        );
      );
      witnesses++;
    );
    if (flags != 0*flags, error("residue survived at ",q));
    M *= q;
  );
  if (M <= 2^8000, error("insufficient modulus"));
  print("Independent audit: ",#rows," lifts, ",witnesses," prime witnesses, ",logint(M,2)+1," bits.");
};
