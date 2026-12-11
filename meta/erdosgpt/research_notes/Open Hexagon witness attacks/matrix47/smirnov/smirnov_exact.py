"""Extract Smirnov's printed APA scheme and certify its exact error tensor.

The paper prints gamma, alpha, beta side by side at x=1/10. The unique
binomial 0.11 means x+x**2. No floating-point approximation is used.
"""

from collections import Counter, defaultdict
from hashlib import sha256
import itertools
import json
from pathlib import Path
import re
import sys


HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[3]
sys.path.insert(0, str(ROOT / ".research-tools/python"))
from pypdf import PdfReader
import sympy as sp


def add(a, b, scale=1):
    out = dict(a)
    for exponent, coefficient in b.items():
        out[exponent] = out.get(exponent, 0) + scale * coefficient
        if not out[exponent]:
            del out[exponent]
    return out


def multiply(a, b):
    out = {}
    for e, c in a.items():
        for f, d in b.items():
            out[e + f] = out.get(e + f, 0) + c * d
    return {e: c for e, c in out.items() if c}


def polynomial(token):
    if token == "0":
        return {}
    sign = -1 if token.startswith("-") else 1
    token = token.lstrip("+-")
    if token == "0.11":
        return {1: sign, 2: sign}
    exponents = {"10": -1, "1": 0, "0.1": 1, "0.01": 2}
    assert token in exponents, token
    return {exponents[token]: sign}


def parse():
    pdf = HERE / "1412.1687.pdf"
    text = "\n".join(page.extract_text(extraction_mode="layout")
                     for page in PdfReader(pdf).pages)
    (HERE / "1412.1687-layout.txt").write_text(text, encoding="utf-8")
    table = text.split("ALGORITHM", 1)[1].split("DISCUSSION", 1)[0]
    terms, rows, number = [], [], 0
    for line in table.splitlines():
        heading = re.fullmatch(r"\s*t\s*=\s*(\d+)\s*", line)
        if heading:
            if number:
                assert len(rows) == 4, (number, rows)
                terms.append([[polynomial(row[4 * f + j])
                               for row in rows for j in range(4)]
                              for f in range(3)])
            number = int(heading[1])
            assert number == len(terms) + 1
            rows = []
            continue
        tokens = line.split()
        if len(tokens) == 12 and all(re.fullmatch(r"-?\d+(?:\.\d+)?", t)
                                     for t in tokens):
            assert number
            rows.append(tokens)
    assert number == 46 and len(rows) == 4
    terms.append([[polynomial(row[4 * f + j])
                   for row in rows for j in range(4)] for f in range(3)])
    assert len(terms) == 46
    nonzero = sum(bool(p) for term in terms for factor in term for p in factor)
    assert nonzero == 352, nonzero
    binomials = [(t + 1, f, i) for t, term in enumerate(terms)
                 for f, factor in enumerate(term)
                 for i, p in enumerate(factor) if len(p) == 2]
    assert binomials == [(46, 0, 6)], binomials
    return terms, sha256(pdf.read_bytes()).hexdigest()


def tensor_error(terms):
    tensor = defaultdict(dict)
    for gamma, alpha, beta in terms:
        for c, g in enumerate(gamma):
            for a, u in enumerate(alpha):
                if not g or not u:
                    continue
                gu = multiply(g, u)
                for b, v in enumerate(beta):
                    if v:
                        key = (c, a, b)
                        tensor[key] = add(tensor[key], multiply(gu, v))
    expected = {(4 * i + k, 4 * i + j, 4 * j + k)
                for i in range(4) for j in range(4) for k in range(4)}
    assert all(tensor.get(key, {}).get(0, 0) == int(key in expected)
               for key in itertools.product(range(16), repeat=3))
    assert all(e >= 0 for p in tensor.values() for e in p)
    for key in expected:
        tensor[key] = add(tensor[key], {0: 1}, -1)
    return {key: p for key, p in tensor.items() if p}


def flatten(error, mode):
    result = [[{} for _ in range(256)] for _ in range(16)]
    others = [i for i in range(3) if i != mode]
    for key, value in error.items():
        result[key[mode]][16 * key[others[0]] + key[others[1]]] = value
    return result


def diagonal_minor(matrix):
    """Find a large induced diagonal of nonzero monomial entries."""
    options = [(r, c) for r in range(16) for c in range(256)
               if len(matrix[r][c]) == 1]
    best = []
    # Each greedy seed gives an independently checkable lower bound, not a
    # maximum-matching claim. Stop once we have a comfortably large minor.
    for first in options:
        chosen = [first]
        for r, c in options:
            if all(not matrix[r][d] and not matrix[s][c] for s, d in chosen):
                chosen.append((r, c))
        if len(chosen) > len(best):
            best = chosen
        if len(best) >= 8:
            break
    assert best
    determinant = {0: 1}
    for r, c in best:
        determinant = multiply(determinant, matrix[r][c])
    assert len(determinant) == 1
    return {"order": len(best), "rows": [r for r, _ in best],
            "columns": [c for _, c in best],
            "diagonal_entries": [matrix[r][c] for r, c in best],
            "determinant": determinant}


if __name__ == "__main__":
    terms, digest = parse()
    error = tensor_error(terms)
    objective = {}
    for p in error.values():
        objective = add(objective, multiply(p, p))
    assert {e: objective.get(e, 0) for e in range(1, 8)} == {
        1: 0, 2: 37, 3: 0, 4: 53, 5: 0, 6: 37, 7: 0}
    certificates = [diagonal_minor(flatten(error, mode)) for mode in range(3)]
    x = sp.Symbol("x")
    ranks_at_one = [sp.Matrix([[sum(p.values()) for p in row]
                              for row in flatten(error, mode)]).rank()
                    for mode in range(3)]
    result = {"source_pdf_sha256": digest, "terms": 46,
              "nonzero_factor_entries": 352,
              "binomial_entry": "gamma[46,2,3]=x+x^2 (one-based)",
              "tensor_order": ["gamma output C_ik", "alpha input A_ij",
                               "beta input B_jk"],
              "nonzero_error_entries": len(error),
              "error_monomials": dict(sorted(Counter(e for p in error.values()
                                                       for e in p).items())),
              "objective_sum_error_squares": objective,
              "flattening_ranks_at_x_1": ranks_at_one,
              "monomial_minor_certificates": certificates}
    (HERE / "factors.json").write_text(json.dumps(terms, indent=2))
    (HERE / "error_tensor.json").write_text(json.dumps([
        {"coordinate": key, "polynomial": p} for key, p in sorted(error.items())
    ], indent=2))
    (HERE / "exact_error_certificate.json").write_text(json.dumps(result, indent=2))
    print(json.dumps(result, indent=2), flush=True)
