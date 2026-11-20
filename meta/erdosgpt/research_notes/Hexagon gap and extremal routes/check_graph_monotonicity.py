"""Bounded exact checks of the standard even-order polarity deletion; no search."""

import itertools
import json
import time
from pathlib import Path


def field_product(a, b, modulus, q):
    out = 0
    while b:
        if b & 1:
            out ^= a
        b >>= 1
        a <<= 1
        if a & q:
            a ^= modulus
    return out


def check(q, modulus):
    # These four small polynomial quotient fields are checked directly:
    # every nonzero element has an inverse, so no assumed irreducibility table.
    mul = lambda a, b: field_product(a, b, modulus, q)
    for a in range(1, q):
        assert sum(mul(a, b) == 1 for b in range(1, q)) == 1
    for a, b, c in itertools.product(range(q), repeat=3):
        assert mul(a, b) == mul(b, a)
        assert mul(mul(a, b), c) == mul(a, mul(b, c))
        assert mul(a, b ^ c) == mul(a, b) ^ mul(a, c)

    points = ([(1, a, b) for a in range(q) for b in range(q)]
              + [(0, 1, a) for a in range(q)] + [(0, 0, 1)])
    absolute = [p for p in points if p[0] ^ p[1] ^ p[2] == 0]
    assert len(absolute) == q + 1
    nucleus = (1, 1, 1)
    assert nucleus not in absolute
    retained = [p for p in points if p not in absolute and p != nucleus]
    assert len(retained) == q * q - 1
    adjacency = [0] * len(retained)
    for i, p in enumerate(retained):
        for j in range(i):
            r = retained[j]
            if mul(p[0], r[0]) ^ mul(p[1], r[1]) ^ mul(p[2], r[2]) == 0:
                adjacency[i] |= 1 << j
                adjacency[j] |= 1 << i
    assert {row.bit_count() for row in adjacency} == {q}
    maximum_codegree = max((adjacency[i] & adjacency[j]).bit_count()
                           for i in range(len(retained)) for j in range(i))
    assert maximum_codegree <= 1
    return {"q": q, "quotient_polynomial_bits": bin(modulus),
            "vertices": len(retained), "degree": q,
            "edges": sum(row.bit_count() for row in adjacency) // 2,
            "maximum_codegree": maximum_codegree, "C4_free": True}


started = time.monotonic()
records = [check(q, modulus) for q, modulus in
           [(2, 0b11), (4, 0b111), (8, 0b1011), (16, 0b10011)]]
result = {"verified": True, "search_or_solver_run": False,
          "construction": "Orthogonal polarity graph minus its absolute line and nucleus",
          "records": records,
          "scope": "Four bounded checks of a known general construction, not nonexistence at q^2, not an infinite drop, and not a solution of Erdos85.",
          "elapsed_seconds": time.monotonic() - started}
Path(__file__).with_suffix(".json").write_text(json.dumps(result, indent=2) + "\n",
                                           encoding="utf-8")
print(json.dumps(result), flush=True)
