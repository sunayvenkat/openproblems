"""Certify the pointwise and moment bounds for occupied denominators."""

from decimal import Context, Decimal, ROUND_CEILING
from fractions import Fraction as Q
from functools import cache


context = Context(prec=32, rounding=ROUND_CEILING)
point_bound = Q("0.169")
raw_order = Q("3.90")
weighted_order = Q("5.70")
margin = Q("0.001")
h, c, sigma = Q("1.44"), Q("2.88"), Q("0.665")
rate = Q("0.05754")
sphere_parameters = [(Q("0.40"), Q("0.18726"), Q("0.9165151")),
                     (Q("0.45"), Q("0.23027"), Q("0.8930285"))]
root_cosine = Q("0.20")
binary_radius, ternary_radius = Q("0.002"), Q("0.018")
binary_eigen, ternary_eigen = Q("0.08935"), Q("0.19702")
binary_cost, ternary_cost = Q("0.01443"), Q("0.10263")
slice_radius, slice_cost = Q("0.045"), Q("0.21472")
core_radius, core_cost, core_eigen = Q("0.012"), Q("0.07332"), Q("0.15998")
slice_slope, slice_offset = Q("1.4322"), Q("0.134449")
slice_spheres = [(Q("0.35"), Q("0.14873"), Q("0.9367496")), *sphere_parameters]


@cache
def log_upper(x):
    if x == 1:
        return Q(0)
    argument = context.divide(Decimal(x.numerator), Decimal(x.denominator))
    # Decimal.ln is correctly rounded to nearest. Move one ulp upward.
    return Q(context.next_plus(context.ln(argument)))


@cache
def entropy_upper(y):
    if y == 0:
        return Q(0)
    return y * log_upper(1 / y) + (1 - y) * log_upper(1 / (1 - y))


def may_exceed(lines, xmax, constraints):
    """All moment bounds must exceed their target at the same u."""
    lower, upper = Q(0), xmax
    for exponent, cost, intercept in constraints:
        for slope, offset in lines:
            a, b = exponent * slope - cost, intercept - exponent * offset
            # Strict inequality a*u > b.
            if a > 0:
                lower = max(lower, b / a)
            elif a < 0:
                upper = min(upper, b / a)
            elif b >= 0:
                return False
    return lower < upper


def moment_excess(lines, x0, x1, y0, order, weighted):
    # Each triple represents exponent*F > intercept + cost*u.
    target = Q(2, 3) + (4 * x0 / 3 - margin if weighted else 0)
    v = (1 - x0) / 3
    extra = max(0, 2 * x1 / 3 - (1 - x1) * y0 / 3)
    constraints = [(order, 1, target - x1),
                   (order - c, sigma, target - Q(2, 3)),
                   (order - h, extra / x1, target - v - extra)]
    return may_exceed(lines, x1, constraints)


