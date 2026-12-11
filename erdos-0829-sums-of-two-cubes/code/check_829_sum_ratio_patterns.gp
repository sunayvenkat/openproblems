\\ Run with PARI/GP 2.17: gp -fq check_829_sum_ratio_patterns.gp
must(ok, message) = if(!ok, error(message));

sum_curve(u) = {
  my(A=3*prod(i=1,3,u[i]), f=prod(i=1,3,x-A*u[i]^3));
  ellinit([0,polcoef(f,2),0,polcoef(f,1),polcoef(f,0)]);
};

recover_pairs(u, R) = {
  my(A=3*prod(i=1,3,u[i]), T=R[1]/A, v=vector(3), m, scale, a, b);
  for(i=1,3,
    must(issquare((T-u[i]^3)/(3*u[i]), &v[i]), "rational square on the cover");
    must(0<v[i] && v[i]<u[i], "positive unequal summands"));
  a=(u+v)/2; b=(u-v)/2;
  m=1/gcd(a[1],b[1]);
  must(denominator(m)==1, "integer common scale");
  for(i=1,3,
    scale=1/gcd(a[i],b[i]);
    must(scale==m, "simultaneous primitivity"));
  a=m*a; b=m*b;
  my(N=a[1]^3+b[1]^3, w=sqrtint(denominator(R[1])));
  for(i=1,3,
    must(gcd(a[i],b[i])==1 && a[i]^3+b[i]^3==N, "primitive integer pair");
    must(a[i]+b[i]==m*u[i], "sum ratios"));
  must(w^2==denominator(R[1]) && 6%(m/w)==0 && denominator(m/w)==1, "height denominator");
  [N,m,a,b];
};

