# Project: Portfolio Site Overhaul (sheldon-gomes.surge.sh)

**Status:** Active — audit complete 2026-05-31, fixes pending
**Goal:** Make https://sheldon-gomes.surge.sh/ Google-PM-grade — a 90-second scan that proves the AI-PM bar to a hiring manager.
**Owner actions flagged below** (🔒) are GitHub/account changes Claude won't perform on your behalf.

---

## The core finding: every path from the site dead-ends

Walked the live site + every link a hiring manager (HM) would click. The *design is good* (serif type, restrained green accent, whitespace, clean cards — keep it). The problem is the plumbing leaks at every step:

1. **Dead CTAs.** "Open app ↗", "Preview →", "Case Study →" all point to `#`. The live products are never reached.
2. **Flagship invisible.** All four RedInk repos (`scoring-pipeline`, `redink-ui`, `qqq-eval-suite`, `qqq-anomaly-lab`) are **PRIVATE** on GitHub. No route on the site reaches RedInk.
3. **Wrong hero.** Featured project is Product Management OS (a personal productivity tool), not RedInk.
4. **GitHub undercuts on arrival** — see table below.

A HM grades what they can *reach* in 90 seconds. Today that's two typo'd public repos and a bare profile.

---

## GitHub state (the one working external link besides LinkedIn)

Profile `github.com/sheldongomes1`: no avatar (default identicon), no display name ("sheldongomes1" not "Sheldon Gomes"), no bio, no profile README.

| Repo | Visibility | Issue |
|---|---|---|
| `ProductMangementOS` | Public | **Typo in repo name** ("Mangement") |
| `pm-confessional` | Public | Desc "Lennys podcast PM Confessional" — terse, no apostrophe |
| `HiringCandidateStrategicFitAnalyzer` | Public | Tagged **HTML** (hides Python/Flask backend) |
| `eval-first-doc-assistant` | Public | **No description** |
| `scoring-pipeline` | 🔒 Private | RedInk — invisible |
| `redink-ui` | 🔒 Private | RedInk — invisible |
| `qqq-eval-suite` | 🔒 Private | RedInk — invisible |
| `qqq-anomaly-lab` | 🔒 Private | RedInk — invisible |

---

## Priority fix list

### P0 — broken plumbing (no copy survives a dead link)
1. **Wire the real CTAs** (mapping below). Highest-leverage 30-min fix on the site.
2. **Make RedInk reachable.** 🔒 Either make polished versions public *after a secret scan*, OR ship a public `redink` case-study repo (README + architecture diagram + eval report) with code private. Decide first (open question below).
3. **Rename typo'd repo** 🔒 — `ProductMangementOS` → `product-management-os`. GitHub auto-redirects old URLs. (`CyrptoDivergence` — SCRAPPED, delete instead; see below.)
4. **Fix GitHub profile** 🔒 — display name "Sheldon Gomes", avatar, bio, profile README (draft below).
5. **Swap site hero to RedInk** (PMOS demoted to a supporting card).
6. **Real metrics** in the dark band (kill "3+ / 1 / GCP / MCP" vanity numbers).
7. **Name the products; delete the "Coming Soon" empty card.**
8. **Senior pedigree in hero eyebrow** (15y · CFA · SocGen).

### P1 — the 10x
9. Add the **progression timeline / maturity ladder** (below) between Featured and Also Building.
10. Reframe every project card **Problem → Insight → Tradeoff → Result**.
11. One screenshot / 15-sec GIF per flagship product.
12. Single specific CTA (target AI PM roles + résumé link).

### P2 — depth
13. **AI-PM-bar matrix** (products × grounding/evals/agentic/telemetry/shipping).
14. Curate Skills UP — cut "SQL (working)", "CI/CD Basics", "HTML/CSS", "Replit" (junior signals).
15. Link LinkedIn build posts as learning-in-public proof.

### P3 — polish
16. OpenGraph share card. 17. RedInk 90-sec demo video embed. 18. Subtle fade-in on scroll.

---

## Drop-in content

### CTA link mapping (fix the `#` placeholders)
| Card / button | Currently | Point it to |
|---|---|---|
| Strategic Fit "Open app" | `#` | https://strategic-fit-analyzer-615130038366.us-east1.run.app/ |
| PM Confessional "Preview / Open app" | `#` | https://pm-confessional-359562560246.us-central1.run.app |
| RedInk "Open app" | (absent) | https://redink-ui-prod.web.app |
| "Case Study" (each) | `#` | the relevant LinkedIn writeup or a `/case-studies/<x>` page |

### Hero
- **Eyebrow:** `SENIOR PM · 15 YEARS · CFA · NOW BUILDING AI PRODUCTS`
- **Headline:** keep "From user problem to shipped product."
- **Sub:** "Senior PM (Societe Generale, CFA) shipping eval-first AI products end to end — from grounded RAG to multi-repo anomaly detection."

### Metrics band (replace vanity numbers)
`1,900+ filings scored` · `700+ grounded sources` · `33→90% precision` · `56× latency cut`

