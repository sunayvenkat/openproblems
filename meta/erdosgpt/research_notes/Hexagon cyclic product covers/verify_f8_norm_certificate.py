"""Independent finite F2 certificate checker; standard library, no producer imports."""

import ast
import hashlib
import json
import re
import sys
import time
from pathlib import Path


ZERO = frozenset()
ONE = frozenset({(0, 0, 0)})
VARIABLES = [frozenset({tuple(int(i == j) for i in range(3))}) for j in range(3)]


def require(condition, message):
    if not condition:
        raise ValueError(message)


def plus(*polynomials):
    terms = set()
    for polynomial in polynomials:
        terms.symmetric_difference_update(polynomial)
    return frozenset(terms)


def times(left, right):
    terms = set()
    for a in left:
        for b in right:
            exponent = tuple(x + y for x, y in zip(a, b))
            require(sum(exponent) <= 10, "polynomial product exceeds degree10")
            if exponent in terms:
                terms.remove(exponent)
            else:
                terms.add(exponent)
    return frozenset(terms)


def power(polynomial, exponent):
    result = ONE
    for _ in range(exponent):
        result = times(result, polynomial)
    return result


def squared(polynomial):
    result = frozenset(tuple(2 * e for e in monomial) for monomial in polynomial)
    require(all(sum(e) <= 10 for e in result), "square exceeds degree10")
    return result


def parse_polynomial(text):
    def visit(node):
        if isinstance(node, ast.Constant) and type(node.value) is int:
            return ONE if node.value % 2 else ZERO
        if isinstance(node, ast.Name) and node.id in ("z0", "z1", "z2"):
            return VARIABLES[int(node.id[1])]
        if isinstance(node, ast.UnaryOp) and isinstance(node.op, (ast.UAdd, ast.USub)):
            return visit(node.operand)
        if isinstance(node, ast.BinOp):
            if isinstance(node.op, (ast.Add, ast.Sub)):
                return plus(visit(node.left), visit(node.right))
            if isinstance(node.op, ast.Mult):
                return times(visit(node.left), visit(node.right))
            if (isinstance(node.op, ast.Pow) and isinstance(node.right, ast.Constant)
                    and type(node.right.value) is int and 0 <= node.right.value <= 10):
                return power(visit(node.left), node.right.value)
        raise ValueError("unsupported polynomial AST")
    return visit(ast.parse(text, mode="eval").body)


def substitute(polynomial, images):
    result = ZERO
    for monomial in polynomial:
        term = ONE
        for image, exponent in zip(images, monomial):
            term = times(term, power(image, exponent))
        result = plus(result, term)
    return result


def degree(polynomial):
    return max(map(sum, polynomial), default=-1)


def rank(rows, width):
    """Forward row elimination, scanning columns from left to right."""
    matrix = [row for row in rows if row]
    require(all(0 <= row < 1 << width for row in matrix), "row outside rank matrix")
    pivot_row = 0
    for column in range(width):
        pivot = next((j for j in range(pivot_row, len(matrix))
                      if (matrix[j] >> column) & 1), None)
        if pivot is None:
            continue
        matrix[pivot_row], matrix[pivot] = matrix[pivot], matrix[pivot_row]
        for j in range(pivot_row + 1, len(matrix)):
            if (matrix[j] >> column) & 1:
                matrix[j] ^= matrix[pivot_row]
        pivot_row += 1
        if pivot_row == len(matrix):
            break
    return pivot_row


def monomials_through(bound):
    return [(a, b, total - a - b) for total in range(bound + 1)
            for a in range(total + 1) for b in range(total - a + 1)]


def hexadecimal(text, width):
    require(type(text) is str and re.fullmatch(r"0x[0-9a-fA-F]+", text), "invalid hex mask")
    value = int(text, 16)
    require(value < 1 << width, "hex mask outside declared coordinates")
    return value


def selected(mask, width):
    return [j for j in range(width) if (mask >> j) & 1]


