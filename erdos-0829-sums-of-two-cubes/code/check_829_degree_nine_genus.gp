\\ Run with PARI/GP 2.17 or later.
default(parisizemax, 250000000);

verify_ray_norm_19() = {
  my(K = bnfinit(x^3-19, 1), primes2 = idealprimedec(K, 2));
  my(L2 = select(v -> v.f == 1, primes2)[1]);
  my(F = polredbest(polcompositum(x^3-19, x^3-3*x+1)[1]));
  my(V = bnfinit(F, 1), R = bnrinit(V, 9, 1), U, residue);
  if(!bnfcertify(K) || K.cyc != [3], error("pure cubic class group"));
  if(idealnorm(K, L2) != 2 || idealpow(K, L2, 3) != idealhnf(K, 3-x),
    error("cube of the degree-one prime above two"));
  if(lift(Mod(2,19)^6) != 7, error("ordinary genus character"));
  if(!bnfcertify(V) || V.cyc != [3] || V.disc != -75006330133563,
    error("degree-nine field"));
  if(R.cyc != [27,9,9,3,3,3], error("finite ray group modulo nine"));
  for(i = 1, #R.cyc,
    \\ The norm to Q is the norm to K followed by the norm from K.
    U = idealnorm(V, R.gen[i]);
    residue = Mod(U/19^valuation(U,19), 19);
    if(residue^(6*(R.cyc[i]/3)) != 1, error("nontrivial ray-torsion row"))
  );
  if(33^3+92^3 != 19*35^3 || gcd(33,92) != 1 || (33+92)%19 == 0,
    error("occupied nonneutral word"));
  print("d=19: certified ordinary groups ", [K.cyc,V.cyc],
    ", ray group ", R.cyc, ", all ray-torsion genus values trivial");
};

