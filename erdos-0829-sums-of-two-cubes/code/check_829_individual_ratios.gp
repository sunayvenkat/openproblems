\\ Run with PARI/GP 2.17: gp -fq check_829_individual_ratios.gp
must(ok, message) = if(!ok, error(message));

ratio_two() = {
  my(E=ellinit([0,-432*7^2]), G=[84,756], good=List(), R,U,V,m,b,c,N);
  must(ellrank(E)[1..2]==[1,1] && elltors(E)[1]==1, "rank or torsion");
  must(abs(ellheight(E,G)/2-0.14904596336893218856)<1e-19, "height normalization");
  for(j=-15,15,
    if(!j,next);
    R=ellmul(E,G,j);
    U=(252+R[2])/(6*R[1]); V=(R[2]-252)/(6*R[1]);
    m=lcm(denominator(U),denominator(V)); b=U*m; c=V*m;
    must(b^3-c^3==7*m^3 && gcd(m,b*c)==1, "primitive Fermat point");
    must((c%2==1)==(j%3!=2), "congruence at two");
    if(min(b,c)<=0 || gcd(2*m,c)!=1 || j==1,next);
    N=m^3+b^3;
    must(N==(2*m)^3+c^3 && b!=2*m, "distinct representations");
    listput(good,j);
    if(j==-3,
      must([m,b,c,N]==[38,73,17,443889], "first example");
      my(factors=factor(N), q=prod(i=1,matsize(factors)[1],factors[i,1]^(factors[i,2]\3)));
      my(d=N/q^3, T=N/m^3, w=(q/m)*(b/m)*(c/m)^2);
      must(w^3==T*(T-1)*(T-8)^2/d, "fixed cubic twist recovery")));
  must(Vec(good)==[-12,-8,-3,9,13], "positive arc through index fifteen");
  print("Ratio two: signed indices ",Vec(good),"; coefficient ",4/(27*sqrt(ellheight(E,G)/2)));
};

check_two_local() = {
  my(primes=[2,3,7,13], ks, modulus, counts=List(), roots);
  for(i=1,#primes,
    ks=if(primes[i]==2,6,3);
    for(e=1,ks,
      modulus=primes[i]^e;
      roots=sum(x=0,modulus-1,x^3%modulus==modulus-1);
      must(roots<=3,"number of local cube roots");
      listput(counts,roots)));
  must(Vec(counts)==[1,1,1,1,1,1,1,3,3,3,3,3,3,3,3],"local counts");
  print("Unit-cube roots at powers of 2, 3, 7, 13: ",Vec(counts));
};

check_difference_depth() = {
  my(E=ellinit([0,-432*7^2]), G=[84,756], points=vector(30,j,ellmul(E,G,j)));
  my(U=vector(30,j,(252+points[j][2])/(6*points[j][1])));
  my(V=vector(30,j,(points[j][2]-252)/(6*points[j][1])));
  my(primes=[5,7,13], matches=vector(3));
  for(k=1,3,
    my(p=primes[k]);
    for(i=1,29,for(j=i+1,30,
      my(depth=vecmin([valuation(U[i]^3+1,p),valuation(U[j]^3+1,p),
                         valuation(U[i]-U[j],p),valuation(V[i]-V[j],p)]));
      if(depth<=0,next);
      my(xdiff=ellsub(E,points[i],points[j])[1]);
      must(3*valuation(xdiff,p)-2*valuation(7,p)<=-6*depth,"fixed-curve difference depth");
      matches[k]++)));
  must(vecmin(matches)>0,"no test at a selected prime");
  print("Exact matching-depth checks at 5, 7 (dividing D), 13: ",matches);
};

three_summands() = {
  my(N=2724248230569896697541, A=[3515718,7975069,8518752], B=[13891669,13039368,12818077]);
  my(m=gcd(gcd(A[1],A[2]),A[3]), T=N/m^3, U=A/m, V=B/m, roots=vector(3,i,U[i]^3));
  for(i=1,3,
    must(A[i]^3+B[i]^3==N && gcd(A[i],B[i])==1,"three primitive pairs");
    must(T-roots[i]==V[i]^3 && denominator(V[i])==m,"configuration recovery"));
  my(W=V[1]*V[2]*V[3]^2, Z=W/(T-roots[3]), h=2*T-roots[1]-roots[2]-Z^3);
  must(W^3==(T-roots[1])*(T-roots[2])*(T-roots[3])^2,"cyclic cover");
  my(F=x^6+2*(roots[1]+roots[2]-2*roots[3])*x^3+(roots[1]-roots[2])^2);
  must(h^2==subst(F,x,Z) && gcd(F,deriv(F))==1,"smooth genus-two model");
  print("Three primitive representations verified on both genus-two models at N = ",N);
};

ratio_two();
check_two_local();
check_difference_depth();
three_summands();
