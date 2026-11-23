"""Capture the read-only Gamer520 scan and expose bounded candidate batches."""

import argparse
import json
from pathlib import Path
import subprocess
import tempfile


GROUPS = ("ambiguous", "platform_merges", "new")
CROSS_PLATFORM = "cross_platform_candidates"
CLI = Path(__file__).resolve().with_name("game-library")


def emit(data):
    print(json.dumps(data, ensure_ascii=False))


def capture(max_pages):
    run = subprocess.run(
        [str(CLI), "source", "gamer520", "scan", "--platform", "all",
         "--max-pages", str(max_pages)],
        capture_output=True, text=True, encoding="utf-8",
    )
    if not run.stdout.strip():
        raise ValueError(run.stderr.strip()[-1200:] or "Scan returned no data")
    scan = json.loads(run.stdout)
    summary = {
        "complete": scan["complete"],
        "platforms": {
            name: {
                "complete": result["complete"],
                "stop_reason": result["stop_reason"],
                "pages_scanned": result["pages_scanned"],
                "next_cursor": result["next_cursor"],
                "existing": result["summary"]["existing"],
                **{group: len(result[group]) for group in GROUPS},
            }
            for name, result in scan["platforms"].items()
        },
        CROSS_PLATFORM: len(scan[CROSS_PLATFORM]),
    }
    if run.returncode or not scan["complete"]:
        summary["error"] = run.stderr.strip()[-1200:]
        emit(summary)
        return run.returncode or 1
    with tempfile.NamedTemporaryFile(
        mode="w", encoding="utf-8", prefix="gamer520-scan-", suffix=".json", delete=False
    ) as snapshot:
        json.dump(scan, snapshot, ensure_ascii=False)
    emit({"snapshot": snapshot.name, **summary})
    return 0


def page(snapshot, platform, group, start, limit):
    scan = json.loads(snapshot.read_text(encoding="utf-8"))
    if not scan["complete"]:
        raise ValueError("Scan snapshot is incomplete")
    items = scan[CROSS_PLATFORM] if platform == "all" else scan["platforms"][platform][group]
    batch = items[start:start + limit]
    end = start + len(batch)
    emit({
        "platform": platform, "group": group, "start": start,
        "total": len(items), "next": end if end < len(items) else None, "items": batch,
    })
    return 0


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    commands = parser.add_subparsers(dest="command", required=True)
    scan = commands.add_parser("capture", help="Save a complete scan and print its summary")
    scan.add_argument("--max-pages", type=int, default=100)
    batch = commands.add_parser("page", help="Read a batch from the same scan snapshot")
    batch.add_argument("snapshot", type=Path)
    batch.add_argument("platform", choices=("PC", "Switch", "all"))
    batch.add_argument("group", choices=(*GROUPS, CROSS_PLATFORM))
    batch.add_argument("start", type=int)
    batch.add_argument("--limit", type=int, choices=range(1, 6), default=5)
    args = parser.parse_args()
    try:
        if args.command == "capture":
            if args.max_pages < 1:
                parser.error("--max-pages must be positive")
            return capture(args.max_pages)
        if args.start < 0 or (args.platform == "all") != (args.group == CROSS_PLATFORM):
            parser.error("Use a nonnegative offset and 'all' only for cross_platform_candidates")
        return page(args.snapshot, args.platform, args.group, args.start, args.limit)
    except (OSError, ValueError, KeyError) as error:
        parser.exit(1, f"Gamer520 scan: {error}\n")


if __name__ == "__main__":
    raise SystemExit(main())
