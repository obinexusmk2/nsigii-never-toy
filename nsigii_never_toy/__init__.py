"""
nsigii-never-toy
================
NSIGII Pillar 1: Never a Toy

This SDK enforces the principle that NSIGII systems are
educational and research-grade tools — never playthings,
never trivialised, never misused.

Responsibilities
----------------
- Guard every component invocation with a UsageClassifier
- Log and reject toy/recreational usage patterns
- Provide an EducationalIntent wrapper that contextualises
  every action within the NSIGII curriculum
- Expose the ToyGuard middleware for pipeline insertion
"""

from nsigii_never_toy.guard import ToyGuard, UsageClassifier, UsageClass
from nsigii_never_toy.educational import EducationalIntent, LearningContext
from nsigii_never_toy.policy import NeverAToyPolicy

__version__ = "0.1.0"
__all__ = [
    "ToyGuard",
    "UsageClassifier",
    "UsageClass",
    "EducationalIntent",
    "LearningContext",
    "NeverAToyPolicy",
]
