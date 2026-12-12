# AMI-Kids

**Screenless child companion** in the AMI family — mic/speakers, parent-paired, home-linked.

[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)
[![CI](https://github.com/wilfullyapt/AMI-Kids/actions/workflows/ci.yml/badge.svg)](https://github.com/wilfullyapt/AMI-Kids/actions/workflows/ci.yml)

## What this is

A kid-facing appliance with **teacher-first** headspaces and hard safety caps.  
Paired by parent **[mobile-ami](https://github.com/wilfullyapt/mobile-ami)**; deep lesson/family SoR on **[AMI-Stronghold](https://github.com/wilfullyapt/AMI-Stronghold)**.

Phase **0** = package + EXPERIENCE contract + CI. Device daemon and remote tunnel come next.

## Docs

- **[EXPERIENCE.md](EXPERIENCE.md)** — organs, caps, sync, crons
- **[DESIGN.md](DESIGN.md)** — boundaries
- **[docs/NEXT.md](docs/NEXT.md)** — craft order

## Quickstart

```bash
python3 -m venv .venv && source .venv/bin/activate
pip install -e ".[dev]"
ruff check src tests && pytest -q
ami-kids version
ami-kids experience
```

## License

MIT
