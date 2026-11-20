{
forprime(q=5,12000,
  if(q==37,next);
  my(f=znorder(Mod(q,37)));
  if(f>9 || (f==1 && Mod(2,q)^((q-1)/37)!=1),next);
  my(fs=factor((x^37-2)*Mod(1,q))[,1]);
  my(data=vector(#fs,i,
    my(g=lift(fs[i]),n=lift(polresultant(fs[i],x^2+2*y*x+1,x)));
    [Vecrev(g),Vecrev(n)]));
  write(".research-tools/four-block37-localfactors.jsonl",[q,data]);
);
}
