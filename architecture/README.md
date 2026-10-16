# RedInk Architecture Diagrams

## redink-architecture-simple.excalidraw

Clean high-level view — three bands:

1. **Pipeline** — Ingestion → Scoring+LLM → Serve
2. **Three-Pillar Conviction Model** — Anomaly · Earnings Quality · Transparency
3. **Eval Framework** — Code evals · Judge evals · Golden dataset

**Web:** https://excalidraw.com/#json=hhbBgdUohyMBzeF1smJgd,7iZWg4n2CeNEPpCAcK51AQ

---

## redink-architecture.excalidraw

Complete end-to-end architecture across the RedInk ecosystem:

- **qqq-anomaly-lab-repo** — Tier 1 ingestion (SEC EDGAR → 8 engineered features)
- **scoring-pipeline** — Tier 2 9-step DAG (quant scores + Claude LLM briefs + three-pillar conviction)
- **qqq-eval-suite** — LLM eval framework (Hamel/Shreya Analyze-Measure-Improve)
- **redink-api** — Cloud Run BQ proxy
- **redink-ui** — Next.js analyst UI

Covers external systems (SEC EDGAR, Claude Sonnet 4.6, Firebase, PostHog, GCP), both BigQuery datasets (`qqq_anomaly`, `qqq_finance` with all 9 intelligence tables + row counts), and the data flow arrows between every tier.

### Open it

- **Web:** https://excalidraw.com/#json=_W0muljcPSWvSGTirHyv-,mGrhVmBSd4-9yW_owpC26w
- **Local:** open `redink-architecture.excalidraw` on https://excalidraw.com (File → Open) or in the Excalidraw desktop app.

Mirror copy lives in `redink-ui/docs/architecture/`.
