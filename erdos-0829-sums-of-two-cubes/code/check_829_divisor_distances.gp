\\ Check the two determinant divisors, the ramified correction and the compressed vectors.
rootlabel(u,v,p,j,e) = {
  if(j>e, return(2));
  my(m=p^j,r=Mod(-u,m)/v);
  if(r==1, return(0));
  if(p!=3, r=Mod(-u,p)/v);
  return(sign(lift(r)-lift(1/r)));
}

checkpair(n,ab,cd,factors) = {
  my(g=gcd(ab[1],ab[2]),h=gcd(cd[1],cd[2]),u=ab/g,v=cd/h);
  my(x=vecsum(ab),y=vecsum(cd),b=n/g^3,c=n/h^3);
  my(direct=abs(u[1]*v[2]-u[2]*v[1]),reverse=abs(u[1]*v[1]-u[2]*v[2]));
  if(!direct || !reverse || max(direct,reverse)^3>=b*c, error("determinant size"));
  my(gplus=gcd(gcd(b,c),direct),gminus=gcd(gcd(b,c),reverse),dot=0);
  for(i=1,matsize(factors)[1],
    my(p=factors[i,1],e=factors[i,2],f=valuation(b,p),l=valuation(c,p));
    my(dx=abs(valuation(x,p)-valuation(y,p)));
    my(zd=0,ad=0,zz=0,aa=0,cross=0,first=0,second=0);
    for(j=1,e,
      my(r=rootlabel(u[1],u[2],p,j,f),s=rootlabel(v[1],v[2],p,j,l));
      my(ra=abs(r)==1,sa=abs(s)==1);
      zd+=abs((r==0)-(s==0));
      ad+=abs(ra-sa);
      zz+=(r==0 && s==0);
      aa+=(ra && sa);
      if(ra && sa, cross+=r*s);
      if(ra, first+=r);
      if(sa, second+=s);
    );
    if(2*valuation(gplus,p)!=2*zz+aa+cross, error("direct mismatch"));
    if(2*valuation(gminus,p)!=2*zz+aa-cross, error("reverse mismatch"));
    if(2*zd+ad!=3*dx+2*(p==3 && dx>0), error("prime-level distance"));
    if(abs(valuation(g,p)-valuation(h,p))>dx, error("common-factor distance"));
    if(abs(first)!=valuation(b/vecsum(u),p) || abs(second)!=valuation(c/vecsum(v),p),
      error("compressed norm"));
    dot+=sign(first*second)*sqrt(abs(first*second))*log(p);
  );
  if(abs(dot)>=3*log(x*y/gcd(x,y)^2), error("compressed Gram inequality"));
  return([g!=h,valuation(b,3)!=valuation(c,3),min(valuation(b,3),valuation(c,3))>=2 && valuation(b,3)!=valuation(c,3)]);
}

runcheck(limit) = {
  my(fibers=Map(),entries,counts=[0,0,0],inputs=0,pairs=0);
  for(y=1,sqrtnint(limit-1,3),
    for(x=1,min(y,sqrtnint(limit-y^3,3)),
      my(n=x^3+y^3);
      if(!mapisdefined(fibers,n,&entries),entries=[]);
      mapput(fibers,n,concat(entries,[[x,y]]));
    );
  );
  my(values=Mat(fibers));
  for(row=1,matsize(values)[1],
    my(n=values[row,1],v=values[row,2]);
    if(#v<2,next);
    inputs++;
    my(f=factor(n));
    for(i=1,#v,for(j=1,i-1,counts+=checkpair(n,v[i],v[j],f); pairs++));
  );
  print("limit, repeated inputs, comparisons, mixed gcds, different 3-adic depths, two different positive 3-adic depths:");
  print([limit,inputs,pairs,counts[1],counts[2],counts[3]]);
}

runcheck(10^8);

fixedratio(t)=[19*t^2+19*t-156,228*t^2-19*t-13,190*t^2-143*t-117,171*t^2+143*t-130];
{
  my(f=fixedratio('t));
  if(f[1]^3+f[2]^3!=f[3]^3+f[4]^3 || 19*(f[1]+f[2])!=13*(f[3]+f[4]),error("conic identity"));
  forstep(offset=2,8,6,
    my(v=fixedratio(10^200+offset),n=v[1]^3+v[2]^3,g=gcd(v[1],v[2]),h=gcd(v[3],v[4]));
    if(vecmin(v)<=0 || g!=1 || h!=if(offset==2,1,19),error("example gcds"));
    if(600!<=n || 247^490>=n/h^3 || 490^2<20^2*600,error("ball radius certificate"));
    print(["1208-digit close pair",offset,g,h,#Str(n)]);
  );
}
