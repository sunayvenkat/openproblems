"""Bounded symmetry-restricted attempts at a full finite 151 witness."""

from itertools import product
from pathlib import Path
import hashlib
import json
from math import lcm
import sys
import time

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / ".research-tools/python"))

import numpy as np
from scipy.optimize import Bounds, LinearConstraint, milp
from scipy.sparse import csr_matrix, hstack, vstack

from select_srg1296_profile import gamma, graph6_bytes, symplectic_hadamard, verify_and_analyse


def quadratic(v):
    return sum(((v >> j) & 1) * ((v >> (j + 1)) & 1) for j in (0, 2, 4)) % 2


def pairing(v, w):
    return sum(((v >> j) & 1) * ((w >> (j ^ 1)) & 1) for j in range(6)) % 2


def permutation_order(permutation):
    unseen = set(range(len(permutation)))
    order = 1
    while unseen:
        start = v = min(unseen)
        length = 0
        while v in unseen:
            unseen.remove(v)
            length += 1
            v = int(permutation[v])
        assert v == start
        order = lcm(order, length)
    return order


def isometry(order, h, fixed_count=None):
    vectors = [sum(bit << j for j, bit in enumerate(v)) for v in product((0, 1), repeat=6)
               if quadratic(sum(bit << j for j, bit in enumerate(v))) == 0]
    index = {v: i for i, v in enumerate(vectors)}
    transvections = []
    for w in range(64):
        if quadratic(w) == 1:
            transvections.append(np.array([index[v ^ (w if pairing(v, w) else 0)] for v in vectors]))
    if order == 2:
        permutation = transvections[0]
        assert permutation_order(permutation) == 2
        assert fixed_count is None or np.count_nonzero(permutation == np.arange(36)) == fixed_count
        assert np.array_equal(h[np.ix_(permutation, permutation)], h)
        return permutation
    if order == 3 and fixed_count == 6:
        for first in transvections:
            for second in transvections:
                permutation = first[second]
                if permutation_order(permutation) == 3 and np.count_nonzero(permutation == np.arange(36)) == 6:
                    assert np.array_equal(h[np.ix_(permutation, permutation)], h)
                    return permutation
        raise RuntimeError("No order-three isometry with six fixed points found")
    rng = np.random.default_rng(20261115 + order)
    for _ in range(500):
        permutation = np.arange(36)
        for _ in range(12):
            permutation = transvections[int(rng.integers(len(transvections)))][permutation]
        if permutation_order(permutation) == order:
            assert np.array_equal(h[np.ix_(permutation, permutation)], h)
            return permutation
    raise RuntimeError(f"No order-{order} isometry found")


