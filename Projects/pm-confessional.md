# Project: PM Confessional
**Path:** `/home/sheldongomes/AIProjects/pm-confessional/`
**Repo:** https://github.com/sheldongomes1/pm-confessional
**Live:** https://pm-confessional-359562560246.us-central1.run.app
**Status:** SHIPPED — migrated off Replit, live on Google Cloud (Cloud Run + Cloud SQL, 2026-05-30)
**Stack:** React 19 SPA + Express 5 API + Postgres 16/pgvector + Anthropic + Gemini

---

## What It Is

A searchable archive of the mistakes product leaders admit to on podcasts, plus a
Decision Coach that grounds its advice in those confessions instead of improvising.

**One-line pitch:** PM Confessional turns other people's regrets into advice you can act on — and refuses to answer when the archive doesn't cover your decision.

701 regrets extracted from 298 podcast episodes (as of the May 2026 prod dump).
Each confession is embedded (Gemini, vector(768)) and semantically searchable.
The coach retrieves the 5 closest confessions and reasons over them with Claude —
citing the sources.

---

## Architecture

```
podcast episodes (Lenny's Data MCP)
        ↓  regret extraction (Claude)
regrets table  →  embeddings (Gemini text-embedding, 768-dim, pgvector HNSW)
        ↓  semantic search (cosine)
Decision Coach (Claude, grounded on top-5 confessions + citations)
        ↓
React SPA  →  /api  →  Express  →  Postgres
```

Single Cloud Run service: the Express server serves the built SPA so the
frontend's relative `/api` calls work from one origin.

---

## Key Decisions

- **Deterministic refusal over hallucinated advice:** when top-1 cosine similarity
  is low, the coach skips the model entirely and returns a templated refusal built
  from the actual (weak) matches. The template *is* the safety mechanism — it can't
  invent domain advice. Faster, cheaper, and can't lie.
- **Grounding over generation:** the coach is pinned to 5 retrieved confessions, not
  free-form generation. Retrieval confidence is captured per session and paired with
  PostHog `coach_refused` events to measure the miss funnel.
- **Two models, by job:** Gemini for embeddings (cheap, free tier), Claude for
  extraction and coaching (reasoning + citations).
- **Off Replit → Google Cloud:** persistent Express server + pgvector fit Cloud Run +
  Cloud SQL better than Vercel's serverless model, and keep it on the GCP stack the
  rest of the portfolio already runs on. Migration assets in `deploy/`.

---

## Why It Matters (for the Google story)

A second production AI product, distinct from RedInk: shows retrieval-grounded LLM
design, an explicit trust/safety mechanism (refusal), evals on the judge, and a
clean migration off a no-code host onto managed cloud infra. Breadth + judgment, not
just another wrapper.

---

## Related

- Sibling production product: [[redink]]
- Eval methodology reused from: [[qqq-eval-suite]]
- Analytics: PostHog project PMConfessional (id 415646)

---

*Last updated: 2026-05-30*