def certify(x0, x1, y0, y1, depth=0):
    # z increases in x. At x0, bound its numerator below and denominator above.
    z = (x0 + (1 - x0) * y0**2) / (x0 + (1 - x0) * y1)
    lines = [(0, (1 - x0) * entropy_upper(y1) / 3),
             (log_upper(2 / z), 0),
             (max(0, log_upper(2 / (z + Q(1, 4)))) + 2 * rate,
              (1 - x0) * rate / 3)]
    # The effective gap is increasing in both variables for these parameters.
    # Consequently y0 also gives a lower bound on the reflected half-shell.
    numerator = (2 * x0 * ternary_eigen
                 + (1 - x0) * (2 * y0 * root_cosine - (1 - binary_eigen) / 4))
    denom = x0 + (1 - x0) * y0
    effective_gap = 1 + numerator / denom
    if effective_gap > 0:
        for cosine, cost, _ in sphere_parameters:
            cap_cost = max(0, log_upper(2 * (1 - cosine) / effective_gap))
            lines.append((cap_cost + 2 * cost + ternary_cost,
                          (1 - x0) * (binary_cost + 2 * rate) / 3))
    core_gap = 1 + 2 * core_eigen
    slice_gap = (x0 * core_gap + (1 - x0) * (slice_slope * y0 - slice_offset)) / denom
    # Without a multiplier polynomial its centered kernel still contributes
    # y^2. Bound both reflected shells using the largest possible denominator.
    mean_gap = ((x0 * core_gap + (1 - x1) * y0**2)
                / (x1 + (1 - x1) * (1 - y0)))
    for gap, multiplier_cost in [(slice_gap, slice_cost), (mean_gap, 0)]:
        if gap > 0:
            for cosine, cost, _ in slice_spheres:
                cap_cost = max(0, log_upper(2 * (1 - cosine) / gap))
                lines.append((cap_cost + 2 * cost + core_cost,
                              (1 - x0) * multiplier_cost / 3))
    point = min(slope * x1 + offset for slope, offset in lines)
    if (point <= point_bound
            and not moment_excess(lines, x0, x1, y0, raw_order, False)
            and not moment_excess(lines, x0, x1, y0, weighted_order, True)):
        return 1
    if depth >= 48:
        raise AssertionError(f"unresolved box {x0, x1, y0, y1}")
    if x1 - x0 > y1 - y0:
        mid = (x0 + x1) / 2
        return (certify(x0, mid, y0, y1, depth + 1)
                + certify(mid, x1, y0, y1, depth + 1))
    mid = (y0 + y1) / 2
    return (certify(x0, x1, y0, mid, depth + 1)
            + certify(x0, x1, mid, y1, depth + 1))


if __name__ == "__main__":
    sine_lower = Q("0.9797958")
    assert root_cosine == Q(1, 5) and sine_lower**2 < 1 - root_cosine**2
    a = (1 - sine_lower) / (2 * sine_lower)
    assert log_upper(1 + a) + a * log_upper(1 + 1 / a) < rate
    for cosine, cost, sine_lower in slice_spheres:
        assert sine_lower**2 < 1 - cosine**2
        a = (1 - sine_lower) / (2 * sine_lower)
        assert log_upper(1 + a) + a * log_upper(1 + 1 / a) < cost
    assert 0 <= root_cosine - ternary_eigen < (1 - binary_eigen) / 8
    assert binary_eigen**2 < 4 * binary_radius * (1 - binary_radius)
    assert (ternary_eigen - ternary_radius / 2)**2 < 2 * ternary_radius * (1 - ternary_radius)
    assert entropy_upper(binary_radius) < binary_cost
    assert entropy_upper(ternary_radius) + ternary_radius * log_upper(Q(2)) < ternary_cost
    assert (core_eigen - core_radius / 2)**2 < 2 * core_radius * (1 - core_radius)
    assert entropy_upper(core_radius) + core_radius * log_upper(Q(2)) < core_cost
    assert entropy_upper(slice_radius) + slice_radius * log_upper(Q(2)) < slice_cost
    tangent = Q("0.70")
    assert Q("1.023")**2 * (1 - slice_radius) < 1
    assert Q("0.30")**2 == 2 * slice_radius
    assert slice_slope == 2 * tangent * Q("1.023")
    assert slice_offset == tangent**2 - 2 * tangent * Q("0.30") + slice_slope * slice_radius
    assert slice_slope * slice_radius < slice_offset
    assert 0 <= slice_slope - (1 + 2 * core_eigen) <= slice_offset
    assert h * log_upper(Q(2)) < 1 and c * log_upper(Q(2)) < 2
    small = Q(1, 100)
    cap = small * log_upper(Q(11))
    assert cap < point_bound
    assert small + weighted_order * cap < Q(2, 3) - margin
    leaves = certify(small, Q(1), Q(0), Q(1, 2))
    print(f"{leaves} boxes plus the small-core range certified.")
    print(f"Pointwise {point_bound}, raw order {raw_order}, "
          f"weighted order {weighted_order} with margin {margin}.")
