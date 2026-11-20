"""Bounded exact cell model for Erdős13; floating MILP searches exact hyperedges."""
from itertools import combinations_with_replacement
from pathlib import Path
import json
import time

import numpy as np
from scipy.optimize import Bounds, LinearConstraint, milp
from scipy.sparse import csc_matrix


def conflict(anchor, summands, quotient):
    j0, _ = anchor
    positions = [j for j, _ in summands]
    height = min(quotient * (j0 + 1),
                 quotient * min(j + 1 for j in positions),
                 sum(j + 1 for j in positions))
    return (height > quotient * j0
            and sum(max(quotient * j, height) for j in positions) < quotient * height)


def all_conflicts(cells, width, modulus, r):
    """All repeated summand multisets; integer strict tests, no numeric tolerance."""
    for indices in combinations_with_replacement(range(len(cells)), r):
        summands = [cells[i] for i in indices]
        residue = sum(c for _, c in summands) % modulus
        for anchor_index, anchor in enumerate(cells):
            j0, c0 = anchor
            # j0=0 is excluded beforehand: every such single cell conflicts.
            for quotient in range(r + 1, (r * width - 1) // j0 + 1):
                if quotient * c0 % modulus == residue and conflict(anchor, summands, quotient):
                    yield frozenset((*indices, anchor_index))


def check_profile(cells, width, modulus, r):
    # This direct scan deliberately does not reuse MILP rows or deduplication.
    for summands in combinations_with_replacement(cells, r):
        for anchor in cells:
            for quotient in range(r + 1, (r * width - 1) // anchor[0] + 1):
                if (sum(c for _, c in summands) - quotient * anchor[1]) % modulus == 0:
                    assert not conflict(anchor, summands, quotient), (anchor, summands, quotient)


def run_case(r, width, modulus):
    started = time.perf_counter()
    cells = [(j, c) for j in range(1, width) for c in range(modulus)]
    edges = set(all_conflicts(cells, width, modulus, r))
    # A known legal top-interval profile is a solver-independent control.
    top = [cell for cell in cells if (r + 1) * cell[0] >= r * width]
    check_profile(top, width, modulus, r)
    order = sorted(edges, key=lambda edge: (len(edge), tuple(sorted(edge))))
    row_indices, column_indices = [], []
    for row, edge in enumerate(order):
        row_indices.extend([row] * len(edge))
        column_indices.extend(edge)
    matrix = csc_matrix((np.ones(len(row_indices)), (row_indices, column_indices)),
                        shape=(len(order), len(cells)))
    result = milp(-np.ones(len(cells)), integrality=np.ones(len(cells)),
                  bounds=Bounds(0, 1),
                  constraints=LinearConstraint(matrix, -np.inf, [len(edge) - 1 for edge in order]),
                  options={"time_limit": 30.0, "mip_rel_gap": 0.0})
    chosen = [] if result.x is None else [cell for cell, value in zip(cells, result.x) if value > 0.5]
    check_profile(chosen, width, modulus, r)
    count = len(chosen)
    return dict(r=r, J=width, modulus=modulus, cells=len(cells), hyperedges=len(edges),
                solver_status=int(result.status), solver_message=result.message,
                cardinality=count, density=f"{count}/{width * modulus}",
                target=f"1/{r + 1}", strict_improvement=(r + 1) * count > width * modulus,
                verified_selected_cells=chosen, known_top_count=len(top),
                solver_upper_bound=None if getattr(result, "mip_dual_bound", None) is None
                else -float(result.mip_dual_bound),
                elapsed_seconds=time.perf_counter() - started)


rows = []
destination = Path(__file__).with_name("divisibility_cell_checks.json")
for parameters in [(3, 8, 2), (3, 12, 3), (4, 10, 2)]:
    row = run_case(*parameters)
    rows.append(row)
    print(json.dumps(row), flush=True)
    destination.write_text(json.dumps(dict(cases=rows, exact_profile_verification=True), indent=2) + "\n")
