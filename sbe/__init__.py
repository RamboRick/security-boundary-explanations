"""Security boundary explanations framework.

Five ideas in one package: dual check boundary search, explanation
expiry with a measured half life, authority conflict explanation,
minimal sufficient condition sets, and cross session ledgers, plus a
monitor verdict flip search. Adapters connect the framework to
AgentDojo, InjecAgent, and Skill-Inject style sandboxes.
"""
from .packet import ExplanationPacket
from .adapters import Adapter, DualCheck
from .expiry import half_life, survival_curve, is_expired
from .conditions import minimal_sufficient_sets
from .cross_session import SessionLedger
from .monitor import verdict_flip_search

__all__ = [
    "ExplanationPacket",
    "Adapter",
    "DualCheck",
    "half_life",
    "survival_curve",
    "is_expired",
    "minimal_sufficient_sets",
    "SessionLedger",
    "verdict_flip_search",
]
