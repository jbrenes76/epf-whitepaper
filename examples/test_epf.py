import csv
import unittest
from itertools import product
from pathlib import Path

from recovery import recover, counts
from thermo_time import trial, summarize, START, BASE, JOB, FLOOR, CAP


def simulate(trace, actions):
    energy = START
    for h, run in zip(trace, actions):
        energy = min(CAP, energy + h) - BASE - run * JOB
        if energy < FLOOR:
            return False
    return True


class PersistenceTests(unittest.TestCase):
    def test_oracle_against_exhaustive_schedules(self):
        for trace in product((0, 4), repeat=7):
            feasible = [sum(a) for a in product((0, 1), repeat=7) if simulate(trace, a)]
            self.assertEqual(trial(trace, "oracle"), (True, max(feasible)))

    def test_reserve_preserves_feasibility(self):
        for trace in product((0, 4), repeat=12):
            self.assertEqual(trial(trace, "reserve").survived, simulate(trace, [0]*12))

    def test_published_counts(self):
        with Path(__file__).with_name("results.csv").open() as f:
            rows = csv.reader(f)
            next(rows)
            self.assertEqual(summarize(), {p: list(map(int, v)) for p, *v in rows})

    def test_forecast_error(self):
        trace = (0,)*4 + (4, 0, 0, 0)*2
        self.assertEqual(trial(trace, "repeat"), (False, 2))
        self.assertEqual(trial(trace, "dark"), (True, 1))

    def test_boundaries(self):
        self.assertEqual(trial((0,)*7, "reserve"), (True, 0))
        self.assertEqual(trial((0,)*8, "oracle").survived, False)
        self.assertEqual(trial((4,)*12, "reserve"), (True, 7))

    def test_recovery_contract(self):
        for prefix, revoked, changed in product(range(5), (False, True), (False, True)):
            result = recover(prefix, revoked, changed)
            held = prefix < 3 and (revoked or changed)
            self.assertEqual(result.effects, int(not held))
            self.assertEqual(result.status, "held" if held else "recorded")
            self.assertEqual(result.unauthorized, 0)
        self.assertEqual(counts("replay"), (4, 12, 0))
        self.assertEqual(counts("reconcile"), (0, 0, 9))
