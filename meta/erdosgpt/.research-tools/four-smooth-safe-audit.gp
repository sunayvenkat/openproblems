pbase = primes([2,37]);
howmany=0; emod=1; smallest=10^11; largest=0;
recurse(k,u)={
  if(k==0,
    if(u>=50010 && isprime(u-1) && isprime(2*u-1),
      howmany++; emod=lcm(emod,2*u);
      smallest=min(smallest,u-1); largest=max(largest,u-1)
    ),
    while(u<=10^11, recurse(k-1,u); u*=pbase[k])
  )
};
recurse(#pbase,4);
print([howmany,smallest,largest,emod, logint(emod,2)+1]);
print(10^1119*emod*8^howmany<9^howmany);
quit
