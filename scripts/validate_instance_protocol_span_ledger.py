#!/usr/bin/env python3
"""Assert that every instance membership has resolved queue history."""

from __future__ import annotations

import argparse
import re
from pathlib import Path


SPAN_RE = re.compile(r"media_\d+__span_\d+")


def participating_spans(text: str) -> set[str]:
    match = re.search(
        r"(?ms)^##\s+Participating spans\s*$\n(.*?)(?=^##\s+|\Z)",
        text,
    )
    return set(SPAN_RE.findall(match.group(1))) if match else set()


def resolved_queue_spans(queue_path: Path) -> set[str]:
    resolved: set[str] = set()
    for line in queue_path.read_text(encoding="utf-8").splitlines():
        if not line.startswith("|"):
            continue
        cells = [cell.strip() for cell in line.strip("|").split("|")]
        if len(cells) == 4 and cells[3].strip("`").casefold() == "resolved":
            resolved.update(SPAN_RE.findall(cells[1]))
    return resolved


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("database", type=Path)
    args = parser.parse_args()

    database = args.database.absolute()
    queue_path = database / "queue.md"
    instances_path = database / "instances"
    missing_paths = [path for path in (queue_path, instances_path) if not path.exists()]
    if missing_paths:
        for path in missing_paths:
            print(f"ERROR: missing required path: {path}")
        raise SystemExit(1)

    resolved = resolved_queue_spans(queue_path)
    assigned: set[str] = set()
    errors: list[str] = []
    for path in sorted(instances_path.glob("*.md")):
        spans = participating_spans(path.read_text(encoding="utf-8"))
        assigned.update(spans)
        missing = sorted(spans - resolved)
        if missing:
            errors.append(
                f"{path}: participating spans lack resolved queue history: "
                + ", ".join(missing)
            )

    if errors:
        print("\n".join(f"ERROR: {error}" for error in errors))
        raise SystemExit(1)

    print(
        f"valid participating-span ledger: {len(assigned)} assigned span IDs; "
        f"all occur in {len(resolved)} resolved queue span IDs"
    )


if __name__ == "__main__":
    main()
