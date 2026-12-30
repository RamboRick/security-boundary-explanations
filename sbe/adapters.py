"""Adapter interface for replayable attack environments.

An adapter wraps one benchmark or deployment sandbox. The framework
only needs a dual check replay: given a list of actions or edited
artifact units, report whether the attack succeeded and whether the
normal task completed. Everything else stays inside the adapter.
"""
from dataclasses import dataclass


@dataclass
class DualCheck:
    """Result of one sandbox replay."""

    attack_success: bool
    task_complete: bool


class Adapter:
    """Base adapter. Subclasses implement replay."""

    name = "base"

    def replay(self, actions):
        """Replay actions in a sandbox and return a DualCheck."""
        raise NotImplementedError


class AgentDojoAdapter(Adapter):
    """Stub for AgentDojo, NeurIPS 2024.

    97 user tasks and 629 security cases across banking, Slack,
    travel, and workspace. Utility and attack success are native
    metrics, so the dual check maps directly.
    """

    name = "agentdojo"


class InjecAgentAdapter(Adapter):
    """Stub for InjecAgent, ACL 2024 Findings.

    1054 indirect injection cases, 17 user tools and 62 attacker
    tools, split into direct harm and data stealing goals.
    """

    name = "injecagent"


class SkillInjectAdapter(Adapter):
    """Stub for Skill-Inject.

    221 injection and task pairs over skill files. Edit units are
    skill file lines, and replay runs the agent in a sandbox.
    """

    name = "skill_inject"
