default(parisizemax,1000000000);
B=read(".research-tools/four-block-field37.paribin");
T=readvec(".research-tools/four-block37-small-targets.txt");
{
foreach(T,row,
  my(q=row[1],wanted=Set(row[2]));
  foreach(idealprimedec(B,q),pr,
    my(f=liftall(minpoly(nfmodpr(B,x,pr))), coeff=Vecrev(f));
    if(!setsearch(wanted,coeff),next);
    my(gen=lift(nfbasistoalg(B,bnfisprincipal(B,pr)[2])));
    my(c=vector(37,i,polcoef(gen,i-1)));
    if(denominator(c)!=1 || abs(polresultant(B.pol,gen)) != q^pr.f ||
       Mod(gen,Mod(1,q)*f)!=0, error("bad generator for ",[q,coeff]));
    write(".research-tools/four-block37-small-locals.jsonl",[q,coeff,c]);
  );
  print("Certified ",q);
);
}
