\\ PARI/GP 2.17.4. The large field uses an exact principal-ideal witness.
default(parisizemax, 250000000);

cubic_character(value, prime) = {
  my(power = (prime-1)/3, root = znprimroot(prime)^power);
  my(residue = Mod(value, prime)^power);
  if(residue == 1, return(0));
  if(residue == root, 1, 2);
};

cube_pairs(n) = {
  my(pairs = List(), b);
  for(a = 0, sqrtnint(n,3),
    if(ispower(n-a^3,3,&b) && a <= b, listput(pairs,[a,b]))
  );
  Vec(pairs);
};

dimensions(n) = {
  my(primes = factor(n)[,1], w = #primes-1);
  my(m = matrix(w,w,i,j, if(i == j,
    -cubic_character(n/primes[i+1], primes[i+1]),
    cubic_character(primes[i+1], primes[j+1]))));
  my(good = select(j -> primes[j+1]%9 == 1, vector(w,i,i)));
  my(ram = matrix(w+1,#good,i,j, if(i > w,
    cubic_character(3,primes[good[j]+1]), m[i,good[j]])));
  [w-matrank(Mod(m,3)), matrank(Mod(ram,3))];
};

add_valuations(field, values, element_or_ideal, weight) = {
  my(factors = idealfactor(field,element_or_ideal), key, previous);
  for(i = 1, matsize(factors)[1],
    key = idealhnf(field,factors[i,1]);
    if(!mapisdefined(values,key,&previous), previous = 0);
    mapput(values,key,previous+weight*factors[i,2])
  );
  values;
};

verify_zero() = {
  my(n = 564266, field = bnfinit(x^3-n,1));
  if(factor(n)[,1] != [2,307,919]~ || field.cyc != [6,3,3,3], error("small field"));
  if(!bnfcertify(field), error("small class group certification"));
  if(dimensions(n) != [2,0] || #cube_pairs(n), error("zero-image example"));
  print([n,field.cyc,dimensions(n),cube_pairs(n)]);
};

verify_occupied() = {
  my(n = 6212751734, field = bnfinit(x^3-n,1), primes = [1459,2953]);
  my(id = [85,46,9; 0,1,0; 0,0,1], cube = idealpow(field,id,3));
  my(factored = bnfisprincipal(field,cube,5)[2], values = Map());
  my(sig_three = vector(2,j,cubic_character(3,primes[j])));
  my(sig_id = vector(2,j,cubic_character(85,primes[j])));
  if(field.zk != [1,x,x^2] || idealnorm(field,id) != 85, error("ideal basis or norm"));
  if(factor(n)[,1] != [2,7,103,1459,2953]~, error("large factorization"));
  if(dimensions(n) != [3,1] || sig_three != [1,1] || sig_id != [0,1], error("genus ranks"));
  for(i = 1, matsize(factored)[1],
    values = add_valuations(field,values,factored[i,1],factored[i,2])
  );
  values = add_valuations(field,values,cube,-1);
  if(vecsum(abs(Mat(values)[,2])) != 0, error("cube of ideal is not the generated ideal"));
  if(cube_pairs(n) != [[1447,1471]], error("large representation"));
  print([n,dimensions(n),sig_three,sig_id,"principal cube verified",cube_pairs(n)]);
};

verify_multiplier() = {
  my(d = 19, q = 811004293658, n = d*q^3, field = bnfinit(x^3-d,1));
  my(primes = factor(q)[,1], shallow = List(), deep = List(), pairs = List());
  my(core = Mat([cubic_character(3,19),0]), extra, t, a, b);
  if(field.cyc != [3] || !bnfcertify(field), error("class group at 19"));
  if(q != 2*13*23^2*907*65011 || numdiv(n) != 3584, error("multiplier factorization"));
  foreach(primes,p,if(p%3 == 1 && cubic_character(d,p) == 0,
    if(p%9 == 1, listput(deep,p), listput(shallow,p))
  ));
  if(Vec(shallow) != [907] || #deep, error("multiplier primes"));
  extra = Mat([cubic_character(3,907),cubic_character(19,907)]);
  if(matrank(Mod(core,3)) != 1 || matrank(Mod(extra,3)) != 1
      || matrank(Mod(matconcat([core;extra]),3)) != 1, error("joint matrix rank"));
  fordiv(n,s,
    if(s^3 > n && s^3 <= 4*n && (4*n/s-s^2)%3 == 0,
      if(issquare((4*n/s-s^2)/3,&t) && (s-t)%2 == 0,
        a = (s-t)/2; b = (s+t)/2;
        if(gcd(a,b) == 1, listput(pairs,[a,b]))
      )
    )
  );
  if(Vec(pairs) != [[444043315083,2157835469981]], error("primitive pairs at multiplier"));
  print([d,q,Vec(shallow),"joint rank 1",Vec(pairs)]);
};

verify_full_torsion_primes() = {
  my(E = ellinit([0,-34992]), P = [36,-108], R = ellmul(E,P,18));
  my(u = (324+R[2])/(6*R[1]), v = (324-R[2])/(6*R[1]));
  my(q = lcm(denominator(u),denominator(v)), a = u*q, b = v*q);
  my(neutral = [73,271,307,919,2179], active = [757,2269,2971,26407]);
  my(M = ellminimalmodel(E), ranks = ellrank(M), group);
  if(M[1..5] != [0,0,1,0,-1] || ranks[1..2] != [1,1] || elltors(M)[1] != 1,
    error("rank and torsion of F_9"));
  if(min(a,b)<=0 || gcd(a,b)!=1 || a^3+b^3!=9*q^3 || #Str(q)!=107,
    error("positive primitive coordinates at 18P"));
  foreach(concat(neutral,active),p,
    if(!isprime(p) || q%p || p%9!=1 || cubic_character(9,p)!=0,
      error("full-torsion multiplier prime"));
    group = ellgroup(ellinit([0,-34992],p));
    if(#group!=2 || group[2]%9, error("incomplete nine-torsion"));
  );
  foreach(neutral,p,if((a+b)%p, error("wrong neutral digit")));
  foreach(active,p,if((a^2-a*b+b^2)%p || (a+b)%p==0, error("wrong active digit")));
  print([9,"18P",#Str(q),neutral,active]);
};

verify_zero();
verify_occupied();
verify_multiplier();
verify_full_torsion_primes();
