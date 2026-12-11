\\ PARI/GP 2.17.4. Run gp -fq check_829_quartic_saturation.gp.
must(condition, label) = if(!condition, error(label));

\\ Compare l^2 times the uniform lower height with the given upper height.
\\ Multiplication by 96 and exponentiation make the test rational and exact.
excluded_by_height(n,s,l) = {
  my(c=gcd(s^2,4*n/s), g=if(n%2,1,16));
  (9*n*s/256)^(3*l^2)*(15/16)^(16*l^2) > (4*n/(s*c))^24*2^32/g^6
};

small_inputs() = {
  my(cert=List(), npos=0, b3, b, s, k, c, pnt, ep, card, found);
  must(2400^20>(256/9)^27*2^80*(16/15)^144, "large-input threshold");
  for(n=3,2399,
    if(!issquarefree(n),next);
    for(a=1,sqrtnint(n,3),
      b3=n-a^3;
      if(b3<=a^3 || !ispower(b3,3,&b),next);
      s=a+b; npos++;
      must(excluded_by_height(n,s,5),"prime at least five still possible");
      if(excluded_by_height(n,s,3),next);
      k=if(n%2,1,2); c=36*n*s/k^4;
      pnt=[-3*s^2/k^2,9*s^2*(b-a)/k^3]; found=0;
      forprime(p=5,100,
        if(c%p==0,next);
        ep=ellinit([-c,0],p); card=ellcard(ep);
        if(card%3==0 && ellmul(ep,pnt,card/3)!=[0],
          listput(cert,[n,p,card]); found=1; break
        )
      );
      must(found,"missing mod-three witness")
    )
  );
  print("small square-free positive pairs = ",npos);
  print("[N, good prime, group order] = ",Vec(cert))
};

four_inputs() = {
  my(inputs=[1801049058342701083,682238339160892906483,2724248230569896697541],
     n, ps, sums, mat, q, t);
  for(k=1,#inputs,
    n=inputs[k]; ps=factor(n)[,1]; must(issquarefree(n),"square-free input");
    sums=List();
    fordiv(n,s,
      if(s^3<=n || s^3>=4*n,next);
      q=(4*n/s-s^2)/3;
      if(denominator(q)==1 && issquare(q,&t) && (s+t)%2==0,
        listput(sums,s)
      )
    );
    sums=vecsort(Vec(sums)); must(#sums==4,"four-pair fiber");
    mat=matrix(4,#ps,i,j,valuation(n/sums[i],ps[j]));
    must(matrank(Mod(1,2)*mat)==4,"mod-two rank");
    print([n,sums,core(prod(i=1,4,n/sums[i])),matrank(Mod(1,2)*mat)])
  )
};

small_inputs(); four_inputs();
