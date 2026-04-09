"""
nsigii_never_toy.educational
============================
EducationalIntent and LearningContext — structured wrappers
that contextualise every NSIGII action within the curriculum.
"""

from __future__ import annotations
from dataclasses import dataclass, field
from typing import List, Dict, Any, Optional
import time


@dataclass
class LearningContext:
    """
    Captures the educational context of an NSIGII interaction.

    Attributes
    ----------
    subject      : The topic being studied (e.g. "IoT sensing policy")
    level        : Beginner / Intermediate / Advanced / Research
    institution  : Optional institutional affiliation
    objectives   : List of learning objectives this interaction serves
    """
    subject     : str
    level       : str = "Intermediate"
    institution : Optional[str] = None
    objectives  : List[str] = field(default_factory=list)

    def add_objective(self, objective: str) -> "LearningContext":
        self.objectives.append(objective)
        return self

    def summary(self) -> str:
        objs = "; ".join(self.objectives) if self.objectives else "unspecified"
        return (
            f"Subject: {self.subject} | Level: {self.level} "
            f"| Institution: {self.institution or 'independent'} "
            f"| Objectives: {objs}"
        )


@dataclass
class EducationalIntent:
    """
    Wraps an NSIGII action payload with its learning context,
    ensuring every interaction can be traced back to an educational purpose.

    This is the primary data structure passed from the Never-a-Toy
    SDK into downstream NSIGII components.
    """
    action     : str
    context    : LearningContext
    payload    : Dict[str, Any]  = field(default_factory=dict)
    timestamp  : float           = field(default_factory=time.time)
    trace_id   : Optional[str]   = None

    def annotate(self, key: str, value: Any) -> "EducationalIntent":
        self.payload[key] = value
        return self

    def to_dict(self) -> Dict[str, Any]:
        return {
            "action"    : self.action,
            "context"   : self.context.summary(),
            "payload"   : self.payload,
            "timestamp" : self.timestamp,
            "trace_id"  : self.trace_id,
        }

    def __repr__(self) -> str:
        return (
            f"<EducationalIntent action={self.action!r} "
            f"subject={self.context.subject!r}>"
        )
