# Roadmap — RedInk
Last updated: 2026-07-04 (reconciliation refresh)

> **🔴 2026-07-04 STATUS BANNER — read before trusting the tables below.**
> **RedInk v2 (Phase D / script-vs-filing divergence) STALLED and did NOT ship by the Jun 21 target.**
> The transcript pipeline was never run (GCS `transcripts_raw/` empty), its code is still uncommitted in
> qqq-anomaly-lab-repo (last commit Apr 11), and it is blocked on one un-made decision: the extraction "bite"
> schema. FMP (~$70/mo) is still billing with zero output — cancel if v2 is deferred.
> **Open decision:** Go / No-Go on v2 (see RedInkBoard). If No-Go, the Google story leads with three live
> Cloud Run products instead: PM Confessional, Strategic Fit Canvas, and Signal Intelligence System (Google
> ADK multi-agent). The Phase D tables below describe the *intended* plan, not shipped state.
> Full detail: `reports/refresh/2026-07-04.md`.

**One product. One demo. One story.**
RedInk is a financial anomaly detection system for Nasdaq-100 SEC filings. It flags quarters where a company's numbers diverged from its own history and its peer group — and where management's narrative didn't acknowledge it.

This is the product Sheldon demos to Marily, Hamel, and Google. Same demo, same story, same URL.

> **Post-Apr-25 status note:** The Marily/Hamel demo window (April 25) has passed. Phase A/B/C status below is pre-deadline state and needs a refresh once Sheldon confirms what shipped. The active build now is **Phase D — Script-vs-Filing Divergence (Transcript Integration)**, targeting June 21 to be Google-application-ready by July 1.

---

## North Star
Get hired at Google as a PM — demonstrating deep AI product thinking through a shipped, eval-first product with grounding, narrative divergence detection, and production discipline.

**Two separate deadlines — do not conflate:**

| Milestone | Deadline | What it requires |
|-----------|----------|-----------------|
| RedInk demo video submitted | **April 25, 2026** | Working demo, narrative divergence live, video recorded |
| Google application ready | **Q3 2026 (target)** | RedInk at Google-bait bar + warm referral + mock interviews done + 20+ LinkedIn posts |

April 25 is a course deadline. Getting hired at Google is a longer play — the portfolio needs to be truly impressive, not just submitted. RedInk is the foundation; the Google-bait upgrades (evals report, architecture diagram, 2-min video, clean README) happen in May–June after Demo Day.

---

## What the Demo Shows (Target State by April 25)

A recruiter or course evaluator opens RedInk and sees:

1. **A ranked list of anomalies** — top quarters across the QQQ universe, sorted by anomaly score
2. **Click any row** → detail panel with:
   - Anomaly score + self-history z-score + peer-relative z-score
   - Top financial drivers (driver bars with magnitude)
   - **Narrative divergence label: CONTRADICTS / NEUTRAL / CORROBORATES**
   - **Cited MD&A passage** — the exact sentence where management said the opposite of what the numbers show
   - **Confidence score** — how certain the model is
   - SEC filing link
3. **Dataset Insights tab** — portfolio-level patterns, divergence breakdown across the universe
4. **Eval quality indicators** — trust chips showing model quality status

**Hero demo row:** WBD (Warner Bros. Discovery) Q2 2022 — Score 100.0. Revenue and assets surging post-merger while profitability collapsed. MD&A says business is strong. Numbers say otherwise.

---

## Architecture — Four Layers

```
Layer 1: Data        qqq-anomaly-lab-repo  →  GCS (1,906 analysis JSONs + 1,831 narrative JSONs)
Layer 2: Scoring     scoring-pipeline      →  quarterly_scores_detailed.csv (anomaly + divergence)
Layer 3: UI          redink-ui             →  live demo at tryredink.surge.sh (or Cloud Run)
Layer 4: Evals       qqq-eval-suite        →  golden dataset + LLM judge + TPR/TNR metrics
```

