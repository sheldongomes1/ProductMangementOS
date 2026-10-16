# Project: 10k-anomaly (Marily Nika Capstone)
**Status: ABSORBED into RedInk — no separate build**
**Decision date:** 2026-04-07

---

## Decision

The 10k-anomaly capstone features (narrative divergence detection, RAG pipeline, eval framework) are being built inside `scoring-pipeline` and `redink-ui` as part of the main RedInk product.

The Marily Nika AI PM Bootcamp Demo Day (May 1, 2026) will demo RedInk directly. There is no separate Streamlit app or standalone capstone deliverable.

**Why:** One product is more compelling than two parallel systems doing the same thing. The scoring-pipeline already has the anomaly scores. The narrative JSONs are already in GCS. Building the RAG/divergence layer there, and surfacing it in redink-ui, produces a better product and a better story — for Marily, Hamel, and Google.

---

## What Was Planned (now lives in scoring-pipeline)

| Feature | Where it's being built |
|---------|----------------------|
| MD&A extraction + chunking | scoring-pipeline: `narrative_divergence.py` |
| Embedding + vector store (ChromaDB) | scoring-pipeline: `narrative_divergence.py` |
| RAG retrieval (top-3 chunks) | scoring-pipeline: `score_narrative_divergence.py` |
| LLM divergence scoring (Claude Sonnet) | scoring-pipeline: `score_narrative_divergence.py` |
| Output: divergence_label, confidence, cited_passage | scoring-pipeline CSV output |
| UI: divergence badge + cited passage display | redink-ui v1 |
| Eval framework (100 labeled cases) | qqq-eval-suite |

---

## The Codebase Zip

A codebase was delivered as a zip (Streamlit + BigQuery + Vertex AI). It has NOT been run.
It is superseded by the scoring-pipeline approach. Archive it; do not build it out.

**Reference only** for: tech stack ideas, Streamlit UI patterns, the confidence threshold design (≥0.60 to display, ≥0.80 for prominent display).
