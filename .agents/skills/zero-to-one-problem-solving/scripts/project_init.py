#!/usr/bin/env python3
"""Deterministic project scaffolding & iteration manager for zero-to-one-problem-solving.

Zero external dependencies (Python 3.9+ stdlib only).
Commands:
  init      Initialize CHARTER.md, DATA_CARD.md, ITERATION.md, src/eda/, and iter_01.
  next-iter Archive the current ITERATION.md into its iteration folder and advance to iter_(N+1).
  status    Print a compact <=2 KB summary of project alignment & iteration progress.
"""

from __future__ import annotations

import argparse
import re
import sys
from datetime import datetime, timezone
from pathlib import Path

ITER_DIR_RE = re.compile(r"^iter_(\d+)$")


def write_if_missing(path: Path, content: str) -> bool:
    if path.exists():
        return False
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(content, encoding="utf-8")
    return True


def latest_iter_num(root: Path) -> int:
    iters_dir = root / "iterations"
    if not iters_dir.is_dir():
        return 0
    nums = []
    for p in iters_dir.iterdir():
        if p.is_dir():
            m = ITER_DIR_RE.match(p.name)
            if m:
                nums.append(int(m.group(1)))
    return max(nums, default=0)


def charter_template(name: str, domain: str) -> str:
    return (
        f"# Project Charter: {name}\n"
        f"- **Domain & Core Question:** ({domain}) <input -> output, physical/math units>\n"
        "- **Why It Matters / End Goal:** <concrete outcome>\n"
        "- **Trivial Baseline:** <simplest benchmark we must beat>\n"
        "- **Success Signal (Iteration 1):** <observable metric + native visual check>\n"
        "- **Explicit Non-Goals (Not Now):** <what we refuse to build in Iteration 1>\n"
        "- **Top 3 Riskiest Unknowns:**\n"
        "  1. <assumption that could invalidate approach>\n"
        "  2. <data or physics bottleneck>\n"
        "  3. <evaluation or feasibility risk>\n"
        "- **Constraints:** <compute, latency, hardware, data policy>\n"
    )


def data_card_template(domain: str) -> str:
    return (
        f"# Data Card ({domain})\n"
        "- **Source & Version:** <dataset / sensor / synthetic generator + version>\n"
        "- **Inspection Command:** `python3 src/eda/inspect_data.py` | **Visuals:** `artifacts/eda/`\n\n"
        "## What This Data IS\n"
        "- **Modality, Shape & Units:** <exact dtype, shape, sampling rate / spacing>\n"
        "- **Size & Coverage:** <N samples, M subjects/sessions, regimes>\n"
        "- **Labels / Targets:** <provenance, precision, known noise>\n\n"
        "## What This Data IS NOT (Limitations & Confounders)\n"
        "- <missing regimes, artifacts, biases, hard limits>\n\n"
        "## Hygiene & Split Contract\n"
        "- **Leakage Axis (MUST split by):** <subject / time / scene / session>\n"
        "- **Sanity Findings:** <NaNs, Inf, clipping, imbalance — exact counts>\n"
        "- **Data Hypotheses:** <candidate representations or cleaning steps>\n"
    )


def iteration_template(num: int, goal: str) -> str:
    tag = f"{num:02d}"
    return (
        f"# Iteration {tag}: {goal}\n"
        "- **Status:** aligning\n"
        "- **Core Hypothesis:** <If we do X, Y changes by Z because ...>\n"
        "- **Single New Ingredient:** <the ONE major addition this iteration>\n\n"
        "## Scope & I/O Contract\n"
        "- **In Scope:** <minimal vertical slice>\n"
        "- **Parking Lot (Deferred):** <good ideas explicitly excluded now>\n"
        "- **Interface:** `<input shape/units> -> <output shape/units>`\n\n"
        "## Verification & Sanity Gates\n"
        "- **Sanity Check:** <input-at-boundary viz + overfit-1-batch / synthetic known truth>\n"
        f"- **Eval Command:** `<exact command>` | **Visuals:** `iterations/iter_{tag}/`\n"
        "- **Kill Criterion:** <condition that forces stopping or pivoting>\n"
    )


def report_template(num: int, goal: str) -> str:
    tag = f"{num:02d}"
    ts = datetime.now(timezone.utc).strftime("%Y-%m-%d")
    return (
        f"# Iteration {tag} Report ({ts}): {goal}\n\n"
        "## 1. Outcome vs. Baseline\n"
        "- **Command:** `<exact eval command>`\n"
        "- **Result:** `<metric>` (baseline: `<before>`, delta: `<+/-x>`)\n"
        "- **Sanity Checks:** <PASS/FAIL — boundary viz, overfit/synthetic truth, invariants>\n\n"
        "## 2. Visual & Error Analysis (Worst-K Inspection)\n"
        f"- **Visual Artifacts:** `iterations/iter_{tag}/`\n"
        "- **Error Taxonomy (ranked by impact):**\n"
        "  1. `<bucket A>` (~X%): <observed native-modality cause>\n"
        "  2. `<bucket B>` (~Y%): <observed cause>\n\n"
        "## 3. What We Learned\n"
        "- **Confirmed:** <measured facts>\n"
        "- **Falsified:** <disproven hypotheses>\n"
        "- **Complexity Pruned:** <dead code/ideas deleted>\n\n"
        "## 4. Next Move (Requires Alignment)\n"
        "- **Recommended:** <data/repr pivot | single structural fix | ml-optimization | ship>\n"
        f"- **Proposed Iter {num + 1:02d} Goal:** <1 sentence targeting #1 failure bucket>\n"
    )


