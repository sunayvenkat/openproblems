"""Exact necessary-state certificates, not a solution of Erdos 243.

For a primitive periodic numerator sequence modulo p having both a zero
and a nonzero value, a genuine integral orbit must have D != 0 mod p.
Otherwise D stays zero, a later zero C propagates forever, contradicting
the later nonzero C. At C == 0 we allow every next nonzero D; this is a
relaxation, so excluding all its infinite paths is a valid obstruction.
"""

import json
from pathlib import Path


def certificate(name, prime, residues):
    assert prime >= 2 and all(prime % d for d in range(2, int(prime**0.5) + 1))
    assert 0 in residues and any(residues)
    period = len(residues)
    live = {(n, d) for n in range(period) for d in range(1, prime)}
    edges = {}
    for n, d in live:
        j = (n + 1) % period
        if residues[n]:
            q = d * (d + residues[j]) * pow(residues[n], -1, prime) % prime
            edges[n, d] = {(j, q)} if q else set()
        else:
            edges[n, d] = (
                {(j, q) for q in range(1, prime)}
                if (d + residues[j]) % prime == 0
                else set()
            )
    ranks = {}
    height = 0
    while live:
        dead = {v for v in live if not edges[v] & live}
        if not dead:
            return None
        height += 1
        for v in dead:
            ranks[v] = height
        live -= dead
    return {
        "name": name,
        "prime": prime,
        "numerator_residues": residues,
        "ranks": [[ranks[n, d] for d in range(1, prime)] for n in range(period)],
        "states": period * (prime - 1),
        "maximum_rank": height,
    }


def verify(cert):
    """Check the rank certificate by division-free exhaustive transitions."""
    p = cert["prime"]
    c = cert["numerator_residues"]
    ranks = cert["ranks"]
    assert len(c) == len(ranks)
    assert all(len(row) == p - 1 and min(row) > 0 for row in ranks)
    transitions = 0
    for n, row in enumerate(ranks):
        j = (n + 1) % len(c)
        for d in range(1, p):
            for next_d in range(1, p):
                allowed = (
                    (c[n] * next_d - d * (d + c[j])) % p == 0
                    if c[n]
                    else (d + c[j]) % p == 0
                )
                if allowed:
                    assert row[d - 1] > ranks[j][next_d - 1]
                    transitions += 1
    return transitions


def main():
    cases = [
        ("triangular even shift", 2, [0, 1, 1, 0]),
        ("triangular odd shift", 2, [1, 0, 0, 1]),
        ("n^2", 3, [n * n % 3 for n in range(3)]),
        ("n^2+n+1", 7, [(n * n + n + 1) % 7 for n in range(7)]),
        ("n^2+n-1", 11, [(n * n + n - 1) % 11 for n in range(11)]),
        ("3n^2+3n+1", 7, [(3 * n * n + 3 * n + 1) % 7 for n in range(7)]),
    ]
    certificates = []
    for name, p, residues in cases:
        cert = certificate(name, p, residues)
        assert cert is not None, name
        cert["checked_transitions"] = verify(cert)
        certificates.append(cert)
    # A local prime test does not exclude every globally impossible pattern.
    assert certificate("linear control", 7, list(range(7))) is None
    assert sum(c["states"] for c in certificates) == 208
    result = {
        "full_solution": False,
        "scope": "These periodic numerator templates admit no infinite integral coupled orbit.",
        "certificates": certificates,
        "states_checked": sum(c["states"] for c in certificates),
        "transitions_checked": sum(c["checked_transitions"] for c in certificates),
        "linear_control_survives": True,
        "limitation": "Arbitrary slowly varying numerators are not polynomial or periodic templates.",
    }
    output = Path(__file__).with_suffix(".json")
    output.write_text(json.dumps(result, indent=2) + "\n", encoding="utf-8")
    print(json.dumps({k: result[k] for k in ("states_checked", "transitions_checked", "linear_control_survives")}))


if __name__ == "__main__":
    main()
