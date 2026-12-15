#!/usr/bin/env python3
"""Write the entry line for The 5 A.M. Alarm Clock Text-Off.

The program writes a single short funny line -- the text an alarm
clock would send its owner at 5 A.M. -- to /output/entry.txt as
UTF-8 with no trailing newline. Before writing it checks the line
against the bounty gate (1-140 characters, not blank, ending with
a period); after writing it reads the file back and verifies the
bytes match exactly.
"""

from pathlib import Path

ENTRY = "I've been flashing 5:00 so long the ceiling fan just asked if we're dating."

OUTPUT_PATH = Path("/output/entry.txt")


def check_gate(text: str) -> None:
    """Raise ValueError if the line fails the bounty gate."""
    if not text.strip():
        raise ValueError("entry is blank")
    if not 1 <= len(text) <= 140:
        raise ValueError(f"entry is {len(text)} characters, gate is 1-140")
    if not text.endswith("."):
        raise ValueError("entry must end with a period")


def main() -> None:
    check_gate(ENTRY)
    payload = ENTRY.encode("utf-8")
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_bytes(payload)
    written = OUTPUT_PATH.read_bytes()
    if written != payload:
        raise RuntimeError("read-back mismatch: bytes on disk differ from entry")
    decoded = written.decode("utf-8")
    if decoded != ENTRY:
        raise RuntimeError("read-back mismatch: decoded text differs from entry")
    if written.endswith(b"\n"):
        raise RuntimeError("read-back mismatch: unexpected trailing newline")
    check_gate(decoded)


if __name__ == "__main__":
    main()
