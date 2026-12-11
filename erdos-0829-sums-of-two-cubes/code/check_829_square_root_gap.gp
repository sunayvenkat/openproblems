\\ Give the primality proofs room to increase the GP stack.
default(parisizemax, 160000000);

enorm(z) = z[1]^2-z[1]*z[2]+z[2]^2;
emul(z,w) = [z[1]*w[1]-z[2]*w[2], z[1]*w[2]+z[2]*w[1]-z[2]*w[2]];
cube_sum(z) = z[1]^3+z[2]^3;
require(ok, what) = if(!ok, error(what));
resultant_primes(f,g) = factor(abs(polresultant(f,g)))[,1]~;

v = [x-1,-x-3];
u = [x+4,2*x+1];
z = [6*x^3+12*x^2+28*x+3,3*x^3+12*x^2+26*x+31];
require(u==emul([0,1],v)+[1,-1], "displacement of norm three");
w = enorm(u)*u-enorm(v)*v;
require(3*z == [2*w[2]-w[1],w[1]+w[2]], "Eisenstein identity");
a = emul(z,u);
b = emul(z,v);
p = enorm(z);
cofactors = [3*x^2+3*x+13,3*x^2+6*x+7,3*x^2+6*x+11];
m = prod(j=1,3,cofactors[j]);
require(cube_sum(a)==p*m && cube_sum(b)==p*m, "common cube sum");
require(pollead(p)==27 && poldegree(p)==6 && pollead(m*p)==729, "degree and leading terms");
require(pollead(m-p)==27 && poldegree(m-p)==5, "square-root gap");
require(polisirreducible(Mod(1,2)*p), "sextic irreducible modulo 2");
require(resultant_primes(a[1],a[2])==[3,5,7,31], "first resultant");
require(resultant_primes(b[1],b[2])==[2,3,5,31], "second resultant");
require(resultant_primes(p,m)==[3,5,31], "cofactor resultant");
require(subst(a,x,0)==[-19,96] && subst(b,x,0)==[90,53], "base pairs");
require(subst(p,x,0)==877 && subst(m,x,0)==1001 && isprime(877), "base factors");
require(issquarefree(877*1001) && poldisc(m*p)!=0, "binary-form hypotheses");

check_input(t, ndigits, pdigits, precision) = {
  my(aa=subst(a,x,t), bb=subst(b,x,t), pp=subst(p,x,t), mm=subst(m,x,t), nn=pp*mm);
  require(vecmin(aa)>0 && vecmin(bb)>0 && vecmin(aa)!=vecmin(bb), "positive distinct pairs");
  require(gcd(aa[1],aa[2])==1 && gcd(bb[1],bb[2])==1 && gcd(pp,mm)==1, "integer gcds");
  require(cube_sum(aa)==nn && cube_sum(bb)==nn, "integer cube sums");
  require(#digits(nn)==ndigits && #digits(pp)==pdigits && isprime(pp), "certified prime factor");
  require(pp<mm && precision^2*pp>(precision-8)^2*mm, "relative distance to the square root");
};
check_input(6510*(10^50+17),649,325,10^55);
t = 6510*(10^16+519);
check_input(t,241,121,10^21);
pieces = subst(cofactors,x,t);
require(gcd(pieces[1],pieces[2]*pieces[3])==1 && gcd(pieces[2],pieces[3])==1, "cofactor gcds");
for(j=1,3, ff=factor(pieces[j]); require(vecmax(ff[,2])==1 && prod(i=1,matsize(ff)[1],isprime(ff[i,1]))==1 && factorback(ff)==pieces[j], "proven square-free factorization"));
print("Verified the polynomial identities, resultant supports, sharp limiting coefficient and binary-form hypotheses.");
print("Proved primality of the 325-digit factor on the 649-digit input and squarefreeness of the 241-digit example.");
