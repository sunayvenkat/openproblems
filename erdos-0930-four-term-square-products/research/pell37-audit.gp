\\ Pass audit37 the path to the decompressed JSON-lines certificate.
cheb37 = polchebyshev(37, 1, 'x);

seed37(q) = {
  my(period = 2520*q, target = [1, period/2-1, period/2+1, period-1]);
  my(a = select(j -> q == 1 || j%1260 == 1 || j%1260 == 1259, vector(period/2, i, 2*i-1)));
  forprime(p = 3, 7601,
    my(A = Mod(1,p)*[3,8;1,3]);
    if (A^period != matid(2), next);
    a = select(j -> kronecker(lift(5+4*subst(cheb37,'x,(A^j)[2,1])),p) >= 0, a);
    if (a == target, return(period/2));
  );
  error("initial classes at ", q, ": ", a);
};

audit37(path) = {
  my(seed = 1, M, count = 0, rows = readvec(path));
  foreach([1,3,5,11,13,17,19,23,29,31,37], q, seed = lcm(seed, seed37(q)));
  M = seed;
  foreach(rows, row,
    my(q = row[1], previous = row[2], witnesses = row[3]);
    if (!isprime(q) || q^valuation(M,q) != previous, error("incorrect lift order"));
    my(pos = vector(q-1,i,1), neg = vector(q-1,i,1));
    foreach(witnesses, pair,
      my(k = pair[1], s = pair[2], p = 1+k*previous*q);
      if (seed%k || !isprime(p) || (s^2-8)%p, error("invalid auxiliary prime or root"));
      my(w = Mod(3+s,p), wbar = 1/w, step = w^(M%(p-1)), invstep = 1/step, denom = 1/Mod(2*s,p));
      if (step^q != 1, error("invalid period"));
      for(i = 1, q-1,
        w *= step; wbar *= invstep;
        if (!pos[i] && !neg[i], next);
        my(t = (w-wbar)*denom, y = 4*subst(cheb37,'x,t));
        if (pos[i] && (5+y)^((p-1)/2) == -1, pos[i] = 0);
        if (neg[i] && (5-y)^((p-1)/2) == -1, neg[i] = 0);
      );
      count++;
    );
    if (vecsum(pos)+vecsum(neg), error("an index survived at ", q));
    M *= q;
  );
  if (M <= 2^15500, error("modulus below the required height"));
  print("Independent audit: ", #rows, " lifts, ", count, " certified prime witnesses, ", logint(M,2)+1, " bits.");
};
