"""Explanation expiry and half life estimation.

A certified boundary rests on an artifact, a model version, and tool
interfaces that change. Replaying the packet across updates gives a
survival curve. The half life is the number of updates after which
the certified flip holds in only half of cases.
"""


def survival_curve(valid_counts, total):
    """Fraction of explanations still valid after each update."""
    if total <= 0:
        return []
    return [count / total for count in valid_counts]


def half_life(curve):
    """First update index where survival drops to half or below.

    Returns infinity when the curve never drops that far.
    """
    for index, fraction in enumerate(curve):
        if fraction <= 0.5:
            return float(index)
    return float("inf")


def is_expired(packet, updates_since_certified):
    """True when an explanation is past its half life."""
    return updates_since_certified >= packet.expiry_half_life
