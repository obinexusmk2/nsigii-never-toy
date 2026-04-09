# nsigii-never-toy

**NSIGII Pillar 1 — Never a Toy**: usage classification and educational intent enforcement.

Part of the **OBINexus NSIGII Python SDK Suite**.

## Overview

This package implements the first pillar of the NSIGII governance protocol: AI must never be used as mere entertainment without a legitimate educational, research, or productive purpose.

## Key Components

- **`UsageClass`** — enum classifying intent: `EDUCATIONAL`, `RESEARCH`, `PRODUCTION` (permitted); `RECREATIONAL`, `MALICIOUS` (blocked); `UNCLASSIFIED` (warned)
- **`ToyGuard`** — decorator/guard that enforces usage classification before allowing execution
- **`IntentClassifier`** — heuristic classifier that analyses action strings and payload content

## Usage

```python
from nsigii_never_toy.guard import ToyGuard, UsageClass
from nsigii_never_toy.classifier import IntentClassifier

guard = ToyGuard(permitted={UsageClass.EDUCATIONAL, UsageClass.RESEARCH, UsageClass.PRODUCTION})

@guard.run
def process_sensor_data(reading):
    return reading

classifier = IntentClassifier()
cls = classifier.classify("sensor.reading", {"source": "iot-node"})
print(cls)  # UsageClass.PRODUCTION
```

## License

OBINexus Sovereign License 1.0 — © Nnamdi Michael Okpala / OBINexus
