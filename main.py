"""Emit one chat-stopping reply via a two-part deterrent."""

import os
from pathlib import Path

# The trap: continuing costs snacks and a parental debrief,
# so the cheapest move left in the thread is saying nothing.
REPLY = (
    "Invoking the Mum-and-Snacks Clause: whoever replies next buys "
    "everyone snacks and explains this thread to my mum, just added. "
    "Silence is free."
)


def destination() -> Path:
    folder = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    folder.mkdir(parents=True, exist_ok=True)
    return folder / "entry.txt"


def main() -> None:
    # One line only: the whole joke lands or dies as a single message.
    destination().write_text(REPLY + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
