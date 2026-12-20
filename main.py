"""Write the alarm clock's fifth-snooze text for the make.fun bounty.

Three concrete details carry it: the count of five snoozes, last night's
solemn promise quoted back, and the blanket-versus-meeting choice. The
clock sounds less like an alarm and more like a disappointed witness.
"""

import os
from pathlib import Path

LINE = (
    "That's five. Last night you said 'no snoozing, I mean it.' "
    "The blanket is lying to you; the 9 a.m. meeting isn't."
)


def main() -> None:
    assert 1 <= len(LINE) <= 139, "entry must be 1-139 characters"
    assert "\n" not in LINE, "entry must stay on one line"
    output_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
