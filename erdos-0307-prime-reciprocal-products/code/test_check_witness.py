import subprocess
import sys
import unittest
from fractions import Fraction
from pathlib import Path
from unittest.mock import patch

from check_witness import forced_partner, witness_identities


class WitnessTests(unittest.TestCase):
    def test_forced_partner(self):
        def check():
            self.assertEqual(forced_partner([2, 3, 5]), (31,))
            self.assertEqual(forced_partner([2, 5, 11]), (3, 29))
            for p in ([], [2], [2, 7], [4, 5], [3, 3]):
                with self.subTest(p=p), self.assertRaises(ValueError):
                    forced_partner(p)

        check()
        with patch.dict(sys.modules, {"flint": None}):
            check()
        script = Path(__file__).with_name("check_witness.py")
        command = [sys.executable, str(script), "--p", "2", "3", "5"]
        run = subprocess.run(command, capture_output=True, text=True)
        self.assertEqual(run.returncode, 1, run.stderr)
        self.assertEqual(run.stdout.splitlines(), [
            "Q = 31", "A(P) = M(Q) PASS", "A(Q) = M(P) FAIL", "REJECT",
        ])

    def test_one_way_match(self):
        p, q = [2, 3, 5], [31]
        self.assertEqual(witness_identities(p, q), ((31, 31), (1, 30)))
        self.assertEqual(witness_identities(q, p), ((1, 30), (31, 31)))
        script = Path(__file__).with_name("check_witness.py")
        for left, right, forward, reverse in [
            (p, q, "PASS", "FAIL"),
            (q, p, "FAIL", "PASS"),
            (p, ["0" * 5000 + "31"], "PASS", "FAIL"),
        ]:
            with self.subTest(left=left):
                run = subprocess.run(
                    [sys.executable, script, "--p", *map(str, left), "--q", *map(str, right)],
                    capture_output=True, text=True,
                )
                self.assertEqual(run.returncode, 1, run.stderr)
                self.assertEqual(run.stdout.splitlines(), [
                    f"A(P) = M(Q) {forward}", f"A(Q) = M(P) {reverse}", "REJECT",
                ])

    def test_large_product(self):
        p = [2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41, 43, 47, 53]
        reciprocal_sum = sum(Fraction(1, v) for v in p)
        self.assertGreater(reciprocal_sum.denominator, 2**64)
        self.assertEqual(witness_identities(p, [59]), (
            (reciprocal_sum.numerator, 59), (1, reciprocal_sum.denominator),
        ))

    def test_nonprimes(self):
        for n in (-3, 0, 1, True, 3.0, 4, 49, 561):
            with self.subTest(n=n), self.assertRaisesRegex(ValueError, "prime integer"):
                witness_identities([2], [n])

    def test_prime_and_square_above_32_bits(self):
        prime = 4_294_967_311
        self.assertEqual(witness_identities([2], [prime]), ((1, prime), (1, 2)))
        with self.assertRaisesRegex(ValueError, "prime integer"):
            witness_identities([2], [65_537**2])

    def test_empty_or_repeated(self):
        for p, q, reason in [
            ([], [2], "nonempty"), ([2], [], "nonempty"),
            ([2, 2], [3], "more than once"), ([2], [3, 3], "more than once"),
            ([3, 5], [2, 3], "more than once"),
        ]:
            with self.subTest(p=p, q=q), self.assertRaisesRegex(ValueError, reason):
                witness_identities(p, q)
