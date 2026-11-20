default(parisizemax,1000000000);
B=read(".research-tools/four-block-field37.paribin");
targets=readvec(".research-tools/four-block37-targets.txt");
{
foreach(targets, row,
  my(q=row[1], roots=Set(row[2]));
  foreach(idealprimedec(B,q,1), pr,
    my(a=lift(-polcoef(liftall(minpoly(nfmodpr(B,x,pr))),0))%q);
    if(!setsearch(roots,a),next);
    my(gen=lift(nfbasistoalg(B,bnfisprincipal(B,pr)[2])));
    my(c=vector(37,i,polcoef(gen,i-1)));
    if(denominator(c)!=1 || abs(polresultant(B.pol,gen))!=q || subst(gen,x,a)%q,
       error("bad generator for ", [q,a]));
    write(".research-tools/four-block37-locals.jsonl",[q,a,c]);
  );
  print("Certified ",q);
);
}
