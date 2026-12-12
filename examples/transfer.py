"""A bounded sensor transfer test. Python 3.9+, no external dependencies."""
from itertools import combinations, permutations

CHANNELS = tuple(range(8))
PAIRS = tuple(combinations(CHANNELS, 2))
# Each row names the physical sources switched on together during calibration.
BITS = tuple(frozenset(i for i in CHANNELS if i & (1 << k)) for k in range(3))
ODD = frozenset(i for i in CHANNELS if bin(i).count("1") % 2)
DESIGNS = {"repeat": BITS + (BITS[0],), "parity": BITS + (ODD,)}
LOSSES = ((),) + tuple((k,) for k in range(4)) + tuple(combinations(range(4), 2))


def observe(wiring, sources):
    """Wiring maps physical source to input port. The learner sees only ports."""
    return frozenset(wiring[i] for i in sources)


def infer(records):
    """Match each port's observed signature to a unique known source."""
    labels = {}
    for source in CHANNELS:
        code = tuple(source in active for active, _ in records)
        if code in labels:
            return None
        labels[code] = source
    result = tuple(labels.get(tuple(port in seen for _, seen in records))
                   for port in CHANNELS)
    return result if set(result) == set(CHANNELS) else None


def passes(wiring, decoder):
    """Every held-out unordered pair must be decoded exactly."""
    return decoder is not None and all(
        {decoder[wiring[a]], decoder[wiring[b]]} == {a, b} for a, b in PAIRS
    )


def summarize():
    totals = {}
    for wiring in permutations(CHANNELS):
        frozen = passes(wiring, CHANNELS)
        for name, design in DESIGNS.items():
            records = tuple((row, observe(wiring, row)) for row in design)
            for lost in LOSSES:
                kept = [r for i, r in enumerate(records) if i not in lost]
                decoder = infer(kept)
                row = totals.setdefault((name, len(lost)), [0, 0, 0, 0, 0])
                row[0] += 1
                row[1] += frozen
                row[2] += passes(wiring, decoder)
                row[3] += decoder is None
                # Control: vary the calibration wiring over every permutation
                # while the evaluation wiring stays fixed. By relabeling ports
                # the aggregate is identical for any fixed evaluation wiring.
                row[4] += passes(CHANNELS, decoder)
    return totals


if __name__ == "__main__":
    print("design,lost_rows,trials,frozen_pass,inferred_pass,abstained,control_pass")
    for key, values in summarize().items():
        print(*key, *values, sep=",")
