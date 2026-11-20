"""Rebuild Hexagon 2610.00194 Construction 5.1 and verify its exact fiber structure.

This prepares source-verified data. It does not search for a 151 counterexample.
"""

from collections import Counter, defaultdict
import hashlib
from itertools import product
import json
from pathlib import Path


HERE = Path(__file__).resolve().parent


def normalize(v):
    inverse = pow(next(x for x in v if x % 5), -1, 5)
    return tuple(x * inverse % 5 for x in v)


def polar(y, z):
    return (2*y[0]*z[0] + y[1]*z[2] + y[2]*z[1]
            + y[3]*z[4] + y[4]*z[3]) % 5


def build():
    points = sorted((0,)*i + (1,) + tail
                    for i in range(5) for tail in product(range(5), repeat=4-i))
    nonsquare = [y for y in points if (y[0]**2 + y[1]*y[2] + y[3]*y[4]) % 5 in (2, 3)]
    line = sorted([normalize((0, 1, 0, t, 0)) for t in range(5)] + [(0, 0, 0, 1, 0)])
    assert len(points) == 781 and len(nonsquare) == 300 and len(line) == 6
    attached = [normalize((0, y[4], 0, -y[2], 0)) for y in nonsquare]
    fibers = [min(normalize(tuple(y[i] + t*p[i] for i in range(5))) for t in range(5))
              for y, p in zip(nonsquare, attached)]
    adjacency = [0] * 306
    for j in range(306):
        for i in range(j):
            if j < 300:
                edge = ((attached[i] != attached[j] and polar(nonsquare[i], nonsquare[j]) == 0)
                        or fibers[i] == fibers[j])
            elif i < 300:
                edge = attached[i] == line[j - 300]
            else:
                edge = True
            if edge:
                adjacency[i] |= 1 << j
                adjacency[j] |= 1 << i
    assert all(row.bit_count() == 55 for row in adjacency)
    for j in range(306):
        for i in range(j):
            assert (adjacency[i] & adjacency[j]).bit_count() == (4 if adjacency[i] >> j & 1 else 11)
    groups = defaultdict(list)
    for i, f in enumerate(fibers):
        groups[f].append(i)
    assert len(groups) == 60 and all(len(f) == 5 for f in groups.values())
    assert set(Counter(attached).values()) == {50}
    for f in groups.values():
        assert all((adjacency[v] & sum(1 << u for u in f)).bit_count() == 4 for v in f)
    fs = list(groups.values())
    for j, f in enumerate(fs):
        for g in fs[:j]:
            if attached[f[0]] != attached[g[0]]:
                gm = sum(1 << u for u in g)
                fm = sum(1 << u for u in f)
                assert all((adjacency[v] & gm).bit_count() == 1 for v in f)
                assert all((adjacency[v] & fm).bit_count() == 1 for v in g)
    bits = [adjacency[i] >> j & 1 for j in range(306) for i in range(j)]
    bits.extend([0] * (-len(bits) % 6))
    g6 = bytes([126, 63, 67, 113] + [63 + sum(bits[k+t] << (5-t) for t in range(6))
                                    for k in range(0, len(bits), 6)]) + b'\n'
    digest = hashlib.sha256(g6).hexdigest()
    assert digest == '68139471b37b8747c0387b6564949da70243b689eaff7b0c40394fe0621666f4'
    (HERE / 'srg306_55_4_11.g6').write_bytes(g6)
    record = {
        'source': 'https://hexagonmath.org/2610.00194v1',
        'construction': '5.1, independently rebuilt from the mathematical rule',
        'n': 306, 'degree': 55, 'lambda': 4, 'mu': 11,
        'sha256': digest, 'matches_paper_graph6_sha256': True,
        'fiber_structure_checked': '60 K5 fibers; perfect matchings across distinct attached classes',
        'vertices': nonsquare + line, 'attached_line_points': attached,
        'fibers': list(groups.values()),
        'scope': 'Exact source/structure verification only. No independence upper bound or 151 witness.',
    }
    (HERE / 'srg306_verified.json').write_text(json.dumps(record, indent=2) + '\n')
    print(json.dumps({k: v for k, v in record.items()
                      if k not in ('vertices', 'attached_line_points', 'fibers')}))


if __name__ == '__main__':
    build()
