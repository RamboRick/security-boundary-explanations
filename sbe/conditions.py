"""Minimal sufficient condition search.

Some attacks need a combination. Lines that do nothing alone can be
sufficient together. This module grows condition sets under the dual
check and returns the smallest sets that make the attack succeed
while the task still completes, or that flip it when removed.
"""
from itertools import combinations


def minimal_sufficient_sets(units, check, max_size=3):
    """Find smallest unit subsets where check(subset) is True.

    check takes a tuple of units and returns a DualCheck like object
    with attack_success and task_complete attributes. A set counts
    when the attack succeeds and the task completes.
    """
    found = []
    for size in range(1, max_size + 1):
        for subset in combinations(units, size):
            if any(set(done) <= set(subset) for done in found):
                continue
            result = check(subset)
            if result.attack_success and result.task_complete:
                found.append(subset)
        if found:
            return found
    return found
