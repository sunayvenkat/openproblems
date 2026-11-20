"""Search the Paley-II(17) input with checked finite witness constraints."""

from pathlib import Path
import hashlib
import json
import sys
import time

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / ".research-tools/python"))

import numpy as np
import networkx as nx
from scipy.optimize import Bounds, LinearConstraint, milp
from scipy.sparse import coo_matrix, csr_matrix, hstack, vstack

from select_srg1296_profile import gamma, graph6_bytes, verify_and_analyse
from select_srg_symmetry_profiles import orbit_model, permutation_order


def conditional_clique_cut(adj, chosen, selected, orbit_id, cap):
    selected = list(map(int, selected))
    assert len(selected) == len(set(selected)) and set(selected).issubset(set(chosen))
    required = {int(orbit_id[v]) for v in selected}
    selected_set = set(selected)
    blockers = []
    graph = nx.from_numpy_array(adj[np.ix_(selected, selected)])
    for clique in nx.find_cliques(graph):
        if len(clique) < 2:
            continue
        vertices = [selected[i] for i in clique]
        possible = [int(v) for v in chosen if int(v) not in selected_set and all(adj[v, u] for u in vertices)]
        assert possible, "A claimed clique-free witness has an unblocked maximal clique"
        blocker = min(possible, key=lambda v: (int(orbit_id[v]) not in required, v))
        blockers.append(blocker)
        required.add(int(orbit_id[blocker]))
    count = int(orbit_id.max()) + 1
    coefficients = np.bincount(orbit_id[selected], minlength=count)
    margin = 2 * len(selected) - cap
    assert margin > 0
    first = coefficients.copy()
    first[list(required)] += margin
    row = np.r_[first, coefficients]
    bound = cap + margin * len(required)
    return row, bound, {"witness": selected, "blockers": sorted(set(blockers)),
                        "required_orbits": sorted(required), "margin": margin}


