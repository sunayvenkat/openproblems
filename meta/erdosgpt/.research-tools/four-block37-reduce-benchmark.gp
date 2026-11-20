desctest(qmin,k,ntr)={
 my(f=x^37-2, pass=0, smooth=0, total=0, c1=0, c2=0, c3=0, median=List(), count=0);
 gettime();
 forprime(q=qmin,qmin+1000000,
   if(q%37==1,next);
   my(r=lift(Mod(2,q)^lift(Mod(37,q-1)^(-1))),A=matid(k),rj=Mod(r,q));
   A[1,1]=q;
   for(j=2,k,A[1,j]=-lift(rj); rj*=r);
   A=qflll(A,3); c1+=gettime();
   my(mn=10^250, good=0);
   for(j=1,k,
     my(F=Polrev(Vec(A[,j])),norm=abs(polresultant(f,F)));
     if(norm==0 || norm%q, error([q,F,norm]));
     mn=min(mn,norm);
     if(norm<q*q,good=1;break);
   );
   c2+=gettime();
   if(good,pass++;smooth++,
    my(z=factor(mn/q));
    if(vecmax(vector(matsize(z)[1],i,z[i,1]^z[i,2]))<q,smooth++);
   );
   c3+=gettime();
   listput(median,log(mn)/log(q));
   count++;
   if(count==ntr,break);
 );
 print([qmin,k,ntr,pass,smooth,vecsort(Vec(median))[ntr\2],c1,c2,c3]);
};
