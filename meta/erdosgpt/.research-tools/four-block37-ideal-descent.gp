\\ Exact norm descent for prime ideals of Q(2^(1/37)).
\\ Algebraic number field data are used only to propose fallback generators.
getfield() = {
  if(type(field37) != "t_VEC",
    field37=read(".research-tools/four-block-field37.paribin"));
  field37
};

smoothbelow(c,b) = {
  if(c < b, return(1));
  my(z=factorint(c), product=1);
  for(i=1,matsize(z)[1],
    my(t=z[i,1]^z[i,2]);
    if(t >= b, return(0));
    if(!isprime(z[i,1]), error("unexpected composite factor"));
    product*=t);
  if(product!=c,error("incomplete rational factorization"));
  1
};

\\ A zero modulo the selected factor puts the integral element in that ideal.
certify(g,factor,q,bound) = {
  if(g==0 || denominator(g)!=1 || Mod(g,Mod(1,q)*factor)!=0,
    error("wrong proposed element", [q,factor,g]));
  my(nn=abs(polresultant(x^37-2,g)));
  if(!nn || nn%bound,error("wrong norm multiple",[q,factor,nn]));
  if(!smoothbelow(nn/bound,bound),error("descent did not decrease norm"));
  1
};

linearwitness(q,r) = {
  my(rr=Mod(r,q), dimensions=[12,16,20]);
  foreach(dimensions,k,
    my(A=matid(k), powr=rr);
    A[1,1]=q;
    for(c=2,k,A[1,c]=-lift(powr);powr*=rr);
    A=qflll(A,3);
    for(c=1,k,
      my(g=Polrev(Vec(A[,c])),n=abs(polresultant(x^37-2,g)));
      if(n && n%q==0 && (n<q^2 || (n<q^4 && smoothbelow(n/q,q))),return(g)));
  );
  0
};

fullgenerator(q,fac) = {
  my(B=getfield(), deg=poldegree(fac));
  foreach(idealprimedec(B,q,deg),pr,
    if(pr.f!=deg,next);
    if(liftall(minpoly(nfmodpr(B,x,pr)))!=fac,next);
    return(lift(nfbasistoalg(B,bnfisprincipal(B,pr)[2]))));
  error("missing factor",[q,fac])
};

\\ This can be run on disjoint rational-prime intervals in any order.
ideals37(lo,hi,cap) = {
  my(total=0, exact=0, extra=0, sumq=0);
  forprime(q=lo,hi,
    my(factors);
    if(q==2 || q==37, factors=[x-(2%q)],
      if(q%37!=1 && q*q>cap,
        factors=[x-lift(Mod(2,q)^lift(Mod(37,q-1)^(-1)))],
        if(q%37==1 && Mod(2,q)^((q-1)/37)!=1, next);
        my(ff=factormod(x^37-2,q)); factors=vector(matsize(ff)[1],i,lift(ff[i,1]))));
    foreach(factors,f,
      my(d=poldegree(f),b=q^d);
      if(b>cap,next);
      my(normfac=lift(Mod(1,q)*f),g=0);
      if(d==1 && q>100,g=linearwitness(q,(-polcoef(f,0))%q));
      if(g==0,
        g=fullgenerator(q,normfac);exact++;
        if(type(save37)=="t_STR",
          write(save37,[q,Vecrev(Vec(normfac)),vector(37,i,polcoef(g,i-1))])));
      certify(g,normfac,q,b);
      total++; sumq+=b; if(d!=1,extra++));
  );
  print([lo,hi,cap,total,exact,extra,sumq])
};
