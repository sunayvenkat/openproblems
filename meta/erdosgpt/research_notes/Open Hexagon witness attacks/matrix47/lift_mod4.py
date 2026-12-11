"""Exact first 2-adic lifting equations for the five published F2 schemes.

All 2256 factor entries may change, including entries that are zero modulo 2.
An obstruction excludes integral unramified lifts of this reduction, not complex
rank-47 algorithms in general. Source data and cyclic convention: schemes.json.
"""

import hashlib
import json
from pathlib import Path
import random
import time


HERE = Path(__file__).resolve().parent
NVAR = 47 * 3 * 16
NEQ = 16 ** 3


def bits(number):
    while number:
        bit = number & -number
        yield bit.bit_length() - 1
        number ^= bit


def decode(codes):
    return [[[int(code, 16) >> i & 1 for i in range(16)]
             for code in triple] for triple in codes]


def tensor(factors):
    result = [0] * NEQ
    for a, b, c in factors:
        for i, ai in enumerate(a):
            if not ai:
                continue
            for j, bj in enumerate(b):
                if not bj:
                    continue
                for k, ck in enumerate(c):
                    if ck:
                        result[256 * i + 16 * j + k] += ai * bj * ck
    return result


def target():
    result = [0] * NEQ
    for i in range(4):
        for j in range(4):
            for k in range(4):
                result[256 * (4 * i + j) + 16 * (4 * j + k) + 4 * k + i] = 1
    return result


def jacobian(factors):
    rows = [0] * NEQ
    for t, (a, b, c) in enumerate(factors):
        aa, bb, cc = [[i for i, x in enumerate(v) if x] for v in (a, b, c)]
        for i in range(16):
            mask = 1 << (48 * t + i)
            for j in bb:
                for k in cc:
                    rows[256 * i + 16 * j + k] |= mask
        for j in range(16):
            mask = 1 << (48 * t + 16 + j)
            for i in aa:
                for k in cc:
                    rows[256 * i + 16 * j + k] |= mask
        for k in range(16):
            mask = 1 << (48 * t + 32 + k)
            for i in aa:
                for j in bb:
                    rows[256 * i + 16 * j + k] |= mask
    return rows


def eliminate(rows, rhs):
    basis = {}
    relations = []
    for index, (row, value) in enumerate(zip(rows, rhs)):
        combination = 1 << index
        while row:
            pivot = (row & -row).bit_length() - 1
            if pivot not in basis:
                basis[pivot] = (row, value, combination)
                break
            old_row, old_value, old_combination = basis[pivot]
            row ^= old_row
            value ^= old_value
            combination ^= old_combination
        else:
            relations.append((combination, value))
    return basis, relations


def kernel(basis):
    pivots = sorted(basis, reverse=True)
    answer = []
    for free in range(NVAR):
        if free in basis:
            continue
        vector = 1 << free
        for pivot in pivots:
            if (basis[pivot][0] & vector).bit_count() & 1:
                vector ^= 1 << pivot
        answer.append(vector)
    return answer


def verify_relation(rows, rhs, combination, claimed_rhs):
    total_row = total_rhs = 0
    for index in bits(combination):
        total_row ^= rows[index]
        total_rhs ^= rhs[index]
    assert total_row == 0 and total_rhs == claimed_rhs


def self_check(factors, base, rows):
    rng = random.Random(47)
    for _ in range(2):
        correction = rng.getrandbits(NVAR)
        changed = [[[x + 2 * (correction >> (48 * t + 16 * p + i) & 1)
                     for i, x in enumerate(v)] for p, v in enumerate(triple)]
                   for t, triple in enumerate(factors)]
        changed_tensor = tensor(changed)
        assert all((b - a - 2 * ((row & correction).bit_count() & 1)) % 4 == 0
                   for a, b, row in zip(base, changed_tensor, rows))
    # A one-dimensional toy product 1*1*1 has derivative x+y+z modulo 2.
    toy_basis, toy_relations = eliminate([0b111, 0b111], [0, 1])
    assert len(toy_basis) == 1 and toy_relations == [(0b11, 1)]


def analyze(name, codes):
    started = time.time()
    factors = decode(codes)
    base = tensor(factors)
    goal = target()
    assert all((a - b) % 2 == 0 for a, b in zip(base, goal)), name
    rhs = [((b - a) // 2) & 1 for a, b in zip(base, goal)]
    rows = jacobian(factors)
    self_check(factors, base, rows)
    basis, relations = eliminate(rows, rhs)
    for combination, value in relations:
        verify_relation(rows, rhs, combination, value)
    nullspace = kernel(basis)
    assert len(nullspace) == NVAR - len(basis)
    for vector in nullspace:
        assert all((row & vector).bit_count() % 2 == 0 for row in rows)
    obstructing = [combination for combination, value in relations if value]
    result = {
        "scheme": name,
        "variables": NVAR,
        "equations": NEQ,
        "jacobian_rank": len(basis),
        "kernel_dimension": len(nullspace),
        "cokernel_dimension": len(relations),
        "integral_mod4_lift_exists": not obstructing,
        "obstructing_relation_count": len(obstructing),
        "first_obstruction_equations": list(bits(obstructing[0])) if obstructing else [],
        "variable_index": "48*term+16*factor+coordinate; factor=0,1,2; coordinate=4*i+j",
        "equation_index": "256*a+16*b+c for E_a tensor E_b tensor E_c",
        "seconds": round(time.time() - started, 4),
    }
    if not obstructing:
        solution = 0
        for pivot in sorted(basis, reverse=True):
            row, value, _ = basis[pivot]
            if ((row & solution).bit_count() & 1) ^ value:
                solution ^= 1 << pivot
        assert all(((row & solution).bit_count() & 1) == b
                   for row, b in zip(rows, rhs))
        result["one_correction_hex"] = hex(solution)
    detail = dict(result)
    detail["kernel_basis_hex"] = [hex(v) for v in nullspace]
    detail["cokernel_basis_hex_with_rhs"] = [[hex(v), b] for v, b in relations]
    (HERE / f"{name}_mod4.json").write_text(json.dumps(detail, indent=2) + "\n")
    print(json.dumps({k: v for k, v in result.items()
                      if k != "first_obstruction_equations"}), flush=True)
    return result


if __name__ == "__main__":
    data_path = HERE / "schemes.json"
    data = json.loads(data_path.read_text())
    names = ["C4", "AT47", "KM47", "C3", "C5"]
    results = [analyze(name, data["schemes"][name]) for name in names]
    (HERE / "mod4_summary.json").write_text(json.dumps({
        "source_pdf_sha256": data["source_sha256"],
        "schemes_json_sha256": hashlib.sha256(data_path.read_bytes()).hexdigest(),
        "script_sha256": hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
        "results": results,
    }, indent=2) + "\n")