### Featured project — RedInk (the new hero)
> **RedInk — eval-first financial anomaly detection across the Nasdaq-100.**
> **Problem:** Analysts can't manually catch when a company's numbers diverge from its own history *and* management's narrative glosses over it.
> **Insight:** The signal isn't the anomaly — it's the *gap* between the numbers and the story management tells about them.
> **Tradeoff:** Scoped narrative-divergence to top anomalies (not the full 1,371-filing universe) to ship a trustworthy demo over a boil-the-ocean one.
> **Result:** 1,900+ filings scored; narrative-divergence labels (CONTRADICTS/NEUTRAL/CORROBORATES) with cited MD&A passages; LLM-as-judge eval suite (TPR/TNR), 96.2% code-eval pass. v2 (in progress) adds an agent comparing earnings-call vs. filing language.

### Supporting cards (Problem → Result)
**PM Confessional** — grounded "Decision Coach" over 700+ verbatim PM regrets (Lenny's Podcast). Precision 33%→90% via prompt iteration; warm-search latency 11.2s→0.2s (56×); confidence threshold tuned 0.65→0.70 to *refuse rather than guess* (top-1 relevance 30%→80%). Live on Cloud Run. *[Open app]*

**Strategic Fit Canvas** — resume + JD → AI-scored candidate fit with radar chart; auth, batch processing, analytics dashboard, feedback loop. *Kept deliberately raw — the early-prototype "before" of the arc.* Live on Cloud Run. *[Open app]*

**Product Management OS** — open-source AI system (Python · MCP · Claude API) that reads goals + backlog and surfaces what to work on next. The meta-tool that runs this whole portfolio. *[GitHub]*

### Progression timeline / maturity ladder (the 10x)
| Phase | Product | Concept mastered |
|---|---|---|
| 0→1, raw | Strategic Fit Canvas | Shipping a real web app end-to-end (auth, uploads, deploy) |
| Grounding + evals | PM Confessional | RAG with provenance; precision auditing; threshold tuning; 56× latency fix |
| Eval-first systems | **RedInk (flagship)** | Multi-repo architecture; LLM-judge eval suite; narrative divergence; telemetry |
| Agentic | RedInk v2 (in progress) | Multi-step call-vs-filing agent; label golden set *before* building |
| Meta / infra | Product OS | Building the system that builds products; learning in public |

Narrative: *learned to ship → learned to measure → learned to build systems → learned to make them agentic — in public.*

### GitHub profile README (drop into `sheldongomes1/sheldongomes1` repo) 🔒
```markdown
### Sheldon Gomes
Senior Product Manager (15 years, Societe Generale · CFA) — now shipping eval-first AI products end to end.

**Flagship:** RedInk — Nasdaq-100 financial anomaly detection with narrative-divergence
detection and an LLM-as-judge eval suite. [live demo] · [case study]

**Also live:** PM Confessional (grounded RAG over 700+ PM regrets) ·
Strategic Fit Canvas (candidate fit analyzer).

Portfolio → sheldon-gomes.surge.sh · LinkedIn → /in/sheldongomes
```

### Curated Skills (cut the hedged/junior entries)
KEEP: Product Strategy · Prioritisation · User Research · PRDs & Specs · Go-to-Market · Evals & Measurement · Grounding / RAG · Agentic Workflows · Google Cloud · Claude API · MCP.
CUT: "SQL (working)", "CI/CD Basics", "HTML / CSS", "Replit".

---

## Owner-only steps (🔒 — Claude won't do these for you)

**Before making any RedInk repo public — secret scan (run in each repo):**
```bash
git log -p | grep -iE "api[_-]?key|secret|token|password|BEGIN .*PRIVATE KEY|AIza|sk-" | head
# also check: .claude/ is gitignored, no service-account JSON committed, no .env in history
```
If history is dirty, prefer a fresh public "case-study" repo (README + diagram + eval report) over flipping the dirty repo public.

**Rename typo'd repo** (Settings → rename; GitHub auto-redirects):
`ProductMangementOS → product-management-os`

**Delete scrapped repo** `CyrptoDivergence` (decided 2026-05-31 — see steps below).

**Profile:** add display name "Sheldon Gomes", avatar, bio; create `sheldongomes1/sheldongomes1` public repo with the README above.

---

## Open decisions (need Sheldon)
1. **RedInk repos private on purpose?** (secrets / data licensing / course rules) → determines make-public-after-scan vs. public case-study repo.
2. **Where is the portfolio source?** (a repo, or hand-deployed to surge?) → determines whether Claude hands over HTML or just copy. Surge deploy is `surge ./dist sheldon-gomes.surge.sh`.
3. ~~Keep `CyrptoDivergence`?~~ **DECIDED 2026-05-31: scrapped — delete the GitHub repo (owner action).**

---

## Audit evidence
Reviewed live 2026-05-31 via browser: hero, metrics band, Featured (PMOS + Loom), Also Building (3 cards incl. empty "Coming Soon"), How I Think, Skills, Contact. Clicked all project CTAs → confirmed `#` placeholders. Reviewed GitHub profile + all 9 repos. LinkedIn not reviewed (auth wall / personal account).

Related: [[PortfolioBoard]] · memory `project_pm_confessional`, `project_strategic_fit_analyzer`, `project_redink_ecosystem`.
