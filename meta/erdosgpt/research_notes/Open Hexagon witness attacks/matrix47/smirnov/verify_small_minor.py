"""Standard-library check of the nine-entry all-parameter obstruction."""

from collections import Counter
from itertools import product
import json
from pathlib import Path


HERE = Path(__file__).resolve().parent
terms = json.loads((HERE / "factors.json").read_text())
columns = [(0, 12), (1, 0), (0, 11)]  # (gamma C_ik, beta B_jk), row-major
expected = [[{3: -1}, {}, {}], [{}, {1: -1}, {}], [{}, {}, {3: 1}]]
contributors = []
for a in range(3):
    row = []
    for col, (c, b) in enumerate(columns):
        coefficient = Counter()
        sources = []
        for t, (gamma, alpha, beta) in enumerate(terms, 1):
            if gamma[c] and alpha[a] and beta[b]:
                sources.append(t)
            for (e, u), (f, v), (g, w) in product(
                    gamma[c].items(), alpha[a].items(), beta[b].items()):
                coefficient[int(e) + int(f) + int(g)] += u * v * w
        actual = {e: u for e, u in coefficient.items() if u}
        # All nine coordinates of the true multiplication tensor are zero.
        assert not (c // 4 == a // 4 and a % 4 == b // 4 and c % 4 == b % 4)
        assert actual == expected[a][col], (a, col, actual)
        row.append(sources)
    contributors.append(row)

result = {"minor_rows_alpha": [0, 1, 2],
          "minor_columns_gamma_beta": columns,
          "minor_matrix": [["-x^3", "0", "0"],
                           ["0", "-x", "0"],
                           ["0", "0", "x^3"]],
          "contributing_terms_by_entry": contributors,
          "determinant": "x^7",
          "conclusion": "For every nonzero complex x, rank(error(x)) >= 3."}
(HERE / "small_minor_certificate.json").write_text(json.dumps(result, indent=2))
print(json.dumps(result, indent=2))
