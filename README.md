# Model-Agnostic Agentic Engineering Workflow (v3.0)

Lean, progressive-disclosure workflow built on **`AGENTS.md`** + **`.agents/skills/` (`agentskills.io`)**, tuned for **Gemini (Antigravity / Gemini CLI)** and **DeepSeek in DeepSeek Harness (DSH)**—with zero boilerplate transported into your projects.

---

## Core Design Principles (v3.0)

1. **Ultra-lean root `AGENTS.md` (~55 lines / ~3.4 KB):** Leaves room in every target project for real, high-signal project commands and repo-specific gotchas.
2. **One living state file (`STATE.md`):** Replaces 10+ overlapping tracking files (`CHARTER`, `BRIEF`, `SPEC`, `PLAN`, `PROGRESS`, `DATA_CARD`) with a single scannable file—zero sync hell.
3. **Align before code + Intentional `/clear` resets:** Complex/from-scratch problems start with conversation, data/EDA understanding, and an aligned iteration spec before writing solution code—resetting context cleanly between Align → Build → Review.
4. **Text + visual parity:** Every saved plot/montage is paired with a compact text/JSON diagnostic digest so both text-only models (DeepSeek in DSH) and multimodal models (Gemini) stay accurate.
5. **Clean transport:** `init-agents` copies **only** `AGENTS.md` and `.agents/skills/` into your project (no `scripts/` folder clutter).

---

## Repository Layout

```text
.
├── AGENTS.md                           # Tier 1: Always-on rules, routing (Spike/S/M/G/ML) & skill catalog
├── .agents/skills/                     # Tier 2 & 3: On-demand skills (auto-discovered by Gemini & DSH)
│   ├── zero-to-one-problem-solving/    # Hard from-scratch projects (MRI, Neuro, RF, VLM, Robotics): Align -> EDA -> Grill -> Slice -> Viz -> Iterate
│   ├── ml-optimization/                # Metric-pushing on working pipelines (oracle, paired bootstrap ledger.py, structure vs params)
│   ├── spec-and-plan/                  # Ambiguous features/refactors in existing repos
│   ├── long-running-harness/           # Multi-session continuity (STATE.md + optional features.json + git checkpoints)
│   ├── multi-agent-orchestration/      # Disjoint parallel work (git worktrees) & fresh-context verifiers
│   └── verify-and-ship/                # Exact-env parity, anti-reward-hacking diff audit, residual-risk report
├── scripts/install.sh                  # Local (`init-agents`) & remote (`curl | bash`) installer (NOT copied to target repos)
└── archive/                            # Original v1 monoliths preserved for reference
```

---

## How to Use

### 1. Install into any project folder (from inside that folder)
With your `init-agents` alias (`alias init-agents="/Users/maksiuuuuuuu/Desktop/Agents/scripts/install.sh"`):
```bash
init-agents                 # Copies AGENTS.md + .agents/skills/ (ready natively for Gemini/Antigravity & DSH)
init-agents --gemini        # Also adds a 1-line GEMINI.md shim (for Gemini CLI)
init-agents --update        # Refreshes .agents/skills/ in-place WITHOUT overwriting your customized AGENTS.md
```
Then fill in **Section 4 (`Project Context`)** of the project's `AGENTS.md` with its exact smoke/test/eval commands and gotchas.

### 2. Download on any remote machine / GPU server (once pushed to GitHub)
```bash
curl -fsSL https://raw.githubusercontent.com/MaksiuMilcarz/Agents/main/scripts/install.sh | bash -s --
```

### 3. Starting a Hard From-Scratch Project
```bash
Z2O=.agents/skills/zero-to-one-problem-solving/scripts/project_init.py
python3 "$Z2O" init . --name "My MRI Project" --domain mri     # creates STATE.md + src/eda/inspect_data.py
python3 "$Z2O" next-iter . --goal "Fix #1 failure bucket"      # snapshots STATE.md & advances to Iter N+1
```

### 4. Deterministic ML Experiment Ledger & Paired Stats
```bash
LEDGER=.agents/skills/ml-optimization/scripts/ledger.py
python3 "$LEDGER" init .
python3 "$LEDGER" compare --noise-floor base_scores.json       # works for both deterministic & stochastic evals!
python3 "$LEDGER" compare --baseline base.json --candidate cand.json --direction maximize
python3 "$LEDGER" log --phase structure --name cross_signal --metrics '{"score": 0.845}' --verdict keep
python3 "$LEDGER" summary --metric score --direction maximize
```
