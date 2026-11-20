\\ Unconditional certificate for K=Q[x]/(x^37-2). Run the functions from
\\ this directory. class37ideals permits independent rational-prime ranges.
class37cap = 13*2^24;

class37smaller(c,b) = {
  if(c<b,return(1));
  my(z=factorint(c),product=1);
  for(i=1,matsize(z)[1],
    my(t=z[i,1]^z[i,2]);
    if(t>=b,return(0));
    if(!isprime(z[i,1]),error("composite factor"));
    product*=t);
  if(product!=c,error("incomplete factorization"));
  1
};

class37linear(q,r) = {
  my(rr=Mod(r,q));
  foreach([12,16,20],k,
    my(A=matid(k),power=rr);
    A[1,1]=q;
    for(j=2,k,A[1,j]=-lift(power);power*=rr);
    A=qflll(A,3);
    for(j=1,k,
      my(g=Polrev(Vec(A[,j])),n=abs(polresultant(x^37-2,g)));
      if(n && n%q==0 && (n<q^2 || (n<q^4 && class37smaller(n/q,q))),return(g))));
  0
};

class37check(q,f,g) = {
  my(d=poldegree(f),b=q^d,ff=Mod(1,q)*f);
  if(d==1,
    if(Mod(-polcoef(f,0),q)^37!=Mod(2,q),error("wrong linear root")),
    if(!polisirreducible(ff) || (Mod(1,q)*(x^37-2))%ff!=0,error("wrong higher factor")));
  if(g==0 || denominator(g)!=1 || Mod(g,ff)!=0,error("wrong element or ideal"));
  my(n=abs(polresultant(x^37-2,g)));
  if(!n || n%b || !class37smaller(n/b,b),error("invalid norm descent",[q,f]));
  1
};

class37ideals(lo=2,hi=class37cap,backup="class37-generators.txt") = {
  if(lo<2 || hi>class37cap || lo>hi,error("invalid prime interval"));
  my(known=Map(),total=0,extra=0,exact=0,sumq=0);
  foreach(readvec(backup),row,
    my(key=[row[1],row[2]]);
    if(mapisdefined(known,key),error("repeated backup ideal"));
    mapput(known,key,Polrev(row[3])));
  forprime(q=lo,hi,
    my(factors);
    if(q==2 || q==37,factors=[x-(2%q)],
      if(q%37!=1 && q*q>class37cap,
        factors=[x-lift(Mod(2,q)^lift(Mod(37,q-1)^(-1)))],
        if(q%37==1 && Mod(2,q)^((q-1)/37)!=1,next);
        my(ff=factormod(x^37-2,q));factors=vector(matsize(ff)[1],i,lift(ff[i,1]))));
    foreach(factors,f,
      my(d=poldegree(f),b=q^d,g=0);
      if(b>class37cap,next);
      f=lift(Mod(1,q)*f);
      if(d==1 && q>100,g=class37linear(q,(-polcoef(f,0))%q));
      if(g==0,g=mapget(known,[q,Vecrev(Vec(f))]);exact++);
      class37check(q,f,g);
      total++;sumq+=b;if(d!=1,extra++)));
  my(result=[total,exact,extra,sumq]);
  if(lo==2 && hi==class37cap && result!=[12029514,1066,940,1272998370725907],
    error("coverage mismatch",result));
  result
};

class37bin(n) = {
  my(k=logint(n,2));
  1+1024*k+((n*1024)>>k)-1024
};

class37bins(file) = {
  my(limit=2^36,len=36*1024,a=vector(len),b=vector(len),c=vector(len));
  forprime(q=2,class37cap,a[class37bin(q)]++);
  forprimestep(q=2,limit,Mod(1,74),
    my(i=class37bin(q));b[i]++;
    if(Mod(2,q)^((q-1)/37)==1,c[i]++));
  my(out=fileopen(file,"w"));
  filewrite(out,Str([a,b,c]));fileclose(out);
  [vecsum(a),vecsum(b),vecsum(c)]
};