core_word(a, b, ps, roots) = {
  my(z, w = vector(#ps));
  for(i = 1, #ps,
    z = -Mod(a, ps[i])/b;
    if(z == 1, w[i] = 0,
      z == roots[i], w[i] = 1,
      z == Mod(roots[i], ps[i])^2, w[i] = 2,
      error("invalid core label at ", ps[i]))
  );
  w;
};

verify_points_21691() = {
  my(d = 21691, ps = [109,199], roots = [63,106], E = ellinit([0,-432*d^2]));
  my(triples = [[1088,-107,39],[89,-81,2]], pts = vector(2), w = vector(2));
  my(coeffs = [[3,3],[1,0],[-1,-3],[1,-4],[-1,5],[3,-1],[-1,1],[0,-2],[1,4]]);
  my(seen = Set([]), denoms = Set([]), a, b, q, T, u, v, word);
  if(factor(d)[,1] != Col(ps), error("core factorization"));
  for(i = 1, 2,
    if(Mod(ps[3-i],ps[i])^((ps[i]-1)/3) != 1 ||
       Mod(roots[i],ps[i])^3 != 1 || roots[i] == 1, error("cubic data"));
    [a,b,q] = triples[i];
    if(gcd(a,b) != 1 || a^3+b^3 != d*q^3, error("signed generator"));
    pts[i] = [12*d*q/(a+b),36*d*(a-b)/(a+b)];
    w[i] = core_word(a,b,ps,roots)
  );
  if(w != [[0,2],[1,2]], error("basis words"));
  foreach(coeffs, c,
    \\ Each resulting point is a double, hence has trivial binary class.
    T = ellmul(E, elladd(E,ellmul(E,pts[1],c[1]),ellmul(E,pts[2],c[2])), 2);
    u = (36*d+T[2])/(6*T[1]); v = (36*d-T[2])/(6*T[1]);
    q = lcm(denominator(u),denominator(v)); a = u*q; b = v*q;
    if(a <= 0 || b <= a || gcd(a,b) != 1 || a^3+b^3 != d*q^3,
      error("positive primitive point at ", c));
    word = core_word(a,b,ps,roots);
    if(word != lift(Mod(2*(c[1]*w[1]+c[2]*w[2]),3)), error("additivity at ", c));
    seen = setunion(seen, [word]); denoms = setunion(denoms, [q])
  );
  if(#seen != 9 || #denoms != 9, error("words or reduced denominators"));
  print("d=21691: basis ", w, ", nine distinct words on positive primitive doubles");
};

passes_sixth_powers(s, V, ps, roots) = {
  my(a = polcoef(lift(V),0), b = polcoef(lift(V),1), p, units);
  for(i = 1, #ps,
    p = ps[i];
    units = select(z -> z != 0, [Mod(s,p), Mod(a+b*roots[i],p), Mod(a-b*(1+roots[i]),p)]);
    if(#units != 2 || (-units[1]/units[2])^((p-1)/6) != 1, return(0))
  );
  1;
};

verify_fixed_fiber() = {
  my(n = 5350828349503, ps = [7,13,31,37,103,127,3919], roots = [4,9,25,10,46,19,1169]);
  my(om = Mod(y,y^2+y+1), eis = [[3,1],[4,1],[6,1],[7,3],[11,2],[13,6],[67,10]]);
  my(gs = vector(#ps,i,eis[i][1]+eis[i][2]*om), gc = vector(#ps,i,eis[i][1]+eis[i][2]*om^2));
  my(eunits = [1,-1,om,-om,om^2,-om^2], pts = [[12199,15234],[10590,16087]]);
  my(E = ellinit([0,-432*n^2]), ep = vector(2), v = vector(2), vc = vector(2), words = vector(2));
  my(s = 27559, ds = (4*n/s-s^2)/3, Xstar = 12*n/s, V = -2659+12413*om, Vc = -2659+12413*om^2);
  my(interval = Set([]), kept = Set([]), expected = Set([]), a, b, R, T, w, sumdigit, z);
  if(factor(n) != matrix(#ps,2,i,j,if(j==1,ps[i],1)), error("square-free core"));
  for(i = 1, #ps,
    if(gs[i]*gc[i] != ps[i] || (eis[i][1]+eis[i][2]*roots[i])%ps[i], error("prime generator"))
  );
  for(i = 1, 2,
    [a,b] = pts[i];
    if(a^3+b^3 != n || gcd(a,b) != 1 || min(a,b) <= 0, error("primitive witnesses"));
    ep[i] = [12*n/(a+b),36*n*(a-b)/(a+b)];
    words[i] = core_word(a,b,ps,roots);
    expected = setunion(expected, Set([[a+b,words[i]],[a+b,lift(Mod(-words[i],3))]]));
    v[i] = om*(a+b*om); vc[i] = om^2*(a+b*om^2)
  );
  w = lift(Mod(words[1]-words[2],3));
  if(w != [0,2,0,1,2,0,1], error("chord word"));
  expected = setunion(expected, Set([[s,w],[s,lift(Mod(-w,3))]]));
  forvec(word = vector(#ps,i,[0,2]),
    sumdigit = prod(i=1,#ps,if(word[i]==0,ps[i],1));
    if(n < sumdigit^3 && sumdigit^3 < 4*n,
      interval = setunion(interval, [sumdigit]);
      z = prod(i=1,#ps,if(word[i]==1,gs[i],word[i]==2,gc[i],1));
      foreach(eunits,unit,
        if(passes_sixth_powers(sumdigit,unit*z,ps,roots),
          kept = setunion(kept, [[sumdigit,word]]); break)
      )
    )
  );
  if(interval != [22351,26677,27433,27559] || kept != expected, error("joint word enumeration"));
  if(s*V*Vc != n || !passes_sixth_powers(s,V,ps,roots), error("sixth powers for the chord word"));
  if(V*vc[1]*v[2]*gs[2]^3 != -129184284438001 || Vc*v[1]*vc[2]*gc[2]^3 != -129184284438001,
    error("tangent classes differ by the specified cube"));
  if(ds != 5712529 || sqrtint(ds) != 2390 || issquare(ds), error("global discriminant"));
  if(ds%8 != 1 || kronecker(ds,3) != 1 || !vecprod(vector(#ps,i,kronecker(ds,ps[i])==1)),
    error("discriminant in a specified completion"));
  R = elladd(E,ep[1],ellmul(E,ep[2],5));
  T = elladd(E,ep[1],ellmul(E,ep[2],-13));
  if(valuation(T[1]-Xstar,2) != 7 || valuation(R[1]-Xstar,3) != 5 ||
      valuation(72*n/s,2) != 3 || valuation(72*n/s,3) != 2, error("formal-group depths"));
  print("N=",n,": four interval sums, six oriented words after sixth powers, two primitive pairs; common 18-Kummer class at every place above 6N verified");
};

verify_ray_norm_19();
verify_points_21691();
verify_fixed_fiber();
