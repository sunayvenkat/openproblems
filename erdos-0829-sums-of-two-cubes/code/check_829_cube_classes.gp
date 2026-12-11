\\ PARI/GP 2.17.4. All calculations on the example use exact integers.
\\ Cantor composition for the smooth genus-four curve y^2=f in odd characteristic.
add_divisors(first, second, f) = {
  my(u=first[1], v=first[2], w=second[1], z=second[2]);
  my(a=gcdext(u,w), b=gcdext(a[3],v+z), common=b[3]);
  my(denom=(u*w)\(common^2), ordinate);
  denom /= pollead(denom);
  ordinate = (((b[1]*a[1]*u*z+b[1]*a[2]*w*v+b[2]*(v*z+f))\common)%denom);
  while(poldegree(denom)>4,
    denom=(f-ordinate^2)\denom;
    denom /= pollead(denom);
    ordinate=(-ordinate)%denom;
  );
  if((f-ordinate^2)%denom, error("invalid reduced divisor"));
  return([denom,ordinate]);
};

multiply_divisor(mult, divisor, f) = {
  my(result=[1,0], base=divisor);
  while(mult,
    if(mult%2,result=add_divisors(result,base,f));
    mult=mult\2;
    if(mult,base=add_divisors(base,base,f));
  );
  return(result);
};

check_torsion() = {
  my(f=Mod(1,181)*(x^9-1), a=Mod(36,181), b=Mod(11,181), w=Mod(48,181));
  my(diff, multiple);
  for(i=1,2, my(p=[17,53][i]);
    if(hyperellcharpoly(Mod(1,p)*(x^9-1))!=(x^2+p)^4, error("Frobenius"));
  );
  if(gcd(17^9+1,53^9+1)!=162 || (53^9+1)%17!=3 || (17^9+1)%53!=39,
     error("torsion exponent"));
  if(3*a^9!=4 || 3*b^2!=1 || b^2!=a^9-1 || w==1 || w^3!=1,
     error("bad point over F_181"));
  diff=add_divisors([x-a,b],[x-w*a,-b],f);
  if(multiply_divisor(162,diff,f)!=
     add_divisors(multiply_divisor(81,diff,f),multiply_divisor(81,diff,f),f),
     error("division check"));
  multiple=multiply_divisor(486,diff,f);
  if(poldegree(multiple[1])==0, error("small pair not certified"));
  if(multiply_divisor(subst(hyperellcharpoly(f),x,1),diff,f)[1]!=1,
     error("group-order check"));
  print("486(P-sigma P) at p=181 has Mumford u = ",lift(multiple[1]));
};

check_cube_classes() = {
  my(n = 39298590948183288478041167308363765516455966778899582778609345656144325923975);
  my(pairs = [[11934445089063696379132828,33501004274744453266213847],
              [21771485561196370298168599,30715736185239197204053976]]);
  my(upper = [109,181], lower = [127,163], sums, fac = factor(n));
  my(q = 1, d, cand, full_count = 0, witnessed, candidate_count, in_range);
  if(factorback(fac) != n || !prod(i=1,matsize(fac)[1],isprime(fac[i,1])),
     error("factorization failed"));
  for(i=1,matsize(fac)[1], q *= fac[i,1]^(fac[i,2]\3));
  d = n/q^3;
  sums = vector(2,i,pairs[i][1]+pairs[i][2]);
  for(i=1,2,
    my(a=pairs[i][1], b=pairs[i][2], s=sums[i], t=b-a);
    if(a<=0 || gcd(a,b)!=1 || a^3+b^3!=n || 4*n!=s^3+3*s*t^2,
       error("invalid primitive pair"));
  );
  if(sums[2]*prod(i=1,2,upper[i])^3 != sums[1]*prod(i=1,2,lower[i])^3,
     error("incorrect cube ratio"));
  for(i=1,2, for(j=1,2,
    my(p=if(i==1,upper[j],lower[j]));
    if(p%9!=1 || valuation(n,p)!=3 || Mod(d,p)^((p-1)/3)!=1 ||
       sums[i]%p!=0 || sums[3-i]%p==0, error("incorrect prime assignment"));
  ));
  \\ Every positive pair is a common multiple of a unique primitive one.
  fordiv(q,g,
    my(m=n/g^3, number=0, in_interval=0, solutions=List());
    cand=[1];
    for(i=1,matsize(fac)[1],
      my(p=fac[i,1], e=valuation(m,p));
      if(e==0,next);
      if(p==3,
        if(e==1, cand=[]; break);
        cand *= p^(e-1),
        if(p%3==2, cand *= p^e, cand=concat(cand,cand*p^e))
      );
    );
    for(i=1,#cand,
      my(s=cand[i], discr, t, a, b);
      if(s^3<=m || s^3>4*m, next);
      in_interval++;
      discr=4*(m/s)-s^2;
      if(discr%3 || !issquare(discr/3,&t) || (s-t)%2, next);
      a=(s-t)/2; b=(s+t)/2;
      if(a>0 && gcd(a,b)==1, number++; listput(solutions,[a,b]));
    );
    full_count += number;
    if(g==1,
      witnessed=Set(Vec(solutions)); candidate_count=#cand; in_range=in_interval;
    );
  );
  if(witnessed!=Set(pairs) || candidate_count!=4096 || in_range!=6 || full_count!=2,
     error("exhaustive primitive count failed"));
  print("N has ",#digits(n)," digits, d = ",d,", q = ",q);
  print("4096 primitive candidate divisors, six in the interval, two primitive pairs");
  print("All ",numdiv(q)," gcds give ",full_count," unordered positive pairs in total");
  print("Four switched primes, exact exponent three, each with d a local cube");
};
check_torsion();
check_cube_classes();
