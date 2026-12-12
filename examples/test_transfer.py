import csv
import unittest
from itertools import permutations
from pathlib import Path

from transfer import CHANNELS, DESIGNS, LOSSES, infer, observe, passes, summarize


class TransferTests(unittest.TestCase):
    def test_inversion_and_identifiability(self):
        wiring = (3, 0, 6, 1, 7, 4, 2, 5)
        for name, design in DESIGNS.items():
            self.assertEqual([len(row) for row in design], [4] * 4)
            for lost in LOSSES:
                records = [(r, observe(wiring, r)) for i, r in enumerate(design)
                           if i not in lost]
                decoder = infer(records)
                identifiable = (not lost or (len(lost) == 1 and
                                (name == "parity" or lost[0] in (0, 3))))
                if identifiable:
                    self.assertEqual(decoder, tuple(wiring.index(i) for i in CHANNELS))
                else:
                    self.assertIsNone(decoder)

    def test_pair_criterion(self):
        for wiring in permutations(CHANNELS):
            self.assertEqual(passes(wiring, CHANNELS), wiring == CHANNELS)

    def test_common_reference_error(self):
        # Fixture exchanges physical sources 0 and 1 during calibration only.
        swap = (1, 0, 2, 3, 4, 5, 6, 7)
        records = [(r, observe(swap, r)) for r in DESIGNS["parity"]]
        decoder = infer(records)
        self.assertEqual(decoder, swap)
        self.assertFalse(passes(CHANNELS, decoder))

    def test_corrupt_measurement(self):
        records = [(r, r) for r in DESIGNS["parity"]]
        r = records[0][0]
        records[0] = (r, r ^ {0})
        self.assertIsNone(infer(records))

    def test_unrelated_calibration(self):
        target = (4, 0, 2, 7, 3, 6, 5, 1)
        design = DESIGNS["parity"][:3]
        successes = []
        for wiring in permutations(CHANNELS):
            records = [(r, observe(wiring, r)) for r in design]
            if passes(target, infer(records)):
                successes.append(wiring)
        self.assertEqual(successes, [target])

    def test_published_transfer_counts(self):
        with Path(__file__).with_name("transfer.csv").open() as f:
            rows = csv.reader(f)
            next(rows)
            expected = {(name, int(k)): list(map(int, v)) for name, k, *v in rows}
        self.assertEqual(summarize(), expected)