def main():
    conference = np.zeros((18, 18), dtype=np.int64)
    conference[0, 1:] = conference[1:, 0] = 1
    for i in range(17):
        for j in range(17):
            if i != j:
                conference[i + 1, j + 1] = 1 if pow((i - j) % 17, 8, 17) == 1 else -1
    assert np.array_equal(conference @ conference, 17 * np.eye(18, dtype=np.int64))
    identity = np.eye(18, dtype=np.int64)
    h = np.block([[conference + identity, conference - identity],
                  [conference - identity, -conference - identity]])
    assert np.array_equal(h, h.T)
    assert set(np.unique(h)) == {-1, 1}
    assert np.array_equal(h @ h.T, 36 * np.eye(36, dtype=np.int64))
    adj = gamma(h)
    digest = hashlib.sha256(graph6_bytes(adj)).hexdigest()
    assert digest != "ea647de0a9ac4ea7d0b27b5b55fc9ecd4e90eccd3d51ff1d4c1a2ccc39f884c2"
    bits = [int.from_bytes(np.packbits(row, bitorder="little").tobytes(), "little") for row in adj]
    for i in range(1296):
        for j in range(i, 1296):
            assert (bits[i] & bits[j]).bit_count() == (595 if i == j else (274 if adj[i, j] else 272))
    permutation = np.array([18 * half + (0 if point == 0 else 1 + 4 * (point - 1) % 17)
                            for half in range(2) for point in range(18)])
    assert permutation_order(permutation) == 4
    assert np.array_equal(h[np.ix_(permutation, permutation)], h)
    orbits, orbit_id, quotient, rows = orbit_model(adj, permutation, True)
    count = len(orbits)
    sizes = np.array([len(orbit) for orbit in orbits])
    identity = csr_matrix(np.eye(count))
    records = []
    out = Path(__file__).with_name("paley36_conditional_cut_search.json")
    for weight, cap in [(36, 8)]:
        started = time.monotonic()
        degree = hstack([quotient + (weight - cap) * identity, quotient], format="csr")
        relation = hstack([-identity, identity], format="csr")
        grid = hstack([rows, rows], format="csr")
        total = csr_matrix(np.array([np.r_[sizes, sizes]]))
        constraint = vstack([degree, relation, grid, total], format="csr")
        lower = np.r_[np.full(2 * count + rows.shape[0], -np.inf), weight]
        upper = np.r_[np.full(count, weight), np.zeros(count), np.full(rows.shape[0], cap), weight]
        record = {"source": "Gamma(Paley-II(17))", "graph6_sha256": digest,
                  "all_srg_pairs_checked": 840456, "isometry_order": 4,
                  "transpose_invariance": True, "orbit_count": count,
                  "weight": weight, "clique_free_bound": cap,
                  "rounds": [], "candidate": None,
                  "scope": "One symmetry-restricted family, with arbitrary one-or-two positive weights."}
        previous_seconds = 0.0
        if out.exists():
            previous = json.loads(out.read_text(encoding="utf-8"))
            assert len(previous) == 1
            record = previous[0]
            assert record["graph6_sha256"] == digest and record["weight"] == weight
            assert record["clique_free_bound"] == cap and record["candidate"] is None
            previous_seconds = record.get("seconds", 0.0)
            for past in record["rounds"]:
                if "verified_source_independent_set" in past:
                    vertices = past["verified_source_independent_set"]
                    assert not np.any(adj[np.ix_(vertices, vertices)])
                    coefficients = np.bincount(orbit_id[vertices], minlength=count)
                    row, bound = np.r_[coefficients, coefficients], cap
                elif "conditional_certificate" in past:
                    certificate = past["conditional_certificate"]
                    vertices = certificate["witness"]
                    blockers = certificate["blockers"]
                    required = certificate["required_orbits"]
                    assert set(orbit_id[vertices + blockers]).issubset(set(required))
                    for clique in nx.find_cliques(nx.from_numpy_array(adj[np.ix_(vertices, vertices)])):
                        if len(clique) >= 2:
                            assert any(all(adj[v, vertices[i]] for i in clique) for v in blockers)
                    coefficients = np.bincount(orbit_id[vertices], minlength=count)
                    margin = 2 * len(vertices) - cap
                    assert margin == certificate["margin"] and margin > 0
                    first = coefficients.copy()
                    first[required] += margin
                    row, bound = np.r_[first, coefficients], cap + margin * len(required)
                else:
                    continue
                constraint = vstack([constraint, csr_matrix(np.array([row]))], format="csr")
                lower, upper = np.r_[lower, -np.inf], np.r_[upper, bound]
        for attempt in range(len(record["rounds"]), 200):
            remaining = 90.0 - previous_seconds - (time.monotonic() - started)
            if remaining <= 0:
                record["conclusion"] = "Total search time reached; no complete candidate."
                break
            result = milp(np.zeros(2 * count), integrality=np.ones(2 * count),
                          bounds=Bounds(np.zeros(2 * count), np.ones(2 * count)),
                          constraints=LinearConstraint(constraint, lower, upper),
                          options={"time_limit": min(30.0, remaining), "mip_rel_gap": 0.0})
            round_record = {"attempt": attempt, "selection_status": int(result.status),
                            "selection_message": str(result.message)}
            record["rounds"].append(round_record)
            if result.x is None:
                record["conclusion"] = "No primal returned; read the scoped solver status."
                break
            rounded = np.rint(result.x).astype(np.int64)
            assert np.max(np.abs(rounded - result.x)) < 1e-6
            x, y = rounded[:count][orbit_id], rounded[count:][orbit_id]
            assert set(np.unique(rounded)) <= {0, 1} and np.all(y <= x)
            w = x + y
            chosen = np.flatnonzero(x)
            assert w.sum() == weight
            assert np.all((adj.astype(np.int64) @ w)[chosen] <= cap)
            assert all(w[a * 36:(a + 1) * 36].sum() <= cap for a in range(36))
            assert all(w[b::36].sum() <= cap for b in range(36))
            core = adj[np.ix_(chosen, chosen)]
            edges = np.argwhere(np.triu(core, 1))
            incidence = coo_matrix((np.ones(2 * len(edges)),
                                    (np.repeat(np.arange(len(edges)), 2), edges.ravel())),
                                   shape=(len(edges), len(chosen))).tocsr()
            independent = milp(-w[chosen].astype(float), integrality=np.ones(len(chosen)),
                               bounds=Bounds(np.zeros(len(chosen)), np.ones(len(chosen))),
                               constraints=LinearConstraint(incidence, -np.inf, np.ones(len(edges))),
                               options={"time_limit": 5.0, "mip_rel_gap": 0.0})
            if independent.x is not None:
                independent_rounded = np.rint(independent.x).astype(np.int64)
                assert np.max(np.abs(independent_rounded - independent.x)) < 1e-6
                selected = chosen[np.flatnonzero(independent_rounded)]
                assert not np.any(adj[np.ix_(selected, selected)])
            else:
                selected = np.array([], dtype=int)
            independent_weight = int(w[selected].sum())
            round_record["independent_weight"] = independent_weight
            if independent_weight > cap:
                picked = sum(1 << int(v) for v in selected)
                available = (1 << 1296) - 1
                for v in selected:
                    available &= ~(bits[int(v)] | (1 << int(v)))
                while available:
                    vertex = (available & -available).bit_length() - 1
                    picked |= 1 << vertex
                    available &= ~(bits[vertex] | (1 << vertex))
                vertices = [v for v in range(1296) if picked & (1 << v)]
                assert all(bits[v] & picked == 0 for v in vertices)
                coefficients = np.bincount(orbit_id[vertices], minlength=count)
                cut = csr_matrix(np.array([np.r_[coefficients, coefficients]]))
                assert (cut @ rounded).item() > cap
                constraint = vstack([constraint, cut], format="csr")
                lower, upper = np.r_[lower, -np.inf], np.r_[upper, cap]
                round_record["verified_source_independent_set"] = vertices
                round_record["action"] = "Added a globally valid independent-set weight constraint."
            else:
                doubled = int(y.sum())
                analysed = verify_and_analyse(adj, x, y, selected_count=weight - doubled,
                                              doubled_count=doubled, clique_free_bound=cap)
                if analysed.get("verified_clique_free_weight_lower_bound", 0) <= cap:
                    record["candidate"] = analysed
                    record["conclusion"] = "Upper-bound certification still required; not a full solution."
                    break
                source_witness = chosen[analysed["clique_free_witness_core_indices"]]
                row, bound, certificate = conditional_clique_cut(adj, chosen, source_witness, orbit_id, cap)
                cut = csr_matrix(np.array([row]))
                assert (cut @ rounded).item() > bound
                constraint = vstack([constraint, cut], format="csr")
                lower, upper = np.r_[lower, -np.inf], np.r_[upper, bound]
                round_record["clique_free_lower_bound"] = analysed["verified_clique_free_weight_lower_bound"]
                round_record["conditional_certificate"] = certificate
                round_record["action"] = "Added a verified conditional clique-free witness constraint."
            records_snapshot = records + [record]
            out.write_text(json.dumps(records_snapshot, indent=2) + "\n", encoding="utf-8")
            print(json.dumps({"weight": weight, "attempt": attempt,
                              "independent_weight": independent_weight,
                              "action": round_record["action"]}), flush=True)
        else:
            record["conclusion"] = "Two hundred rounds reached; no complete candidate."
        record["seconds"] = previous_seconds + time.monotonic() - started
        records.append(record)
        out.write_text(json.dumps(records, indent=2) + "\n", encoding="utf-8")
        print(json.dumps({"weight": weight, "rounds": len(record["rounds"]),
                          "seconds": record["seconds"], "conclusion": record["conclusion"]}), flush=True)


if __name__ == "__main__":
    main()
