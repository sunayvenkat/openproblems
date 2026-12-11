\\ Run with PARI/GP 2.17 or later.

pointden(P) = {
  my(n=denominator(P[1]), d=sqrtint(n));
  if(d^2!=n,error("nonsquare x-denominator"));
  d;
}

profileproducts(profiles,h) = {
  my(n=#profiles,r=#profiles[1],seen=Map(),count=0);
  forvec(v=vector(n,i,[0,h]),
    if(vecsum(v)==h,
      my(key=vector(r,j,prod(i=1,n,profiles[i][j]^v[i])));
      if(mapisdefined(seen,key),error("coincident multisets of size ",h));
      mapput(seen,key,1); count++));
  if(count!=binomial(n+h-1,h),error("multiset count"));
  count;
}

checkfiber(N,pairs,maxk,h) = {
  my(f=factor(N),q=prod(j=1,matsize(f)[1], f[j,1]^(f[j,2]\3)));
  my(d=N/q^3,E=ellinit([0,0,-d,0,0]),A=[0,0],negativeA=[0,d]);
  my(gamma=if(N%9==2 || N%9==7,3,1),n=#pairs,pts=vector(n));
  my(shifts=vector(n),basic=vector(n),w=matrix(n,maxk));
  for(i=1,n,
    my(a=max(pairs[i][1],pairs[i][2]),b=min(pairs[i][1],pairs[i][2]));
    if(gcd(a,b)!=1 || a^3+b^3!=N || a<=b,error("bad input"));
    my(P=[-a*b/q^2,a^3/q^3],twice=ellmul(E,P,2));
    pts[i]=P;
    shifts[i]=[pointden(elladd(E,P,negativeA)),pointden(elladd(E,P,A)),
      pointden(twice),pointden(elladd(E,twice,negativeA)),pointden(elladd(E,twice,A))];
    if(shifts[i]!=[a,b,q*(a^3-b^3)/gamma,b*(2*a^3+b^3)/gamma,a*(a^3+2*b^3)/gamma],
      error("torsion translates at ",N));
    for(k=1,maxk,w[i,k]=pointden(ellmul(E,P,k)));
    if(w[i,3]!=3*q*a*b*(N^2-(a*b)^3)/gamma^2,error("tripling"));
    basic[i]=[w[i,2],w[i,3]]);
  for(k=2,maxk,
    if((k==3 || (k%3 && k%27!=1 && k%27!=26)) && #Set(Vec(w[,k]))!=n,
      error("multiple collision at ",[N,k])));
  profileproducts(basic,2);
  if(!h,return(1));
  for(ell=1,min(5,h),profileproducts(shifts,ell));
  my(R=vector(h),profiles=vector(n,i,vector(h)));
  for(j=1,h,
    my(index=2*(2*j-1),anchor=ellmul(E,pts[1],index));
    if(anchor[1]<0,anchor=ellmul(E,anchor,2));
    if(anchor[1]<=0,error("no positive anchor")); R[j]=anchor[1];
    my(B=pointden(anchor),At=numerator(anchor[1]),values=vector(n));
    for(i=1,n,
      my(plus=pointden(elladd(E,pts[i],anchor)),minus=pointden(ellsub(E,pts[i],anchor)));
      if(plus*minus!=q^2*At+prod(l=1,2,pairs[i][l])*B^2,error("local identity"));
      if(plus%q || minus%q || (w[i,2]/q)%gcd(plus/q,minus/q),error("signed gcd"));
      values[i]=plus*minus/q^2; profiles[i][j]=plus*minus);
    for(i=1,n,for(l=i+1,n,
      if((vecprod(pairs[i])-vecprod(pairs[l]))%gcd(values[i],values[l]),
        error("cross-input gcd")))));
  if(#Set(R)!=h,error("repeated interpolation node"));
  profileproducts(profiles,h);
}

smallchecks(limit) = {
  my(fibers=Map(),tested=0,nonunit=0,singular=0,divthree=0);
  for(a=2,limit,for(b=1,a-1,
    if(gcd(a,b)!=1,next);
    my(N=a^3+b^3,old=[]);
    mapisdefined(fibers,N,&old); mapput(fibers,N,concat(old,[[a,b]]))));
  foreach(Mat(fibers)[,1],N,
    my(pairs=mapget(fibers,N)); if(#pairs<2,next);
    checkfiber(N,pairs,15,0); tested++;
    if(vecmax(factor(N)[,2])>=3,nonunit++);
    if(N%9==2 || N%9==7,singular++);
    if(N%27==0,divthree++));
  [tested,nonunit,singular,divthree];
}

divisioncheck(limit) = {
  my(X=Mod(x,x^3-(t^2-1)/4),ps=vector(limit),checked=0);
  ps[1]=X^0; ps[2]=t*X^0; ps[3]=3*X^4+3*X; ps[4]=2*t*(X^6+5*X^3-1/2);
  for(k=5,limit,
    my(m=k\2);
    if(k%2,ps[k]=ps[m+2]*ps[m]^3-ps[m-1]*ps[m+1]^3,
      ps[k]=ps[m]*(ps[m+2]*ps[m-1]^2-ps[m-2]*ps[m+1]^2)/t));
  for(k=2,limit,if(k%3,
    my(F=lift(ps[k]),m=(k^2-1)/3);
    if(poldegree(F,t)!=m || poldegree(F,x)>0,error("CM invariance"));
    if(k%2,
      if(polcoef(F,2,t)!=0 || polcoef(F,4,t)/polcoef(F,0,t)!=k^2*(1-k^2)/324,
        error("half-period expansion")));
    my(C=polcoef(F,m,t));
    for(j=1,m,
      my(c=polcoef(F,m-j,t)/C);
      if(c && 4*valuation(c,3)<3*j,error("3-adic root coefficient bound")));
    checked++));
  if(8*lift(ps[4])!=t*(t^4+18*t^2-27),error("fourth polynomial"));
  checked;
}

coprimecheck() = {
  my(N=1729,E=ellinit([0,0,-N,0,0]),qs=[[-12,12^3],[-90,10^3]]);
  my(R=ellmul(E,qs[1],72),ds=vector(4),checked=6*N);
  for(i=1,2,
    ds[2*i-1]=pointden(ellsub(E,qs[i],R)); ds[2*i]=pointden(elladd(E,qs[i],R)));
  for(i=1,#ds,
    if(ds[i]<=1 || gcd(checked,ds[i])!=1,error("private denominator"));
    checked*=ds[i]);
  vector(#ds,i,#Str(ds[i]));
}

print("Division polynomials checked: ",divisioncheck(20));
print("Repeated small fibers [total,q>1,singular at 3,3|q]: ",smallchecks(800));
print("1729, size-six multisets: ",checkfiber(1729,[[12,1],[10,9]],28,6));
print("Independent quartet, size-five multisets: ",checkfiber(1801049058342701083,[[92227,1216500],[136635,1216102],[341995,1207602],[600259,1165884]],20,5));
print("Rank-three quartet, size-five multisets: ",checkfiber(2724248230569896697541,[[10230894,11824693],[8518752,12818077],[3515718,13891669],[13039368,7975069]],20,5));
print("1729, four pairwise-coprime shifted denominators, digits: ",coprimecheck());