vojta() = {
  my(u=[199,211,259], A=3*prod(i=1,3,u[i]), E=sum_curve(u));
  my(N=15170835645, m=15, t=[2468-517,2456-709,2152-1733]);
  my(R=[4*A*N/m^3, 3*A^2*prod(i=1,3,t[i])/m^3]);
  must(R==[14665344749827324/25,168901998739089899088743/125], "seed coordinates");
  must(ellisoncurve(E,R) && ellorder(E,R)==0, "nontorsion seed");
  must(E.disc%11!=0 && E.disc%17!=0, "good reductions");
  must([ellcard(E,11),ellcard(E,17)]==[8,20], "torsion bound");
  must(ellrank(E,0,[R])[2]==2, "rank upper bound from descent");
  must(recover_pairs(u,R)==[N,m,[2468,2456,2152],[517,709,1733]], "original three rows");
  my(f=factor(N));
  for(i=1,matsize(f)[1],
    my(p=f[i,1], e=f[i,2]);
    if(p>=5 && A%p,
      if(m%p==0,
        must(valuation(R[1],p)==-2*e, "formal depth"),
        must(valuation(R[1],p)==e && valuation(R[2],p)==0, "smooth affine branch"))));
  my(repeat=recover_pairs(u,ellmul(E,R,3)));
  must(repeat[1]==117833757980928416372213734650767988034143538556861770092522348261892524474592191600613710394919704958336205794877315, "117-digit example");
  must(repeat[2]%1000000007==423010577, "common scale of tripled point");
  my(nine=recover_pairs(u,ellmul(E,R,9)));
  must(#digits(nine[1])==1072 && nine[1]%1000000007==882159150, "1072-digit example");
  print("Vojta: three primitive pairs at each of the 11-, 117-, and 1072-digit inputs; auxiliary rank between one and two.");
};

rank_one_example() = {
  my(N=24641518275703, a=[3687,4575,15039], b=[29080,29062,27694]);
  my(u=a+b, A=3*prod(i=1,3,u[i]), E=sum_curve(u), t=b-a);
  my(R=[4*A*N,3*A^2*prod(i=1,3,t[i])]);
  must(content(u)==1 && ellisoncurve(E,R) && ellorder(E,R)==0, "rank-one seed");
  must(recover_pairs(u,R)==[N,1,b,a], "three primitive pairs in rank one");
  must(ellrank(E,0,[R])[2]==1, "rank-one descent upper bound");
  print("Rank one: exact rank at N = ",N,", with sum ratios ",u,".");
};

local_class(value, p) = {
  if(!p, return([value<0]));
  my(v=valuation(value,p), unit=value/p^v, t);
  if(p==2,
    t=lift(Mod(unit,8));
    return([v%2,((t-1)/2)%2,((t^2-1)/8)%2]));
  [v%2,kronecker(lift(Mod(unit,p)),p)==-1];
};

local_image(pair, p) = concat(local_class(pair[1],p),local_class(pair[2],p))~;

kummer_coordinates(R, roots) = {
  vector(2,i,if(R[1]!=roots[i],R[1]-roots[i],
    prod(j=1,3,if(i==j,1,roots[i]-roots[j]))));
};

rank_two_descent(H,P,Q) = {
  my(roots=[-38622126088,269256806,38352869282], T1=[roots[1],0], T2=[roots[2],0]);
  my(generators=[-1,2,3,5,7,13,61,79,379,5851,7237], places=concat([0],generators[2..#generators]));
  my(expected=[21,18,16,14,12,10,8,6,5,4,4], basis=Mod(matid(2*#generators),2));
  for(i=1,3,must(ellisoncurve(H,[roots[i],0]),"rational two-torsion"));
  must(Vec(factor(abs(H.disc))[,1])==generators[2..#generators], "support of global square classes");
  for(i=1,#places,
    my(p=places[i], pts, localrank, localbasis, globalmap, constraints);
    if(!p, pts=[T1]; localrank=1,
      p==2, pts=[T1,T2,Q]; localrank=3,
      p==5, pts=[T1,P]; localrank=2,
      p==5851, pts=[T1,Q]; localrank=2,
      pts=[T1,T2]; localrank=2);
    localbasis=Mod(Mat(vector(#pts,j,local_image(kummer_coordinates(pts[j],roots),p))),2);
    must(matrank(localbasis)==localrank, "local image dimension");
    globalmap=Mat(vector(2*#generators,j,local_image(
      if(j<=#generators,[generators[j],1],[1,generators[j-#generators]]),p)));
    constraints=matker(localbasis~)~*globalmap*basis;
    basis=basis*matker(constraints);
    must(matsize(basis)[2]==expected[i], "cumulative global dimension"));
  must(matsize(basis)[2]-2==2, "rank bound after removing full rational two-torsion");
};

rank_two_example() = {
  my(u=[61,79,91], E=sum_curve(u), A=3*prod(i=1,3,u[i]));
  my(H=ellinit([0,0,0,-1481341852473563350452,398841854880699930439620121696]));
  my(P=[-5341389474699642/935089,2663131613950831896803840/904231063]);
  my(Q=[62678322873530/361,483895681772543736696/6859]);
  must(ellisoncurve(H,P) && ellisoncurve(H,Q), "two rational directions");
  my(primes=[11,23,71], cards=[8,24,84]);
  for(i=1,3,must(H.disc%primes[i]!=0 && ellcard(H,primes[i])==cards[i], "good fiber order"));
  my(H23=ellinit(H[1..5],23), H71=ellinit(H[1..5],71));
  must(lift(ellmul(H23,P,8))==[18,14] && ellmul(H23,Q,8)==[0], "P survives at 23");
  must(ellmul(H71,P,28)==[0] && lift(ellmul(H71,Q,28))==[54,62], "Q survives at 71");
  must(ellrank(H,0,[P,Q])[2]==2, "rank-two descent upper bound");
  rank_two_descent(H,P,Q);
  my(change=[3,646212387639,0,0]);
  must(ellchangecurve(E,change)[1..5]==H[1..5], "rational change of model");
  my(R=ellchangepointinv(ellsub(H,P,Q),change));
  R=elladd(E,R,[A*u[1]^3,0]);
  must(ellisoncurve(E,R) && R[2]>0, "seed on original model");
  must(recover_pairs(u,R)==[638814646554873885716347,1500223,[86117088,84281686,70830330],[5396515,34235931,65689963]], "rank-two primitive example");
  print("Rank two: independent reductions at 23 and 71; three primitive pairs in ratio 61:79:91.");
};

four_sums() = {
  my(a=[10230894,8518752,3515718,7975069], b=[11824693,12818077,13891669,13039368]);
  my(N=a[1]^3+b[1]^3, m=content(a+b), u=(a+b)/m, T=4*N/m^3);
  my(v=vector(4,i,(b[i]-a[i])/m), f, values=0);
  for(i=1,4,
    must(gcd(a[i],b[i])==1 && a[i]^3+b[i]^3==N, "Hollerbach pairs");
    must(T-u[i]^3==3*u[i]*v[i]^2, "four-cover coordinates"));
  must(#Set(u)==4, "four distinct branch values");
  for(omit=0,4,
    f=prod(i=1,4,if(i==omit,1,(x-u[i]^3)/(3*u[i])));
    must(poldegree(gcd(f,deriv(f)))==0 && issquare(subst(f,x,T)), "elliptic quotient");
    values++);
  print("Hollerbach: four primitive pairs and ",values," smooth elliptic quotients at ",N,".");
};

vojta();
rank_one_example();
rank_two_example();
four_sums();

