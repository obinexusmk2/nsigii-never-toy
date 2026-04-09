"""
nsigii_never_toy.policy
=======================
NeverAToyPolicy — rule engine that enforces Pillar 1 at the system level.
"""

from __future__ import annotations
from typing import List, Tuple
import logging

from nsigii_never_toy.guard import UsageClass, PERMITTED, BLOCKED

logger = logging.getLogger("nsigii.never_toy.policy")

PolicyRule = Tuple[str, UsageClass]   # (description, required classification)


class NeverAToyPolicy:
    """
    A composable policy engine for the Never-a-Toy pillar.

    Rules can be added dynamically. Each rule associates a human-readable
    description with the minimum UsageClass required to pass it.

    Example
    -------
    ::

        policy = NeverAToyPolicy()
        policy.add_rule("Must be educational or research", UsageClass.EDUCATIONAL)
        ok, failures = policy.evaluate(UsageClass.RECREATIONAL)
        # ok=False, failures=[("Must be educational or research", ...)]
    """

    def __init__(self):
        self._rules: List[PolicyRule] = []
        # Default rules embedded from NSIGII covenant
        self.add_rule(
            "Usage must not be recreational or malicious",
            UsageClass.EDUCATIONAL,
        )

    def add_rule(self, description: str, min_class: UsageClass) -> None:
        self._rules.append((description, min_class))
        logger.debug(f"Policy rule added: {description!r}")

    def evaluate(
        self, usage_class: UsageClass
    ) -> Tuple[bool, List[Tuple[str, str]]]:
        """
        Evaluate the given usage class against all registered rules.

        Returns
        -------
        (passed, failures)
            passed   : True if all rules pass
            failures : List of (rule_description, reason) for failed rules
        """
        failures = []
        for description, required in self._rules:
            if usage_class in BLOCKED:
                failures.append(
                    (description, f"{usage_class.name} is explicitly blocked")
                )
            elif usage_class == UsageClass.UNCLASSIFIED:
                # Unclassified is tolerated but logged
                logger.warning(f"Unclassified usage against rule: {description!r}")

        passed = len(failures) == 0
        if not passed:
            logger.error(
                f"[NeverAToyPolicy] {len(failures)} rule(s) violated by "
                f"usage_class={usage_class.name}"
            )
        return passed, failures

    def __repr__(self) -> str:
        return f"<NeverAToyPolicy rules={len(self._rules)}>"