**10k-anomaly (Marily capstone zip): absorbed.** Its features — narrative divergence, RAG, eval framework — are built inside scoring-pipeline and redink-ui. The Marily demo IS RedInk.

---

## Layer 1: qqq-anomaly-lab-repo — Data Ingestion
**Status: Done ✅** (baseline — minor cleanup remaining)

| Item | Status |
|------|--------|
| 1,906 analysis-ready JSON bundles (101 tickers, 2021–2026) | ✅ Done |
| 1,831 narrative JSON files in GCS (`narrative/`) | ✅ Done |
| Em-dash parsing fix (6 tickers, 108 files re-extracted) | ✅ Done (Apr 6) |
| Review 8 remaining quality flags | ⬜ Post-Apr-25 |
| Foreign filer decision (ARM, ASML, CCEP, FER, PDD, TRI) | ⬜ Post-Apr-25 |
| Scheduled pipeline refresh | ⬜ Post-Apr-25 |

---

## Layer 2: scoring-pipeline — Anomaly Scoring + Narrative Divergence
**Status: Active — anomaly scoring done, narrative divergence to build**

### Phase A — Fixes (do first, unblocks everything)
| Item | Status |
|------|--------|
| Fix empty `company_name` / `cik` columns in flatten.py | ⬜ |
| Commit all code to GitHub (`sheldongomes1/scoring-pipeline`) | ⬜ |
| Upload outputs to GCS (`build_review_pack.py --upload-gcs`) | ⬜ |

### Phase B — Narrative Divergence (the new feature)
| Item | Status |
|------|--------|
| `narrative_divergence.py` — load narrative JSON from GCS, chunk MD&A, embed, store in ChromaDB | ⬜ |
| `score_narrative_divergence.py` — for each top anomaly: retrieve top-3 chunks, call Claude, output label + confidence + cited_passage | ⬜ |
| Extend `quarterly_scores_detailed.csv` schema: add `divergence_label`, `confidence_score`, `cited_passage`, `divergence_rationale` | ⬜ |
| Run on top_anomaly_review_pack (top 20–50 filings) — not full universe | ⬜ |
| Validate output: WBD Q2 2022 must return CONTRADICTS with a real cited passage | ⬜ |

**Decisions closed:**
- OQ-01: **ChromaDB** — zero infra, runs in Cloud Shell, right tool for ~3,000 chunks. Write-up notes production would use Vertex AI Vector Search.
- Embeddings: Google `text-embedding-004` (already in GCP ecosystem)
- LLM for divergence: Claude Sonnet (Anthropic API)
- Scope for demo: top anomalies only (not full 1,371 filing universe)

### Phase C — Post-April-25
| Item | Status |
|------|--------|
| Add `peer_count` confidence column | ⬜ Post-Apr-25 |
| 10-K annual scoring | ⬜ Post-Apr-25 |
| Full universe narrative divergence | ⬜ Post-Apr-25 |

---

## Layer 3: redink-ui — Analyst-Facing UI
**Status: Active — v0 done, v1 = demo-ready with narrative divergence**

### v0 — Complete ✅
Two-panel layout, driver bars, trust chips, SEC filing links, review buttons, Dataset Insights tab, AI narratives, CI/CD, Vitest + ESLint.

### v1 — Demo target (must be done by April 23)
| Item | Status |
|------|--------|
| Fix `company_name` display (currently blank — blocked on scoring-pipeline fix) | ⬜ |
| **Read CSVs from GCS bucket instead of bundled local file** — fetch `scoring_output/` CSVs directly from `gs://qqq-anomaly-raw-sg/`; UI always shows latest scores without manual file copying | ⬜ |
| Consume new CSV columns: `divergence_label`, `confidence_score`, `cited_passage` | ⬜ |
| Divergence badge in list panel (CONTRADICTS / NEUTRAL / CORROBORATES with color) | ⬜ |
| Narrative section in detail panel: label + confidence + cited passage + rationale | ⬜ |
| Dataset Insights: divergence breakdown (% CONTRADICTS across portfolio) | ⬜ |
| Self z-score vs peer z-score breakdown | ⬜ |
| Deploy to live URL (surge.sh or Cloud Run) | ⬜ |

