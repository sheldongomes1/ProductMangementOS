# 21-Day Agentic AI Bootcamp — Personal Roadmap

**Your run:** Day 1 = **Mon Jun 14, 2026** → Day 21 = **Sat Jul 4, 2026**
**P0** = bootcamp learning (self-tracked). **P1** = the RedInk build task for the day. **P2** = stretch / Google job-search.

> **Re-sequenced Jun 15:** the v2 transcript flagship (G5) is **front-loaded across all of Week 1** so it *ships* Day 8 instead of *starting* Day 8. Depth gaps (agentic, grounding, telemetry) move to Week 2; evals + polish + Google to Week 3.
> **Job search = Google only.** **Repo boundary:** plan in product-os, build in the named repo.

---

## 🔴 Why the re-sequence (2026-06-15 audit)
Build stalled — no commits in ~3 weeks; the transcript flagship is uncommitted code that has **never run**, 6 days from the Jun 21 ship target. Already-done items removed from the build thread: deploy (tryredink.dev live), RAG decision (documented), 10-K narratives (475 files extracted), HW3/HW4 evals (champion v2 4.72/5.0). Full evidence: `analysis/roadmap/21day-redink-gap-analysis.md`.

---

## WEEK 1 — Foundations + FLAGSHIP TRANSCRIPT SPRINT (Days 1–7 · Jun 14–20)

### Day 1 — Mon Jun 14 · Env Setup + AI PM Job Landscape
- **P0:** Install Claude Code + OpenClaw; run a test command in each to confirm they work. Watch "AI Jobs Landscape" and write 3 bullets on Google's AI PM hiring signals. Write your 3-sentence "why AI PM now" statement.
- **P1 — 🔴 CRITICAL (commit sweep):** In `qqq-anomaly-lab-repo`, `git add` + commit + push the 8 untracked transcript files. Merge `scoring-pipeline`'s `feat/auto-20260408-1316` branch to main. Commit `redink-ui`'s uncommitted Cloud Run config. (Backs up 3 weeks of work + cleans version control.)
- **P2:** Add target Google AI PM roles + referral contacts to `PortfolioBoard.md`.

### Day 2 — Tue Jun 15 · History of Agentic AI + CLAUDE.md
- **P0:** Watch "A Brief History of Agentic AI"; add one paragraph to your `CLAUDE.md` context-building section. Run Claude Code over 3 Google AI-PM JDs and list the top 5 required skills.
- **P1 — 🚀 FLAGSHIP:** In `qqq-anomaly-lab-repo`, run the transcript **spot-check** (6 tickers / 24 calls via `spot_check_transcripts.py`). Confirm FMP → structure → Haiku produces clean output. Fix any breakage before the full run.
- **P2:** Paste the documented "why no RAG" rationale (`task_definition.md:296`) into your interview talking-point doc.

### Day 3 — Wed Jun 16 · Agentic Loop & Harness Pattern *(reconstructed)*
- **P0:** Watch "Agentic Loop and What's Changing"; write a 5-line summary of the harness pattern (plan → act → observe → repeat). *[Screenshot was cut off; rest inferred.]*
- **P1 — 🚀 FLAGSHIP:** Kick off the **full transcript ingestion** (~2,250 transcripts, Q1 2020 → current, ~91 QQQ cos) to GCS via `precompute_transcripts.py`. Monitor for rate-limits/errors; let it run.
- **P2:** Diagram RedInk's current one-shot LLM calls; mark where the agentic loop will go.

### Day 4 — Thu Jun 17 · Claude Code vs OpenClaw vs Hermes
- **P0:** Configure OpenClaw. Write a 1-page "Claude Code vs OpenClaw: when to use which" with 3 scenarios.
- **P1 — 🚀 FLAGSHIP:** **Structure all ingested transcripts** (regex split + pivot-phrase Q&A + Haiku role classification via `structure_transcripts.py`); upload structured JSON to GCS; verify the structured count matches the ingested count.
- **P2:** Draft the "Build vs Buy: Claude Code vs OpenClaw for RedInk" note.