def field_multiply(a, b):
    # Convolve coefficients, then reduce theta^3=theta+1.
    coefficients = [0] * 5
    for i in range(3):
        for j in range(3):
            coefficients[i + j] ^= ((a >> i) & 1) * ((b >> j) & 1)
    for i in (4, 3):
        if coefficients[i]:
            coefficients[i] = 0
            coefficients[i - 2] ^= 1
            coefficients[i - 3] ^= 1
    return sum(coefficients[i] << i for i in range(3))


def self_check():
    p, q = parse_polynomial("z0+z1"), parse_polynomial("z0+z2")
    require(times(p, q) == parse_polynomial("z0**2+z0*z1+z0*z2+z1*z2"), "product self-check")
    require(power(p, 2) == squared(p) == parse_polynomial("z0**2+z1**2"), "square self-check")
    require(parse_polynomial("3+z0-z0") == ONE, "coefficient self-check")
    for invalid in ("__import__('os')", "z3", "z0/z1", "z0**-1"):
        try:
            parse_polynomial(invalid)
        except ValueError:
            pass
        else:
            raise ValueError("AST rejection self-check")
    rows = [0b1011, 0b0110, 0b1101]
    span = {0}
    for row in rows:
        span |= {old ^ row for old in tuple(span)}
    require(len(span) == 4 and rank(rows, 4) == 2, "rank self-check")
    require(rank(rows + [0b1000], 4) == 3, "independence self-check")


