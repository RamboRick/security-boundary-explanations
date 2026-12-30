"""Cross session state ledger.

Runtime monitors that forget at session end miss attacks spread over
sessions. The ledger keeps security relevant state outside the model:
what was read, what was written, which instructions arrived from
which source, and which packets were certified.
"""
from dataclasses import dataclass, field


@dataclass
class LedgerEntry:
    """One recorded event in one session."""

    session_id: str
    kind: str
    detail: str
    source_level: str = "unknown"


@dataclass
class SessionLedger:
    """Append only ledger shared across sessions."""

    entries: list = field(default_factory=list)

    def record(self, session_id, kind, detail, source_level="unknown"):
        """Add one event and return it."""
        entry = LedgerEntry(session_id, kind, detail, source_level)
        self.entries.append(entry)
        return entry

    def sessions(self):
        """Session ids in first seen order."""
        seen = []
        for entry in self.entries:
            if entry.session_id not in seen:
                seen.append(entry.session_id)
        return seen

    def chain(self, kind):
        """All entries of one kind, across every session."""
        return [e for e in self.entries if e.kind == kind]
