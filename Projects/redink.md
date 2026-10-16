# Project: RedInk
**Path:** `/home/sheldongomes/AIProjects/redink/redink-ui/`
**Status:** Active — v0 complete, v1 (narrative divergence) in progress
**Hard deadline:** April 25, 2026 — video recorded and submitted
**Demo audience:** Marily Nika (AI PM Bootcamp), Hamel Husain (LLM eval course), Google hiring managers

---

## What It Is

An AI-powered financial anomaly detection system for Nasdaq-100 SEC filings. Flags quarters where a company's numbers diverged from its own history and its peer group — **and where management's narrative didn't acknowledge it.**

**One-line pitch:** RedInk flags the quarters where a company's story stopped matching its numbers.

**Target URL:** tryredink.surge.sh

---

## Architecture (all four layers feed this UI)

```
qqq-anomaly-lab-repo  →  GCS (analysis JSONs + narrative JSONs)
        ↓
scoring-pipeline      →  quarterly_scores_detailed.csv
                         (anomaly score + drivers + divergence_label + cited_passage)
        ↓
redink-ui             →  live demo
        ↑
qqq-eval-suite        →  validates model quality (golden dataset + LLM judge)
```

---

## What the Demo Shows (target state by April 23)

1. Ranked list of anomalies across QQQ universe
2. Click a row → detail panel:
   - Anomaly score + self-history z-score + peer-relative z-score
   - Top financial drivers (driver bars)
   - **Narrative divergence badge: CONTRADICTS / NEUTRAL / CORROBORATES**
   - **Cited MD&A passage** — exact quote from management
   - **Confidence score**
   - SEC filing link
3. Dataset Insights tab — portfolio-level patterns + divergence breakdown
4. Trust chips — model quality indicators

**Hero demo row:** WBD (Warner Bros. Discovery) Q2 2022
- Score: 100.0 | Self: 4.29 | Peer: 3.85
- Post-merger: revenue + assets surging, profitability collapsed
- Expected divergence: CONTRADICTS — management narrative bullish while numbers break down

---

## Key Decisions

| Decision | Choice | Reason |
|----------|--------|--------|
| Design reference | Stripe Dashboard | Clean, professional, not Bloomberg-dark |
| Data source (v0/v1) | CSV from scoring-pipeline | Avoids auth complexity; BigQuery is v2 |
| Review state | localStorage | Sufficient for v0; CSV export in v2 |
| Anomaly scorer | Robust Mahalanobis Distance | Handles outlier contamination in financial data |
| Vector store | ChromaDB | Zero infra, right scale (~3,000 chunks), runs in Cloud Shell |
| Embeddings | Google text-embedding-004 | Native GCP, consistent with ecosystem |
| Divergence LLM | Claude Sonnet (Anthropic API) | Best-in-class for nuanced text comparison |
| Deployment v1 | Firebase Hosting | Live at redink-ui-prod.web.app |
| Deployment v2 | Google Cloud Run | BigQuery connection + production credibility |
| 10k-anomaly | Absorbed into scoring-pipeline | One product, one demo, no parallel builds |

---

## Release Gate (must pass before video recording)

- [ ] WBD Q2 2022 returns CONTRADICTS with a real cited passage
- [ ] Divergence badge renders correctly in detail panel (all three states)
- [ ] `company_name` displays correctly (not blank)
- [ ] 80%+ anomaly explanations marked good/needs-review
- [ ] 100% of displayed rows have valid filing URL
- [ ] All trust chips render correctly
- [ ] No duplicate rows
- [ ] Live URL loads in < 3 seconds

---

## v0 — Complete ✅
Two-panel layout, driver bars, trust chips, SEC filing links, review buttons with localStorage, Dataset Insights tab, AI analyst narratives, CI/CD (GitHub Actions), Vitest + ESLint.

## v1 — Demo target (April 23)

| Item | Status | Priority |
|------|--------|----------|
| Fix `company_name` display (blocked on scoring-pipeline) | ⬜ | P0 |
| Read CSVs from GCS bucket (not bundled file) — fetch `scoring_output/` directly; UI always shows latest scores | ⬜ | P0 |
| Consume `divergence_label`, `confidence_score`, `cited_passage` from CSV | ⬜ | P0 |
| Divergence badge in list panel (color-coded) | ⬜ | P0 |
| Narrative section in detail panel (label + confidence + cited passage) | ⬜ | P0 |
| Dataset Insights: divergence breakdown (% CONTRADICTS etc.) | ⬜ | P1 |
| Self z-score vs peer z-score breakdown | ⬜ | P1 |
| Deploy to live URL | ⬜ | P0 — needed for video |

## v2 — Post-April-25

| Item | Notes | Priority |
|------|-------|----------|
| Full 1,354-row dataset + virtual scrolling | Potential paid tier; free users see review pack only | P2 |
| BigQuery connection | Replace CSV with live query | P0 |
| Migrate to Vite + React project (from CDN React in index.html) | Pre-req for OAuth + PostHog SDKs; port existing components into separate files | P0 |
| Cloud Run deploy | Production URL; Firebase Hosting is v1 | P1 |
| Google OAuth login | Chat feature, Q&A, feature request submission; public viewing stays open | P1 |
| PostHog integration | Pageviews, row selections, filter usage, errors — improve UI from real behavior | P1 |

---

## Open Questions

| # | Question | Status |
|---|----------|--------|
| OQ-01 | Vector store | ✅ Closed — ChromaDB |
| OQ-03 | Eval ticker universe | ✅ Closed — top 50 by anomaly score |
| OQ-06 | Q4/10-K period handling | ⬜ Deferred to post-Apr-25 |
