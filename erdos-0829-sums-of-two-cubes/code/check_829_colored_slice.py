"""Certify the occupied-denominator exponent from the tilted four-state slice."""

from functools import cache
from math import isqrt, sqrt

from check_829_joint_cap import Q, entropy_upper, log_upper, moment_excess


TARGET = Q("0.165")
TILT = Q("0.218")
MATCH = Q("0.78")
ODDS_ROOT = Q("0.94")
CORE = Q("0.008")
SCALE = 10**10


@cache
def sqrt_lo(x):
    return Q(isqrt(x.numerator * SCALE**2 // x.denominator), SCALE)


def sqrt_hi(x):
    return sqrt_lo(x) + Q(1, SCALE)


@cache
def sphere_cost(s):
    sine = sqrt_lo(1 - s*s)
    a = (1 / sine - 1) / 2
    return log_upper(1 + a) + a * log_upper(1 + 1/a)


LOG2 = log_upper(Q(2))
CORE_GAP = 1 + CORE + 2 * sqrt_lo(2 * CORE * (1 - CORE))
CORE_COST = entropy_upper(CORE) + CORE * LOG2


@cache
def slice_bounds(v0, v1, a=TILT, match=MATCH):
    """Lower agreement and upper log rank per retained coordinate."""
    match_lo = (sqrt_lo(match) + sqrt_lo(2 * (1-match))) / sqrt_hi(Q(3))
    match_hi = (sqrt_hi(match) + sqrt_hi(2 * (1-match))) / sqrt_lo(Q(3))
    p0, p1 = a + (1-a)*v0, a + (1-a)*v1
    agreement = 3 * v0 * p0 * match
    phase = v1 * p1 * (1 - match_lo**2)
    h = ODDS_ROOT
    lo = match_lo * sqrt_lo(p0) - h * sqrt_hi((1-a)*v1)
    hi = match_hi * sqrt_hi(p1) - h * sqrt_lo((1-a)*v0)
    off_lo = sqrt_lo((1-a)*(1-v1)) - h * sqrt_hi(1-(1-a)*v0)
    off_hi = sqrt_hi((1-a)*(1-v0)) - h * sqrt_lo(1-(1-a)*v1)
    factor = min(Q(1,4), v1*(1-v0)) / (1 - (1-h*h)*v1)
    activity = factor * (max(-lo, hi)**2 + max(-off_lo, off_hi)**2)
    if phase + activity >= Q(1, 2):
        return agreement, 2 * LOG2
    cost = (entropy_upper(phase) + (1-phase)*entropy_upper(activity/(1-phase))
            + phase*LOG2)
    return agreement, cost


def certify(x0, x1, v0, v1, depth=0):
    closest = min(v1, max(v0, Q(1, 2)))
    entropy = entropy_upper(closest)
    if (1-x0)*entropy <= 3*TARGET:
        return 1

    # A violating shell must have retained weight w*nu at least mass.
    mass = 3*TARGET/entropy
    agreement, rank_cost = slice_bounds(v0, v1)
    numerator = x0 * CORE_GAP + mass * agreement
    linear = x1 + mass * v1
    residual = 1-x0-mass
    gap = 2*numerator / (linear + sqrt_hi(linear**2 + residual*numerator))
    s = max(Q("0.01"), min(Q("0.45"), Q(round(10000*(1-gap/2)), 10000)))
    cap = max(0, log_upper(2*(1-s)/gap))
    upper = x1*(cap + 2*sphere_cost(s) + CORE_COST) + (1-x0)*rank_cost/3
    if upper <= TARGET:
        return 1
    if depth >= 55:
        raise AssertionError(f"unresolved box {x0, x1, v0, v1}: {float(upper)}")
    if x1-x0 > v1-v0:
        mid = (x0+x1)/2
        return certify(x0, mid, v0, v1, depth+1) + certify(mid, x1, v0, v1, depth+1)
    mid = (v0+v1)/2
    return certify(x0, x1, v0, mid, depth+1) + certify(x0, x1, mid, v1, depth+1)


RAW_ORDER = Q(4)
WEIGHTED_ORDER = Q("6.2")


@cache
def moment_gap(x, theta, v0, v1, agreement, derivative):
    """Certify a lower gap on the whole activity interval at fixed x, theta."""
    mass = (1-x)*theta
    a = x*CORE_GAP + mass*agreement
    b = x + mass*v0
    c = 1-x-mass
    # A floating proposal only chooses the starting grid point. The rational
    # quadratic test below proves the returned bound, including at equality.
    proposal = 2*float(a)/(float(b) + sqrt(float(b*b+c*a)))
    z = Q(int(1000*proposal), 1000)
    if z > derivative:
        b = x + mass*v1
        proposal = 2*float(a)/(float(b) + sqrt(float(b*b+c*a)))
        z = Q(int(1000*proposal), 1000)
    while a < z*b+c*z*z/4:
        z -= Q(1, 1000)
    return z


def certify_moments(box, depth=0):
    (x0, x1), (v0, v1), (th0, th1) = box
    mass_hi = (1-x0)*th1
    closest = min(v1, max(v0, Q(1, 2)))
    lines = [(0, min(TARGET, mass_hi*entropy_upper(closest)/3)),
             (log_upper(1 + 1/sqrt_lo(x0)), 0)]

    def passed():
        # The third counting bound uses actual log(q)/log(m) >= theta*v.
        return all(not moment_excess(lines, x0, x1, th0*v0, order, weighted)
                   for order, weighted in ((RAW_ORDER, False), (WEIGHTED_ORDER, True)))

    if passed():
        return 1
    for tilt, match in ((TILT, MATCH), (Q("0.1"), Q("0.62")), (0, Q(1,3))):
        agreement, cost = slice_bounds(v0, v1, tilt, match) if tilt else (v0**2, 0)
        derivative = 3*match*(tilt + 2*(1-tilt)*v0)
        gap = min(moment_gap(x, th0, v0, v1, agreement, derivative) for x in (x0, x1))
        s = max(Q("0.01"), min(Q("0.45"), Q(round(1000*(1-gap/2)), 1000)))
        cap = max(0, log_upper(2*(1-s)/gap))
        lines.append((cap + 2*sphere_cost(s) + CORE_COST, mass_hi*cost/3))
    if passed():
        return 1
    if depth >= 60:
        raise AssertionError(f"unresolved moment box {box}")
    axis = max(range(3), key=lambda i: box[i][1] - box[i][0])
    lo, hi = box[axis]
    mid = (lo+hi)/2
    return sum(certify_moments(box[:axis] + [(a,b)] + box[axis+1:], depth+1)
               for a,b in ((lo,mid), (mid,hi)))


if __name__ == "__main__":
    small, large = Q("0.11"), Q("0.29")
    assert small * log_upper(1 + 1/sqrt_lo(small)) < TARGET
    assert (1-large) * LOG2 / 3 < TARGET
    leaves = certify(small, large, Q(0), Q(1))
    print(f"Pointwise exponent {TARGET} certified on {leaves} boxes and both endpoints.")
    small = Q("0.01")
    assert small + WEIGHTED_ORDER * small * log_upper(Q(11)) < Q(2,3)-Q("0.001")
    leaves = certify_moments([(small, Q(1)), (Q(0), Q(1)), (Q(0), Q(1))])
    print(f"Raw order {RAW_ORDER} and weighted order {WEIGHTED_ORDER} "
          f"certified on {leaves} boxes and the small-core range.")