def eda_stub() -> str:
    return (
        '#!/usr/bin/env python3\n'
        '"""Dedicated Stage-1 EDA & native visualization module.\n\n'
        'Customize this script to load your dataset/signals, verify physical units and\n'
        'split-leakage hygiene, print a <=2 KB summary digest, and save native-modality\n'
        'visual montages to artifacts/eda/.\n'
        '"""\n\n'
        'from pathlib import Path\n\n\n'
        'def main() -> None:\n'
        '    out_dir = Path("artifacts/eda")\n'
        '    out_dir.mkdir(parents=True, exist_ok=True)\n'
        '    print("TODO: implement data loading, sanity stats, and visual montage export ->", out_dir)\n\n\n'
        'if __name__ == "__main__":\n'
        '    main()\n'
    )


def cmd_init(args: argparse.Namespace) -> int:
    root = Path(args.dir).resolve()
    for sub in ("src/eda", "artifacts/eda", "iterations/iter_01"):
        (root / sub).mkdir(parents=True, exist_ok=True)

    created = []
    files = [
        (root / "CHARTER.md", charter_template(args.name, args.domain)),
        (root / "DATA_CARD.md", data_card_template(args.domain)),
        (root / "ITERATION.md", iteration_template(1, "Minimal end-to-end vertical slice")),
        (root / "iterations/iter_01/REPORT.md", report_template(1, "Minimal end-to-end vertical slice")),
        (root / "src/eda/inspect_data.py", eda_stub()),
    ]
    for path, content in files:
        if write_if_missing(path, content):
            created.append(str(path.relative_to(root)))

    print(f"Initialized zero-to-one project at {root}")
    print(f"Created ({len(created)}): {', '.join(created) if created else 'none (already existed)'}")
    print("Next step: Stage 0 — align on CHARTER.md in conversation BEFORE writing solution code.")
    return 0


def cmd_next_iter(args: argparse.Namespace) -> int:
    root = Path(args.dir).resolve()
    curr = latest_iter_num(root)
    if curr == 0:
        raise FileNotFoundError(f"No iterations/iter_XX found under {root}. Run `init` first.")

    curr_dir = root / "iterations" / f"iter_{curr:02d}"
    iter_md = root / "ITERATION.md"
    if iter_md.exists():
        archive_spec = curr_dir / "SPEC_SNAPSHOT.md"
        archive_spec.write_text(iter_md.read_text(encoding="utf-8"), encoding="utf-8")

    nxt = curr + 1
    nxt_dir = root / "iterations" / f"iter_{nxt:02d}"
    nxt_dir.mkdir(parents=True, exist_ok=True)

    iter_md.write_text(iteration_template(nxt, args.goal), encoding="utf-8")
    write_if_missing(nxt_dir / "REPORT.md", report_template(nxt, args.goal))

    print(
        f"Archived iter_{curr:02d} spec -> iterations/iter_{curr:02d}/SPEC_SNAPSHOT.md\n"
        f"Advanced to Iteration {nxt:02d}: {args.goal}\n"
        "Next step: Stage 2 — align on updated ITERATION.md before coding."
    )
    return 0


def cmd_status(args: argparse.Namespace) -> int:
    root = Path(args.dir).resolve()
    curr = latest_iter_num(root)
    charter = (root / "CHARTER.md").exists()
    data_card = (root / "DATA_CARD.md").exists()
    iter_md = root / "ITERATION.md"
    headline = iter_md.read_text(encoding="utf-8").splitlines()[0] if iter_md.exists() else "missing"
    print(f"Project: {root}")
    print(f"Artifacts: CHARTER.md={'OK' if charter else 'MISSING'}, DATA_CARD.md={'OK' if data_card else 'MISSING'}")
    print(f"Current iteration: iter_{curr:02d} | {headline}")
    return 0


def build_parser() -> argparse.ArgumentParser:
    p = argparse.ArgumentParser(description="Zero-to-one iterative problem-solving project manager")
    sub = p.add_subparsers(dest="cmd", required=True)

    p_init = sub.add_parser("init", help="Scaffold a new zero-to-one research/engineering project")
    p_init.add_argument("dir", nargs="?", default=".", help="Target directory")
    p_init.add_argument("--name", default="Untitled Project", help="Project title")
    p_init.add_argument("--domain", default="general", help="Domain (e.g., mri, neuro, rf, vlm, robotics)")
    p_init.set_defaults(func=cmd_init)

    p_next = sub.add_parser("next-iter", help="Archive current iteration spec and start Iteration N+1")
    p_next.add_argument("dir", nargs="?", default=".", help="Project directory")
    p_next.add_argument("--goal", required=True, help="One-sentence goal for the next iteration")
    p_next.set_defaults(func=cmd_next_iter)

    p_stat = sub.add_parser("status", help="Show compact project & iteration status")
    p_stat.add_argument("dir", nargs="?", default=".", help="Project directory")
    p_stat.set_defaults(func=cmd_status)

    return p


def main() -> int:
    args = build_parser().parse_args()
    try:
        return args.func(args)
    except Exception as exc:
        print(f"ERROR: {exc}", file=sys.stderr)
        return 1


if __name__ == "__main__":
    raise SystemExit(main())
