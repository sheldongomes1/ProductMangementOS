---

kanban-plugin: board
archived: true
archived_date: 2026-05-29
note: "Snapshot of the April-25 demo sprint board. Superseded by RedInkBoard.md (Phase D / RedInk v2). Kept for the sprint record."

---

## Done

- [x] [[redink-bricks1-3-complete|RedInk Bricks 1–3: Foundation Complete]] #P0
- [x] [[qqq-hw1-complete|Hamel HW1: system_prompt_v1.txt Complete]] #P0


## In Progress

- [ ] [[qqq-hw2-golden-dataset|Hamel HW2: Golden Dataset (20 Labeled Traces)]] #P0 🔴 Overdue — run test_prompt.py now
- [ ] [[redink-brick4-ui-v0|RedInk Brick 4: Analyst-Facing UI v0]] #P0


## This Week

- [ ] [[scoring-pipeline-fix-company-cik|scoring-pipeline: Fix company_name and cik Columns]] #P0 ⏳ Apr 10
- [ ] [[scoring-pipeline-commit-github|scoring-pipeline: Commit All Code to GitHub]] #P0 ⏳ Apr 10
- [ ] [[scoring-pipeline-upload-gcs|scoring-pipeline: Upload Scoring Outputs to GCS]] #P0 ⏳ Apr 10


## Next (before Apr 25)

- [ ] [[qqq-hw3-code-evals|Hamel HW3: code_evals.py + Judge Validated]] #P1 ⏳ Apr 12–19
- [ ] [[redink-brick5-trust-indicators|RedInk Brick 5: Trust Indicators + Driver Visualization]] #P1
- [ ] [[redink-brick6-review-interface|RedInk Brick 6: Review Interface (Good / Needs Review / Skip)]] #P1
- [ ] [[scoring-pipeline-narrative-divergence|scoring-pipeline: Build Narrative Divergence Module]] #P1 ⏳ Apr 24
- [ ] [[redink-ui-consume-gcs|redink-ui: Consume GCS Bucket Directly]] #P1 ⏳ Apr 20
- [ ] [[redink-ui-narrative-divergence-ui|redink-ui: Narrative Divergence UI (Badge + Cited Passage)]] #P1 ⏳ Apr 24
- [ ] [[redink-eval-confidence-ui|RedInk: Eval Confidence UI Integration]] #P1 ⏳ Apr 23


## Post-Sprint

- [ ] [[qqq-v2-prompt|Hamel: Prompt v2 with Measurable Improvement]] #P2 ⏳ Apr 26
- [ ] [[qqq-demo-prep|Hamel: Demo Day Prep — GitHub Polish + Rehearsal]] #P2 ⏳ May 1
- [ ] [[redink-brick7-8-dataset-export|RedInk Bricks 7–8: Full Dataset + CSV Export]] #P2
- [ ] [[redink-brick9-deploy|RedInk Brick 9: Deploy to tryredink.surge.sh]] #P2
- [ ] [[redink-brick10-11-bigquery-release-gate|RedInk Bricks 10–11: BigQuery + Release Gate Dashboard]] #P3


## RedInk v2 — Script-vs-Filing Divergence (May–Jun 2026)

> Full spec: `Projects/transcript-divergence.md` · Tracking task: `Tasks/build-transcript-divergence-v1.md` · Target ship: **June 21, 2026**

- [ ] [[build-transcript-divergence-v1|Build: Script-vs-Filing Divergence (RedInk v2)]] #P0 ⏳ Jun 21
- [x] FMP Premium subscribed + MCP server live in qqq-anomaly-lab-repo (smoke test passed AAPL Q1 FY2024) — 2026-05-19
- [ ] **Set July 1 cancel reminder for FMP subscription ⏳ May 19 (today)**
- [ ] Day 1: FMP ingestion pipeline + spot-check on 6 QQQ tickers ⏳ May 19
- [ ] Day 2: Full ingestion run (~2,250 transcripts Q1 2020 → current) ⏳ May 20
- [ ] Day 3: Three-pass structuring (regex + pivot + Haiku classification) ⏳ May 21
- [ ] Day 4: 10-K ingestion pipeline (Q4 dependency) ⏳ May 22
- [ ] Day 5: Verification + edge case fixes ⏳ May 23
- [ ] Day 6: LinkedIn Post #1 draft — "When the vendor's data shape doesn't match your spec" ⏳ May 24
- [ ] Week 2: 30-row golden set + divergence agent + judge baseline ⏳ May 31
- [ ] Week 3: "Call vs Filing" tab in redink-ui + full QQQ run ⏳ Jun 7
- [ ] Week 4: Eval report + hero rows identified ⏳ Jun 14
- [ ] Week 5: Architecture diagram + 2-min video + 3 LinkedIn posts published ⏳ Jun 21
- [ ] LinkedIn Post #1 draft: "Choosing a transcript data source" ⏳ May 24
- [ ] LinkedIn Post #2 draft: "Designing an agent that catches when CFOs change their story" ⏳ May 31
- [ ] LinkedIn Post #3 draft: "What we found in 400 earnings calls" ⏳ Jun 14


## Blocked

- [ ] [[marily-demo-day-prep|Marily Demo Day Prep (May 1)]] #P1 🔴 Confirm: does Marily course still require separate submission, or is RedInk demo sufficient?


%% kanban:settings
```
{"kanban-plugin":"board","list-collapse":[false,false,false,false,true,false],"new-note-folder":"Tasks","new-note-template":"examples/example_files/example_task.md","show-checkboxes":true}
```
%%
