#!/usr/bin/env python3
"""Generate README.md and stack-map SVGs for awesome-dev-tooling from data/catalog.json."""

from __future__ import annotations

import argparse
import json
import sys

import catalog


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--check",
        action="store_true",
        help="exit 1 when generated files do not match data/catalog.json",
    )
    args = parser.parse_args(argv)

    try:
        data = catalog.load_json(catalog.CATALOG_PATH)
    except FileNotFoundError as exc:
        print(f"missing file: {exc.filename}", file=sys.stderr)
        return 1
    except json.JSONDecodeError as exc:
        print(f"invalid JSON: {exc}", file=sys.stderr)
        return 1

    if not isinstance(data, dict):
        print("data/catalog.json must be a JSON object", file=sys.stderr)
        return 1

    if args.check:
        problems = catalog.sync_errors(data)
        if problems:
            print("generated files are out of sync:", file=sys.stderr)
            for problem in problems:
                print(f"  {problem}", file=sys.stderr)
            return 1
        print("generated files match data/catalog.json")
        return 0

    written = catalog.write_generated(data)
    for path in written:
        print(f"wrote {path.relative_to(catalog.ROOT)}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
