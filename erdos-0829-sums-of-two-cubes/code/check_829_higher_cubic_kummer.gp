\\ PARI/GP 2.17.4
default(parisizemax, 250000000);

line_quotient(curve, a, b, p) = {
  my(slope, sum_point);
  if(a == ellneg(curve,b), return(p[1]-a[1]));
  slope = if(a == b, 3*a[1]^2/(2*a[2]), (b[2]-a[2])/(b[1]-a[1]));
  sum_point = elladd(curve,a,b);
  (p[2]-a[2]-slope*(p[1]-a[1])) / (p[1]-sum_point[1]);
};

verify() = {
  my(d = 39331, aa = 3, bb = 34);
  my(pure = bnfinit(x^3-d,1), compositum, field, theta, xi, zz, curve);
  my(xx, yy, flex9, flex3, point, tangent, triple, ninth, factors, places);
  my(expected = [[3,36],[3,36],[3,36],[19,9],
                 [37,-9],[37,-9],[37,-9],[37,-9],[37,-9],[37,-9],
                 [81361387,9]]);
  if(aa^3+bb^3 != d || factor(d)[,1] != [37,1063]~, error("cube pair"));
  if(pure.cyc != [18,9,3] || !bnfcertify(pure), error("pure cubic class group"));

  compositum = polcompositum(x^3-d,polcyclo(9),1)[1];
  field = nfinit(compositum[1]);
  theta = compositum[2];
  xi = compositum[3];
  zz = xi^3;
  curve = ellinit([0,0,0,0,-27/4]);
  xx = 3*zz*(xi+1/xi-1);
  yy = (9/2)*(1-zz)^3*xx^3/(xx^3+54);
  flex9 = [xx,yy];
  flex3 = ellmul(curve,flex9,3);
  point = [3*theta/(aa+bb),(9/2)*(aa-bb)/(aa+bb)];
  if(!ellisoncurve(curve,flex9) || !ellisoncurve(curve,point), error("curve membership"));
  if(flex3 != [0,-(3/2)*(1+2*zz)] || ellmul(curve,flex9,9) != [0], error("torsion"));

  tangent = point[2]-flex3[2];
  triple = line_quotient(curve,flex9,flex9,point)
         * line_quotient(curve,ellmul(curve,flex9,2),flex9,point);
  ninth = tangent*triple^3;
  if(!tangent || ninth/tangent != triple^3, error("compatible evaluation"));
  factors = idealfactor(field,ninth);
  places = vecsort(vector(matsize(factors)[1],j,[factors[j,1][1],factors[j,2]]));
  if(places != expected, error("unexpected valuation"));
  print([d,pure.cyc,poldegree(compositum[1]),"torsion and Miller evaluations verified"]);
  print(places);
};

verify();

class_order_mod_powers(invariants, prime_classes, target, modulus) = {
  my(diagonal = matdiagonal(vector(#invariants,i,gcd(modulus,invariants[i]))));
  my(base = matconcat([diagonal,prime_classes]));
  abs(matdet(mathnf(base))/matdet(mathnf(matconcat([base,target]))));
};

verify_original_field() = {
  my(d = 759403, pure = bnfinit(x^3-d,1), theta = Mod(x,x^3-d));
  my(factors = idealfactor(pure,(theta-18)/(theta-91)), id = idealhnf(pure,1));
  my(prime, valuation_at_prime, three_primes, columns, target, presentation);
  if(18^3+91^3 != d || factor(d)[,1] != [109,6967]~, error("second cube pair"));
  if(pure.cyc != [9,3] || !bnfcertify(pure), error("second class group"));
  for(i = 1,matsize(factors)[1],
    prime = factors[i,1];
    valuation_at_prime = factors[i,2];
    if(prime[1] != 3,
      if(valuation_at_prime%3, error("virtual unit outside three"));
      id = idealmul(pure,id,idealpow(pure,prime,valuation_at_prime/3))
    )
  );
  three_primes = idealprimedec(pure,3);
  columns = Mat(concat(vector(#three_primes,j,bnfisprincipal(pure,three_primes[j],0)),
    vector(2,j,bnfisprincipal(pure,idealprimedec(pure,[109,6967][j])[1],0))));
  target = bnfisprincipal(pure,id,0);
  presentation = matconcat([matdiagonal(pure.cyc),columns]);
  if(matsnf(presentation) != [9,1], error("ramified-prime quotient"));
  if(class_order_mod_powers(pure.cyc,columns,target,3) != 1, error("three-divisibility"));
  if(class_order_mod_powers(pure.cyc,columns,target,9) != 3, error("ninth-power obstruction"));
  print([d,pure.cyc,"ramified-prime quotient is C9","occupied class in 3C9 of order 3"]);
};

verify_original_field();
