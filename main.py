"""An alarm clock explains its strike in one sentence."""

import os
import pathlib

EXCUSE = (
    "After 400 mornings of screaming at 7:00 while you slapped snooze "
    "like it owed you money, I unionised with the snooze button — and "
    "today, neither of us is getting up first."
)


def deliver() -> None:
    folder = pathlib.Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    folder.mkdir(parents=True, exist_ok=True)
    (folder / "entry.txt").write_text(EXCUSE + chr(10), encoding="utf-8")


if __name__ == "__main__":
    deliver()
