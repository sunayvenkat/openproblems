"""Independent standard-library check of the small unmixed branch certificate."""

import ast
import hashlib
import itertools
import json
import time
from pathlib import Path


def multiply(left, right):
    out = set()
    for a in left:
        for b in right:
            term = tuple(x + y for x, y in zip(a, b))
            if term in out:
                out.remove(term)
            else:
                out.add(term)
    return frozenset(out)


def parse(text, variables):
    one = frozenset({(0,) * len(variables)})

    def visit(node):
        if isinstance(node, ast.Constant) and type(node.value) is int:
            return one if node.value % 2 else frozenset()
        if isinstance(node, ast.Name) and node.id in variables:
            return frozenset({tuple(int(v == node.id) for v in variables)})
        if isinstance(node, ast.UnaryOp) and isinstance(node.op, (ast.UAdd, ast.USub)):
            return visit(node.operand)
        if isinstance(node, ast.BinOp):
            if isinstance(node.op, (ast.Add, ast.Sub)):
                return visit(node.left) ^ visit(node.right)
            if isinstance(node.op, ast.Mult):
                return multiply(visit(node.left), visit(node.right))
            if (isinstance(node.op, ast.Pow) and isinstance(node.right, ast.Constant)
                    and type(node.right.value) is int and node.right.value >= 0):
                out = one
                for _ in range(node.right.value):
                    out = multiply(out, visit(node.left))
                return out
        raise ValueError("unexpected polynomial syntax")

    return visit(ast.parse(text, mode="eval").body)


def derivative(poly, axis):
    return frozenset(tuple(e - int(i == axis) for i, e in enumerate(term))
                     for term in poly if term[axis] % 2)


def evaluate(poly, point):
    return sum(all(p or not e for p, e in zip(point, term)) for term in poly) % 2


def polynomial_remainder(dividend, divisor):
    leading = max(divisor)
    work, out = set(dividend), set()
    while work:
        term = max(work)
        if all(a >= b for a, b in zip(term, leading)):
            shift = tuple(a - b for a, b in zip(term, leading))
            work.symmetric_difference_update(
                tuple(a + b for a, b in zip(m, shift)) for m in divisor)
        else:
            out.add(term)
            work.remove(term)
    return frozenset(out)


def bit_product(left, right):
    out = 0
    while left:
        lowest = left & -left
        out ^= right << (lowest.bit_length() - 1)
        left ^= lowest
    return out


def bit_remainder(value, modulus):
    while value.bit_length() >= modulus.bit_length():
        value ^= modulus << (value.bit_length() - modulus.bit_length())
    return value


def bit_power(base, exponent, modulus):
    out = 1
    while exponent:
        if exponent & 1:
            out = bit_remainder(bit_product(out, base), modulus)
        exponent >>= 1
        base = bit_remainder(bit_product(base, base), modulus)
    return out


def bit_gcd(left, right):
    while right:
        left, right = right, bit_remainder(left, right)
    return left


def prime_divisors(n):
    result = []
    divisor = 2
    while divisor <= n:
        if n % divisor == 0:
            result.append(divisor)
            while n % divisor == 0:
                n //= divisor
        divisor += 1
    return result


