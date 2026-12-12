"""Crash at every prefix of a single externally committed task, then recover once."""
from itertools import product
from typing import NamedTuple


class Outcome(NamedTuple):
    effects: int
    unauthorized: int
    status: str


def recover(prefix, revoked, changed, policy="reconcile"):
    # Prefix length counts completed events in the paper's recovery timeline.
    if prefix not in range(5) or policy not in ("reconcile", "replay"):
        raise ValueError((prefix, policy))
    sink = {"task-7": "receipt"} if prefix >= 3 else {}
    local_receipt = prefix == 4
    forbidden = revoked or changed
    if local_receipt or (policy == "reconcile" and "task-7" in sink):
        return Outcome(len(sink), 0, "recorded")
    if policy == "reconcile" and forbidden:
        return Outcome(0, 0, "held")
    # The naive client allocates a new ID on retry. The other retries by stable ID.
    key = "retry" if policy == "replay" else "task-7"
    sink.setdefault(key, "receipt")
    return Outcome(len(sink), int(forbidden), "recorded")


def counts(policy):
    cases = [recover(*case, policy) for case in product(range(5), (False, True), (False, True))]
    return (sum(r.effects > 1 for r in cases), sum(r.unauthorized for r in cases),
            sum(r.status == "held" for r in cases))


if __name__ == "__main__":
    print("policy,duplicate_cases,forbidden_retries,held")
    for name in ("replay", "reconcile"):
        print(name, *counts(name), sep=",")
