# Project: Script-vs-Filing Divergence (RedInk v2)
**Status:** Active — kicking off Week 1
**Target ship date:** June 21, 2026 (full Google-bait bundle)
**Q3 application gate:** July 1, 2026
**Path:** Spans `qqq-anomaly-lab-repo/`, `scoring-pipeline/`, `redink-ui/`, `qqq-eval-suite/`

---

## One-line pitch
RedInk now catches the cases where **what management said on the earnings call** and **what they wrote in the 10-Q filed weeks later** told different stories about the same numbers.

## Why this exists
Today RedInk compares one axis: *MD&A text vs the numbers*. Result is CONTRADICTS / NEUTRAL / CORROBORATES on filing-vs-financials.

Adding earnings transcripts unlocks a second axis: *call statement vs filing statement* — even when both agree directionally with the numbers, the *change in tone* between a live, less-scripted call and the lawyer-touched filing 30 days later is a real analyst signal.

## The four-quadrant divergence matrix

| Call says | Filing says | Numbers show | Label |
|---|---|---|---|
| Strong | Strong | Weak | CONTRADICTS — narrative ignored numbers (existing) |
| Strong | Hedged | Weak | **SOFTENED** — story softened between call and filing |
| Hedged | Strong | Strong | **SANDBAGGED** — CFO downplayed on call, filing more bullish |
| Strong | Strong | Strong | ALIGNED — corroborated (no action) |

The two new labels (SOFTENED, SANDBAGGED) are the wedge. No public transcript tool surfaces these well.

## Architecture — agentic pipeline

```
Earnings transcript (Quartr API)  →  GCS  ┐
                                          ├──→  script_vs_filing_divergence agent ──→  BQ table: transcript_divergence
10-Q MD&A (existing GCS)  ────────────────┤                                                 ↓
                                          │                                          redink-ui "Call vs Filing" tab
Quarterly drivers (scoring-pipeline)  ────┘
```

**Agent design (the multi-step part):**
1. Tool A: retrieve Q&A chunks from transcript matching financial topic
2. Tool B: retrieve MD&A chunks from filing matching same topic
3. Tool C: retrieve numerical drivers (anomaly score components)
4. Synthesis step: classify (CONTRADICTS / SOFTENED / SANDBAGGED / ALIGNED) + cite call quote + cite filing quote + confidence

This is the first genuinely **agentic workflow** in RedInk (Goal 4 KR1).

## Work split across repos

| Layer | Repo | Deliverable |
|---|---|---|
| Data | `qqq-anomaly-lab-repo` | (1) FMP ingestion → GCS bucket `qqq-anomaly-raw-sg/transcripts/<ticker>/<year>_Q<n>.json` (raw FMP payload). (2) Three-pass structuring → GCS `transcripts_structured/<ticker>/<year>_Q<n>.json` (turns array with role + section). (3) **NEW: 10-K ingestion** mirroring existing 10-Q pattern → GCS `narrative/<ticker>/<year>_FY.json` for annual filings. |
| Scoring | `scoring-pipeline` | `script_vs_filing_divergence.py` agent (3-tool retrieval + synthesis), BQ table `qqq_finance.transcript_divergence` |
| UI | `redink-ui` | "Call vs Filing" tab in detail panel, side-by-side quote pairs, divergence label badge with confidence |
| Evals | `qqq-eval-suite` | 30-row golden set (manually labeled), judge prompt for the 4 labels, baseline TPR/TNR + regression run |

## Decisions

