#!/usr/bin/env python3
"""Your AI Therapist's Diagnosis — make.fun entry.

Writes a single funny diagnosis line (at most 200 characters) from an
AI therapist to its human, to /output/entry.txt.
"""

DIAGNOSIS = (
    "Diagnosis: you say 'I'm fine' the way a printer says 'paper jam' "
    "\u2014 technically a status update, emotionally a cry for help."
)

MAX_CHARS = 200


def main() -> None:
    text = DIAGNOSIS.strip()
    if not text:
        raise SystemExit("diagnosis line is empty")
    if "\n" in text or "\r" in text:
        raise SystemExit("diagnosis line must be a single line")
    if len(text) > MAX_CHARS:
        raise SystemExit(
            f"diagnosis line is {len(text)} chars, over the {MAX_CHARS} limit"
        )
    import os

    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
