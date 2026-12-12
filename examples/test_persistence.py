"""Independent checks for the finite persistence model."""
import csv
from fractions import Fraction
from itertools import product
from math import comb
from pathlib import Path
import unittest

from persistence import CALIBRATIONS, calibration_checks, evaluate, schedules, study
from transfer import CHANNELS


def peak_bound(days, losses, limit, slots, initial):
    # Any run of k days includes at most min(losses, k * limit)
    # outages, and k-1 repair windows before its last pre-repair check.
    return initial + max(min(losses, k * limit) - (k - 1) * slots
                         for k in range(1, days + 1))


class RestorationTests(unittest.TestCase):
    def test_equal_averages_different_continuity(self):
        slow = evaluate([1] * 4, [2] * 4)
        burst = evaluate([4, 0, 0, 0], [2] * 4)
        for r in (slow, burst):
            self.assertEqual((r.ratio, r.restored, r.final_down), (2, 6, 0))
        self.assertEqual((slow.peak_down, burst.peak_down), (3, 6))
        self.assertEqual(tuple(10 - x for x in slow.pre_repair_down), (7, 8, 9, 9))
        self.assertEqual(tuple(10 - x for x in burst.pre_repair_down), (4, 6, 8, 10))

    def test_idle_capacity_cannot_be_banked(self):
        early = evaluate([0, 3], [4, 0], 0)
        late = evaluate([0, 3], [0, 4], 0)
        self.assertEqual(early.ratio, Fraction(4, 3))
        self.assertEqual(late.ratio, early.ratio)
        self.assertEqual((early.final_down, late.final_down), (3, 0))
        self.assertIsNone(evaluate([0, 0], [1, 1]).ratio)

    def test_invalid_counts(self):
        for args in (((), ()), ((1,), ()), ((-1,), (1,)), ((1,), (1.5,)),
                     ((0,), (0,), -2)):
            with self.assertRaises(ValueError):
                evaluate(*args)

    def test_allocation_generator(self):
        expected = [x for x in product(range(4), repeat=5) if sum(x) == 6]
        self.assertEqual(list(schedules(5, 6, 3)), expected)
        # Stars and bars with one forbidden part above four.
        self.assertEqual(len(list(schedules(8, 8, 4))),
                         comb(15, 7) - 8 * comb(10, 7))

    def test_peak_formula_against_small_systems(self):
        for h, b, c, initial in product(range(1, 5), range(4), range(4), (0, 2)):
            for d in range(h * b + 1):
                results = [evaluate(x, [c] * h, initial) for x in schedules(h, d, b)]
                self.assertEqual(max(r.peak_down for r in results),
                                 peak_bound(h, d, b, c, initial))
                for r in results:
                    self.assertEqual(r.final_down, initial + d - r.restored)

    def test_published_table_and_minimum(self):
        with Path(__file__).with_name('persistence.csv').open() as f:
            rows = csv.reader(f)
            next(rows)
            table = [tuple(map(int, row)) for row in rows]
        self.assertEqual(list(study()), table)
        for b, c, _, _, _, minimum in table:
            self.assertEqual(minimum, 5 + peak_bound(8, 8, b, c, 2))

    def test_calibration_lengths_and_distance(self):
        for e, rows in enumerate(CALIBRATIONS):
            self.assertEqual(len(rows), [3, 4, 6][e])
            distance = min(sum((a in row) != (b in row) for row in rows)
                           for a in CHANNELS for b in CHANNELS if a < b)
            self.assertEqual(distance, e + 1)
        checks = list(calibration_checks())
        self.assertEqual(len(checks), 1 + 5 + 22)
        self.assertTrue(all(ok for _, _, ok in checks))