### Day 5 — Fri Jun 18 · n8n Foundations + First Automation
- **P0:** Set up n8n; build WF1 (Slack→email) and WF2 (job-listing scraper); confirm both run. Answer 1 product-sense question in writing using CIRCLES.
- **P1 — 🚀 FLAGSHIP:** In `scoring-pipeline`, build the **transcript-vs-filing divergence scoring step** (load transcript + MD&A from GCS → prompt Claude → output `divergence_label` + `cited_passage` + `rationale`). Test on 3 filings.
- **P2:** Point the n8n scraper at Google AI PM postings (Careers + LinkedIn).

### Day 6 — Sat Jun 19 · n8n Advanced + Stories
- **P0:** Build WF3 (AI-news RSS) and WF4 (Google AI-PM req alert). Write STAR stories for your top 10 behavioral questions.
- **P1 — 🚀 FLAGSHIP:** In `scoring-pipeline`, **wire 10-K (annual) narratives into the divergence scoring** for Q4 comparison (10-K narratives already extracted, 475 files). Test on 3 annual filings.
- **P2:** Draft a RedInk STAR story (precision 33→90% via eval-driven dev).

### Day 7 — Sun Jun 20 · Week 1 Review + Mock Interview
- **P0:** Complete a full mock (1 technical + 1 product + 1 execution); write down your 3 weakest answers. Produce a 1-page Week-1 cheat sheet.
- **P1 — 🚀 FLAGSHIP (dress rehearsal):** Run the full pipeline end-to-end; materialize transcript + 10-K divergence to BigQuery; spot-verify 5 known cases (e.g., WBD Q2 2022) and fix obvious errors.
- **P2:** Record the 90-second RedInk demo narration.

---

## WEEK 2 — SHIP + DEPTH GAPS (Days 8–14 · Jun 21–27)

### Day 8 — Mon Jun 21 · mini-Steve (OpenClaw) · **SHIP v2**
- **P0:** Build the mini-Steve assistant scaffold in OpenClaw (calendar + email stub that runs).
- **P1 — 🚀 SHIP:** Surface transcript-vs-filing divergence in `redink-ui` (new column/view from the new BQ table). Restore the CD workflow. **Deploy to tryredink.dev and verify v2 is live.**
- **P2:** Write a 1-paragraph mini-Steve portfolio blurb.

### Day 9 — Tue Jun 22 · Calendar & Email Automation
- **P0:** Add working calendar + email automation to mini-Steve (multi-step tool use, end-to-end test).
- **P1 — ⚠️ G4 grounding:** In `redink-ui`, **display `divergence_rationale`** (fetched but never shown) and **hyperlink each cited passage to its SEC filing source**.
- **P2:** Use mini-Steve to draft outreach to 3 Google contacts.

### Day 10 — Wed Jun 23 · PRD → Prototype
- **P0:** Take a written PRD to a working prototype with Claude Code and run it.
- **P1 — ⚠️ G4 grounding:** In `scoring-pipeline`, add `cited_passage` to the **analyst-briefs and analyst-actions output schemas** (they already receive it as input). Re-run; confirm citations persist to BQ.
- **P2:** Save the PRD→prototype as a case-study draft.

### Day 11 — Thu Jun 24 · OpenClaw Architecture
- **P0:** Write the OpenClaw architecture teardown (good/bad/ugly: security, cost, legal) as a 1-pager.
- **P1 — 🔴 G2 agentic:** In `scoring-pipeline`, **write the spec** for the "investigate this anomaly" multi-step workflow (fetch filing → pull drivers → check divergence → propose next artifact, with tool use).
- **P2:** Reuse the teardown as a Week-3 system-design case study.

### Day 12 — Fri Jun 25 · Build vs Buy
- **P0:** Write a reusable Build-vs-Buy framework doc; apply it to one real RedInk decision (FMP vs build scraper).
- **P1 — 🔴 G2 agentic:** **Build the agentic-loop MVP** in `scoring-pipeline` (multi-step, ≥1 real tool call, returns a grounded next-step). Test on 2 anomalies.
- **P2:** Record a 60-sec Loom explaining the agentic workflow.

