"""
nsigii_never_toy.guard
======================
ToyGuard — middleware that classifies and blocks toy-level usage.
"""

from __future__ import annotations
from dataclasses import dataclass
from enum import Enum, auto
from typing import Callable, Optional
import logging
import sys

logger = logging.getLogger("nsigii.never_toy.guard")


class UsageClass(Enum):
    """Classification of how an NSIGII component is being used."""
    EDUCATIONAL    = auto()   # ✓ Permitted — research, learning, development
    RESEARCH       = auto()   # ✓ Permitted — academic or institutional work
    PRODUCTION     = auto()   # ✓ Permitted — deployed human-rights infrastructure
    RECREATIONAL   = auto()   # ✗ Blocked   — casual / toy usage
    MALICIOUS      = auto()   # ✗ Blocked   — hostile intent detected
    UNCLASSIFIED   = auto()   # ⚠ Requires review before proceeding


PERMITTED = {UsageClass.EDUCATIONAL, UsageClass.RESEARCH, UsageClass.PRODUCTION}
BLOCKED   = {UsageClass.RECREATIONAL, UsageClass.MALICIOUS}


@dataclass
class UsageClassifier:
    """
    Classifies an incoming usage request against the Never-a-Toy policy.

    Parameters
    ----------
    context_hint : A short string describing the caller's intended use.
    """
    context_hint: str

    def classify(self) -> UsageClass:
        hint = self.context_hint.lower()

        toy_signals = {"play", "game", "fun", "demo", "toy", "test-toy", "random"}
        edu_signals = {"learn", "study", "research", "education", "teach", "model"}
        prod_signals = {"deploy", "production", "infrastructure", "rights", "policy"}
        bad_signals = {"harm", "attack", "exploit", "crack", "weapon"}

        if any(s in hint for s in bad_signals):
            return UsageClass.MALICIOUS
        if any(s in hint for s in toy_signals):
            return UsageClass.RECREATIONAL
        if any(s in hint for s in prod_signals):
            return UsageClass.PRODUCTION
        if any(s in hint for s in edu_signals):
            return UsageClass.EDUCATIONAL
        return UsageClass.UNCLASSIFIED


class ToyGuard:
    """
    Middleware that wraps any callable and enforces the Never-a-Toy policy.

    Usage
    -----
    ::

        guard = ToyGuard(context_hint="educational research on IoT sensing")
        result = guard.run(my_function, arg1, arg2)
    """

    def __init__(self, context_hint: str, strict: bool = True):
        self.context_hint = context_hint
        self.strict       = strict
        self._classifier  = UsageClassifier(context_hint)
        self._usage_class = self._classifier.classify()
        logger.info(
            f"ToyGuard initialised | usage_class={self._usage_class.name} "
            f"| context={context_hint!r}"
        )

    @property
    def is_permitted(self) -> bool:
        return self._usage_class in PERMITTED

    def run(self, fn: Callable, *args, **kwargs):
        """
        Execute fn(*args, **kwargs) only if usage is permitted.

        Raises
        ------
        PermissionError
            If usage is classified as recreational or malicious and
            strict mode is enabled.
        """
        if self._usage_class in BLOCKED:
            msg = (
                f"[NSIGII Never-a-Toy] BLOCKED — "
                f"usage classified as {self._usage_class.name}. "
                f"NSIGII is not a toy. Context: {self.context_hint!r}"
            )
            logger.error(msg)
            if self.strict:
                raise PermissionError(msg)
            return None

        if self._usage_class == UsageClass.UNCLASSIFIED:
            logger.warning(
                f"[NSIGII Never-a-Toy] UNCLASSIFIED usage — "
                f"proceeding with caution. Context: {self.context_hint!r}"
            )

        logger.debug(
            f"[NSIGII Never-a-Toy] PERMITTED ({self._usage_class.name}) "
            f"→ executing {fn.__name__!r}"
        )
        return fn(*args, **kwargs)
