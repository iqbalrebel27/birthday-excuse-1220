#!/usr/bin/env python3
"""Mrs. Patel Named the Vase Gerald — one-line birthday excuse."""
import os

FALLBACK_ENTRY = (
    "i sent your flowers to mrs. patel at 14 instead of you at 41, "
    "she cried, named the vase gerald, and now i owe her a sunday roast "
    "i cannot cancel"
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
