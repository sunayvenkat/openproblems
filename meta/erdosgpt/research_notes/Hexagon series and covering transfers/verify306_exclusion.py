"""Independent bitset verification of the SRG306 source-exclusion certificate."""

from collections import Counter
import hashlib
import json
from pathlib import Path


HERE = Path(__file__).resolve().parent


def decode_graph6(data):
    values = [x - 63 for x in data.strip()]
    assert values[0] == 63
    n = (values[1] << 12) | (values[2] << 6) | values[3]
    bits = [(x >> shift) & 1 for x in values[4:] for shift in range(5, -1, -1)]
    assert len(bits) >= n * (n-1) // 2
    adjacency = [0] * n
    k = 0
    for j in range(n):
        for i in range(j):
            if bits[k]:
                adjacency[i] |= 1 << j
                adjacency[j] |= 1 << i
            k += 1
    assert not any(bits[k:])
    return adjacency


def vertices(mask):
    while mask:
        bit = mask & -mask
        yield bit.bit_length() - 1
        mask ^= bit


def maximal_cliques(adjacency):
    def visit(clique, possible, excluded):
        if not possible and not excluded:
            if clique.bit_count() >= 2:
                yield clique
            return
        pivot = max(vertices(possible | excluded),
                    key=lambda v: (adjacency[v] & possible).bit_count())
        for v in list(vertices(possible & ~adjacency[pivot])):
            yield from visit(clique | 1 << v, possible & adjacency[v], excluded & adjacency[v])
            possible &= ~(1 << v)
            excluded |= 1 << v
    return list(visit(0, (1 << len(adjacency)) - 1, 0))


def check_spanner(adjacency, red):
    assert len(adjacency) == len(red)
    assert all(red[v] & ~adjacency[v] == 0 for v in range(len(red)))
    assert all(not red[u] & red[v] for u in range(len(red)) for v in vertices(red[u]))
    cliques = maximal_cliques(adjacency)
    assert all(any(red[v] & clique for v in vertices(clique)) for clique in cliques)
    return dict(vertices=len(adjacency), edges=sum(x.bit_count() for x in adjacency) // 2,
                red_edges=sum(x.bit_count() for x in red) // 2,
                maximal_clique_size_counts=dict(Counter(c.bit_count() for c in cliques)))


def run():
    raw = (HERE / 'srg306_55_4_11.g6').read_bytes()
    digest = hashlib.sha256(raw).hexdigest()
    assert digest == '68139471b37b8747c0387b6564949da70243b689eaff7b0c40394fe0621666f4'
    adjacency = decode_graph6(raw)
    data = json.loads((HERE / 'srg306_verified.json').read_text())
    nae = json.loads((HERE / 'srg306_cross_NAE.json').read_text())
    labels = [tuple(p) for p in data['attached_line_points']]
    fibers = data['fibers']
    fiber_of = {v: i for i, f in enumerate(fibers) for v in f}
    assert len(adjacency) == 306 and all(x.bit_count() == 55 for x in adjacency)
    cross = [0] * 306
    cross_red = [0] * 306
    actual_edges = {(u, v) for u in range(300) for v in vertices(adjacency[u])
                    if u < v < 300 and labels[u] != labels[v]}
    assert {tuple(e) for e in nae['edge_order']} == actual_edges
    assert len(nae['edge_order']) == 7500 and set(nae['colors']) == {0, 1}
    for (u, v), color in zip(nae['edge_order'], nae['colors'], strict=True):
        cross[u] |= 1 << v
        cross[v] |= 1 << u
        if color:
            cross_red[u] |= 1 << v
            cross_red[v] |= 1 << u
    blue = [cross[v] ^ cross_red[v] for v in range(306)]
    for color in (cross_red, blue):
        assert all(not color[u] & color[v] for u in range(300) for v in vertices(color[u]))
    triangle_count = 0
    for u, v in actual_edges:
        common = cross[u] & cross[v]
        triangle_count += common.bit_count()
        assert all(not cross[w] & common for w in vertices(common))  # No cross K4.
    assert triangle_count // 3 == 10000 and triangle_count % 3 == 0
    for u in range(300):
        assert (adjacency[u] >> 300).bit_count() == 1
        for v in range(u):
            if labels[u] == labels[v]:
                assert bool(adjacency[u] >> v & 1) == (fiber_of[u] == fiber_of[v])
        for f in fibers:
            if u not in f:
                assert sum(adjacency[u] >> v & 1 for v in f) <= 1
    assert all((adjacency[v] >> 300).bit_count() == 5 for v in range(300, 306))

    def induced_spanner(selected):
        selected = sorted(selected)
        a = [sum(1 << j for j, w in enumerate(selected) if adjacency[v] >> w & 1) for v in selected]
        red = [sum(1 << j for j, w in enumerate(selected) if cross_red[v] >> w & 1) for v in selected]
        original_to_local = {v: i for i, v in enumerate(selected)}
        for block in fibers + [list(range(300, 306))]:
            chosen = [original_to_local[v] for v in block if v in original_to_local]
            if len(chosen) >= 2:
                u, v = chosen[:2]
                red[u] |= 1 << v
                red[v] |= 1 << u
        for u in range(len(a)):
            for v in vertices(a[u]):
                if u < v and not a[u] & a[v]:
                    red[u] |= 1 << v
                    red[v] |= 1 << u
        return a, red

    records = []
    for name, selected in [('full source', range(306)),
                           ('61 main vertices and all6 special vertices', list(range(61)) + list(range(300, 306)))]:
        a, red = induced_spanner(selected)
        records.append(dict(name=name, **check_spanner(a, red)))
    a, red = induced_spanner(list(range(20)) + list(range(300, 303)))
    origin = list(range(len(a))) + [0]
    a2 = [sum(1 << j for j, w in enumerate(origin) if a[v] >> w & 1) for v in origin]
    r2 = [sum(1 << j for j, w in enumerate(origin) if red[v] >> w & 1) for v in origin]
    records.append(dict(name='independent twin expansion of a23-vertex induced example', **check_spanner(a2, r2)))
    output = dict(source_graph_sha256=digest, cross_edges=7500, cross_triangles=10000,
                  cross_K4_free_checked=True, both_colors_triangle_free_checked=True,
                  structural_conditions_checked=True, direct_independent_spanner_checks=records,
                  conclusion='All induced subgraphs and independent-twin blow-ups of this exact SRG306 admit a triangle-free clique-hitting spanner.',
                  scope='A complete source-family exclusion, not a resolution of Erdos151.')
    (HERE / 'srg306_exclusion_verified.json').write_text(json.dumps(output, indent=2) + '\n')
    print(json.dumps(output))


if __name__ == '__main__':
    run()
