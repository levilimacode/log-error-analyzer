import argparse
import json
import sys
from collections import Counter
from pathlib import Path
from typing import Dict, List


def analyze_log_file(log_path: Path, levels: List[str]) -> Dict[str, object]:
    target_levels = {lvl.upper() for lvl in levels}
    counts: Counter[str] = Counter()
    matched_lines: List[str] = []
    total_lines = 0

    with log_path.open("r", encoding="utf-8", errors="replace") as file:
        for line_number, raw_line in enumerate(file, start=1):
            total_lines += 1
            stripped = raw_line.rstrip("\r\n")
            upper_line = stripped.upper()

            for level in ("DEBUG", "INFO", "WARNING", "ERROR", "CRITICAL"):
                if f"[{level}]" in upper_line or f" {level} " in upper_line or upper_line.startswith(f"{level}:"):
                    counts[level] += 1

            if any(f"[{lvl}]" in upper_line or f" {lvl} " in upper_line or upper_line.startswith(f"{lvl}:") for lvl in target_levels):
                matched_lines.append(f"L{line_number}: {stripped}")

    return {
        "file": str(log_path),
        "total_lines": total_lines,
        "counts_by_level": dict(counts),
        "matched_count": len(matched_lines),
        "matches": matched_lines,
    }


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Scan application log files, filter selected severity levels, and print a summary report."
    )
    parser.add_argument("log_file", help="Path to the input .log or .txt file.")
    parser.add_argument(
        "-l",
        "--levels",
        nargs="+",
        default=["ERROR", "WARNING"],
        help="Log levels to filter (default: ERROR WARNING).",
    )
    parser.add_argument(
        "--json",
        action="store_true",
        help="Output the summary report as JSON.",
    )

    args = parser.parse_args()
    log_path = Path(args.log_file)

    if not log_path.exists() or not log_path.is_file():
        print(f"Error: Log file not found: {log_path}", file=sys.stderr)
        return 1

    report = analyze_log_file(log_path, args.levels)

    if args.json:
        print(json.dumps(report, indent=2, ensure_ascii=False))
    else:
        print(f"File: {report['file']}")
        print(f"Total lines scanned: {report['total_lines']}")
        print(f"Counts by level: {report['counts_by_level']}")
        print(f"Matched entries ({', '.join(args.levels)}): {report['matched_count']}")
        for entry in report["matches"]:  # type: ignore[attr-defined]
            print(entry)

    return 0


if __name__ == "__main__":
    raise SystemExit(main())
