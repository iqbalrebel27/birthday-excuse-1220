#!/usr/bin/env python3
"""Colin Has Played Happy Birthday Nine Times — one-line birthday excuse."""
import os

FALLBACK_ENTRY = (
    "i got stuck in the lift at 7:18 with colin from 9b and his tuba, "
    "he's played happy birthday nine times, "
    "and maintenance just said at least another hour"
)


def write_entry():
    targets = []
    env_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if env_dir:
        targets.append(os.path.join(env_dir, "entry.txt"))
    targets.extend(["/output/entry.txt", "output/entry.txt", "entry.txt"])
    for path in targets:
        try:
            parent = os.path.dirname(path)
            if parent:
                os.makedirs(parent, exist_ok=True)
            with open(path, "w", encoding="utf-8") as fh:
                fh.write(FALLBACK_ENTRY + "\n")
        except Exception:
            pass


if __name__ == "__main__":
    try:
        write_entry()
    except Exception:
        pass
    raise SystemExit(0)