### Day 13 — Sat Jun 26 · Vibe Coding Interviews
- **P0:** Do 2 timed vibe-coding prompts; note your mistakes.
- **P1 — 🔴 G2 agentic:** **Wire the "investigate anomaly" workflow into `redink-ui`** (button → multi-step run → result panel). Verify on the live app.
- **P2:** Record a vibe-coding session as portfolio evidence.

### Day 14 — Sun Jun 27 · HM Prep + Week 2 Review
- **P0:** Run AI-assisted HM-call prep; finalize mini-Steve + RedInk v2 as case-study material.
- **P1 — 🔴 G7 telemetry:** **Instrument `scoring-pipeline` LLM calls** — capture `.usage` tokens, cost, and latency per call; log to a run summary. (Zero observability today.)
- **P2:** Line up a Google referral; confirm Google networking calls for week of Jul 1.

---

## WEEK 3 — EVALS + POLISH + PUBLISH + GOOGLE (Days 15–21 · Jun 28–Jul 4)

### Day 15 — Sun Jun 28 · Evals + Observability
- **P0:** Read eval best-practices; write 3 takeaways.
- **P1 — 🔴 G6 + G7 evals:** In `qqq-eval-suite`, **add ~15 metrics** (coverage/calibration/drift) to cross **35 → 50+**, AND **instrument judge runs** with latency/cost/token/failure capture. Produce an updated scorecard.
- **P2:** Draft the "evals are the PRD" LinkedIn post (`VOICE.md`).

### Day 16 — Mon Jun 29 · System-Design Case Study
- **P0:** Practice explaining OpenClaw as a system-design case in a mock loop.
- **P1 — 🔴 G8 bundle:** **Produce the RedInk system-design diagram** (data → scoring → UI → evals); save to `product-os/architecture/`.
- **P2:** Add precision/recall + a threshold curve to the eval suite (stretch on top of Day 15).

### Day 17 — Tue Jun 30 · Publish Case Study #1
- **P0:** Write and publish RedInk case study #1 (problem, approach, evals, results).
- **P1 — ⚠️ G8 bundle:** **Record the 2-minute RedInk demo video** from the existing storyboard (`redink-ui/docs/video-storyboards.md`, live app at tryredink.dev). Export and save.
- **P2:** Post the case study to LinkedIn (`VOICE.md`).

### Day 18 — Wed Jul 1 · Case Study #2 · **Google window opens**
- **P0:** Write and publish case study #2 (mini-Steve or PRD→prototype).
- **P1 — 🔴 GOOGLE GATE:** **Submit ≥1 Google AI PM application** with portfolio links attached.
- **P2:** Turn on the n8n job-search automations.

### Day 19 — Thu Jul 2 · Take-Home Mastery
- **P0:** Run one full take-home case end-to-end with a proven structure.
- **P1 — ⚠️ G8 bundle:** **Close out the professional bundle** — verify live link, README, arch diagram (D16), demo video (D17), eval report; publish the LinkedIn post. Tick every Google-bait checklist item.
- **P2:** Secure a Google referral; follow up on the application.

### Day 20 — Fri Jul 3 · Full Interview Loop
- **P0:** Complete a full AI PM loop (technical + product + execution + vibe coding); log feedback.
- **P1 — portfolio:** **Dry-run the Demo Day presentation** across all 3 projects; time it to ≤10 min.
- **P2:** Drill your single weakest interview dimension.

### Day 21 — Sat Jul 4 · Demo Day + Delivery
- **P0:** Deliver the Demo Day presentation; write a debrief.
- **P1 — portfolio:** **Publish all portfolio artifacts + 3 case studies**; confirm every Google-bait checklist is green.
- **P2:** Write your 30-day post-bootcamp job-search plan.

---

## Build thread by week (re-sequenced)
| Week | RedInk focus | Days |
|---|---|---|
| 1 | Commit sweep + ship the transcript flagship (G1 → G5) | 1–7 |
| 2 | Ship v2, then grounding + agentic + pipeline telemetry (G4, G2, G7) | 8–14 |
| 3 | Evals 50+ & observability, demo bundle, Google application (G6, G8) | 15–21 |
