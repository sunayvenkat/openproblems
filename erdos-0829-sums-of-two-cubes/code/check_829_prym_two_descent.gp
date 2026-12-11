\\ PARI/GP 2.17.4. Run gp -fq check_829_prym_two_descent.gp.
must(condition, label) = if(!condition, error(label));

odd_certificate() = {
  my(T = nfinit(x^9-2), P, theta, h, target, b, e, trace);
  P = idealprimedec(T, 2)[1]; theta = Mod(x, x^9-2);
  forstep(u = -1, 1, 2,
    h = 1 + u*theta^2 + theta^4;
    forstep(sign = -1, 1, 2,
      target = sign*h; b = 1; trace = List();
      while(1,
        e = idealval(T, b^2-target, P); listput(trace, e);
        if(e%2 || e>=18, break);
        b += theta^(e/2)
      );
      must(e%2 && e<18, "odd-input dyadic square defect");
      forstep(unit = 1, 5, 4,
        must(!nfislocalpower(T,P,unit*target,2), "square after unramified quadratic twist")
      );
      print([u,sign,Vec(trace)])
    )
  )
};

even_certificate() = {
  my(f=polcyclo(9), U=nfinit(f), P=idealprimedec(U,2)[1], z=Mod(x,f), h, b=1+z^5+z);
  forstep(u=-1,1,2,
    h=u^2+u*z+z^2;
    forstep(sign=-1,1,2,
      must(idealval(U,sign*h-b^2,P)==1, "even-input dyadic square defect");
      must(!nfislocalpower(U,P,sign*h,2), "unexpected square in the degree-six completion")
    );
    print([u,idealval(U,h-b^2,P),idealval(U,-h-b^2,P)])
  )
};

genus_certificate() = {
  my(f=Mod(1,2)*polcyclo(9), t=Mod(x,f), gC=1+3*2^6, gD=(2*gC-2-3*8)/18+1);
  must(polisirreducible(f) && t^9==1, "ninth-root representation");
  for(j=1,8,must(t^j!=1,"unexpected fixed vector"));
  must(gC==193 && gD==21, "Riemann-Hurwitz");
  print([gC,gD])
};

good_prime_certificate() = {
  my(d=1729, p=1117, sums=[13,19], roots=[453,83], h, rhs);
  must(isprime(p) && p%36==1 && issquarefree(d), "example input");
  must(1^3+12^3==d && 9^3+10^3==d,"example pairs");
  for(i=1,2,
    rhs=Mod(4*d,p)/sums[i]^3; h=roots[i]^2+roots[i]+1;
    must(Mod(roots[i],p)^9==rhs && kronecker(h,p)==-1,"good-prime nondivisibility");
    print([sums[i],p,roots[i],h%p,lift(rhs)])
  )
};

print("odd input [u, sign, successive valuations]"); odd_certificate();
print("even input [u, plus valuation, minus valuation]"); even_certificate();
print("genera [cover, quotient]"); genus_certificate();
print("1729 [sum, prime, ninth root, descent residue, radicand]"); good_prime_certificate();