### v2 — Post-April-25
Full 1,354-row dataset, virtual scrolling, BigQuery connection, CSV export, user auth.

---

## Layer 4: qqq-eval-suite — Eval Framework for RedInk
**Status: Active — HW1 done, HW2 overdue**

This is the eval framework that validates RedInk's outputs — both the anomaly explanations and the narrative divergence labels. This is what makes RedInk a serious product, not a demo.

| Phase | Description | Target | Status |
|-------|------------|--------|--------|
| HW1 | system_prompt_v1.txt | Mar 29 | ✅ Done |
| HW2 | golden_dataset.csv — 20 labeled traces | Apr 5 | 🔄 Overdue — do now |
| HW3 | code_evals.py + LLM-as-judge | Apr 12 | ⬜ |
| HW3+ | Judge validated, TPR/TNR calculated | Apr 19 | ⬜ |
| V2 | Prompt v2 with measurable improvement | Apr 26 | ⬜ Post-deadline |
| Demo | GitHub polished, eval report published | May 1 | ⬜ |

**Next action:** Run `test_prompt.py` → paste output → begin open coding for HW2.

**OQ-03 closed:** Use the top 50 tickers by anomaly score as the labeled eval universe. They're already in `top_anomaly_review_pack.csv`. No separate selection needed.

---

## Phase D — Script-vs-Filing Divergence (Transcript Integration)
**Status: Active (kickoff May 18, 2026) — target ship June 21, 2026**

Full spec: `Projects/transcript-divergence.md`

### What it adds
A second divergence axis. Today RedInk compares MD&A text to numbers. Phase D adds **call statement vs filing statement** — catching the cases where management said one thing on the earnings call and softened (or sandbagged) it in the 10-Q filed weeks later.

### Four-quadrant matrix
| Call | Filing | Numbers | Label |
|---|---|---|---|
| Strong | Strong | Weak | CONTRADICTS (existing) |
| Strong | Hedged | Weak | **SOFTENED** (new) |
| Hedged | Strong | Strong | **SANDBAGGED** (new) |
| Strong | Strong | Strong | ALIGNED |

### Decisions
| # | Decision | Choice |
|---|---|---|
| TD-01 | Transcript source | **FMP Premium tier confirmed working (2026-05-19)** — flat content string only, no structured fields. ~$70/mo, cancel July 1. |
| TD-02 | v1 scope | **Full QQQ × every fiscal quarter Q1 2020 → current (~2,250 transcripts, ~91 unique companies)** |
| TD-03 | Ship plan | Full Google-bait bundle |
| TD-04 | Agent prompt iteration ceiling | 3 days |
| TD-05 | Eval discipline | Label 30-case golden set BEFORE writing the agent |
| TD-06 | Q&A separation | **Deterministic pivot-phrase detection** in qqq-anomaly-lab-repo structuring pass (FMP returns no `is_qa`) |
| TD-07 | Speaker role attribution | **Claude Haiku one-shot classification** per transcript (~$11 total) — FMP returns no `speaker_type` |
| TD-08 | Structuring pipeline location | **qqq-anomaly-lab-repo** at ingestion time — raw → structured → GCS |
| TD-09 | Q4 handling | **Add 10-K ingestion to Week 1** so Q4 calls have a filing counterpart |

### Work split
| Layer | Repo | Deliverable |
|---|---|---|
| Data | qqq-anomaly-lab-repo | Quartr ingestion → GCS, Q&A boundaries preserved |
| Scoring | scoring-pipeline | `script_vs_filing_divergence.py` agent + BQ table `transcript_divergence` |
| UI | redink-ui | "Call vs Filing" tab + side-by-side quote pairs |
| Evals | qqq-eval-suite | 30-row golden set, judge prompt, baseline metrics |

