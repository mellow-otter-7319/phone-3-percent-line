#!/usr/bin/env python3
"""Your Phone at 3%: A One-Line Comedy Contest entry.

Writes exactly one funny sentence, spoken by a phone at 3% battery,
to /output/entry.txt (falling back to ./output/entry.txt).
Deterministic, offline, standard library only.
"""

from pathlib import Path

LINE = (
    "I have 3% left, so here's my will: delete the 47 recipe "
    "screenshots you'll never cook and let me die with free storage."
)


def output_path() -> Path:
    primary = Path("/output")
    try:
        primary.mkdir(parents=True, exist_ok=True)
        probe = primary / ".write-test"
        probe.write_text("", encoding="utf-8")
        probe.unlink()
        return primary / "entry.txt"
    except OSError:
        fallback = Path("./output")
        fallback.mkdir(parents=True, exist_ok=True)
        return fallback / "entry.txt"


def main() -> None:
    assert len(LINE) <= 140, len(LINE)
    path = output_path()
    path.write_text(LINE + "\n", encoding="utf-8")
    print(LINE)


if __name__ == "__main__":
    main()
