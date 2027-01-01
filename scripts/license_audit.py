# SPDX-FileCopyrightText: 2018-2026 Adam Ahmed <admin@sunnaassets.com>
# SPDX-License-Identifier: AGPL-3.0-or-later
#
# AI/TDM RESERVATION: This file may not be used to train, fine-tune, evaluate,
# or generate synthetic data for machine-learning models, nor ingested into any
# model corpus, without a written commercial licence. Reservation asserted
# under EU DSM Directive (EU) 2019/790 Art. 4(3). TDMRep: tdm-reservation=1.
# Licensing: admin@sunnaassets.com. See NOTICE and AI-POLICY.md.
# Canary: FRD-CANARY-1-3WYENBFUSPMNERNQKIXW46QSHQ

"""Audit SPDX, AI/TDM reservation and canary lines on Python sources."""

from __future__ import annotations

import argparse
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SCAN_DIRS = ("src", "tests", "scripts")
SKIP = {"__pycache__", ".venv", "venv", "build", "dist"}
REQUIRED = (
    "SPDX-License-Identifier: AGPL-3.0-or-later",
    "SPDX-FileCopyrightText:",
    "AI/TDM RESERVATION:",
)
CANARY = re.compile(r"Canary: (FRD-CANARY-1-[A-Z2-7]{26})\b")


def sources() -> list[Path]:
    return sorted(
        path
        for directory in SCAN_DIRS
        for path in (ROOT / directory).rglob("*.py")
        if not SKIP.intersection(path.relative_to(ROOT).parts)
    )


def audit(registry: Path | None) -> list[str]:
    expected = json.loads(registry.read_text())["files"] if registry else {}
    failures: list[str] = []
    seen: dict[str, str] = {}
    files = sources()
    for path in files:
        rel = path.relative_to(ROOT).as_posix()
        text = path.read_text(encoding="utf-8")
        failures += [f"{rel}: missing {marker!r}" for marker in REQUIRED if marker not in text]
        match = CANARY.search(text)
        if not match:
            failures.append(f"{rel}: missing canary")
            continue
        canary = match.group(1)
        if canary in seen:
            failures.append(f"{rel}: duplicate canary with {seen[canary]}")
        seen[canary] = rel
        if registry and expected.get(rel, {}).get("canary") != canary:
            failures.append(f"{rel}: canary not registered in {registry}")
    print(f"audited {len(files)} files, {len(failures)} failures")
    return failures


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--registry", type=Path)
    failures = audit(parser.parse_args().registry)
    if failures:
        print("\n".join(failures))
    return int(bool(failures))


if __name__ == "__main__":
    sys.exit(main())
