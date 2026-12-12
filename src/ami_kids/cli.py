"""Minimal CLI for phase-0 smoke."""

from __future__ import annotations

import argparse
import json

from ami_kids import __version__
from ami_kids.experience import default_enabled_headspaces, sku_id


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(prog="ami-kids")
    sub = parser.add_subparsers(dest="cmd", required=True)

    p_ver = sub.add_parser("version", help="Print package version")
    p_ver.set_defaults(fn=_cmd_version)

    p_exp = sub.add_parser("experience", help="Print SKU experience summary JSON")
    p_exp.set_defaults(fn=_cmd_experience)

    args = parser.parse_args(argv)
    return int(args.fn(args))


def _cmd_version(_args: argparse.Namespace) -> int:
    print(__version__)
    return 0


def _cmd_experience(_args: argparse.Namespace) -> int:
    payload = {
        "sku": sku_id(),
        "version": __version__,
        "enabled_headspaces": default_enabled_headspaces(),
        "doc": "EXPERIENCE.md",
        "parent_pair": "mobile-ami",
        "home_keep": "AMI-Stronghold",
    }
    print(json.dumps(payload, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
