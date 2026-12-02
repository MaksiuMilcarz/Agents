# Zero-to-One Templates

Keep every file short, scannable, and decision-oriented. Update files before changing code when direction shifts.

---

## 1. `CHARTER.md` (Stage 0 — ≤15 Lines, Written Before Code)
```markdown
# Project Charter: <Project Name>
- **Domain & Core Question:** <1–2 sentences: phenomenon, input -> output, units>
- **Why It Matters / End Goal:** <concrete outcome>
- **Trivial Baseline:** <simplest benchmark we must beat>
- **Success Signal (Iteration 1):** <observable metric + visual check>
- **Explicit Non-Goals (Not Now):** <what we refuse to build in Iteration 1>
- **Top 3 Riskiest Unknowns:**
  1. <assumption that could invalidate approach>
  2. <data/physics bottleneck>
  3. <evaluation/feasibility risk>
- **Constraints:** <compute, latency, hardware, privacy/licensing, timeline>
```

---

## 2. `DATA_CARD.md` (Stage 1 — What the Data IS and IS NOT)
```markdown
# Data Card
- **Source & Version:** <dataset / sensor / simulator + version or hash>
- **Inspection Command:** `python3 src/eda/inspect_data.py` | **Visuals:** `artifacts/eda/`

## What This Data IS
- **Modality, Shape & Units:** <e.g., 3D float32 MRI volumes (H,W,D), 1mm isotropic, NIfTI RAS>
- **Size & Coverage:** <N samples, M subjects/sessions, regimes covered>
- **Labels / Targets:** <how produced, precision, known noise>

## What This Data IS NOT (Limitations & Confounders)
- <missing regimes, acquisition artifacts, selection biases, label gaps>

## Hygiene & Split Contract
- **Leakage Axis (MUST group/split by):** <subject / time / scene / session>
- **Sanity Findings:** <NaNs, outliers, clipping, class imbalance — exact counts>
- **Data Hypotheses:** <transformations, filtering, or curation ideas to test later>
```

---

## 3. `ITERATION.md` (Stage 2 — Locked Current Iteration Spec)
```markdown
# Iteration <NN>: <Short Goal>
- **Status:** aligning | building | evaluating | complete
- **Core Hypothesis:** <If we do X, metric/behavior Y should change by Z because ...>
- **Single New Ingredient:** <the ONE major change in this iteration>

## Scope & I/O Contract
- **In Scope:** <minimal vertical slice>
- **Parking Lot (Deferred to Later Iterations):** <good ideas explicitly NOT built now>
- **Interface:** `<input type/shape/units> -> <output type/shape/units>`

## Verification & Sanity Gates
- **Sanity Check:** <overfit-1-batch / synthetic ground-truth recovery / unit check>
- **Eval Command:** `<exact command>` | **Reference Baseline:** `<value>`
- **Native Visuals to Generate:** `<exact plots/montages saved to iterations/iter_NN/>`
- **Kill Criterion:** <condition that forces stopping or pivoting>
```

---

## 4. `iterations/iter_NN/REPORT.md` (Stage 5 & 6 — Learnings & Next Move)
```markdown
# Iteration <NN> Report: <Short Goal>

## 1. Outcome vs. Baseline
- **Command:** `<exact eval command>`
- **Result:** `<primary metric>` (baseline: `<before>`, delta: `<+/-x>`)
- **Sanity Checks:** <PASS/FAIL — boundary input viz, overfit/synthetic truth, invariants>

## 2. Visual & Error Analysis (Worst-K Inspection)
- **Visual Artifacts:** `iterations/iter_NN/<plots>`
- **Error Taxonomy (ranked by metric impact):**
  1. `<failure bucket A>` (~X% of error): <observed native-modality cause>
  2. `<failure bucket B>` (~Y% of error): <observed cause>

## 3. What We Learned
- **Confirmed:** <facts backed by measurements>
- **Falsified:** <hypotheses disproven — do not repeat>
- **Complexity Pruned:** <dead code/ideas removed before next iteration>

## 4. Next Iteration Proposal (Requires Alignment)
- **Recommended Move:** <data/repr pivot | single structural fix | handoff to ml-optimization | ship>
- **Proposed Iter <NN+1> Goal:** <1 sentence targeting #1 failure bucket>
```
