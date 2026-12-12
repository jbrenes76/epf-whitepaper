"""Finite EPF scheduling experiment. Python 3.9+, standard library only."""
from functools import lru_cache
from itertools import product
from typing import NamedTuple

CAP, START, FLOOR, BASE, JOB = 12, 9, 2, 1, 3
HORIZON = 12
POLICIES = ("eager", "guard", "repeat", "dark", "reserve", "oracle")


class Score(NamedTuple):
    survived: bool
    jobs: int


def trial(trace, policy):
    """One job offered each slot. Failure stops the run before that slot's job."""
    if policy not in POLICIES:
        raise ValueError(policy)

    @lru_cache(None)
    def best(t, energy):
        if t == len(trace):
            return Score(True, 0)
        available = min(CAP, energy + trace[t]) - BASE
        if available < FLOOR:
            return Score(False, 0)
        # Maximize survival first, then completed work. Only oracle branches.
        options = [False]
        if available - JOB >= FLOOR:
            projected = available - JOB
            if policy == "oracle":
                options.append(True)
            else:
                remaining = len(trace) - t - 1
                lookahead = remaining if policy == "reserve" else min(3, remaining)
                for _ in range(lookahead):
                    forecast = trace[t] if policy == "repeat" else 0
                    projected = min(CAP, projected + forecast) - BASE
                    if projected < FLOOR:
                        break
                options = [policy == "eager" or
                           (policy == "guard" and available - JOB >= FLOOR + 3) or
                           (policy in ("repeat", "dark", "reserve") and projected >= FLOOR)]
        scores = []
        for run in options:
            future = best(t + 1, available - JOB * run)
            scores.append(Score(future.survived, future.jobs + run))
        return max(scores)

    return best(0, START)


def summarize(n=HORIZON):
    totals = {p: [0, 0, 0] for p in POLICIES}
    for trace in product((0, 4), repeat=n):
        for p in POLICIES:
            ok, jobs = trial(trace, p)
            totals[p][0] += ok
            totals[p][1] += jobs
            totals[p][2] += jobs * ok
    return totals


if __name__ == "__main__":
    print("policy,completed_traces,all_jobs,jobs_on_completed_traces")
    for name, counts in summarize().items():
        print(name, *counts, sep=",")
