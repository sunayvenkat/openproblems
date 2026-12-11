\\ PARI/GP 2.17. Run with gp -q check_829_smooth_neutral_patterns.gp.
{
  my(pool = List());
  forstep(p = ceil(4000000 / 2520) * 2520 + 1, 4400000, 2520,
    if(isprime(p), listput(pool, p)));
  my(ps = Vec(pool)[1..24], N = vecprod(ps));
  if(ps[24]^21 >= N || ps[1]^27 <= 4*N, error("Arity bound failed"));
  my(nonresidues = vector(24, i, sum(j = 1, 24,
      2^(j-1) * (kronecker(ps[j], ps[i]) == -1))));
  my(candidates = List(), realCount = 0, actualCount = 0);
  forsubset([24, 8], indices,
    my(s = prod(j = 1, 8, ps[indices[j]]));
    if(s^3 <= N || s^3 >= 4*N, next);
    realCount++;
    my(active = 2^24 - 1 - sum(j = 1, 8, 2^(indices[j]-1)));
    my(delta = (4*N/s - s^2)/3);
    if(issquare(delta), actualCount++);
    if(sum(j = 1, 8, hammingweight(bitand(active, nonresidues[indices[j]])) % 2), next);
    if(delta % 8 != 1 || delta % 3 != 1 || delta % 5 != 1 || delta % 7 != 1,
      error("Auxiliary square condition failed"));
    if(sum(j = 1, 24, kronecker(delta, ps[j]) != 1), error("Local square check failed"));
    listput(candidates, s));

  my(keep = List(), ratios = Map());
  foreach(vecsort(Vec(candidates)), s,
    my(newRatios = vector(#keep, i, s/keep[i]));
    if(sum(i = 1, #newRatios, mapisdefined(ratios, newRatios[i])), next);
    for(i = 1, #newRatios, mapput(ratios, newRatios[i], 1));
    listput(keep, s));
  my(counts = [realCount, #candidates, actualCount, #keep, #ratios]);
  if(counts != [367892, 1957, 0, 459, 105111], error("Unexpected counts: ", counts));
  print("Primes: ", ps);
  print("N = ", N);
  print("Real, locally square, genuinely square, Sidon subset, distinct positive ratios: ", counts);
}
