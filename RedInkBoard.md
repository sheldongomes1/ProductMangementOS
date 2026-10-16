---

kanban-plugin: board

---

## Done (RedInk v1 — shipped Apr 25, live at tryredink.dev)

- [x] [[redink-bricks1-3-complete|RedInk Bricks 1–3: Foundation Complete]] #P0
- [x] [[qqq-hw1-complete|Hamel HW1: system_prompt_v1.txt]] #P0
- [x] [[qqq-hw2-golden-dataset|Hamel HW2: golden dataset (248 labeled rows)]] #P0
- [x] [[qqq-hw3-code-evals|Hamel HW3: code_evals + judge_evals + TPR/TNR (champion ~4.72 avg)]] #P0
- [x] [[scoring-pipeline-narrative-divergence|scoring-pipeline: narrative divergence live (BQ `narrative_divergence`)]] #P0
- [x] [[redink-ui-narrative-divergence-ui|redink-ui v1: divergence badge + cited passage + GCS/BQ consumption]] #P0
- [x] redink-ui: Next.js + Firebase auth + PostHog (session replay, exceptions, engagement) through PR #25 #P1
- [x] redink-presentation: demo-day deck + 2-min video assets #P1
- [x] [[marily-demo-day-prep|April 25 Marily/Hamel demo submitted]] #P0
- [x] scoring-pipeline: orchestrator + freshness verifier + explainability scoring #P1
- [x] redink-api: FastAPI Cloud Run proxy (since ARCHIVED/superseded) #P1


## Maintenance (protect what shipped)

- [ ] **Commit qqq-eval-suite** (72 files uncommitted since Apr 11: eval modules, v2 judge prompts, calibration report). Backs the "eval-first" interview claim. *(Run in that repo.)* #P1
- [ ] **Commit qqq-anomaly-lab-repo** (transcript modules + core edits, untracked since May 24). Keep them as reference even though v2 is cut. *(Run in that repo.)* #P1
- [ ] **redink-ui: commit Docker/Firestore packaging + restore `deploy.yml`** so tryredink.dev can be redeployed. *(Run in that repo.)* #P2
- [ ] scoring-pipeline: commit `roadmap.md` / `decisions.md` / `lessons.md` / `query-disambiguation.md`. *(Run in that repo.)* #P3


## Decisions log

- [x] **2026-10-16: RedInk v2 (script-vs-filing divergence) CUT.** Stalled ~4 months, Jun 21 target missed, transcripts never ingested. v1 + the eval suite carry the RedInk story. See [[build-transcript-divergence-v1]] and `Projects/transcript-divergence.md`.


%% kanban:settings
```
{"kanban-plugin":"board","list-collapse":[true,false,false],"new-note-folder":"Tasks","new-note-template":"examples/example_files/example_task.md","show-checkboxes":true}
```
%%
