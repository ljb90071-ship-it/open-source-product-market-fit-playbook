"""Demo entrypoint for Open Source PMF Playbook."""

from __future__ import annotations

import argparse


def build_parser() -> argparse.ArgumentParser:
    p = argparse.ArgumentParser(description="A reusable playbook to test, measure, and improve open-source product-market-fit signals.")
    p.add_argument("--version", action="store_true", help="Print version and exit")
    p.add_argument("--hello", action="store_true", help="Print demo message")
    return p


def main() -> int:
    parser = build_parser()
    args = parser.parse_args()
    if args.version:
        print("0.1.0")
        return 0
    if args.hello:
        print("open-source growth experiment bootstrap")
        return 0
    parser.print_help()
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

