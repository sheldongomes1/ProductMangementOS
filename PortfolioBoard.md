---

kanban-plugin: board

---

## Now

WIP limit until Dec 31: the inference track + pm-confessional#4 only. Build queue: `BACKLOG.md` → "Now: build queue"; all ideas: `ideas/INDEX.md`.

- [ ] **Inference engineering course** (Maven, finish by Dec 31): study blocks per `~/AIProjects/inference-study-plan.md`; hands-on track on the RedInk investigator, worksheets in `scoring-pipeline/build-ideas/inference-track/` (Dec 20, 23, 27, 29, 31) @{2026-12-31} #P0
- [ ] **RBC interviews** (active process). Prep with RedInk + eval-gate stories. #P0
- [x] **Cancel FMP Premium** (~$70/mo, unused since RedInk v2 was cut) @{2026-10-16} #P0
- [ ] **Secure plaintext secrets** in `~/AIProjects/`: `llm_keys.md`, `llm_keys (1).md`, `github-recovery-codes.txt`. Move them to a password manager and rotate the keys. #P0
- [x] **Commit product-os** locally @{2026-10-16} (NOT pushed: GitHub remote is public; make it private before pushing). #P1
- [x] **Triaged GitHub issues** @{2026-10-16}: 16 closed (verified each muse premise against the code), 10 build tasks kept (3 P1 / 7 P2). Daily sync: `scripts/sync_github_issues.py`. #P1
- [ ] [[gh-qqq-eval-suite-2|qqq-eval-suite#2: model-identity receipts for judges]] (commit the 72 pending files first; model-risk story for RBC; starts after Dec 31) #P1
- [ ] [[gh-pm-confessional-4|pm-confessional#4: golden search eval for the rerank path]] (live app still pins gemini-2.5-flash/-lite past the Dec 1 auto-route date; smallest step only until Dec 31) #P1
- [ ] [[gh-redink-ui-16|redink-ui#16: GOOG/GOOGL double-count bug]] #P1
- [ ] Add a verification gate to the `muse` idea generator (check repo claims against the code before filing; of 15 build ideas on Oct 16, 2 had false premises, 1 was a duplicate, 2 were already built). 2026-12-12 triage of 72 ideas confirmed it: 17 duplicates, divergence pillar pitched 8x. Paste-ready rules: `ideas/MUSE-RULES.md` #P2
- [x] **Triaged 72 muse build ideas** @{2026-12-12}: 2 build, 4 next, 32 park, 17 dup, 18 kill. Index: `ideas/INDEX.md`; sync: `scripts/sync_build_ideas.py` #P1


## Active builds (eval-first AI)

- [ ] **skill-gate**: CLI that verifies AI skills (golden cases, held-out split, k runs, calibrated judge, hashed receipt). Last commit Sep 25 (Milestone 4). #P1
- [ ] **brief-gate-skill**: Portfolio Brief Gate, eval-gated exec portfolio brief (watermelon detection, cited claims). Last commit Sep 25 (Workspace edition). #P1
- [ ] **concord**: Coherence Gate. Last commit Oct 2 (per-product scorer on real models). #P1
- [ ] **switchyard / Railhead**. Last commit Sep 22 (web UI). #P2
- [ ] **signal-intelligence-system**: Google ADK multi-agent pain detector (live). Last commit Sep 27 (Jev severity promotion rule). #P2


## Long-term: Google + AI cutting edge

- [ ] [[apply-to-google|Apply to Google PM Role]] (long-term goal; blockers met, timing after RBC outcome) #P1
- [ ] [[google-network-building|Build Google PM Network on LinkedIn]] #P2
- [ ] **22 Google contacts to network with**, each an outreach task (`Tasks/gh-linkedin-coach-*`) with a value-add angle tied to your eval-gate work. Index: [[google-network-targets]]. Ali Douvre's note is drafted and unsent. #P2
- [ ] [[fill-knowledge-gaps|Complete FILL IN Items in Knowledge Base]] #P2
- [ ] [[create-voice-guide|Run Voice Interview + Finalize VOICE.md]] #P2


## Triage (untracked folders)

- [ ] Decide track / archive for: `konspec`, `coachceo`, `problem_first_ai`, `second-brain` (paused Aug 1), `GoogleInterviews`, `jobsearch`, `claudeproject` #P3


## Done

- [x] **Ship Signal Intelligence System (Google ADK multi-agent pain detector)** @{2026-06-22} #P0 — live on Cloud Run
- [x] **Rebuild portfolio site (sheldongomes.dev)** @{2026-06-28} #P0
- [x] **Launch "No Black Boxes" LinkedIn newsletter** @{2026-06-14} #P1 — posts through post-15
- [x] [[linkedin-content-cadence|LinkedIn cadence established (~1/week)]] #P1
- [x] Ship PM Confessional (grounded Decision Coach + 701 confessions) @{2026-05-30} #P0 — https://pm-confessional-359562560246.us-central1.run.app
- [x] [[build-fit-canvas-v2|Ship Strategic Fit Canvas]] @{2026-05-30} #P1 — https://strategic-fit-analyzer-615130038366.us-east1.run.app/ (kept raw on purpose)
- [x] RedInk v1 shipped + demoed Apr 25 (see RedInkBoard) #P0
- [x] [[shipped-portfolio-v1|Ship 7 AI Mini-Products (V1 Portfolio)]] #P0
- [x] [[marily-prd-complete|Marily Capstone: PRD + Game Plan Complete]] #P0
- [x] [[product-os-setup|Set Up ProductOS for Google PM Mission]] @{2026-02-13} #P0
- [x] [[course-l10-analysis-setup|Course L10: Analysis Folders + Skills Created]] #P1


%% kanban:settings
```
{"kanban-plugin":"board","list-collapse":[false,false,false,false,true],"new-note-folder":"Tasks","new-note-template":"examples/example_files/example_task.md","show-checkboxes":true}
```
%%
