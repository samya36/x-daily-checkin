#!/usr/bin/env python3
"""Create or open the X/Twitter daily check-in dashboard."""

from __future__ import annotations

import argparse
import shutil
import subprocess
import sys
import webbrowser
from pathlib import Path


DEFAULT_OUTPUT = Path.home() / "twitter-daily-checkin" / "index.html"


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        description="Create or open a local X/Twitter daily check-in dashboard."
    )
    parser.add_argument(
        "--output",
        type=Path,
        default=DEFAULT_OUTPUT,
        help=f"Destination HTML path. Default: {DEFAULT_OUTPUT}",
    )
    parser.add_argument(
        "--overwrite",
        action="store_true",
        help="Overwrite an existing dashboard file with the bundled template.",
    )
    parser.add_argument(
        "--no-open",
        action="store_true",
        help="Create the file without opening it in the browser.",
    )
    return parser.parse_args()


def open_file(path: Path) -> None:
    if sys.platform == "darwin":
        subprocess.run(["open", str(path)], check=False)
    elif sys.platform.startswith("win"):
        try:
            path.startfile()  # type: ignore[attr-defined]
        except OSError:
            webbrowser.open(path.as_uri())
    else:
        subprocess.run(["xdg-open", str(path)], check=False)


def main() -> int:
    args = parse_args()
    skill_root = Path(__file__).resolve().parents[1]
    template = skill_root / "assets" / "template" / "index.html"

    if not template.exists():
        print(f"Template not found: {template}", file=sys.stderr)
        return 1

    output = args.output.expanduser().resolve()
    output.parent.mkdir(parents=True, exist_ok=True)

    created_or_refreshed = False
    if args.overwrite or not output.exists():
        shutil.copy2(template, output)
        created_or_refreshed = True

    if not args.no_open:
        open_file(output)

    action = "created/refreshed" if created_or_refreshed else "opened existing"
    print(f"{action}: {output}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
