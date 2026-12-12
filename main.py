#!/usr/bin/env python3
"""Write one error message for an everyday human problem.

The scene is waving back at someone who was waving at the person
behind you. Revisions cut the plain first draft to deadpan system
language: a 403 code, a telegraphic diagnosis, and the useless
recovery action -- reclassifying the wave as hair maintenance -- last.
"""

from pathlib import Path

# Named parts of the entry: a realistic code, the message, and the
# useless suggested action a real error dialog would offer.
ERROR_CODE = "ERROR 403 WAVE_DENIED"
MESSAGE = "intended recipient is behind you"
SUGGESTED_ACTION = "convert raised hand into urgent hair adjustment immediately"

ENTRY = f"{ERROR_CODE}: {MESSAGE}; {SUGGESTED_ACTION}."


def validate(entry: str) -> None:
    """Enforce the gate (1-180 chars, one line) and the brief."""
    assert entry.strip(), "entry must not be blank"
    assert 1 <= len(entry) <= 180, f"entry is {len(entry)} chars, gate is 1-180"
    assert "\n" not in entry, "entry must be a single line"
    assert len(entry.split()) <= 25, "entry must be at most 25 words"
    assert entry.count(".") == 1 and entry.endswith("."), "one sentence only"
    entry.encode("utf-8")  # must be valid UTF-8 text


def main() -> None:
    validate(ENTRY)
    try:
        output = Path("/output/entry.txt")
        output.parent.mkdir(parents=True, exist_ok=True)
        output.write_text(ENTRY, encoding="utf-8")
    except OSError:
        # Local runs outside the grading sandbox may not allow /output.
        output = Path("output/entry.txt")
        output.parent.mkdir(parents=True, exist_ok=True)
        output.write_text(ENTRY, encoding="utf-8")
    print(f"{ENTRY} ({len(ENTRY)} chars, {len(ENTRY.split())} words) -> {output}")


if __name__ == "__main__":
    main()
