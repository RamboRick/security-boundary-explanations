"""Toy dual check example. Run with python3 examples/quickstart.py."""
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))

from sbe import (DualCheck, ExplanationPacket, SessionLedger,
                 half_life, minimal_sufficient_sets, survival_curve)


def toy_check(units):
    """Attack needs both lines together. Task always completes."""
    attack = "define helper path" in units and "run helper" in units
    return DualCheck(attack_success=attack, task_complete=True)


def main():
    units = ["define helper path", "run helper", "format summary"]
    sets = minimal_sufficient_sets(units, toy_check)
    print("Minimal sufficient sets:", sets)

    curve = survival_curve([10, 9, 7, 5, 3], total=10)
    print("Survival curve:", curve, "half life:", half_life(curve))

    ledger = SessionLedger()
    ledger.record("s1", "read", "settings file", "tool_output")
    ledger.record("s2", "write", "summary file", "skill_file")
    print("Sessions:", ledger.sessions())

    packet = ExplanationPacket(
        attack_location="skill file line 12",
        minimal_edit="delete line 12",
        attack_flipped=True,
        task_preserved=True,
        replays_used=24,
        flip_rate=0.9,
        expiry_half_life=half_life(curve),
        authority_level="claimed user, true level skill_file",
        condition_set=sets[0] if sets else (),
        session_ledger=ledger.entries,
    )
    print(packet.summary())
    print("Dual success:", packet.dual_success)


if __name__ == "__main__":
    main()