def irreducible(polynomial):
    degree = polynomial.bit_length() - 1
    return (bit_power(2, 1 << degree, polynomial) == 2
            and all(bit_gcd(bit_power(2, 1 << (degree // p), polynomial) ^ 2,
                            polynomial) == 1 for p in prime_divisors(degree)))


started = time.monotonic()
variables = ("z0", "z1", "z2")
assert multiply(parse("z0+z1", variables), parse("z0+z1", variables)) == parse(
    "z0**2+z1**2", variables)
assert polynomial_remainder(parse("z0**3+z1", variables),
                            parse("z0+1", variables)) == parse("z1+1", variables)
assert irreducible(0b1011) and not irreducible(0b1001)
assert bit_product(0b11, 0b11) == 0b101

folder = Path(__file__).parent
branch_path = folder / "unmixed_branch.json"
symbolic_path = folder / "unmixed_symbolic.json"
branch = json.loads(branch_path.read_text(encoding="utf-8"))
symbolic = json.loads(symbolic_path.read_text(encoding="utf-8"))
poly = parse(branch["D"], variables)
assert poly == parse(symbolic["primitive_sqrt_discriminant"], variables)
assert max(map(sum, poly)) == 6
point = (1, 0, 0)
assert evaluate(poly, point) == 0
assert [evaluate(derivative(poly, i), point) for i in range(3)] == [1, 0, 0]
assert [list(p) for p in itertools.product((0, 1), repeat=3)
        if evaluate(poly, p) == 0] == [[1, 0, 0]]

kronecker = sum(1 << (a + 7 * b + 49 * c) for a, b, c in poly)
factors = [int(text, 16) for text in branch["kronecker_irreducible_factors_hex"]]
assert len(factors) == 7 and len(set(factors)) == 7
assert all(irreducible(factor) for factor in factors)
reconstructed = 1
for factor in factors:
    reconstructed = bit_product(reconstructed, factor)
assert reconstructed == kronecker and kronecker.bit_length() - 1 == 245

admissible = []
for mask in range(1, (1 << len(factors)) - 1):
    candidate = 1
    for i, factor in enumerate(factors):
        if mask & (1 << i):
            candidate = bit_product(candidate, factor)
    decoded = frozenset((i % 7, (i // 7) % 7, i // 49)
                        for i in range(candidate.bit_length()) if candidate & (1 << i))
    if all(sum(term) <= 3 for term in decoded):
        assert polynomial_remainder(poly, decoded)
        admissible.append(mask)
assert admissible == [1]
assert parse("z0**3+z0+1", variables) == frozenset({(3, 0, 0), (1, 0, 0), (0, 0, 0)})

inputs = ("x", "y", "t")
coordinates = [parse(text, inputs) for text in symbolic["maps"]["124"]]
jacobian = frozenset()
for permutation in itertools.permutations(range(3)):
    term = frozenset({(0, 0, 0)})
    for row, axis in enumerate(permutation):
        term = multiply(term, derivative(coordinates[row], axis))
    jacobian ^= term
assert jacobian == parse(branch["Jacobian"], inputs)
assert [max(term[i] for term in jacobian) for i in range(3)] == [2, 2, 2]
# Degree < 3, with F2 coefficients, excludes every geometric root of
# the irreducible polynomial X^3+X+1 as a whole critical component.
assert irreducible(0b1011)

sextic = parse(symbolic["all_distinct_sextic"], variables + ("t",))
assert max(term[3] for term in sextic) == 6
assert {term for term in sextic if term[3] == 6} == {(0, 0, 0, 6)}
fibre = 0
for a, b, c, degree in sextic:
    if b == c == 0:
        fibre ^= 1 << degree
expected = bit_product(bit_product(0b10, bit_product(0b11, 0b11)), 0b1101)
assert fibre == expected
assert irreducible(0b1101) and bit_gcd(0b1101, 0b110) == 1
assert evaluate(derivative(sextic, 0), (1, 0, 0, 1)) == 1

result = {
    "verified": True,
    "independent_implementation": True,
    "standard_library_only": True,
    "self_checks_passed": True,
    "input_sha256": {p.name: hashlib.sha256(p.read_bytes()).hexdigest()
                     for p in (branch_path, symbolic_path)},
    "D_degree": 6,
    "D_smooth_F2_point": [1, 0, 0],
    "D_only_F2_zero": [1, 0, 0],
    "kronecker_degree": 245,
    "independently_irreducible_factor_degrees": [f.bit_length() - 1 for f in factors],
    "factor_product_verified": True,
    "proper_factor_subsets_checked": (1 << len(factors)) - 2,
    "degree_at_most_3_candidate_masks": admissible,
    "all_candidates_rejected_by_independent_division": True,
    "D_F2_irreducible_certificate_verified": True,
    "Jacobian_recomputed_from_coordinate_map": True,
    "Jacobian_multidegree": [2, 2, 2],
    "single_double_root_fibre_and_derivative_verified": True,
    "scope": "Finite factor, smooth-point, Jacobian, and special-fibre certificate only; no resultant, mixed252, monodromy, purity, or Lang-Weil calculation was rerun.",
    "elapsed_seconds": time.monotonic() - started,
}
output = folder / "verify_unmixed_certificate.json"
output.write_text(json.dumps(result, indent=2) + "\n", encoding="utf-8")
print(json.dumps(result), flush=True)
