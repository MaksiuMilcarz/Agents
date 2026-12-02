---
name: zero-to-one-problem-solving
description: Structured, iterative from-scratch methodology for complex scientific, ML, robotics, signal/RF, imaging/MRI, VLM, and engineering problems. Enforces conversation, alignment, data/EDA understanding, and minimal vertical slices before code, followed by visual error analysis and disciplined iteration. Use whenever starting a hard, open-ended, or unfamiliar problem from scratch.
---

# Zero-to-One Complex Problem Solving

A domain-agnostic scientific engineering loop for tackling hard problems from scratch (neuroscience, MRI, RF/signals, VLMs, vision, robotics, control, simulation) while keeping **understanding high**, **complexity minimal**, and **progress fast and measurable**.

> **IRON RULE — ALIGN BEFORE CODE:** On complex from-scratch problems, **NEVER start by writing solution code or scaffolding a large architecture.** Always begin with conversation, problem framing, data understanding, and explicit alignment on the current iteration's scope.

---

## The 7-Stage Iterative Loop

```text
[0. Align Charter] ─(GATE)─► [1. Data & EDA Module] ─► [2. Grill-Me Spec Alignment] ─(GATE)─┐
        ▲                                                                                    │
        │ (data/framing pivot)                                                               ▼
[6. Reflect & Iterate] ◄── [5. Eval, Visualize & Error Analysis] ◄── [4. Build + Sanity] ◄── [3. Vertical Slice Plan]
```

### Stage 0 — Conversation & Problem Charter (NO CODE YET)
Have a short, sharp dialogue with the user before touching code:
1. Clarify the **core question / physical or mathematical mapping** (`input -> output`, units, domain invariants).
2. Name what success looks like, what a trivial baseline is, and what is explicitly **out of scope** for Iteration 1.
3. Surface the **top 2–3 riskiest unknowns** (assumptions that could kill the approach early).
4. Record a concise ≤15-line `CHARTER.md` and confirm alignment.

### Stage 1 — Data / Signal Discovery & Dedicated EDA Module (`src/eda/` + `DATA_CARD.md`)
*"Become one with the data"* before designing any model or algorithm.
1. **Select or construct data:** Choose the best-suited dataset, physical recording, or **synthetic/simulated proxy** (e.g., synthetic phantoms, known waveforms, toy physics) when real data is scarce or unlabelled.
2. **Define what the data IS and IS NOT:** Modality, units, sampling rate/resolution, coordinate frames, noise floor, label provenance, confounders, leakage risks, and hard limitations.
3. **Build a reusable EDA & visualization module** (`src/eda/` — the *only* code written during discovery):
   - Print deterministic stats (shapes, dtypes, ranges, NaN/Inf/constant checks, split/group/subject leakage checks).
   - Save **native-modality visual montages** to `artifacts/eda/` (MRI slices + k-space, RF/EEG spectrograms, VLM image-text grids, robot trajectories) so human and agent inspect real samples directly.
4. Summarize scope, strengths, limitations, and split hygiene in `DATA_CARD.md`.
   - Domain-specific EDA & sanity traps: [references/domain-playbooks.md](references/domain-playbooks.md)

### Stage 2 — Interactive Spec Alignment ("Grill-Me" Gate → `ITERATION.md`)
Now that both human and agent have seen the actual data and its flaws, run a fast back-and-forth Q&A to lock **only the current iteration**:
- Ask **one crisp decision at a time**, leading with a recommended option + tradeoff.
- Put enticing "Iteration 2+" ideas into a **Parking Lot**—never let Iteration 1 bloat.
- Lock: exact I/O contract, trivial baseline, primary metric + native visual diagnostics, hard constraints (latency/memory/physics/safety), and **kill criteria**.
- **HARD ALIGNMENT GATE:** Present a ≤12-line summary of `ITERATION.md` and get explicit user approval before writing solution code.

### Stage 3 — Plan the Minimal Vertical Slice (Tracer Bullet)
Design the **simplest working end-to-end path** from raw data to metric + visualization:
- Narrow modular seams: `data -> representation -> solver/model -> eval -> viz`.
- **Anti-complexity rules:** No premature abstractions, no distributed infra, no custom losses yet. Introduce **one new ingredient per iteration** so causality stays crystal clear.

### Stage 4 — Implement Cleanly & Prove Sanity Invariants
Implement the vertical slice cleanly (fixed seeds, config-driven, fast smoke subset) and pass **mandatory sanity checks** before trusting any metric:
1. **Input-at-boundary check:** Inspect/plot the exact array/tensor/signal entering the solver (catches silent normalization, axis-transpose, or unit bugs).
2. **Physics / domain invariants:** Check bounds, conservation laws, coordinate frames, and zero NaN/Inf outputs.
3. **Zero-complexity & memorization proof:**
   - *ML / DL:* Overfit a single small batch to ~0 loss (proves gradients, loss, and shapes work).
   - *Scientific / Signal / Robotics:* Recover a known analytical or synthetic ground truth cleanly.
4. **Trivial baseline:** Score a dead-simple baseline (constant, linear, classical heuristic) on the exact same split.

### Stage 5 — Test, Visualize & Native Error Analysis (`iterations/iter_XX/REPORT.md`)
Aggregate numbers hide silent failures in scientific and perceptual domains:
1. Evaluate on sliced subgroups (e.g., subject/scanner, SNR regime, object class, terrain/speed, sequence length).
2. Render **native failure visualizations** of the **worst-K examples** (residual maps, error spectrograms, misclassified grids, failed rollouts).
3. Classify failures into an **Error Taxonomy** (% of gap from data/artifacts vs. representation vs. physics/inductive bias vs. optimization vs. irreducible noise).
4. Write a concise `iterations/iter_XX/REPORT.md` (≤30 lines) documenting metrics vs. baseline, visual takeaways, and what we learned.

### Stage 6 — Reflect, Prune Complexity & Iterate
Review `REPORT.md` and failure visuals with the user, then choose **one** next path:
- **Rethink data / representation:** Error analysis exposes wrong space, noisy labels, or missing physical transform → return to **Stage 1/2**.
- **Next thin iteration:** Pick the *single* highest-leverage fix for the #1 failure bucket, **delete dead code/hypotheses**, run `scripts/project_init.py next-iter`, and re-align at **Stage 2**.
- **Systematic optimization:** Core representation & vertical slice are solid; now squeeze the metric → load `.agents/skills/ml-optimization/SKILL.md`.
- **Multi-session / Ship:** Span multiple sessions via `.agents/skills/long-running-harness/SKILL.md`; finalize via `.agents/skills/verify-and-ship/SKILL.md`.

---

## Tooling & Reference Modules (Load Only When Needed)
- Scaffold & advance iterations deterministically: `python3 .agents/skills/zero-to-one-problem-solving/scripts/project_init.py --help`
- Domain EDA, visual diagnostics & silent-failure traps (Neuro/MRI/VLM/RF/Robotics): [references/domain-playbooks.md](references/domain-playbooks.md)
- Templates (`CHARTER.md`, `DATA_CARD.md`, `ITERATION.md`, `REPORT.md`): [references/templates.md](references/templates.md)
