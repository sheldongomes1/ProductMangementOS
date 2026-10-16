# 21-Day Bootcamp → RedInk Gap Analysis

**Date:** 2026-06-14
**Purpose:** Map every product-relevant bootcamp learning objective against the current state of the four RedInk repos, and turn the gaps into a punch-list that's woven into the [21-Day Roadmap](../../21dayplan/21-DAY-ROADMAP.md) as each day's **P1**.
**Method:** Read-only inventory of `qqq-anomaly-lab-repo`, `scoring-pipeline`, `qqq-eval-suite`, `redink-ui` (Jun 14, 2026).

> **Repo boundary:** product-os is the planning layer. Each gap below names which repo to **open Claude in** — no code is edited from here.

---

## Scorecard (verified by evidence audit, 2026-06-15)

> ⚠️ **Build stalled.** Last commits: scoring-pipeline Apr 30 (unmerged branch), eval-suite Apr 11, redink-ui Apr 24, anomaly-lab transcript files May 24 (uncommitted, never run). 6 days to the Jun 21 ship target with the flagship feature not started in earnest.

| # | Learning objective | Lives in | Verified status | Verdict |
|---|---|---|---|---|
| G1 | Commit hygiene / version control | all repos | 8 untracked transcript files; scoring-pipeline on unmerged branch; redink-ui config uncommitted | 🔴 MISSING |
| G2 | Agentic loop / multi-step tool use | (none) | Confirmed: all one-shot, **0 `tools=`** across 6 `messages.create()` | 🔴 MISSING |
| G3 | RAG / retrieval | scoring-pipeline | **Decision already documented** (`task_definition.md:296`, `README:99`) | ✅ DONE |
| G4 | Grounding / citations | scoring-pipeline + redink-ui | divergence cited_passage ✅ & renders; briefs/actions don't emit it; `divergence_rationale` never displayed; no SEC hyperlink | ⚠️ PARTIAL |
| G5 | Script-vs-filing divergence (v2) | qqq-anomaly-lab + scoring-pipeline | Transcript code uncommitted + never run; 10-Q only. **But 10-K narratives already extracted (475 files)** | 🔴 MISSING (flagship) |
| G6 | Evals: 50+ metrics + precision/recall | qqq-eval-suite | **35** checks (not 32) — need +15; no P/R. HW3/HW4 done (champion v2 4.72/5.0) | 🔴 MISSING |
| G7 | Telemetry / observability | redink-ui ✅ / pipeline ❌ / evals ❌ | UI PostHog full; pipeline & eval runs have zero `.usage`/cost/latency | 🔴 MISSING upstream |
| G8 | Demo / shipping artifacts | redink-ui + product-os | **tryredink.dev LIVE** ✅; eval report ✅; storyboard written ✅. Left: commit config + CD, record video, arch diagram, post | ⚠️ PARTIAL |
| — | n8n automation | (none) | Absent — **Google job-search track, not RedInk product** | ➡️ Career track |

---

## Punch-list (the missing pieces)

### G1 — Commit the uncommitted transcript code  · Day 1 · `qqq-anomaly-lab-repo`
8 untracked files implement FMP transcript ingestion + Haiku speaker classification (`fmp_client.py`, `haiku_classifier.py`, `transcript_ingest.py`, `transcript_structure.py`, `precompute_transcripts.py`, `structure_transcripts.py`, `spot_check_transcripts.py`, `.claude/settings.json`) plus 5 modified files. This is the foundation of v2 and is currently un-versioned — flagged as the #1 risk in project memory. **Action:** review, commit, push.

### G2 — Agentic "investigate this anomaly" workflow  · Days 3, 7, 10 · `scoring-pipeline` + `redink-ui`
Today every explanation is a single `messages.create()` with no tools. The Day-3 harness-pattern lesson maps directly here. **Action:** spec (Day 3) → PoC (Day 7) → MVP wired to UI (Day 10) a multi-step loop: *fetch filing → pull top drivers → check divergence → propose next artifact*, with real tool use. This is the single biggest interview-narrative gap ("how does your agent actually reason?").

### G3 — RAG / retrieval decision  · Day 2 · `scoring-pipeline`
No vector store, embeddings, or retrieval anywhere — full MD&A text is passed inline. This may be a *correct* choice (one filing fits the context window), but you need the defensible answer. **Action:** write the "why full-context, not RAG" memo; OR scope a retrieval layer if cross-filing/transcript volume forces it (v2 transcripts + 10-Ks may tip this).

### G4 — Grounding on every output + UI rationale  · Days 4, 5 · `scoring-pipeline` + `redink-ui`
`cited_passage` exists only on the `narrative_divergence` table. Analyst briefs (`anomaly_explanations`) and analyst actions have **no citations**. And `divergence_rationale` is stored but never rendered in the UI. **Action:** (Day 4) add provenance to analyst briefs; (Day 5) surface rationale in `redink-ui` + hyperlink cited passages to the SEC filing location.

### G5 — Script-vs-filing divergence = RedInk v2 flagship  · Days 8, 9 · `qqq-anomaly-lab` + `scoring-pipeline`
Divergence today is 10-Q MD&A only. The v2 thesis (transcript tone vs filing tone, + 10-K for Q4) isn't wired into the pipeline. **Action:** (Day 8, ship target) run transcript ingestion end-to-end + integrate; (Day 9) add 10-K ingestion + score transcript-vs-filing divergence.

### G6 — Evals to 50+ metrics + precision/recall  · Days 12, 13, 15 · `qqq-eval-suite`
32 binary checks + 3 LLM judges today (target is 50+). The suite is deliberately binary PASS/FAIL — no numerical precision/recall, no threshold curves. **Action:** (Day 12) add coverage/calibration/drift dimensions; (Day 13) add precision/recall + threshold curves; (Day 15) cross 50 and ship a scorecard.

### G7 — Telemetry on pipeline + eval runs  · Days 6, 11, 15 · `scoring-pipeline` + `qqq-eval-suite`
`redink-ui` has full PostHog (events, session replay, web vitals, errors). The pipeline and eval suite have **zero** observability — no cost, latency, or token tracking. **Action:** (Day 6) instrument pipeline LLM calls; (Day 11) instrument judge calls; (Day 15) eval observability dashboard.

### G8 — Demo bundle: deploy + video + professional bundle  · Days 14, 17, 19 · `redink-ui` + `product-os`
No public URL is documented and the GitHub Actions deploy workflow was deleted (Dockerfile + Cloud Run config exist). No demo video. **Action:** (Day 14) deploy to a public Cloud Run URL + restore CI; (Day 17) record the 2-min demo video; (Day 19) complete the Google-bait professional bundle (live link, README, arch diagram, eval report, video, LinkedIn post).

---

## What is NOT a RedInk gap

- **n8n automations (Days 5–6)** — Slack→email, job scraper, AI-news RSS, LinkedIn alert. These are **job-search / career** tooling, not RedInk product features. They stay in the P0 learning slot, not the RedInk P1 thread.
- **mini-Steve (Week 2)** — a *separate* portfolio mini-product built to learn OpenClaw. It becomes case study #2, but it's not part of RedInk.

---

## Strongest interview story from this audit
Your **UI layer is the most mature** (full PostHog, citations displayed, Cloud Run-ready) while the **depth is upstream** (agentic reasoning, retrieval, eval observability). For a 90-second recruiter demo that's ideal — the visible layer shines. For a technical loop it's the risk surface: expect "walk me through how your agent reasons" (G2) and "show me your eval cost/latency" (G6/G7). Days 3, 7, 10, 15 are the ones that turn those from weaknesses into stories.
