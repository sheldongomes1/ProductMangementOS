---

kanban-plugin: board
new-note-folder: Tasks
new-note-template: examples/example_files/example_task.md
show-checkboxes: true
list-collapse: [false, false, false, false, false]

---

## 🏁 CLOSED OUT — Day 21 (Sat 2026-07-04) · Post-mortem

**Window:** Jun 14 → Jul 4 2026. This board is now archived; live tracking moves back to RedInkBoard + PortfolioBoard. Full reconciliation: `reports/refresh/2026-07-04.md`.

**What landed (the P0 learning + breadth):**
- Portfolio breadth grew: Signal Intelligence System shipped LIVE (Google ADK multi-agent), portfolio site rebuilt, "No Black Boxes" newsletter launched (Jun 14), posts through post-15.
- scoring-pipeline: orchestrator + freshness verifier + explainability scoring; Agentic Investigator build started.
- Google window opened Jul 1 (application gate).

**What STALLED (the daily P1 flagship thread — the whole reason build was front-loaded):**
- 🔴 The transcript / script-vs-filing divergence sprint (Days 1–8 P1) never shipped. Code still uncommitted (last commit Apr 11). Nothing ingested — GCS `transcripts_raw/` empty. Blocked on the extraction "bite" schema; "run it" retracted Jun 17. RedInk v2 Jun 21 ship target missed.

**Lesson:** the flagship was gated on a single un-made schema decision for the entire window. Front-loading the build didn't help because the blocker was a *decision*, not *effort*. Next time: force the gating decision in week 1, or pick a build with no open design question.

**Decision carried forward → RedInkBoard "Go / No-Go on RedInk v2".**

---

## ✅ Done


## 🔴 History — day-by-day plan (archived)

- [ ] **Day 1 — Mon Jun 14 · Env Setup + AI PM Job Landscape**
	- [ ] P0 — Install Claude Code + OpenClaw; run a test command in each. Watch "AI Jobs Landscape" → write 3 bullets on Google AI PM signals. Write 3-sentence "why AI PM now"
	- [ ] P1 🔴 — Commit + push 8 untracked transcript files in `qqq-anomaly-lab-repo`; merge scoring-pipeline branch to main; commit redink-ui Cloud Run config
	- [ ] P2 — Add target Google AI PM roles + referral contacts to PortfolioBoard


## 📅 Week 1 — Foundations + FLAGSHIP Transcript Sprint (Jun 14–20)

- [ ] **Day 2 — Tue Jun 15 · History of Agentic AI + CLAUDE.md**
	- [ ] P0 — Watch "Brief History of Agentic AI" → add 1 paragraph to CLAUDE.md; run Claude Code over 3 Google AI-PM JDs → list top 5 skills
	- [ ] P1 🚀 — Run transcript spot-check (6 tickers/24 calls via `spot_check_transcripts.py`); confirm FMP→structure→Haiku is clean; fix breakage (`qqq-anomaly-lab-repo`)
	- [ ] P2 — Paste documented "why no RAG" rationale into interview talking-point doc
- [ ] **Day 3 — Wed Jun 16 · Agentic Loop & Harness Pattern**
	- [ ] P0 — Watch "Agentic Loop and What's Changing" → write 5-line summary of the harness pattern
	- [ ] P1 🚀 — Kick off full transcript ingestion (~2,250 transcripts) to GCS via `precompute_transcripts.py`; monitor for errors (`qqq-anomaly-lab-repo`)
	- [ ] P2 — Diagram current one-shot LLM calls + mark agentic upgrade points
- [ ] **Day 4 — Thu Jun 17 · Claude Code vs OpenClaw vs Hermes**
	- [ ] P0 — Configure OpenClaw; write 1-page "Claude Code vs OpenClaw: when to use which" with 3 scenarios
	- [ ] P1 🚀 — Structure all transcripts (`structure_transcripts.py`: regex + Q&A + Haiku roles); upload to GCS; verify counts match (`qqq-anomaly-lab-repo`)
	- [ ] P2 — Draft "Build vs Buy: Claude Code vs OpenClaw for RedInk" note
- [ ] **Day 5 — Fri Jun 18 · n8n Foundations + First Automation**
	- [ ] P0 — Set up n8n; build WF1 (Slack→email) + WF2 (job scraper), confirm both run; answer 1 CIRCLES product-sense question in writing
	- [ ] P1 🚀 — Build transcript-vs-filing divergence scoring step in `scoring-pipeline` (transcript+MD&A→Claude→label+cited_passage+rationale); test on 3 filings
	- [ ] P2 — Point n8n scraper at Google AI PM postings (Careers + LinkedIn)
- [ ] **Day 6 — Sat Jun 19 · n8n Advanced + Stories**
	- [ ] P0 — Build WF3 (AI-news RSS) + WF4 (Google AI-PM req alert); write STAR stories for top 10 questions
	- [ ] P1 🚀 — Wire 10-K annual narratives into divergence scoring for Q4 (475 files already extracted); test on 3 annual filings (`scoring-pipeline`)
	- [ ] P2 — Draft RedInk STAR story (precision 33→90%)
- [ ] **Day 7 — Sun Jun 20 · Week 1 Review + Mock Interview**
	- [ ] P0 — Full mock (tech + product + execution); note 3 weakest answers; produce 1-page cheat sheet
	- [ ] P1 🚀 — Full pipeline end-to-end; materialize transcript+10-K divergence to BigQuery; spot-verify 5 known cases (e.g., WBD); fix errors (`scoring-pipeline`)
	- [ ] P2 — Record the 90-second RedInk demo narration


## 🛠 Week 2 — Ship + Depth Gaps (Jun 21–27)

