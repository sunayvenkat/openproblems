\\ Independent enumeration using PARI's own prime progression and powers.
bin37(n) = {
  my(k=logint(n,2));
  1+1024*k + ((n*1024)>>k)-1024
};
audit37bins(cap,limit,file) = {
  my(len=1024*logint(limit,2), a=vector(len), b=vector(len), c=vector(len));
  forprime(q=2,cap,a[bin37(q)]++);
  forprimestep(q=2,limit,Mod(1,74),
    my(i=bin37(q));b[i]++;
    if(Mod(2,q)^((q-1)/37)==1,c[i]++));
  write(file,[a,b,c]);
  print([vecsum(a),vecsum(b),vecsum(c)])
};
