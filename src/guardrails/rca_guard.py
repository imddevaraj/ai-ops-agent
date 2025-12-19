from jsonschema import validate, ValidationError

class RCAGuard:
    def __init__(self, schema: dict):
        self.schema = schema

    def validate(self, rca: dict, signals: list):
        # Schema validation
        try:
            validate(instance=rca, schema=self.schema)
        except ValidationError as e:
            return False, f"Schema validation failed: {e.message}"

        # Evidence must reference known signals
        evidence_text = " ".join(rca["evidence"]).lower()
        signal_text = " ".join(
            s["description"].lower() for s in signals
        )

        if not any(word in evidence_text for word in signal_text.split()):
            return False, "RCA evidence does not match observed signals"

        # Confidence sanity check
        if rca["confidence"] > 0.9 and len(signals) < 2:
            return False, "Confidence too high for limited evidence"

        return True, "RCA validated"
