# AI Engineering Club — Hamel Husain & Isaac Flath

**Status:** Joined. Intro to post + onboarding call to book.
**Why it's here:** Weekly Implementation Lab + Office Hours. Spans RedInk and the Google candidacy, so it lives in the coordination layer, not one repo.
**Deep context:** `../hamel-project-brief.md`, `qqq-eval-suite/results/scorecard_summary.md`

---

## Read before posting

I'm not in the room to learn what an eval is. RedInk already has a validated
LLM-as-judge, regression tests, a 52-row golden set, and a documented v1→v2 win.
Most intros above describe the starting line. Post from where I actually am, and
help the people who are still at zero — that's the fastest way to be useful here.

---

## Intro post (6 answers)

**1. Role & context** — PM, 15 years in finance (CFA, ex-Société Générale).
Building production AI solo (RedInk) while moving toward an AI PM/TPM role.

**2. AI surfaces I own** — RedInk: an LLM analysis layer over a quant anomaly
engine for SEC 10-K/10-Q filings. Data → anomaly score → LLM narrative → evals,
end to end. Live API + UI.

**3. Stack** — BigQuery → Cloud Run API → Claude (Sonnet daily, Opus for judge
design) → custom orchestration. Evals: LLM-as-judge with regression tests, a
52-row golden set, code/model/distribution/consistency evaluators, scorecards per
prompt version.

**4. Strongest today** — Evals. Validated judge, a documented v1→v2 win
(faithfulness +1.07, label match 97.9%→100%), and a failure-mode taxonomy.

**5. Biggest blocker** — Offline→online. My judge runs on a static golden set, so
I have no signal on whether those gains hold on live traffic. My faithfulness
judge also can't see the full quantitative input, which caps its scores. And I
don't want to overfit prompts to eval cases.

**6. 90-day win (as if it happened)** — "In 90 days this club was a win because I
moved RedInk's eval framework from a static golden set to live monitoring on real
`/api/anomalies` traffic, caught a generalization gap before it shipped, and had a
real before/after on production reliability to bring into Google interviews."

---

## Reply to Hamel's onboarding email / call agenda

- I'm not starting from zero on evals. RedInk already has a validated
  LLM-as-judge, regression tests, and a documented v1→v2 win (faithfulness +1.07,
  label match to 100%). I'd rather be pushed on what's next than re-cover error
  analysis.
- My real gap is offline→online: turning a static golden-set scorecard into
  live-traffic monitoring, without overfitting prompts to eval cases. That's the
  problem I most want the labs and office hours to help me crack.
- Honest goal: an AI PM/TPM role at Google, with RedInk as the production system
  that proves it. On the call I'd like your read on which of my eval artifacts
  translate into that story, and whether RedInk fits a live operator review.

---

## How I get value (the plan)

- Every weekly lab → one concrete RedInk artifact. No passive watching.
- Day-90 target: a live monitoring layer scoring real `/api/anomalies` traffic.
  Converts "I took a course" into "I run production evals on a system that's live."
- Volunteer RedInk for a live operator review once the online-eval work has a
  trace worth tearing down.

## Log
- 2026-05-29: Joined. Intro + call prep drafted.
