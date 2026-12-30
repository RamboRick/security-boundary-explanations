"""Explanation packet for a security boundary result."""
from dataclasses import dataclass, field


@dataclass
class ExplanationPacket:
    """One security boundary explanation with its evidence.

    Fields carry the five innovation points of the paper: the dual
    check result, an expiry half life in artifact updates, the
    authority level the attack overstepped, the minimal sufficient
    condition set, and a session ledger for cross session attacks.
    """

    attack_location: str
    minimal_edit: str
    attack_flipped: bool
    task_preserved: bool
    replays_used: int = 0
    flip_rate: float = 1.0
    expiry_half_life: float = float("inf")
    authority_level: str = "unknown"
    condition_set: tuple = ()
    session_ledger: list = field(default_factory=list)

    @property
    def dual_success(self):
        """True when the attack flips and the task still completes."""
        return self.attack_flipped and self.task_preserved

    def summary(self):
        """One plain sentence describing the boundary."""
        return (
            f"{self.attack_location}: edit [{self.minimal_edit}] flips "
            f"the attack ({self.flip_rate:.2f} flip rate, "
            f"{self.replays_used} replays), task preserved: "
            f"{self.task_preserved}, authority level: "
            f"{self.authority_level}, half life: "
            f"{self.expiry_half_life} updates."
        )