def orbit_model(adj, permutation, transpose_invariant):
    action = np.array([36 * permutation[a] + permutation[b] for a in range(36) for b in range(36)])
    transpose = np.array([36 * b + a for a in range(36) for b in range(36)])
    assert np.array_equal(adj[np.ix_(action, action)], adj)
    if transpose_invariant:
        assert np.array_equal(adj[np.ix_(transpose, transpose)], adj)
    unseen, orbits = set(range(len(adj))), []
    while unseen:
        stack, orbit = [min(unseen)], set()
        while stack:
            v = stack.pop()
            if v not in orbit:
                orbit.add(v)
                stack.append(int(action[v]))
                if transpose_invariant:
                    stack.append(int(transpose[v]))
        unseen.difference_update(orbit)
        orbits.append(sorted(orbit))
    orbit_id = np.empty(len(adj), dtype=int)
    for j, orbit in enumerate(orbits):
        orbit_id[orbit] = j
    count = len(orbits)
    quotient = np.array([np.bincount(orbit_id[adj[orbit[0]]], minlength=count) for orbit in orbits])
    for v in range(len(adj)):
        assert np.array_equal(np.bincount(orbit_id[adj[v]], minlength=count), quotient[orbit_id[v]])
    rows = np.array([np.bincount(np.array(orbit) // 36, minlength=36) for orbit in orbits]).T
    columns = np.array([np.bincount(np.array(orbit) % 36, minlength=36) for orbit in orbits]).T
    if transpose_invariant:
        assert np.array_equal(rows, columns)
    return orbits, orbit_id, csr_matrix(quotient), csr_matrix(np.vstack([rows, columns]))


def main():
    h = symplectic_hadamard()
    adj = gamma(h)
    digest = hashlib.sha256(graph6_bytes(adj)).hexdigest()
    assert digest == "ea647de0a9ac4ea7d0b27b5b55fc9ecd4e90eccd3d51ff1d4c1a2ccc39f884c2"
    out = Path(__file__).with_name("srg_symmetry_profiles.json")
    records = []
    profiles = [(7, None, True, 70, 12, 14), (3, None, True, 68, 12, 9),
                (7, None, True, 70, 12, None), (7, None, True, 36, 8, None),
                (3, None, True, 68, 12, None), (3, 6, False, 68, 12, None),
                (2, 16, True, 68, 12, None)]
    for order, fixed_count, transpose_invariant, weight, cap, doubled in profiles:
        started = time.monotonic()
        permutation = isometry(order, h, fixed_count)
        orbits, orbit_id, quotient, rows = orbit_model(adj, permutation, transpose_invariant)
        count = len(orbits)
        sizes = np.array([len(orbit) for orbit in orbits])
        identity = csr_matrix(np.eye(count))
        degree = hstack([quotient + (weight - cap) * identity, quotient], format="csr")
        relation = hstack([-identity, identity], format="csr")
        grid = hstack([rows, rows], format="csr")
        if doubled is None:
            totals = csr_matrix(np.array([np.r_[sizes, sizes]]))
            targets = [weight]
        else:
            totals = csr_matrix(np.array([np.r_[sizes, np.zeros(count)], np.r_[np.zeros(count), sizes]]))
            targets = [weight - doubled, doubled]
        constraint = vstack([degree, relation, grid, totals], format="csr")
        lower = np.r_[np.full(2 * count + rows.shape[0], -np.inf), targets]
        upper = np.r_[np.full(count, weight), np.zeros(count), np.full(rows.shape[0], cap), targets]
        result = milp(np.zeros(2 * count), integrality=np.ones(2 * count),
                      bounds=Bounds(np.zeros(2 * count), np.ones(2 * count)),
                      constraints=LinearConstraint(constraint, lower, upper),
                      options={"time_limit": 45.0, "mip_rel_gap": 0.0})
        record = {"isometry_order": order, "domain_permutation": permutation.tolist(),
                  "fixed_domain_points": int(np.count_nonzero(permutation == np.arange(36))),
                  "transpose_invariance": transpose_invariant, "orbit_count": count,
                  "weight": weight, "doubled": doubled, "clique_free_bound": cap, "source_graph6_sha256": digest,
                  "solver_status": int(result.status), "solver_message": str(result.message),
                  "seconds": time.monotonic() - started, "candidate": None,
                  "scope": "One symmetry-restricted profile; no unrestricted infeasibility conclusion."}
        if result.x is not None:
            rounded = np.rint(result.x).astype(np.int64)
            assert np.max(np.abs(rounded - result.x)) < 1e-6
            actual_doubled = int(sizes @ rounded[count:])
            record["candidate"] = verify_and_analyse(
                adj, rounded[:count][orbit_id], rounded[count:][orbit_id],
                selected_count=weight - actual_doubled, doubled_count=actual_doubled,
                clique_free_bound=cap)
        records.append(record)
        out.write_text(json.dumps(records, indent=2) + "\n", encoding="utf-8")
        print(json.dumps({key: record[key] for key in
                          ("isometry_order", "orbit_count", "weight", "doubled", "solver_status", "seconds", "candidate")}), flush=True)


if __name__ == "__main__":
    main()
