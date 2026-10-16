# Architecture decisions (ADRs)

Format documented in `README.md`. `N` is stable and never reused.

## ADR-1: ChromaDB as the vector store for divergence retrieval

**Context:** RedInk's narrative-divergence RAG operates on ~3,000 MD&A chunks and needs to run inside Cloud Shell during the build phase without standing up managed infrastructure.
**Decision:** Use ChromaDB (zero-infra, embedded) as the vector store for v0/v1 retrieval.
**Consequence:** No infra to provision and the right scale for ~3,000 chunks, at the cost of not being production-managed; a production deployment would move to Vertex AI Vector Search. (OQ-01 closed.)

## ADR-2: Google text-embedding-004 for embeddings

**Context:** The portfolio runs on the Google Cloud stack and needs an embedding model for both RedInk retrieval and the PM Confessional coach.
**Decision:** Use Google `text-embedding-004` (via Gemini) for embeddings; PM Confessional uses Gemini embeddings specifically for the free-tier cost profile.
**Consequence:** Native-GCP consistency across the ecosystem and near-zero embedding cost, coupling the stack to Google's embedding API.

## ADR-3: Claude Sonnet for divergence, split by job across model families

**Context:** Divergence detection is nuanced text comparison (call vs filing vs numbers) that needs a strong reasoning model, while embeddings and cheap classification do not.
**Decision:** Use Claude Sonnet (Anthropic API) for divergence scoring and coaching/citation work, Claude Haiku for cheap one-shot classification, Claude Opus for hard design calls (judge prompts, TPR/TNR interpretation), and Gemini for embeddings.
**Consequence:** Each job runs on the cheapest model that clears its quality bar (e.g. Haiku speaker-role classification at ~$11 for 2,250 transcripts), at the cost of a multi-vendor, multi-model dependency surface.

## ADR-4: Deterministic evals for the structured layer, LLM-as-judge for the narrative layer

**Context:** RedInk emits a strict-JSON structured layer (machine-checkable) and a narrative layer whose quality is subjective.
**Decision:** Evaluate the structured layer with deterministic code checks and the narrative layer with an LLM-as-judge.
**Consequence:** Structured checks are fast, reproducible, and free; only the genuinely subjective narrative output incurs LLM-judge cost and the work of aligning the judge to human labels.

## ADR-5: Strict 5-field JSON output with a POSITIVE/NEGATIVE/MIXED direction field

**Context:** The scoring output is consumed by automated evals and a UI, and a naive UP/DOWN direction flag misrepresents mixed financial signals.
**Decision:** Emit a strict JSON object of exactly 5 fields, with the direction field as POSITIVE/NEGATIVE/MIXED.
**Consequence:** Output is machine-readable for deterministic evals and the direction reflects financial reality (mixed quarters), at the cost of a rigid schema every producer must honor.

## ADR-6: Deterministic refusal over hallucinated advice (PM Confessional)

**Context:** A grounded decision coach must not invent domain advice when retrieval is weak (low top-1 cosine similarity).
**Decision:** When retrieval confidence is low, skip the model entirely and return a templated refusal built from the actual weak matches; keep generation pinned to the 5 retrieved confessions rather than free-form.
**Consequence:** The template itself is the safety mechanism — it cannot hallucinate, and it is faster and cheaper — at the cost of visibly refusing on thin queries; refusals are logged as PostHog `coach_refused` events to measure the miss funnel.

## ADR-7: Off Replit onto Google Cloud Run + Cloud SQL

**Context:** PM Confessional started on a no-code host but needs a persistent Express server with pgvector, and the rest of the portfolio already runs on GCP.
**Decision:** Migrate off Replit to Cloud Run + Cloud SQL (pgvector) rather than a serverless model like Vercel.
**Consequence:** A persistent server + pgvector fit the workload and keep the whole portfolio on one stack, at the cost of a migration (assets in `deploy/`) and managed-infra overhead.

## ADR-8: Robust Mahalanobis Distance as the anomaly scorer

**Context:** Financial feature data contains outlier contamination that would distort a naive distance-based anomaly score.
**Decision:** Score anomalies with Robust Mahalanobis Distance.
**Consequence:** The scorer tolerates outlier contamination and multivariate correlation between features, at the cost of more statistical machinery than a simple z-score.

## ADR-9: Structure transcripts at ingestion time in qqq-anomaly-lab-repo

**Context:** Transcripts arrive as flat strings and must become structured turn-JSON; the repo already follows a raw → cleaned → GCS ingestion pattern for filings.
**Decision:** Do transcript structuring (Q&A split, speaker roles) at ingestion time inside qqq-anomaly-lab-repo, writing structured JSON to GCS, rather than in scoring-pipeline.
**Consequence:** The new path mirrors the existing raw-HTML → narrative-JSON → GCS pattern (`transcripts_structured/<ticker>/<year>_Q<n>.json`), keeping ingestion concerns out of scoring, at the cost of adding a structuring stage upstream.

## ADR-10: RedInk reads scoring CSVs from GCS, not a bundled file

**Context:** The demo UI needs to always reflect the latest scoring run without a manual copy-and-redeploy cycle.
**Decision:** Fetch the `scoring_output/` CSVs directly from `gs://qqq-anomaly-raw-sg/` at load time instead of bundling a CSV into the build.
**Consequence:** The UI always shows the latest scores and the snapshot can't go stale, at the cost of a runtime dependency on bucket availability and read access. (See lessons.md, 2026-04-25.)
