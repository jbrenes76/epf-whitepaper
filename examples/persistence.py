"""EPF finite repair model and calibration checks. Run with Python 3.9+."""
from fractions import Fraction
from itertools import combinations
from typing import NamedTuple, Optional

from transfer import BITS, CHANNELS, ODD, infer, observe


class Result(NamedTuple):
    ratio: Optional[Fraction]
    peak_down: int
    restored: int
    final_down: int
    pre_repair_down: tuple


def evaluate(losses, capacity, initial_down=2):
    """Losses occur first. Unused restoration opportunities expire after each step.

    This demand model computes the required number of units before choosing
    an installed population. A trace with peak_down above an installed count
    already fails the service test and does not represent a physical replay.
    """
    losses = tuple(losses)
    capacity = tuple(capacity)
    if not losses or len(losses) != len(capacity):
        raise ValueError("Expected equal nonempty sequences")
    if any(type(x) is not int or x < 0 for x in (*losses, *capacity, initial_down)):
        raise ValueError("Use nonnegative integer counts")

    down, restored = initial_down, 0
    before = []
    for damage, slots in zip(losses, capacity):
        down += damage
        before.append(down)
        used = min(slots, down)
        restored += used
        down -= used
    total = sum(losses)
    ratio = Fraction(sum(capacity), total) if total else None
    return Result(ratio, max(before), restored, down, tuple(before))


def schedules(days, losses, limit):
    """All ordered integer allocations, once per distinct timing pattern."""
    if days == 0:
        if losses == 0:
            yield ()
        return
    lo = max(0, losses - limit * (days - 1))
    for first in range(lo, min(losses, limit) + 1):
        for tail in schedules(days - 1, losses - first, limit):
            yield (first,) + tail


def study():
    """Eight losses over eight days with two units already unavailable."""
    for limit in range(1, 5):
        traces = list(schedules(8, 8, limit))
        for slots in (1, 2, 3, 4):
            runs = [evaluate(x, (slots,) * 8) for x in traces]
            minimum = 5 + max(r.peak_down for r in runs)
            interrupted = sum(10 - r.peak_down < 5 for r in runs)
            recovered = sum(10 - r.peak_down < 5 <= 10 - r.final_down for r in runs)
            yield (limit, slots, len(runs), interrupted, recovered, minimum)


# Nonadaptive binary calibration designs. Row erasures have known positions.
CALIBRATIONS = (
    BITS,
    BITS + (ODD,),
    BITS + tuple(a ^ b for a, b in combinations(BITS, 2)),
)


def calibration_checks():
    # A different wiring only permutes the port signatures. Check one
    # nonidentity permutation against its inverse for every erasure mask.
    wiring = (3, 0, 6, 1, 7, 4, 2, 5)
    target = tuple(wiring.index(i) for i in CHANNELS)
    for erasures, design in enumerate(CALIBRATIONS):
        for count in range(erasures + 1):
            for lost in combinations(range(len(design)), count):
                records = [(r, observe(wiring, r)) for i, r in enumerate(design)
                           if i not in lost]
                yield erasures, lost, infer(records) == target


if __name__ == "__main__":
    if not all(ok for _, _, ok in calibration_checks()):
        raise SystemExit("Calibration check failed")
    print("max_daily_loss,daily_capacity,traces,interrupted_at_10,"
          "interrupted_then_above_or_at_floor_at_end,min_units")
    for row in study():
        print(*row, sep=",")
