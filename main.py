"""What the Fridge Grumbles at 2 AM: one-line entry.

Writes a single deterministic fridge complaint to entry.txt in the
output directory named by OUTPUT_DIR or MAKEFUN_OUTPUT_DIR
(default /output). Standard library only; no network access.

Revision note: the tournament winner was tightened after a re-judge
against the runner-up. Moving "Nine days ago" to the front makes the
grudge land first, and splitting the last clause into its own short
sentence lets "I'm running a tiny morgue." arrive as a clean,
isolated punchline. Validation was also hardened to reject leading
or trailing whitespace and any control character, so the file the
gate reads is byte-for-byte the single line below.
"""

import os
import tempfile
from pathlib import Path

ENTRY = "Nine days ago you labeled it DO NOT EAT. I'm not storing dinner anymore. I'm running a tiny morgue."


def output_dir() -> Path:
    for name in ("OUTPUT_DIR", "MAKEFUN_OUTPUT_DIR"):
        raw = (os.environ.get(name) or "").strip()
        if raw:
            return Path(raw)
    return Path("/output")


def validate(entry: str) -> None:
    if not 1 <= len(entry) <= 139:
        raise ValueError("entry must be 1-139 characters")
    if not entry.strip() or entry != entry.strip():
        raise ValueError("entry must be non-blank with no edge whitespace")
    if any(ord(char) < 32 or ord(char) == 127 for char in entry):
        raise ValueError("entry must be a single line with no control characters")


def main() -> None:
    validate(ENTRY)

    directory = output_dir()
    directory.mkdir(parents=True, exist_ok=True)
    target = directory / "entry.txt"

    fd, tmp_name = tempfile.mkstemp(dir=directory, prefix=".entry-", suffix=".tmp")
    try:
        with os.fdopen(fd, "wb") as handle:
            handle.write(ENTRY.encode("utf-8"))
            handle.flush()
        os.chmod(tmp_name, 0o644)
        os.replace(tmp_name, target)
    except BaseException:
        try:
            os.unlink(tmp_name)
        except FileNotFoundError:
            pass
        raise


if __name__ == "__main__":
    main()
