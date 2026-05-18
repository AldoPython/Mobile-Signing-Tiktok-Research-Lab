"""Command-line entry point for the toy demo signer."""

from __future__ import annotations

import argparse
import json
from pathlib import Path

from .toy_signer import build_demo_headers


def _read_body(args: argparse.Namespace) -> str:
    if args.body_file:
        return Path(args.body_file).read_text(encoding="utf-8")
    return args.body


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description="Generate safe dummy demo headers.")
    parser.add_argument("--url", required=True, help="Demo request URL.")
    parser.add_argument("--body", default="", help="Optional request body string.")
    parser.add_argument("--body-file", help="Optional file containing request body text.")
    parser.add_argument("--timestamp", type=int, help="Optional fixed timestamp.")
    parser.add_argument("--pretty", action="store_true", help="Pretty-print JSON output.")
    return parser


def main(argv: list[str] | None = None) -> int:
    parser = build_parser()
    args = parser.parse_args(argv)
    headers = build_demo_headers(
        url=args.url,
        body=_read_body(args),
        timestamp=args.timestamp,
    )
    indent = 2 if args.pretty else None
    print(json.dumps(headers, indent=indent, sort_keys=True))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
