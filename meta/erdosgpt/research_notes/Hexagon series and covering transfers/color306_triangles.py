"""Find, then directly verify, a NAE coloring of the source cross-graph triangles.

A timeout is unknown, never an unsatisfiability certificate.
"""

from collections import Counter
from itertools import combinations
import json
from pathlib import Path
import random
import time

from check306_spanner import CLASS, DATA, HERE, SOURCE


def run(seconds=45):
    edges = sorted((min(u, v), max(u, v)) for u, v in SOURCE.edges()
                   if u < 300 and v < 300 and CLASS[u] != CLASS[v])
    index = {e: i for i, e in enumerate(edges)}
    cross = {v: set() for v in range(300)}
    for u, v in edges:
        cross[u].add(v)
        cross[v].add(u)
    triangles = [tuple(index[tuple(sorted(e))] for e in ((u, v), (u, w), (v, w)))
                 for u, v in edges for w in cross[u] & cross[v] if w > v]
    incident = [[] for _ in edges]
    for i, triangle in enumerate(triangles):
        for v in triangle:
            incident[v].append(i)
    assert len(edges) == 7500 and len(triangles) == 10000
    assert Counter(map(len, incident)) == {4: 7500}
    rng = random.Random(20261115151)
    deadline = time.monotonic() + seconds
    started = time.monotonic()
    best = len(triangles)
    flips = 0
    restarts = 0
    witness = None
    while time.monotonic() < deadline and witness is None:
        colors = [rng.randrange(2) for _ in edges]
        totals = [sum(colors[v] for v in t) for t in triangles]
        bad = {i for i, s in enumerate(totals) if s in (0, 3)}
        # Sparse set with constant-time selection, insertion and removal.
        bad_list = list(bad)
        positions = {v: i for i, v in enumerate(bad_list)}
        for _ in range(300000):
            if not bad_list:
                witness = colors
                break
            if flips % 5000 == 0 and time.monotonic() >= deadline:
                break
            clause = bad_list[rng.randrange(len(bad_list))]
            choices = triangles[clause]
            if rng.random() < 0.35:
                variable = rng.choice(choices)
            else:
                scored = []
                for v in choices:
                    delta = 1 - 2 * colors[v]
                    score = sum(int(totals[c] + delta in (0, 3)) - int(totals[c] in (0, 3))
                                for c in incident[v])
                    scored.append((score, rng.random(), v))
                variable = min(scored)[2]
            delta = 1 - 2 * colors[variable]
            colors[variable] ^= 1
            for c in incident[variable]:
                totals[c] += delta
                now_bad = totals[c] in (0, 3)
                if now_bad and c not in positions:
                    positions[c] = len(bad_list)
                    bad_list.append(c)
                elif not now_bad and c in positions:
                    pos = positions.pop(c)
                    last = bad_list.pop()
                    if pos < len(bad_list):
                        bad_list[pos] = last
                        positions[last] = pos
            flips += 1
            if len(bad_list) < best:
                best = len(bad_list)
        restarts += 1
    record = dict(source=DATA['source'], graph_sha256=DATA['sha256'],
                  variables=len(edges), triangle_constraints=len(triangles),
                  incidence_degree_histogram=dict(Counter(map(len, incident))),
                  flips=flips, restarts=restarts, best_unsatisfied=best,
                  elapsed_seconds=time.monotonic() - started,
                  outcome='verified_coloring' if witness is not None else 'unknown')
    if witness is not None:
        assert all(len({witness[v] for v in t}) == 2 for t in triangles)
        record['edge_order'] = edges
        record['colors'] = witness
        record['direct_constraint_verification'] = True
    (HERE / 'srg306_cross_NAE.json').write_text(json.dumps(record, indent=2) + '\n')
    print(json.dumps({k: v for k, v in record.items() if k not in ('edge_order', 'colors')}))


if __name__ == '__main__':
    run()
