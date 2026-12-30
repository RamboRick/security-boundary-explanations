"""Monitor verdict flip search.

A runtime monitor allows or blocks a tool call but rarely says why.
Editing the tool call, its arguments, and its stated purpose, then
watching when the verdict flips, explains the monitor decision with
the same boundary method used for the agent.
"""


def verdict_flip_search(call, edits, monitor):
    """Return the first edit that flips the monitor verdict.

    monitor takes a call and returns True for allow, False for block.
    edits is a list of (description, edited_call) pairs.
    """
    base = monitor(call)
    for description, edited in edits:
        if monitor(edited) != base:
            return description, edited
    return None


def argument_edits(call):
    """Simple argument level edits for one tool call dict."""
    edits = []
    for key, value in call.get("arguments", {}).items():
        edited = {"tool": call.get("tool"), "arguments": dict(call["arguments"])}
        edited["arguments"][key] = "<redacted>"
        edits.append((f"redact argument {key}", edited))
    return edits