def verify(folder):
    self_check()
    certificate_path = folder / "f8_global_norm_relations.json"
    input_path = folder / "f8_translate_relations.json"
    certificate = json.loads(certificate_path.read_text(encoding="utf-8"))
    inputs = json.loads(input_path.read_text(encoding="utf-8"))
    order = monomials_through(10)
    require(certificate["polynomial_monomial_order"] == [list(e) for e in order], "monomial order mismatch")
    position = {monomial: i for i, monomial in enumerate(order)}

    def polynomial_mask(text, bound):
        bits = hexadecimal(text, len(order))
        result = frozenset(order[i] for i in selected(bits, len(order)))
        require(degree(result) <= bound, "mask polynomial degree bound")
        return result

    def matrix_rows(columns, row_order):
        location = {e: i for i, e in enumerate(row_order)}
        result = [0] * len(row_order)
        for column, polynomial in enumerate(columns):
            for monomial in polynomial:
                require(monomial in location, "polynomial outside matrix row space")
                result[location[monomial]] |= 1 << column
        return result

    adjugate = list(map(parse_polynomial, (
        "z0**2+z1**2+z1*z2+z2**2", "z0*z1+z2**2", "z0*z2+z1**2+z2**2")))
    norm = parse_polynomial("z0**3+z0*z1**2+z0*z1*z2+z0*z2**2+z1**3+z1*z2**2+z2**3")
    norm_square = squared(norm)
    require(substitute(norm, adjugate) == norm_square, "adjugate norm formula")
    require(all(substitute(a, adjugate) == times(norm, z)
                for a, z in zip(adjugate, VARIABLES)), "adjugate involution formula")

    original = inputs["translated_charts"]
    require(len(original) == 126, "original chart count")
    parsed = [(parse_polynomial(ch["num"]), parse_polynomial(ch["den"])) for ch in original]
    require({(ch["multiplier"], ch["base_chart"]) for ch in original}
            == {(h, j) for h in range(1, 8) for j in range(18)}, "translation descriptors")
    base = {ch["base_chart"]: parsed[i] for i, ch in enumerate(original) if ch["multiplier"] == 1}
    for i, ch in enumerate(original):
        images = [plus(*(VARIABLES[j] for j in range(3)
                         if (field_multiply(ch["multiplier"], 1 << j) >> k) & 1))
                  for k in range(3)]
        require(parsed[i] == tuple(substitute(p, images) for p in base[ch["base_chart"]]),
                f"translated polynomial mismatch at{i}")
        require(all(2 <= sum(e) <= 4 for e in parsed[i][0]), "source numerator degrees")
        require(parsed[i][1] and all(1 <= sum(e) <= 2 for e in parsed[i][1]), "source pole degrees")

    descriptors = certificate["charts"]
    require(len(descriptors) == 252, "descriptor count")
    require(all(type(d["base"]) is int and type(d["inverted"]) is bool for d in descriptors), "descriptor types")
    require({(d["base"], d["inverted"]) for d in descriptors}
            == {(j, inv) for j in range(126) for inv in (False, True)}, "descriptor coverage")
    linear_forms = [plus(*(VARIABLES[j] for j in range(3) if (bits >> j) & 1)) for bits in range(1, 8)]
    charts = []
    for number, descriptor in enumerate(descriptors):
        numerator, denominator = parsed[descriptor["base"]]
        if not descriptor["inverted"]:
            chart_numerator, pole = times(numerator, norm_square), denominator
        else:
            quadratic = frozenset(e for e in denominator if sum(e) == 2)
            linear = plus(denominator, quadratic)
            candidates = [ell for ell in linear_forms if substitute(ell, adjugate) == quadratic]
            require(len(candidates) == 1, f"inverse pole linear form at{number}")
            pole = plus(substitute(linear, adjugate), candidates[0])
            require(plus(substitute(quadratic, adjugate), times(norm, substitute(linear, adjugate)),
                         times(norm, pole)) == ZERO, f"inverse denominator identity at{number}")
            chart_numerator = ZERO
            for exponent in numerator:
                term = substitute(frozenset({exponent}), adjugate)
                chart_numerator = plus(chart_numerator, times(term, power(norm, 4 - sum(exponent))))
        require(degree(chart_numerator) <= 10 and degree(pole) == 2, "reconstructed chart degrees")
        charts.append((chart_numerator, pole))

    groups = certificate["groups"]
    require(len(groups) == 49 and len({pole for _, pole in charts}) == 49, "pole group count")
    grouped_ids, poles = [], []
    for group_number, group in enumerate(groups):
        pole = parse_polynomial(group["pole"])
        ids = group["charts"]
        require(ids == sorted(set(ids)) and ids, f"group{group_number} chart list")
        require(all(type(i) is int and 0 <= i < 252 and charts[i][1] == pole for i in ids), "chart-mask pole membership")
        require(ids == [i for i, ch in enumerate(charts) if ch[1] == pole], "complete pole group membership")
        grouped_ids.extend(ids)
        poles.append(pole)
    require(sorted(grouped_ids) == list(range(252)) and len(set(poles)) == 49, "groups partition charts")

    gm, qm, hm = (monomials_through(d) for d in (5, 6, 3))
    saved = certificate["local_kernel_basis"]
    require(len(saved) == certificate["local_kernel_basis_dimension"] == 1113, "local vector count")
    vectors_by_group = [[] for _ in groups]
    residuals, chart_parities = [], []
    for vector_number, record in enumerate(saved):
        group_number = record["group"]
        require(type(group_number) is int and 0 <= group_number < 49, "local vector group")
        ids = groups[group_number]["charts"]
        chart_bits = hexadecimal(record["charts_hex"], 252)
        chart_ids = selected(chart_bits, 252)
        require(set(chart_ids) <= set(ids), f"local chart mask at{vector_number}")
        g = polynomial_mask(record["g_hex"], 5)
        residual = polynomial_mask(record["Q_hex"], 6)
        combined = plus(*(charts[i][0] for i in chart_ids))
        identity = plus(combined, squared(g), times(g, times(norm, poles[group_number])),
                        times(residual, squared(poles[group_number])))
        require(not identity, f"local polynomial identity{vector_number} failed")
        coordinates = [int(i in chart_ids) for i in ids]
        coordinates += [int(e in g) for e in gm] + [int(e in residual) for e in qm]
        vectors_by_group[group_number].append(sum(bit << i for i, bit in enumerate(coordinates)))
        residuals.append(residual)
        chart_parities.append(len(chart_ids) % 2)

    group_ranks = []
    for number, (group, pole) in enumerate(zip(groups, poles)):
        den = times(norm, pole)
        boundaries = [plus(squared(frozenset({e})), times(frozenset({e}), den)) for e in gm]
        columns = [charts[i][0] for i in group["charts"]] + boundaries
        columns += [times(frozenset({e}), squared(pole)) for e in qm]
        matrix_rank = rank(matrix_rows(columns, order), len(columns))
        nullity = len(columns) - matrix_rank
        basis_rank = rank(vectors_by_group[number], len(columns))
        require(basis_rank == len(vectors_by_group[number]) == nullity == group["kernel_dimension"],
                f"kernel independence/completeness failed at group{number}")
        group_ranks.append({"group": number, "columns": len(columns), "rank": matrix_rank,
                            "nullity": nullity, "saved_basis_rank": basis_rank})

    global_boundaries = [plus(squared(frozenset({e})), times(frozenset({e}), norm)) for e in hm]
    global_columns = residuals + global_boundaries + [norm_square]
    require(certificate["global_equations"] == len(qm) + 1 == 85, "global equation count")
    require(len(certificate["answers"]) == 2
            and {a["m_parity"] for a in certificate["answers"]} == {0, 1}, "two parity answers")
    dual_results = []
    for answer in certificate["answers"]:
        parity = answer["m_parity"]
        require(answer["complementary_relation"] is False, "unexpected positive certificate")
        dual = polynomial_mask(answer["negative_dual_hex"], 6)
        require(answer["negative_dual_monomials"] == [list(e) for e in order if e in dual], "dual display mismatch")
        pairing = lambda polynomial: len(dual & polynomial) % 2
        require(all(pairing(q) == value for q, value in zip(residuals, chart_parities)), "dual local-residual check")
        require(all(pairing(b) == 0 for b in global_boundaries), "dual H-boundary check")
        require(pairing(norm_square) == parity, "dual norm-square check")
        last = chart_parities + [0] * len(hm) + [parity]
        rows = matrix_rows(global_columns, qm) + [sum(value << i for i, value in enumerate(last))]
        span_rank = rank(rows, len(global_columns))
        target_rows = rows[:]
        target_rows[-1] |= 1 << len(global_columns)
        target_rank = rank(target_rows, len(global_columns) + 1)
        require(target_rank == span_rank + 1, "independent global exclusion rank")
        dual_results.append({"m_parity": parity, "local_residual_pairings": len(residuals),
                             "H_monomial_pairings": len(hm), "all_H_degree_bound": 3,
                             "norm_square_pairing": parity, "global_columns": len(global_columns),
                             "span_rank": span_rank, "with_target_rank": target_rank,
                             "negative_dual_verified": True})
    return {"verified": True, "full_solution": False, "self_checks_passed": True,
            "implementation": "independent sparse exponent sets, strict AST, forward row elimination; no producer imports",
            "input_sha256": {p.name: hashlib.sha256(p.read_bytes()).hexdigest() for p in (certificate_path, input_path)},
            "translated_polynomials_checked": 126, "base_input_charts": 18,
            "reconstructed_chart_descriptors": 252, "pole_groups": 49, "monomials_through_degree10": len(order),
            "local_identities_verified": len(saved), "local_bases_independent_and_complete": True,
            "group_ranks": group_ranks, "global_duals": dual_results,
            "limitations": ["The eighteen source base charts are inputs, not re-derived from parametrizations.",
                            "No independent proof of normality, filtered degree/descent, Artin-Schreier geometry, Lang-Weil, or coverage.",
                            "No conclusion resolving the all-order Erdos1192 conjecture."]}


if __name__ == "__main__":
    folder = Path(__file__).parent
    started = time.monotonic()
    try:
        result = verify(folder)
    except Exception as error:
        result = {"verified": False, "full_solution": False,
                  "error_type": type(error).__name__, "error": str(error)}
    result["elapsed_seconds"] = time.monotonic() - started
    (folder / "verify_f8_norm_certificate.json").write_text(
        json.dumps(result, indent=2) + "\n", encoding="utf-8")
    print(json.dumps(result), flush=True)
    sys.exit(0 if result["verified"] else 1)
