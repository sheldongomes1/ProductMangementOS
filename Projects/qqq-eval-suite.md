# Project: qqq-eval-suite
**Path:** `/home/sheldongomes/AIProjects/redink/qqq-eval-suite/`
**Status:** Active — HW1 done, HW2 starting
**Course:** Hamel Husain LLM Evals Course (Maven)
**Demo Day:** May 1, 2026

---

## What It Is

An LLM evaluation suite for the QQQ anomaly detector pipeline. Applies Hamel's Analyze → Measure → Improve methodology to make pipeline outputs trustworthy and measurable.

**One-line purpose:** "Did the pipeline produce output an equity analyst can actually trust and act on?"

**This is NOT a replacement of the GCP pipeline.** It sits alongside it and evaluates its outputs.

---

## Architecture

```
GCP (qqq-anomaly-lab) — do not modify
    → top_anomaly_review_pack.csv (primary traces)
    → quarterly_scores.csv (reference)
    → quarterly_scores_detailed.csv (reference)

qqq-eval-suite (local, Cursor)
    pipeline/   → calls Claude API, generates explanations, saves traces
    evals/      → runs 4 evaluators, produces scorecard CSV
    review_ui/  → Streamlit human review interface
    build_log.md → prompt iterations with before/after scores
```

---

## Current State

### Completed
- [x] HW1: system_prompt_v1.txt with WBD, TSLA, MSTR, ALNY few-shot examples
- [x] Failure mode taxonomy defined (7 codes)
- [x] test_prompt.py written (loads prompt, formats 3 rows, calls Claude API)
- [x] Train/dev/test split designed (5/10/5 traces)

### In Progress
- [ ] HW2: Run test_prompt.py → open code outputs → build golden_dataset.csv (20 labeled traces)

### Not Started
- [ ] HW3: code_evals.py — 4 evaluators running
- [ ] Judge prompt validated (TPR/TNR calculated)
- [ ] Prompt v2 with measurable improvement
- [ ] Human review UI live
- [ ] Demo rehearsed, GitHub polished

---

## The Four Evaluators

| Eval | Type | What It Checks |
|------|------|---------------|
| Schema Check | Code-based (free) | All 5 required JSON fields present |
| Value Range Check | Code-based (free) | anomaly_score 0-1, direction valid enum |
| Faithfulness | LLM-as-judge | Every claim traceable to input metrics |
| Actionability | LLM-as-judge | Names specific metric, direction + magnitude, clear next step |

---

## Failure Mode Taxonomy

| Code | Description |
|------|-------------|
| MAGNITUDE_UNDERSTATEMENT | Flags anomaly but understates severity |
| WRONG_ROOT_CAUSE | Flags correctly, explains wrong driver |
| FALSE_POSITIVE_VOLATILITY | Normal volatility flagged as anomaly |
| FORMAT_VIOLATION | Required field missing or malformed |
| MISSED_ANOMALY | Clear signal in data, model said normal |
| VAGUE_EXPLANATION | Explanation too generic to act on |
| PASS | Output is correct and complete |

---

## Key Decisions

| Decision | Choice | Reason |
|----------|--------|--------|
| Direction field | POSITIVE/NEGATIVE/MIXED | Reflects financial reality better than UP/DOWN |
| Output format | Strict JSON, 5 fields | Machine-readable for evals |
| Eval for structured layer | Deterministic (code) | Faster, reproducible, no LLM cost |
| Eval for narrative layer | LLM-as-judge | Subjective quality requires LLM |
| Primary model | Claude Sonnet 4.6 | Fast, follows .cursorrules well |
| Hard decisions | Claude Opus 4.6 | Judge prompt design, TPR/TNR interpretation |

---

## Hamel Course Timeline

| Session | Topic | Status |
|---------|-------|--------|
| Session 1 | Error Analysis (Ch 1–4) | ✅ HW1 complete |
| Session 2 | LLM-as-Judge (Ch 5) | 🔄 HW2 starting |
| Session 3 | Human Review + Improve (Ch 10–11) | ⬜ Not started |

---

## Infrastructure

| Item | Status | Notes |
|------|--------|-------|
| GitHub repo | ✅ Private | `sheldongomes1/qqq-eval-suite` |
| CI (lint + test) | ✅ Live | ruff + pytest on every push/PR |
| Cloud Run deploy | ⏸ Disabled | Enable Cloud Build API first: `gcloud services enable cloudbuild.googleapis.com run.googleapis.com --project=qqq-anomaly-lab`. Re-enable by removing `if: false` in `ci.yml`. Post April 25. |
| GitHub secrets | ✅ Set | `GCP_CREDENTIALS`, `GCP_PROJECT_ID`, `ANTHROPIC_API_KEY` |

---

## Next Immediate Step

Run test_prompt.py:
```bash
export ANTHROPIC_API_KEY=your_key
python evals/test_prompt.py
```
Paste raw output into Claude.ai → begin open coding → collect 20 labeled traces in golden_dataset.csv.
