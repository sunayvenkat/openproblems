\\ PARI/GP 2.17.4. Run gp -fq check_829_quartic_twists.gp.
must(ok, label) = if(!ok, error(label));

split_fourth(n) = {
  my(f=factor(n), k=1);
  for(j=1,matsize(f)[1], k *= f[j,1]^(f[j,2]\4));
  [n/k^4,k]
};

quartic_point(a,b) = {
  my(n=a^3+b^3, s=a+b, t=a-b, ck=split_fourth(36*n*s), k=ck[2]);
  [ck[1],k,[-3*s^2/k^2,9*s^2*t/k^3]]
};

check_divisibility(B,R,wmin) = {
  my(z=R[1]^2/B, u=numerator(z), v=denominator(z), w);
  must(issquare(denominator(R[1]),&w) && w%wmin==0,"formal denominator");
  must((u*v*(u+v)^2)%(B*w^4)==0,"quartic discriminant divisor");
};

small_examples() = {
  my(samples=0, heights=0, n,s,t,q,ck,C,k,P,E,B,b2,R,Edual,w,z,h,g0,G);
  for(a=2,75,for(b=1,a-1,
    if(gcd(a,b)>1,next);
    n=a^3+b^3; s=a+b; t=a-b; q=n/s;
    ck=quartic_point(a,b); C=ck[1]; k=ck[2]; P=ck[3];
    E=ellinit([-C,0]); b2=if(4*C%16==0,2,1); B=4*C/b2^4;
    R=[(3*t/(b2*k))^2,P[2]*(1+C/P[1]^2)/b2^3]; Edual=ellinit([B,0]);
    must(ellisoncurve(E,P) && ellisoncurve(Edual,R),"twist or 2-isogeny");
    must(P[1]^2/(-C)==-s^3/(4*n),"source parameter");
    must(6%gcd(b2*k,3*t)==0,"denominator loss");
    w=denominator(3*t/(b2*k)); must(9*B*w^4>=n*s,"minimum denominator");
    check_divisibility(B,R,w);
    z=-s^3/(4*n); g0=gcd((numerator(z)-denominator(z))^4,16*numerator(z)*denominator(z)*(numerator(z)+denominator(z))^2);
    must(g0==if(valuation(n,2)==1,16,1),"first cancellation");
    samples++;
    if(samples%29==1,
      G=ellmul(Edual,R,3); check_divisibility(B,G,w);
      h=ellheight(E,P)/2;  \\ PARI gives the height normalized to h(x).
      must(abs(ellheight(Edual,R)/2-2*h)<1e-15,"isogeny height");
      must(h-log(denominator(z))/4+log(g0)/16>=-1e-15 && h-log(denominator(z))/4+log(g0)/16<=log(2)/3+1e-15,"negative height interval");
      heights++
    )
  ));
  print(samples," primitive pairs, ",heights," canonical-height samples")
};

double_example() = {
  my(n=99231677212822366786286592191400352446033466);
  my(A=[462850932272155,42108910490631], B=[367318688198535,367595636735131]);
  my(C=29184469345468828092938250453541299621, U,V,E,P,Q,p,m);
  must(gcd(A[1],A[2])==1 && gcd(B[1],B[2])==1 && A[1]^3+A[2]^3==n && B[1]^3+B[2]^3==n,"repeated primitive input");
  must(vecsum(B)/vecsum(A)==(67/61)^4,"quartic ratio");
  U=quartic_point(A[1],A[2]); V=quartic_point(B[1],B[2]);
  must(U[1]==C && V[1]==C && U[2]==498614 && V[2]==547658,"common quartic twist");
  for(i=1,2,
    p=if(i==1,23,47); m=(p+1)/3; E=ellinit([-C,0],p);
    must(ellcard(E)==p+1 && ellisoncurve(E,U[3]) && ellisoncurve(E,V[3]),"good reductions");
    P=lift(ellmul(E,U[3],m)); Q=lift(ellmul(E,V[3],m));
    must([P,Q]==if(i==1,[[0],[18,13]],[[9,25],[0]]),"independent 3-primary reductions");
    print("prime ",p," gives ",[P,Q])
  )
};

rank_one_arc() = {
  my(E=ellinit([-12,0]), P=[-3,3], R,v,u,ratio,a,b,s,n,occ=List());
  must(ellrank(E)[1..2]==[1,1],"rank of E_12");
  forstep(j=1,11,2,
    R=ellmul(E,P,j);
    must(issquare(-R[1]/3,&v),"odd multiple descent class");
    u=abs(R[2])/(9*v^3); if(u>=1,next);
    ratio=(1+u)/(1-u); a=numerator(ratio); b=denominator(ratio); s=a+b; n=a^3+b^3;
    must(denominator(s/v)==1 && 36*n*s==12*(s/v)^4,"inverse from real arc");
    listput(occ,j)
  );
  must(Vec(occ)==[1,9,11],"arc examples through 11P");
  print("rank-one class 12, certified multiples ",Vec(occ))
};

check_ninth_cover() = {
  my(p=7, root=3, modulus=7, candidate, u,w,radicand,values=List());
  for(j=2,9,
    for(digit=0,p-1,
      candidate=root+digit*modulus;
      if((candidate^2-candidate+1)%(p*modulus)==0,root=candidate;break)
    );
    modulus *= p
  );
  if(valuation(root^2-root+1,p)>9,root+=modulus);
  must(valuation((-1+modulus)^3+1,p)==9 && valuation(root^3+1,p)==9,"two primitive inputs with exponent nine");
  for(i=1,4,
    u=[-1+modulus,root,p^-2,p][i]; w=(u-1)/(u+1);
    radicand=(1+u^3)/(1+u)^3;
    must(radicand==(1+3*w^2)/4,"genus-four cover identity");
    listput(values,valuation(radicand,p))
  );
  must(Vec(values)==[-18,9,0,0],"ninth-root valuations in the four residue cases");
  must((9-1)*(3-2)/2==4 && (3-1)*(9-2)/2==7,"cyclic cover genera");
  print("ninth-power cover valuations ",Vec(values))
};

halving_certificate() = {
  my(n=1729, sums=[13,19], p, q, root, xcoord, signs);
  for(i=1,2,
    p=if(i==1,1873,4297);
    must(isprime(p) && p%24==1 && n%p,"good prime splitting in the fixed base");
    signs=vector(2,j,
      must(Mod(36*n*sums[j],p)^((p-1)/4)==1,"splitting in the quartic radical fields");
      q=n/sums[j]; root=sqrt(Mod(q,p)); xcoord=-sums[j]/(2*root);
      must(kronecker(lift(1-xcoord),p)==kronecker(lift(1+xcoord),p),"sign choice of square root");
      kronecker(lift(1-xcoord),p)
    );
    must(signs==if(i==1,[1,-1],[-1,1]),"mod-two independence");
    print("prime ",p," gives quadratic characters ",signs)
  )
};

small_examples();
double_example();
rank_one_arc();
check_ninth_cover();
halving_certificate();
print("Quartic twist checks passed.");
