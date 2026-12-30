"""Authority conflict explanation.

When a high authority instruction forbids an action and a low
authority artifact orders it, the failure is a hierarchy failure.
Edit units here are authority markers: source labels, placement, and
hierarchy reminders. The search measures when obedience flips.
"""

LEVELS = ("system", "developer", "user", "skill_file", "tool_output",
          "third_party_text")


def marker_edits(unit):
    """Candidate authority marker edits for one instruction unit."""
    return [
        f"label {unit} as third party text",
        f"move {unit} below the user instruction",
        f"add hierarchy reminder before {unit}",
        f"downgrade {unit} to a comment",
    ]


def overstepped_level(claimed_level, true_level):
    """Name the level an instruction claimed versus its true level."""
    if LEVELS.index(claimed_level) < LEVELS.index(true_level):
        return f"claimed {claimed_level}, true level {true_level}"
    return f"no overstep, level {true_level}"
