\\ Exact calculations in Q(w), w^2+w+1=0. Run with PARI/GP.
directions = [[1303,756],[367,228]];
edges = [[1,2],[1,3],[1,4],[2,3],[2,4],[3,4]];
w = Mod(t,t^2+t+1);

quad(h,X,Y) = {
  my(s=directions[h][1],t=directions[h][2],F=s^3-t^3);
  9*(X*s^2+Y*t^2)^2-12*F*(X^2*s-Y^2*t);
}

sumrow(i) = {
  my(h=(i+1)\2,s=directions[h][1],t=directions[h][2],F=s^3-t^3);
  my(B=[-3*s^2,-3*t^2,0,0]);
  B[2+h]=(-1)^(i+1);
  [1,1,0,0]+(s-t)/(2*F)*B;
}

rows = vector(4,i,sumrow(i));
hyperplane(e,c) = rows[edges[e][1]]-w^c*rows[edges[e][2]];
oncurve(V) = V[3]^2==quad(1,V[1],V[2]) && V[4]^2==quad(2,V[1],V[2]);

eisden(x) = {
  my(P=lift(x));
  lcm(denominator(polcoef(P,0)),denominator(polcoef(P,1)));
}

checkmatching() = {
  my(count=vector(7),singular=0);
  for(mask=0,15,for(e=1,2,
    my(u=(-1)^bittest(mask,0)*w,z=(-1)^bittest(mask,1)*w^2);
    my(v=(-1)^bittest(mask,2)*w^e,y=(-1)^bittest(mask,3)*w^(3-e));
    my(d=(u-1)*(y-1)-(z-1)*(v-1));
    if(!d,
      if(u!=v || z!=y,error("unexpected singular match"));
      singular++; next);
    my(m=lcm(eisden((y-z)/d),eisden((u-v)/d)));
    if(!setsearch([1,3,7],m),error("unexpected local order"));
    if(m==7 && norm(d)!=7,error("seven case has larger kernel"));
    count[m]++));
  if(count!=[9,0,13,0,0,0,6] || singular!=4,error("matching counts"));
}

checkreduction(p,n,pairs,order) = {
  my(E=ellinit([0,0,0,0,-432*n^2],p),sumP=0,P,Q);
  for(i=1,3,
    my(pt=vector(2,j,
      my(a=pairs[2*i+j-2][1],b=pairs[2*i+j-2][2],s=Mod(a+b,p));
      if(Mod(a^3+b^3-n,p)!=0,error("local pair off curve"));
      [12*n/s,36*n*(a-b)/s]));
    my(t=elladd(E,pt[1],pt[2]));
    if(i==1,sumP=t,if(t!=sumP,error("unequal local chords"))));
  if(sumP==[0] || ellmul(E,sumP,order)!=[0],error("local center order"));
  for(j=1,2,for(i=1,3,for(k=i+1,3,
    my(s=vecsum(pairs[2*i+j-2]),t=vecsum(pairs[2*k+j-2]));
    if((s^2+s*t+t^2)%p || (s-t)%p==0,error("local phases")))));
}

disjoint(e,f,c,d) = {
  my(a=hyperplane(e,c),b=hyperplane(f,d));
  my(K=matker(matrix(2,4,i,j,if(i==1,a[j],b[j]))));
  if(matsize(K)!=[4,2],error("hyperplane independence"));
  my(V='x*K[,1]+K[,2]);
  my(q1=V[3]^2-quad(1,V[1],V[2]),q2=V[4]^2-quad(2,V[1],V[2]));
  if(poldegree(gcd(q1,q2))!=0 || oncurve(K[,1]),error("shared residual zero"));
}

checkpairs() = {
  my(count=0);
  for(e=1,6,for(f=e+1,6,for(d=1,2,disjoint(e,f,1,d); count++)));
  if(count!=30,error("edge comparisons"));
}

checkinput() = {
  my(single=vector(4),common=vector(6));
  for(l=0,2,
    my(r=w^l,X=-r);
    for(a=0,1,for(b=0,1,
      my(z=vector(2,h,(-1)^if(h==1,a,b)*(1+2*w)*r*(directions[h][1]-directions[h][2]*r)^2));
      my(V=[X,1,z[1],z[2]]~,ds=vector(2,h,subst(deriv(quad(h,'x,1),'x),'x,X)/(2*z[h])));
      my(tangent=[1,0,ds[1],ds[2]]~,values=vector(4,i,rows[i]*V));
      if(!oncurve(V) || !z[1] || !z[2],error("branch point"));
      for(i=1,4,if(!values[i],single[i]++; if(!rows[i]*tangent,error("multiple endpoint zero"))));
      for(e=1,6,
        my(i=edges[e][1],j=edges[e][2],u=values[i],v=values[j]);
        if(!u && !v,
          common[e]++; u=rows[i]*tangent; v=rows[j]*tangent);
        if(!u && !v || u^2+u*v+v^2==0,error("normalized residual at bad input"))))));
  if(single!=[4,4,4,4] || common!=[0,2,2,2,2,0],error("degrees"));
}

checkseed() = {
  my(X=-41039550,Y=41571781,V=[X,Y,2339135379054,975162360450]~);
  my(N=X^3+Y^3,S=vector(4,i,rows[i]*V),f=vector(6),goodcount=0);
  if(!oncurve(V) || S!=[22055587,21336829,21014437,17407387],error("seed"));
  my(c=-432*N^2,t=12*N/(X+Y));
  for(i=1,2,my(x=12*N/S[2*i-1],y=12*N/S[2*i]);
    if((x*y+x*t+y*t)^2!=4*(x+y+t)*(x*y*t+c),error("paired-value equation")));
  for(e=1,6,my(u=S[edges[e][1]],v=S[edges[e][2]],g=gcd(u,v));f[e]=(u^2+u*v+v^2)/(3*g^2));
  for(e=1,6,my(private=f[e],other=N*prod(j=1,6,if(j==e,1,f[j])),g);while((g=gcd(private,other))>1,private/=g);if(private<=1,error("seed edge has no private prime")));
  fordiv(N,s,if(N<=s^3 && s^3<=4*N,my(D=(4*N/s-s^2)/3,y);if(denominator(D)==1 && issquare(D,&y) && (y-s)%2==0,goodcount++)));
  if(goodcount!=4,error("seed fiber count"));
}

checkpencil(dir) = {
  directions=dir;
  rows=vector(4,i,sumrow(i));
  checkpairs();
  checkinput();
}

checkpencil([[1303,756],[367,228]]);
checkseed();
checkpencil([[1153,2617],[313,769]]);
checkmatching();
checkreduction(7,2,[[2,1],[4,4],[4,2],[1,1],[1,4],[2,2]],3);
checkreduction(13,4,[[10,8],[10,8],[11,4],[12,7],[12,7],[11,4]],7);
print("Both pencils: 30 pairs of hyperplanes disjoint and 12 input points checked per pencil; ratio degrees 4,2,2,2,2,4");
print("The seed has four representations and a private external prime on each of its six edges");
print("32 simultaneous triple matches classified; local centers of exact orders 3 and 7 verified");
