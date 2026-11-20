"""Exact checks for the coding-energy identity and the XOR/cyclic distinction."""

import json
from pathlib import Path


def xor_energy(a, order, group_size):
    counts = [1] + [0] * (group_size - 1)
    for _ in range(order):
        counts = [sum(counts[x ^ y] for y in a) for x in range(group_size)]
    return sum(c * c for c in counts), counts


def code_weights(a):
    syndromes = [0] * (1 << len(a))
    weights = [0] * (len(a) + 1)
    for mask in range(1 << len(a)):
        if mask:
            bit = mask & -mask
            syndromes[mask] = syndromes[mask ^ bit] ^ a[bit.bit_length() - 1]
        if syndromes[mask] == 0:
            weights[mask.bit_count()] += 1
    return weights


def parity_tuple_counts(n, length):
    # For any fixed support S of weight w, count index words whose odd support
    # is S. Appending an index toggles one coordinate of that support.
    values = [1] + [0] * n
    for _ in range(length):
        values = [(w * values[w - 1] if w else 0)
                  + ((n - w) * values[w + 1] if w < n else 0)
                  for w in range(n + 1)]
    return values


cases = 0
for mask in range(1 << 8):
    a = [x for x in range(8) if mask & (1 << x)]
    weights = code_weights(a)
    for order in range(1, 5):
        energy, _ = xor_energy(a, order, 8)
        tuple_counts = parity_tuple_counts(len(a), 2 * order)
        assert energy == sum(c * d for c, d in zip(weights, tuple_counts))
        cases += 1

affine_checks = []
for dimension in range(1, 5):
    q = 1 << dimension
    a = [q + x for x in range(q)]
    weights = code_weights(a)
    expected = q * (q - 1) * (q - 2) // 24
    actual = weights[4] if len(weights) > 4 else 0
    assert actual == expected
    for order in (2, 3, 4):
        energy, _ = xor_energy(a, order, 2 * q)
        assert energy == q ** (2 * order - 1)
    affine_checks.append({"dimension": dimension, "size": q,
                          "weight_four_words": expected})

a = [0, 1, 2, 4, 8, 15]
xor_e, xor_counts = xor_energy(a, 2, 16)
cyclic_counts = [sum(1 for x in a for y in a if (x + y) % 16 == s)
                 for s in range(16)]
cyclic_holes = [s for s, count in enumerate(cyclic_counts) if count == 0]
assert min(xor_counts) == 2
assert xor_e == 96
assert cyclic_holes == [11, 13]

result = {"energy_identity_cases": cases,
          "affine_fibre_checks": affine_checks,
          "xor_cover_example": {"set": a, "xor_counts": xor_counts,
                                "xor_energy": xor_e,
                                "cyclic_counts": cyclic_counts,
                                "cyclic_holes": cyclic_holes},
          "full_solution": False}
Path(__file__).with_name("coding_energy_checks.json").write_text(
    json.dumps(result, indent=2) + "\n", encoding="utf-8")
print(json.dumps(result))
