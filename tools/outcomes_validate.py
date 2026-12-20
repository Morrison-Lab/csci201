"""Check data/outcomes.yml before tools/outcomes.py writes the list."""

from outcomes_config import CONNECTIONS, DATA, KEY_RE


def validate(outcomes, module_ids):
    """Raise ValueError on a malformed outcome; return the outcomes."""
    if not outcomes:
        raise ValueError(f"{DATA.name} lists no outcomes")
    seen = set()
    for index, outcome in enumerate(outcomes, start=1):
        key = outcome.get("key", "")
        if not KEY_RE.match(str(key)):
            raise ValueError(f"outcome {index}: key {key!r} is not lower-case-with-hyphens")
        if key in seen:
            raise ValueError(f"outcome key {key!r} appears twice")
        seen.add(key)
        if not str(outcome.get("text", "")).strip():
            raise ValueError(f"outcome {key!r} has no text")
        modules = outcome.get("modules") or []
        if not modules:
            raise ValueError(f"outcome {key!r} names no module")
        unknown = [module for module in modules if module not in module_ids]
        if unknown:
            raise ValueError(
                f"outcome {key!r} names modules {unknown} "
                f"that {CONNECTIONS.name} does not define"
            )
    return outcomes
