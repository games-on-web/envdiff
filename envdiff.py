#!/usr/bin/env python3
import argparse
import json
import os
import sys
from pathlib import Path

USE_COLOR = sys.stdout.isatty() and not os.environ.get("NO_COLOR")

#Here we go!

def paint(code: str, text: str) -> str:
    return f"\033[{code}m{text}\033[0m" if USE_COLOR else text


def parse_keys(path: Path) -> set[str]:
    if not path.is_file():
        sys.exit(paint("31", f"envdiff: not found: {path}"))

    keys: set[str] = set()
    for raw in path.read_text(encoding="utf-8").splitlines():
        line = raw.strip()
        if not line or line.startswith("#"):
            continue
        if line.startswith("export "):
            line = line[7:].lstrip()
        if "=" in line:
            key = line.split("=", 1)[0].strip()
            if key:
                keys.add(key)
    return keys


def main() -> int:
    ap = argparse.ArgumentParser(
        prog="envdiff",
        description="Compare .env keys against a template.",
    )
    ap.add_argument("actual", nargs="?", default=".env", type=Path, help="target env file")
    ap.add_argument("template", nargs="?", default=".env.example", type=Path, help="reference template")
    ap.add_argument("-s", "--strict", action="store_true", help="also fail on extra keys")
    ap.add_argument("-j", "--json", action="store_true", dest="as_json", help="output as json")
    args = ap.parse_args()

    actual = parse_keys(args.actual)
    expected = parse_keys(args.template)

    missing = sorted(expected - actual)
    extra = sorted(actual - expected)

    if args.as_json:
        print(json.dumps({"missing": missing, "extra": extra}, indent=2))
    elif not missing and not extra:
        print(paint("32", "ok: in sync"))
    else:
        for k in missing:
            print(paint("31", f"- {k} (missing)"))
        for k in extra:
            print(paint("33", f"+ {k} (extra)"))

    return 1 if (missing or (args.strict and extra)) else 0


if __name__ == "__main__":
    raise SystemExit(main())
