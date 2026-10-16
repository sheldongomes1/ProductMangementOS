# Lessons log

Dated engineering lessons, newest first. Format documented in `README.md`.

## 2026-05-19 — A flat-string transcript API forces you to rebuild the structure yourself

FMP Premium returns earnings-call transcripts as a single flat content string with no
`is_qa`, `speaker_type`, or sentiment fields. Rather than pay for a richer source, the
missing structure was reconstructed deterministically at ingestion: pivot-phrase search
("open the line for questions", etc.) to split prepared remarks from Q&A, and a one-shot
Claude Haiku call per transcript to map speaker names to roles for ~$11 total. Lesson:
before assuming a data source is unusable, price out reconstructing its missing fields;
cheap deterministic and one-shot-LLM passes often recover 95%+ of the signal.

## 2026-05-19 — Label the golden set before writing the agent, not after

The eval discipline that held up was Hamel's bar: hand-label a 30-case golden set
(each labeled after reading both the transcript and the 10-Q) BEFORE writing the
divergence agent, then re-run the full golden set on every prompt change and ship only
if accuracy is at or above baseline. Writing the agent first and evals later inverts the
loop and lets prompt tweaks drift with no regression guardrail. Time-box prompt iteration
too — three days, then lock and ship.

## 2026-05-19 — Fiscal quarter is not calendar quarter, and it will silently corrupt a batch

Iterating "every quarter" across ~91 companies breaks the moment a filer's fiscal
calendar differs from the calendar year (AAPL fiscal Q1 = calendar Q4). FMP's `quarter`
parameter is fiscal, so ingestion has to iterate fiscal quarters per company and the
mapping must be documented in code, not assumed. Any cross-company time-series batch job
needs this checked on day one or the comparisons quietly pair the wrong periods.

## 2026-04-25 — Read the latest data from the bucket, don't bundle a copy

RedInk originally shipped a CSV bundled into the build, which meant every scoring refresh
required a manual file copy and a redeploy. The fix was to fetch the `scoring_output/`
CSVs directly from the GCS bucket at load time so the UI always reflects the latest
scores. Lesson: a consumer that embeds a snapshot of upstream data will always rot;
point it at the source of truth instead.

## 2026-04-21 — The interview-gap is "how does the agent actually reason," not what it outputs

The 21-day RedInk gap analysis found that every explanation was a single
`messages.create()` call with no tools — a one-shot generation dressed up as an agent.
The biggest narrative and product gap was the absence of a real multi-step loop
(fetch filing → pull top drivers → check divergence → propose next artifact) with actual
tool use. Lesson: for an agentic-AI portfolio, the reasoning harness IS the story; a
correct single-shot output does not demonstrate agency and won't survive the obvious
follow-up question.

## 2026-04-07 — One product beats two parallel systems doing the same thing

The 10k-anomaly capstone was going to be a separate Streamlit app duplicating the
narrative-divergence, RAG, and eval work already living in scoring-pipeline and redink-ui.
It was collapsed into the main RedInk product instead. One product with the anomaly
scores and narrative JSONs already in place is a more compelling demo and a cleaner story
than two systems drifting apart. Lesson: when two builds converge on the same capability,
kill the parallel one before it splits your attention and your data.
