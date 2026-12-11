\\ Run with PARI/GP 2.17 or later.

pairfactor(s,t) = {
  my(g=gcd(s,t), u=s/g, v=t/g);
  (u^2+u*v+v^2)/3;
}

residual(P,Q,N) = {
  my(D=abs(P[1]*Q[2]-P[2]*Q[1]), d=gcd(P[1]-Q[1],P[2]-Q[2]));
  D/(d*gcd(N,D));
}

checkpair(P,Q,N) = {
  my(s=vecsum(P), t=vecsum(Q), g=gcd(s,t), J=Vecrev(Q));
  my(d=gcd(P[1]-Q[1],P[2]-Q[2]), e=gcd(P[1]-J[1],P[2]-J[2]));
  my(F=pairfactor(s,t), A=residual(P,Q,N), B=residual(P,J,N));
  if(d*e*g!=abs(s-t),error("affine gcds"));
  if(denominator(A)!=1 || denominator(B)!=1 || A*B!=F,error("residuals"));
  F;
}

smallcheck(limit) = {
  my(pairs=Map(), collisions=0);
  for(a=1,limit,for(b=a+1,limit,
    if(gcd(a,b)!=1,next);
    my(N=a^3+b^3, earlier=[]);
    if(mapisdefined(pairs,N,&earlier),
      for(i=1,#earlier,checkpair([a,b],earlier[i],N); collisions++));
    mapput(pairs,N,concat(earlier,[[a,b]]))));
  collisions;
}

outsidepart(x,N) = {
  my(g);
  while((g=gcd(x,N))>1,x/=g);
  x;
}

fullpair(P,Q,N) = {
  my(s=vecsum(P),t=vecsum(Q),g=gcd(s,t),u=s/g,v=t/g,J=Vecrev(Q));
  my(B=(u^2+u*v+v^2)/if((u-v)%3==0,3,1));
  my(I=abs(P[1]*Q[2]-P[2]*Q[1])/gcd(P[1]-Q[1],P[2]-Q[2]));
  my(I2=abs(P[1]*J[2]-P[2]*J[1])/gcd(P[1]-J[1],P[2]-J[2]));
  if(denominator(B)!=1 || B^3>(4*N)^2,error("full factor size"));
  if(outsidepart(B,N)!=outsidepart(I*I2,N),error("mixed-gcd intercepts"));
  B;
}

fullcheck(limit) = {
  my(pairs=Map(), collisions=0, mixed=0);
  for(a=0,limit,for(b=max(1,a),limit,
    my(N=a^3+b^3,earlier=[]);
    if(mapisdefined(pairs,N,&earlier),
      for(i=1,#earlier,
        fullpair([a,b],earlier[i],N); collisions++;
        if(gcd(a,b)!=gcd(earlier[i][1],earlier[i][2]),mixed++)));
    mapput(pairs,N,concat(earlier,[[a,b]]))));
  [collisions,mixed];
}

fourcheck() = {
  my(P=[[10230894,11824693],[8518752,12818077],[3515718,13891669],[13039368,7975069]]);
  my(m=#P,N=P[1][1]^3+P[1][2]^3,T=matrix(m,m,i,j,1),S=[],W=1);
  for(i=1,m,
    if(gcd(P[i][1],P[i][2])!=1 || P[i][1]^3+P[i][2]^3!=N,error("points"));
    for(j=i+1,m,
      my(s=vecsum(P[i]),t=vecsum(P[j]),F=checkpair(P[i],P[j],N));
      T[i,j]=T[j,i]=F; S=setunion(S,Set(Vec(factor(F)[,1])));
      W*=(s-t)^2/(s^2+s*t+t^2)));
  if(#S!=17 || sum(i=1,#S,N%S[i]==0)!=1,error("prime counts"));
  if(!prod(i=1,#S,S[i]%3==1),error("splitting"));
  my(L=vector(m,i,lcm(Vec(T[i,]))));
  for(i=1,#S,
    my(p=S[i]); if(valuation(W,p)<-sum(j=1,m,valuation(L[j],p)),error("local bound")));
  if(prod(i=1,m,L[i])*W < 3^binomial(m,2)*2^(m^2-m),error("global bound"));
  print("Four-point fiber: ",#S," split primes, 16 outside N");
}

if(smallcheck(600)!=127,error("small collisions"));
print("127 small collisions passed");
fourcheck();
if(fullpair([2,16],[9,15],4104)!=37,error("4104"));
if(fullcheck(600)!=[746,441],error("full collision count"));
print("746 full-fiber collisions passed, including 441 with different gcds");