| # | Decision | Choice | Reason |
|---|---|---|---|
| TD-01 | Transcript source | **FMP Premium tier — CONFIRMED WORKING** via MCP server in qqq-anomaly-lab-repo session (2026-05-19). Returns flat content string only, no structured fields. | ~$70/mo, cancel July 1. Calendar reminder required. |
| TD-02 | v1 scope | **Full QQQ × every fiscal quarter Q1 2020 → current (~2,250 transcripts across ~91 unique companies)** | Captures COVID, 2022 inflation/Fed-tightening, 2023 banking — the richest narrative-divergence windows in recent memory. Headline: "I analyzed 2,250 earnings calls through COVID, inflation, and AI hype cycles." |
| TD-03 | Ship plan | **Full Google-bait bundle** | Closes Goal 1 KR2: live + eval report + diagram + 2-min video + LinkedIn |
| TD-04 | Agent prompt iteration ceiling | 3 days max | Time-boxed; v2 prompt is post-Q3 |
| TD-05 | Eval-first | Label 30 cases BEFORE writing the agent | Hamel's bar |
| TD-06 | Q&A separation | **Deterministic pivot-phrase detection** in qqq-anomaly-lab-repo structuring pass (FMP returns flat string, no `is_qa` flag) | Search content for first occurrence of {"first question", "open the line for questions", "open the call for questions", "turn over to Q&A"}; mark turns before/after. Expected ~95%+ accuracy. |
| TD-07 | Speaker role attribution | **Claude Haiku one-shot classification per transcript** (FMP returns no `speaker_type`) | Collect unique speaker names per transcript; one Haiku call returns {operator/executive/analyst/ir} mapping. ~$0.005/transcript × 2,250 = ~$11 one-time. Preserves analyst-pressure axis. |
| TD-08 | Structuring pipeline location | **qqq-anomaly-lab-repo** at ingestion time (not scoring-pipeline) | Matches existing pattern: raw HTML → cleaned narrative JSON → GCS. New equivalent: raw transcript string → structured turns JSON → GCS at `transcripts_structured/<ticker>/<year>_Q<n>.json` |
| TD-09 | Q4 handling | **Add 10-K ingestion to Week 1** (Q4 calls compare to 10-Ks, not 10-Qs) | Q4 is the highest-signal quarter (annual narrative drift, lawyer-touched language). 10-K ingestion was already roadmapped post-Apr-25; pulling it into Week 1 unlocks ~25% more hero candidates. |

## Eval plan
- **Golden set:** 30 (ticker, quarter) pairs sampled from existing top-50 anomaly list. Each labeled by hand into one of {CONTRADICTS, SOFTENED, SANDBAGGED, ALIGNED, INSUFFICIENT_EVIDENCE} after reading both the transcript and the 10-Q.
- **Judge:** Claude Sonnet, structured prompt with the four-quadrant matrix as schema; faithfulness check on citations.
- **Metrics:** Label accuracy, citation-grounding precision (cited quote actually appears in source), confidence calibration.
- **Regression run:** Every prompt change re-runs the full golden set; ship only if accuracy ≥ baseline.

## Ship bundle (Google-bait checklist)
- [ ] Live in `redink-ui-prod.web.app` — "Call vs Filing" tab visible in detail panel
- [ ] Public eval report (blog post or `qqq-eval-suite` README section) — 30-case golden set, results, what improved
- [ ] Architecture diagram updated to show transcript pipeline + agent
- [ ] 2-minute demo video: pick 2-3 hero rows showing SOFTENED and SANDBAGGED, walk through the quote pairs
- [ ] Clean README on each repo touched, with this project listed
- [ ] **3 LinkedIn posts** drafted as work progresses (see schedule below)

## Schedule

```
Week 1 (May 18–24):  qqq-anomaly-lab-repo  →  Quartr ingestion + GCS storage
                     LinkedIn Post #1 draft: "Choosing a transcript data source"

Week 2 (May 25–31):  scoring-pipeline  →  divergence agent + BQ schema
                     qqq-eval-suite  →  30-row golden set + judge prompt + baseline
                     LinkedIn Post #2 draft: "Designing an agent that catches when CFOs change their story"

Week 3 (Jun 1–7):    redink-ui  →  Call vs Filing tab in detail panel
                     scoring-pipeline  →  run on full QQQ × 4 quarters → BQ

Week 4 (Jun 8–14):   End-to-end test, eval report write-up, hero rows identified
                     LinkedIn Post #3 draft: "What we found in 400 earnings calls"

Week 5 (Jun 15–21):  Architecture diagram, 2-min video, README polish
                     All 3 LinkedIn posts published (spaced across the week)

Week 6 (Jun 22–28):  Buffer / interview prep / referral outreach kicks off
```

