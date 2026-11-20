"""One bounded scalable-construction model; no claim about arbitrary sets."""
from fractions import Fraction
from itertools import product
from pathlib import Path
import json


def r_sumset(residues, modulus, r):
    full, sums = (1 << modulus) - 1, 1
    for _ in range(r):
        next_sums = 0
        for residue in residues:
            next_sums |= ((sums << residue) | (sums >> (modulus - residue))) & full
        sums = next_sums
    return sums


def profile(residues, modulus, r):
    sums = r_sumset(residues, modulus, r)
    quotient = next(k for k in range(r + 1, r + modulus + 1)
                    if any(sums >> (k * a % modulus) & 1 for a in residues))
    density = Fraction(len(residues) * (quotient - r), modulus * quotient)
    return quotient, density


# Independent direct tuples check the bitset sumsets on every small control.
for modulus in range(2, 6):
    for mask in range(1, 1 << modulus):
        residues = [a for a in range(modulus) if mask >> a & 1]
        for r in range(2, 6):
            expected = {sum(values) % modulus for values in product(residues, repeat=r)}
            assert r_sumset(residues, modulus, r) == sum(1 << a for a in expected)

rows, counterexamples = [], []
for r in range(3, 7):
    best = Fraction(0)
    witness = None
    tested = 0
    for modulus in range(2, 15):
        # The full residue set is the familiar top interval of density1/(r+1).
        assert profile(list(range(modulus)), modulus, r)[1] == Fraction(1, r + 1)
        for mask in range(1, (1 << modulus) - 1):
            residues = [a for a in range(modulus) if mask >> a & 1]
            quotient, density = profile(residues, modulus, r)
            tested += 1
            if density > best:
                best, witness = density, dict(modulus=modulus, residues=residues, first_quotient=quotient)
            if density > Fraction(1, r + 1):
                counterexamples.append(dict(r=r, density=str(density), modulus=modulus,
                                            residues=residues, first_quotient=quotient))
    rows.append(dict(r=r, tested=tested, best_proper_density=str(best),
                     target_density=str(Fraction(1, r + 1)), witness=witness))

# Check the repeated-only countermodel, and explicitly separate mixed sums.
for n in range(1, 201):
    chosen = [a for a in range(n // 2 + 1, n + 1) if not (a % 2 == 0 and 3 * a <= 2 * n)]
    assert all(2 * b % a for a in chosen for b in chosen if a < b)
chosen = [a for a in range(7, 13) if not (a % 2 == 0 and 3 * a <= 24)]
assert chosen == [7, 9, 10, 11, 12] and 7 < min(9, 12) and (9 + 12) % 7 == 0

output = dict(scope='All proper residue subsets, moduli2..14, r3..6; scalable one-interval ansatz only.',
              rows=rows, counterexamples=counterexamples,
              repeated_only_example=dict(N=12, A=chosen, forbidden_mixed_triple=[7, 9, 12]))
Path(__file__).with_name('divisibility_residue_checks.json').write_text(json.dumps(output, indent=2) + '\n')
print(json.dumps(output))
