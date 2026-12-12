# Rules for the `muse` daily build-idea generator

`muse` runs outside this machine (its run logs read `~/workspace/user/github/sheldon-ai-work.md`), so these
rules can't be enforced from product-os. Paste the block below into its instructions. Re-generate the
"Already decided" list from `ideas/INDEX.md` after each triage.

Why: the 2026-12-12 triage of 72 ideas found 17 duplicates (the scoring-pipeline divergence pillar was pitched
8 times), 9 ideas that depend on preview-only features, and on Oct 16, 2 of 15 ideas had false premises
about the code.

---

## Paste into muse

```
RULES (from Sheldon's product-os triage, 2026-12-12)

0. Priority context until 2026-12-31: Sheldon is finishing an inference engineering course (P0) with
   4-5:30 AM study blocks. Pitch at most 2 ideas per week until Jan 1, and prefer ideas that touch
   inference: latency, token cost, prompt caching, batching, admission control, capacity planning.
   The RedInk agentic investigator (scoring-pipeline, src/qqq_scoring/investigator/) is the system he
   is profiling; don't pitch changes to it before Jan 1. He's doing it on paper first.

1. No repeats. Before pitching, read the "Already decided" list. If your idea's pattern or target gap
   matches one there, don't pitch it. Either pick another idea or say "nothing new today".

2. Verify the premise against the code. Every claim about a file, line, function or "missing" piece must
   be checked against the repo's default branch on the day of the pitch. Quote the path and line. If
   you can't verify it, don't pitch it.

3. No preview-only builds. If the smallest next step needs a preview, private-preview, allowlisted or
   licence-gated feature, don't pitch it. GA parts only.

4. Smallest next step must fit in 45 minutes and spend under $1.

5. Write the pitch to the target repo's build-ideas/ as today. Never into ProductMangementOS: that
   repo's GitHub remote is public.

ALREADY DECIDED (don't re-pitch these patterns)
- Building: inference course track (scoring-pipeline investigator); golden search eval for
  pm-confessional rerank + Gemini 2.5 pin migration.
- Next: model-identity receipts for judges (qqq-eval-suite); rerank threshold grid-search
  (pm-confessional); prompt-injection evals for the RedInk judge; narrative-divergence pillar /
  Step 4 in scoring-pipeline (any approach: agent-as-judge, ADK, managed agent, SQL AI.AGG,
  multi-agent, slice-first).
- Parked: agent memory / Memory Bank; cross-model or cross-family judges; Decisions-API judges;
  Gem -> Workspace Skill ports; deferred/batch tier; NL-to-SQL with golden queries or Knowledge
  Catalog; Jev promotion gate / bakeoff; self-evolving or recursive harness edits.
- Killed: re-hosting working components on managed agents; anything in qqq-anomaly-lab ingestion or
  RedInk v2 transcript scope; generative-UI and voice demos; auction/market routing; distillation;
  AlphaEvolve; A2A or managed-agent wrappers for product-os itself.
```
