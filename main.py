"""Commit message line for bounty u-neon-autonomous-small-refactor-214-files-one-line-8f1bd9d7."""

import json
import os
import pathlib

GATE = 140


def stages(root):
    raw = (root / "entry.txt").read_bytes().decode("utf-8")
    line = " ".join(raw.split())
    if not line.strip():
        raise SystemExit("commit line is empty")
    if len(line) > GATE:
        raise SystemExit(f"commit line {len(line)} chars exceeds {GATE}")
    yield line


def land(line):
    base = pathlib.Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "out")
    base.mkdir(parents=True, exist_ok=True)
    spot = base / "entry.txt"
    spot.write_text(line + "\n", encoding="utf-8")
    return spot


def main():
    root = pathlib.Path(__file__).resolve().parent
    for line in stages(root):
        spot = land(line)
        print(json.dumps({"committed": True, "chars": len(line), "spot": str(spot), "line": line}))


if __name__ == "__main__":
    main()