- [ ] **Day 8 — Mon Jun 21 · mini-Steve (OpenClaw) · ⏳ SHIP v2**
	- [ ] P0 — Build mini-Steve scaffold in OpenClaw (calendar + email stub that runs)
	- [ ] P1 🚀 — Surface transcript-vs-filing divergence in `redink-ui` (new column from new BQ table); restore CD; deploy to tryredink.dev + verify v2 live
	- [ ] P2 — Write 1-paragraph mini-Steve portfolio blurb
- [ ] **Day 9 — Tue Jun 22 · Calendar & Email Automation**
	- [ ] P0 — Add working calendar + email automation to mini-Steve (multi-step, end-to-end test)
	- [ ] P1 ⚠️ — In `redink-ui` display `divergence_rationale` (fetched but never shown) + hyperlink cited passages to SEC source
	- [ ] P2 — Use mini-Steve to draft outreach to 3 Google contacts
- [ ] **Day 10 — Wed Jun 23 · PRD → Prototype**
	- [ ] P0 — Take a written PRD to a working prototype with Claude Code and run it
	- [ ] P1 ⚠️ — In `scoring-pipeline` add cited_passage to analyst-briefs + analyst-actions output schemas; re-run; confirm citations persist to BQ
	- [ ] P2 — Save PRD→prototype as a case-study draft
- [ ] **Day 11 — Thu Jun 24 · OpenClaw Architecture**
	- [ ] P0 — Write OpenClaw architecture teardown (good/bad/ugly: security, cost, legal) as 1-pager
	- [ ] P1 🔴 — Write the spec for the "investigate this anomaly" multi-step agentic workflow (`scoring-pipeline`)
	- [ ] P2 — Reuse teardown as a Week-3 system-design case study
- [ ] **Day 12 — Fri Jun 25 · Build vs Buy**
	- [ ] P0 — Write reusable Build-vs-Buy framework; apply to one RedInk decision (FMP vs build)
	- [ ] P1 🔴 — Build agentic-loop MVP in `scoring-pipeline` (multi-step, ≥1 real tool call, grounded next-step); test on 2 anomalies
	- [ ] P2 — Record 60-sec Loom explaining the agentic workflow
- [ ] **Day 13 — Sat Jun 26 · Vibe Coding Interviews**
	- [ ] P0 — Do 2 timed vibe-coding prompts; note mistakes
	- [ ] P1 🔴 — Wire "investigate anomaly" workflow into `redink-ui` (button → multi-step run → result panel); verify on live app
	- [ ] P2 — Record a vibe-coding session
- [ ] **Day 14 — Sun Jun 27 · HM Prep + Week 2 Review**
	- [ ] P0 — AI-assisted HM-call prep; finalize mini-Steve + RedInk v2 as case studies
	- [ ] P1 🔴 — Instrument `scoring-pipeline` LLM calls (.usage tokens + cost + latency per call → run summary)
	- [ ] P2 — Line up a Google referral; confirm Google networking calls for week of Jul 1


## 🎯 Week 3 — Evals + Polish + Publish + Google (Jun 28–Jul 4)

- [ ] **Day 15 — Sun Jun 28 · Evals + Observability**
	- [ ] P0 — Read eval best-practices; write 3 takeaways
	- [ ] P1 🔴 — In `qqq-eval-suite` add ~15 metrics (coverage/calibration/drift) 35→50+ AND instrument judge runs (latency/cost/tokens/failure); new scorecard
	- [ ] P2 — Draft "evals are the PRD" LinkedIn post
- [ ] **Day 16 — Mon Jun 29 · System-Design Case Study**
	- [ ] P0 — Practice explaining OpenClaw as a system-design case in a mock loop
	- [ ] P1 🔴 — Produce RedInk system-design diagram (data→scoring→UI→evals) in `product-os/architecture/`
	- [ ] P2 — Add precision/recall + threshold curve to eval suite (stretch)
- [ ] **Day 17 — Tue Jun 30 · Publish Case Study #1**
	- [ ] P0 — Write + publish RedInk case study #1 (problem, approach, evals, results)
	- [ ] P1 ⚠️ — Record the 2-min demo video from the existing storyboard (live app); export + save
	- [ ] P2 — Post case study to LinkedIn (VOICE.md)
- [ ] **Day 18 — Wed Jul 1 · Case Study #2 · ⏳ Google window opens**
	- [ ] P0 — Write + publish case study #2 (mini-Steve or PRD→prototype)
	- [ ] P1 🔴 — Submit ≥1 Google AI PM application with portfolio links attached
	- [ ] P2 — Turn on n8n job-search automations
- [ ] **Day 19 — Thu Jul 2 · Take-Home Mastery**
	- [ ] P0 — Run one full take-home case end-to-end with a proven structure
	- [ ] P1 ⚠️ — Close out professional bundle (verify link, README, diagram, video, eval report; publish LinkedIn post); tick every Google-bait item
	- [ ] P2 — Secure a Google referral; follow up on the application
- [ ] **Day 20 — Fri Jul 3 · Full Interview Loop**
	- [ ] P0 — Full AI PM loop (technical + product + execution + vibe coding); log feedback
	- [ ] P1 — Dry-run Demo Day across 3 projects; time it to ≤10 min
	- [ ] P2 — Drill your single weakest interview dimension
- [ ] **Day 21 — Sat Jul 4 · Demo Day + Delivery**
	- [ ] P0 — Deliver Demo Day presentation; write a debrief
	- [ ] P1 — Publish all portfolio artifacts + 3 case studies; confirm Google-bait checklists green
	- [ ] P2 — Write 30-day post-bootcamp job-search plan


%% kanban:settings
```
{"kanban-plugin":"board","new-note-folder":"Tasks","new-note-template":"examples/example_files/example_task.md","show-checkboxes":true,"list-collapse":[false,false,false,false,false]}
```
%%
