"""Check the infinitesimal gauge span of the five rank-47 F2 schemes.

The calculation uses only integer bit operations. It independently builds the
Jacobian and the infinitesimal GL4^3 and term-rescaling actions. It does not
assert anything about rank-47 schemes with a different reduction.
"""

import json
from pathlib import Path


HERE = Path(__file__).resolve().parent


def bit_positions(value):
    while value:
        low = value & -value
        yield low.bit_length() - 1
        value ^= low


def gf2_rank(vectors):
    basis = {}
    for vector in vectors:
        while vector:
            pivot = vector.bit_length() - 1
            if pivot not in basis:
                basis[pivot] = vector
                break
            vector ^= basis[pivot]
    return len(basis)


def left_unit(matrix, row, column):
    """E_(row,column) times matrix, row-major 16-bit representation."""
    return ((matrix >> (4 * column)) & 15) << (4 * row)


def right_unit(matrix, row, column):
    """Matrix times E_(row,column)."""
    result = 0
    for i in range(4):
        result |= ((matrix >> (4 * i + row)) & 1) << (4 * i + column)
    return result


def jacobian_rows(scheme):
    rows = [0] * 4096
    for term, triple in enumerate(scheme):
        supports = [tuple(bit_positions(matrix)) for matrix in triple]
        for factor in range(3):
            for coordinate in range(16):
                mask = 1 << (48 * term + 16 * factor + coordinate)
                aa, bb, cc = [((coordinate,) if p == factor else supports[p])
                              for p in range(3)]
                for a in aa:
                    for b in bb:
                        for c in cc:
                            rows[256 * a + 16 * b + c] ^= mask
    return rows


def gauge_columns(scheme):
    columns = []
    # Multiplying two factors of an individual term by inverse units.
    for term, (a, b, c) in enumerate(scheme):
        columns.append((a | (b << 16)) << (48 * term))
        columns.append((a | (c << 32)) << (48 * term))
    # P*A*Q^-1, Q*B*R^-1, R*C*P^-1; minus equals plus over F2.
    for group in range(3):
        for row in range(4):
            for column in range(4):
                vector = 0
                for term, (a, b, c) in enumerate(scheme):
                    if group == 0:
                        delta = (left_unit(a, row, column)
                                 | (right_unit(c, row, column) << 32))
                    elif group == 1:
                        delta = (right_unit(a, row, column)
                                 | (left_unit(b, row, column) << 16))
                    else:
                        delta = ((right_unit(b, row, column) << 16)
                                 | (left_unit(c, row, column) << 32))
                    vector |= delta << (48 * term)
                columns.append(vector)
    return columns


def check(scheme):
    assert len(scheme) == 47
    rows = jacobian_rows(scheme)
    gauges = gauge_columns(scheme)
    assert len(gauges) == 142
    # Every listed gauge direction must annihilate every tensor coefficient.
    assert all((row & gauge).bit_count() % 2 == 0
               for row in rows for gauge in gauges)
    rank_j = gf2_rank(rows)
    rank_g = gf2_rank(gauges)
    tensor_columns = []
    for a, b, c in scheme:
        column = 0
        for i in bit_positions(a):
            for j in bit_positions(b):
                for k in bit_positions(c):
                    column |= 1 << (256 * i + 16 * j + k)
        tensor_columns.append(column)
    rank_terms = gf2_rank(tensor_columns)
    return {"variables": 2256, "jacobian_rank": rank_j,
            "kernel_dimension": 2256 - rank_j,
            "gauge_columns": len(gauges), "gauge_rank": rank_g,
            "gauge_equals_kernel": rank_g == 2256 - rank_j,
            "rank_one_tensor_span_rank": rank_terms}


def self_check():
    # Verify the elementary matrix actions against literal multiplication.
    test = 0x69A5
    for row in range(4):
        for column in range(4):
            expected_left = sum(((test >> (4 * column + j)) & 1)
                                << (4 * row + j) for j in range(4))
            expected_right = sum(((test >> (4 * i + row)) & 1)
                                 << (4 * i + column) for i in range(4))
            assert left_unit(test, row, column) == expected_left
            assert right_unit(test, row, column) == expected_right


if __name__ == "__main__":
    self_check()
    data = json.loads((HERE / "schemes.json").read_text(encoding="utf-8"))
    results = {}
    for name, codes in data["schemes"].items():
        scheme = [tuple(int(matrix, 16) for matrix in triple) for triple in codes]
        results[name] = check(scheme)
        assert results[name]["gauge_equals_kernel"]
        assert results[name]["rank_one_tensor_span_rank"] == 47
        print(name, json.dumps(results[name]), flush=True)
    (HERE / "gauge_span_results.json").write_text(
        json.dumps(results, indent=2) + "\n", encoding="utf-8")
