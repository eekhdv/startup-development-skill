#!/usr/bin/env python3
"""Scaffold a persistent Venture Workspace from templates/venture-brief.md.

Zero external dependencies (Python 3 stdlib only).
"""

from __future__ import annotations

import argparse
import datetime as dt
import re
import shutil
import sys
from pathlib import Path

SKILL_ROOT = Path(__file__).resolve().parent.parent
TEMPLATES_DIR = SKILL_ROOT / "templates"

DEFAULT_BRIEF_FALLBACK = """# Venture Brief: {{VENTURE_NAME}}

- **Business Type:** {{BUSINESS_TYPE}}
- **Target Geography:** {{GEOGRAPHY}}
- **Current Stage:** {{STAGE}}
- **Last Updated:** {{DATE}}

## 1. Core Concept & Founder Objectives
- [Assumption] Problem statement: TBD
- [Assumption] Target customer segment: TBD
- [Assumption] Proposed solution & value proposition: TBD

## 2. Evidence & Assumption Register
| ID | Claim / Hypothesis | Status (`Verified`/`Indicated`/`Assumption`/`Unknown`) | Evidence / Source | Next Action |
| :--- | :--- | :--- | :--- | :--- |
| H1 | Core customer problem exists and is actively funded/solved today | Assumption | Pending discovery | Run 5 Mom Test interviews |

## 3. Decision Log
- {{DATE}}: Initialized venture workspace at stage `{{STAGE}}`.

## 4. Next Actions
1. Define the single biggest uncertainty and lowest-cost test.
"""


def slugify(name: str) -> str:
    slug = re.sub(r"[^a-zA-Z0-9]+", "-", name.strip().lower()).strip("-")
    return slug or "venture"


def render_template(raw: str, replacements: dict[str, str]) -> str:
    out = raw
    for key, val in replacements.items():
        out = out.replace(f"{{{{{key}}}}}", val)
    return out


def parse_args(argv: list[str] | None = None) -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        description="Initialize a persistent Venture Brief workspace for a startup concept."
    )
    parser.add_argument("--name", required=True, help="Venture or project name.")
    parser.add_argument(
        "--type",
        default="Unspecified (e.g., B2B SaaS / Local / Marketplace / Service)",
        help="Business archetype.",
    )
    parser.add_argument(
        "--stage",
        default="Stage 1: Ideation",
        help="Initial startup development stage.",
    )
    parser.add_argument(
        "--geography",
        default="Unspecified",
        help="Target geography / market.",
    )
    parser.add_argument(
        "--out",
        default="./venture",
        help="Target output directory (default: ./venture).",
    )
    parser.add_argument(
        "--with-templates",
        action="store_true",
        help="Also copy stage deliverable templates into <out>/stages/.",
    )
    parser.add_argument(
        "--force",
        action="store_true",
        help="Overwrite an existing venture-brief.md if present.",
    )
    return parser.parse_args(argv)


def main(argv: list[str] | None = None) -> int:
    args = parse_args(argv)
    out_dir = Path(args.out).resolve()
    out_dir.mkdir(parents=True, exist_ok=True)

    brief_template_path = TEMPLATES_DIR / "venture-brief.md"
    raw_brief = (
        brief_template_path.read_text(encoding="utf-8")
        if brief_template_path.exists()
        else DEFAULT_BRIEF_FALLBACK
    )

    today = dt.date.today().isoformat()
    replacements = {
        "VENTURE_NAME": args.name,
        "VENTURE_SLUG": slugify(args.name),
        "BUSINESS_TYPE": args.type,
        "STAGE": args.stage,
        "GEOGRAPHY": args.geography,
        "DATE": today,
    }

    brief_dest = out_dir / "venture-brief.md"
    if brief_dest.exists() and not args.force:
        print(f"ERROR: {brief_dest} already exists. Pass --force to overwrite.", file=sys.stderr)
        return 1

    brief_dest.write_text(render_template(raw_brief, replacements), encoding="utf-8")
    created = [brief_dest]

    if args.with_templates and TEMPLATES_DIR.exists():
        stages_dir = out_dir / "stages"
        stages_dir.mkdir(parents=True, exist_ok=True)
        for tpl in sorted(TEMPLATES_DIR.glob("stage-*.md")):
            dest = stages_dir / tpl.name
            if not dest.exists() or args.force:
                shutil.copy2(tpl, dest)
                created.append(dest)

    print(f"Initialized venture workspace at: {out_dir}")
    for path in created:
        print(f"- {path}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
