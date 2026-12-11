\\ Run with PARI/GP 2.17.4. All coordinates and group operations are exact.
check(test, message) = if(!test, error(message));

r = v^2;
w = 1 + r;
N = 8*r*w^2*(v^4 + 3*r + 1);
D = v^12 + 8*v^10 + 24*v^8 + 30*v^6 + 24*v^4 + 8*r + 1;
t = N/D;
h = 2*t*(t-1)/(w*r);
s = [2, 2/r, 2*t/w, 2*(1-t)/w];
A = v^6 + 4*v^4 - 1;
B = v^6 + 4*v^4 + 8*r + 3;
C = v^6 - 4*r - 1;
G = 3*v^6 + 8*v^4 + 4*r + 1;
z = [-2*A*B/D, -2*C*G/(r*D), 2*C*A/(v*D), 2*B*G/(w*D)];
E = ellinit([0,0,0,0,16*h^2]);
points = vector(4,i, [-4*h/s[i], 4*h*z[i]/s[i]]);
degree(q) = max(poldegree(numerator(q),v), poldegree(denominator(q),v));
slope_degree(P) = if(#P == 1, 0, 3*degree(P[1]^3/h^2)/2);

norms = apply(slope_degree, points);
gram = matrix(4,4,i,j,(slope_degree(elladd(E,points[i],points[j]))-norms[i]-norms[j])/2);
check(gram == [36,0,0,-6; 0,36,0,6; 0,0,36,0; -6,6,0,36], "section degree matrix");
check(matdet(gram) == 2^7*3^6*17, "section degree determinant");

quad_minus = v^2-v+1;
quad_plus = v^2+v+1;
quart_minus = v^4-v^3+4*v^2-v+1;
quart_plus = v^4+v^3+4*v^2+v+1;
cubics = (v^3-2*r-1)*(v^3+2*v-1)*(v^3+2*v+1)*(v^3+2*r+1);
factor8 = 3*v^8+v^7+15*v^6+2*v^5+26*v^4+2*v^3+15*r+v+3;
half_x = -16*w*cubics/(quad_minus*quad_plus^2*quart_minus^2*quart_plus);
half_y = 64*v*w*cubics*factor8/(quad_minus^2*quad_plus^3*quart_minus^3*quart_plus^2);
half = [half_x,half_y];
sum4 = elladd(E,ellsub(E,points[1],points[2]),elladd(E,points[3],points[4]));
check(ellisoncurve(E,half) && ellmul(E,half,2) == sum4, "explicit half point");

H = -h*D^3/16;
all_factors = factor(H)[,1];
K = nfinit(u^2+u+1);
inert_degree = sum(i=1,#all_factors,if(matsize(nffactor(K,subst(all_factors[i],v,x)))[1]==1,poldegree(all_factors[i]),0));
check(inert_degree == 26, "degrees of factors irreducible over the Eisenstein field");

Ep = ellinit([0,0,0,0,Mod(16*subst(h,v,2)^2,41)]);
limits = vector(4,i,ellmul(Ep,subst(points[i],v,2),21));
check(#limits[1] == 2 && #Set(limits) == 1, "the parity row at 41");
positive = [half,ellsub(E,half,points[3]),points[1],points[4]];
ratio(P) = P[2]*(P[1]^3-128*h^2)/(P[1]^3*36*h);
check(apply(slope_degree,positive) == [30,30,36,36], "four positive slope degrees");
signs = vector(4,i,subst(ratio(positive[i]),v,1/5));
check(vecmax(apply(abs,signs)) < 1, "four strict positive pairs after scaling");
check(30+3*(vecsum(apply(slope_degree,positive))-4*10) == 306, "degree for the counting exponent");
print("Verified the full degree matrix, explicit half, degree-26 obstruction, mod-2 row, and four positive directions of degrees 30,30,36,36.");

\\ Compute the homogeneous denominator of each positive direction that can fit
\\ within a budget of degree 92. Record the multiplicity at infinity separately.
basis = [points[1],points[2],points[3],half];
change = [1,0,0,1/2; 0,1,0,-1/2; 0,0,1,1/2; 0,0,0,1/2];
full_gram = change~*gram*change;
short = qfminim(full_gram,102,1000)[3];
check(matsize(short)[2] == 41, "directions of slope degree at most 102 up to sign");
model(a) = ellinit([0,0,0,0,16*a^2]);
linear_combination(curve,pts,coeffs) = {
  my(point=[0]);
  for(i=1,#pts,point=elladd(curve,point,ellmul(curve,pts[i],coeffs[i])));
  point
};
fermat_coordinates(point) = {
  my(x0=point[1], y0=point[2], X0=(x0^3+64*h^2)/x0^2);
  my(Y0=y0*(x0^3-128*h^2)/x0^3);
  D/2 * [(36*h+Y0)/(6*X0),(36*h-Y0)/(6*X0)]
};
v0 = 1/5;
h0 = subst(h,v,v0);
E0 = model(h0);
basis0 = subst(basis,v,v0);
directions = List();
{
  for(j=1,matsize(short)[2],
    coeffs = short[,j];
    point0 = linear_combination(E0,basis0,coeffs);
    if(#point0==1,next);
    ratio0 = point0[2]*(point0[1]^3-128*h0^2)/(point0[1]^3*36*h0);
    check(abs(ratio0)!=1,"positivity boundary");
    if(abs(ratio0)>1,next);
    point = linear_combination(E,basis,coeffs);
    coordinates = fermat_coordinates(point);
    den = lcm(denominator(coordinates[1]),denominator(coordinates[2]));
    pole = vecmax(vector(2,i,poldegree(numerator(coordinates[i]))-poldegree(denominator(coordinates[i]))));
    at_infinity = max(0,pole-10);
    check(poldegree(den)+at_infinity == coeffs~*full_gram*coeffs-10,"homogeneous denominator degree");
    listput(directions,[coeffs,den,at_infinity])
  )
}
check(#directions==11,"positive unordered directions on the interval");
minima = vector(4,i,1000);
independent_minima = vector(4,i,1000);
subsets(chosen,den,at_infinity) = {
  my(k=#chosen, cost=poldegree(den)+at_infinity);
  if(k,
    minima[k] = min(minima[k],cost);
    if(matrank(Mat(vector(k,i,directions[chosen[i]][1])))==k,
      independent_minima[k]=min(independent_minima[k],cost)
    )
  );
  if(k<4,
    for(i=if(k,chosen[k]+1,1),#directions,
      subsets(concat(chosen,i), lcm(den,directions[i][2]), max(at_infinity,directions[i][3]))
    )
  )
};
subsets([],1,0);
check(minima==[20,40,66,91] && independent_minima==minima,"four least multiplier degrees");
print("Verified the first four least multiplier degrees 20,40,66,91, also for independent pairs.");
quit;
