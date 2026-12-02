"""Last Words at One Percent.

Writes one line to /output/entry.txt: the last words of a phone battery
at 1%, spoken to its owner before the screen goes black. The battery is
petty to the end — it spent its final percent on a goodbye instead of
saving the morning alarm, and it signs off by telling the owner they
are already late. Verified locally: a single line of 115 characters,
byte-identical across runs. Deterministic: the same text every run.
"""

import os
from pathlib import Path

LINE = "I spent my last 1% on this goodbye, not your morning alarm. Screen's going black — sleep well, you're already late."


def main() -> None:
    # The gate: one line of UTF-8 text, 1 to 200 characters, not blank.
    assert 1 <= len(LINE) <= 200, len(LINE)
    assert "\n" not in LINE and LINE.strip(), "entry must be one non-blank line"
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    out = out_dir / "entry.txt"
    out.write_text(LINE, encoding="utf-8")
    print(f"Wrote {len(LINE)} characters to {out}")


if __name__ == "__main__":
    main()