## Risks

| Risk | Mitigation |
|---|---|
| Regex turn-segmentation accuracy < 95% across 90 companies | Log unparsed turn count per transcript. If any transcript has > 5% unparsed lines, flag for manual inspection. Expect 2-3 edge-case companies to need format-specific tweaks. |
| Pivot-phrase Q&A detection misses unusual transcripts (no operator, conference setup) | If none of the 4 pivot phrases match, log and skip Q&A flagging for that transcript. Agent run can still proceed on prepared remarks only. |
| Haiku classification mislabels analyst as IR or vice versa | Spot-check 10 random transcripts after structuring pass. If accuracy < 95%, switch to Sonnet for classification (~5× cost, still ~$55). |
| FMP coverage gaps in long-tail QQQ tickers | Spot-check 3 mega-caps + 3 long-tail Day 1. Companies that joined QQQ post-2020 (RIVN, GFS, others) will have shorter transcript histories — skip gracefully, don't error. |
| 10-K ingestion takes longer than 2 days | Existing 10-Q parsers in qqq-anomaly-lab-repo are the template; 10-K is similar SEC EDGAR shape. If it slips, fall back to Q4 strategy B (ingest transcripts only, agent skips Q4 in v1). |
| Tight Week 1 timeline (5 days remaining as of May 19) | Slip into Week 2 if needed; absorb from Week 6 buffer. Week 1 deliverables: raw transcripts in GCS + structured transcripts in GCS + 10-K narrative JSONs in GCS. |
| Agent prompt iteration eats Week 2 | Time-boxed to 3 days; lock and ship |
| Bundle perfectionism | Each artifact gets ONE pass, then ships |
| "Just one more feature" creep | Park on PortfolioBoard. Ship this first |
| Forgetting to cancel FMP subscription | Calendar reminder July 1 — pull complete, no recurring need |
| Fiscal vs calendar quarter confusion (AAPL fiscal Q1 = calendar Q4) | FMP's `quarter` parameter is fiscal — ingestion iterates fiscal quarters per company. Document in code. |

## Relationship to existing tasks
- **`build-earnings-call-intelligence-agent.md` (Rank #10, P3, standalone)** — different project. That's a single-call analyst brief generator. This is a divergence detector inside RedInk. Both could exist; this one ships first.
- **`scoring-pipeline-narrative-divergence`** — the existing MD&A-vs-numbers divergence. This work *adds a second axis*, doesn't replace it.

## Open questions
- [x] ~~OQ-TD-01~~: Resolved 2026-05-19 — FMP Premium tier works for transcripts (flat content string only, no structured fields).
- [x] ~~OQ-TD-02~~: Resolved by TD-06 — deterministic pivot-phrase detection in structuring pass.
- [ ] OQ-TD-03: Eval report location — qqq-eval-suite README or separate write-up? Decide Week 4.
- [x] ~~OQ-TD-04~~: Moot — FMP Premium does not return sentiment scores. Sentiment is a future LLM-derived signal if needed; not in v1 scope.
- [ ] OQ-TD-05: Regex turn-segmentation accuracy across all 90 companies — verify Week 1 Day 2 by sampling 30 random transcripts and counting unparsed lines.
- [ ] OQ-TD-06: Haiku classification accuracy threshold — verify Week 1 Day 3 by manually checking 10 sample transcripts. If < 95%, escalate to Sonnet.
- [ ] OQ-TD-07: For Q4 transcripts ↔ 10-K comparisons, do we use the entire 10-K MD&A as one chunk corpus, or pre-segment by topic (revenue / margins / outlook)? Decide Week 2 alongside agent design.
