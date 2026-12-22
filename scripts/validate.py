#!/usr/bin/env python3
"""Validate the awesome-dev-tooling catalog and confirm generated files are in sync."""

from __future__ import annotations

import sys

import catalog


def main() -> int:
    problems = catalog.validate_repository()
    if problems:
        print(f"catalog validation failed ({len(problems)}):", file=sys.stderr)
        for problem in problems:
            print(f"  {problem}", file=sys.stderr)
        return 1

    data = catalog.load_json(catalog.CATALOG_PATH)
    count = len(data["entries"]) if isinstance(data, dict) and isinstance(data.get("entries"), list) else 0
    print(f"catalog ok: {count} entries, schema valid, generated files in sync")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