### 5-week build sequence
```
Week 1 (May 18–24):  Quartr ingestion → GCS                + LinkedIn Post #1
Week 2 (May 25–31):  Golden set + agent + judge baseline   + LinkedIn Post #2
Week 3 (Jun 1–7):    UI "Call vs Filing" tab + full run
Week 4 (Jun 8–14):   Eval report + hero rows               + LinkedIn Post #3
Week 5 (Jun 15–21):  Architecture diagram + 2-min video + README polish + posts published
Week 6 (Jun 22–28):  Buffer / interview prep / referral outreach kicks off
```

### Risks
- FMP tier confusion (`transcript_split` may not be on Ultimate-only) → Day 1 pricing-page verification + trial-call test before checkout
- FMP coverage gaps in long-tail QQQ → Spot-check 6 tickers Day 1
- Forgetting to cancel FMP subscription → Calendar reminder July 1
- Agent prompt iteration creep → 3-day ceiling, then lock and ship
- Bundle perfectionism → each artifact gets ONE pass

---

## 18-Day Sprint to April 25 (HISTORICAL — pre-deadline plan)

```
Apr 7–9   (Days 1–3):  scoring-pipeline fixes (company_name, GitHub commit, GCS upload)
Apr 10–13 (Days 4–7):  narrative_divergence.py built + running on top anomalies
Apr 12    (Day 6):     HW3 due — code_evals.py (run parallel to narrative work)
Apr 14–17 (Days 8–11): redink-ui v1 — narrative divergence UI + divergence badge + deploy
Apr 18–20 (Days 12–14): HW3+ — judge validated, TPR/TNR calculated
Apr 21–23 (Days 15–17): Full end-to-end demo rehearsal. Polish. Hero row confirmed.
Apr 24    (Day 18):    Buffer + final checks
Apr 25    (Day 19):    Video recorded and submitted. ✅
```

---

## Open Questions (remaining)

| # | Question | Status |
|---|----------|--------|
| OQ-01 | Vector store | ✅ Closed — ChromaDB |
| OQ-03 | 50-ticker eval universe | ✅ Closed — top 50 by anomaly score |
| OQ-06 | Q4/10-K period handling | ⬜ Deferred — not needed for demo |
| OQ-07 | Does 100-case eval dataset meet Hamel's bar? | ⬜ Ask Hamel (post-HW2) |

---

## Risks

| Risk | Impact | Mitigation |
|------|--------|-----------|
| HW2 already overdue | Cascades to HW3 (due Apr 12) | Start today — run test_prompt.py now |
| Narrative divergence build takes longer than expected | Demo has no new feature | Scope to top 20 filings only; don't boil the ocean |
| `company_name` blank in UI | Demo looks unfinished | Fix in scoring-pipeline first, before any UI work |
| redink-ui not deployed by Apr 23 | No live URL for video | Surge.sh deploy is 10 minutes — prioritize over Cloud Run |
| WBD row doesn't produce CONTRADICTS | Hero demo broken | Validate this row first before building full pipeline |

---

## Completed Milestones

- [x] Product framing — eval-first QQQ anomaly detection
- [x] Data foundation — 1,906 analysis JSONs + 1,831 narrative JSONs in GCS
- [x] Anomaly scorer — Robust Mahalanobis Distance, 1,371 filings scored
- [x] system_prompt_v1.txt (HW1)
- [x] Failure mode taxonomy (MAGNITUDE_UNDERSTATEMENT, WRONG_ROOT_CAUSE, etc.)
- [x] redink-ui v0 — full UI with driver bars, trust chips, review interface, CI/CD, tests
- [x] Dataset Insights tab — portfolio-level pattern analysis
- [x] AI analyst narratives + score tooltips
- [x] Claude Code course — all lessons through 23e
- [x] One-product decision — Marily + Hamel + Google all see RedInk
- [x] OQ-01 closed — ChromaDB
- [x] OQ-03 closed — top 50 by anomaly score
