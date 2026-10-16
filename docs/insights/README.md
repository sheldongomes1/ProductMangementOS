# Insights — canonical learnings & decisions

This directory is the single, parseable home for durable knowledge extracted from
across product-os. Two files, two strict formats.

Planning docs (`ROADMAP.md`, `analysis/roadmap/`, `Tasks/`, the `*Board.md` files)
stay where they are — they track *what to do next*. This directory captures only the
durable *why* (decisions) and *what we learned* (lessons) distilled out of them.

## `lessons.md` — dated lessons log

Newest first. Each entry is:

```
## YYYY-MM-DD — <one-line hook>

<2–5 sentences of substance: what happened, what it cost, what to do next time.>
```

- The `## YYYY-MM-DD — <hook>` heading line is the parse anchor. Keep the ` — ` (space, em-dash, space) separator EXACT.
- Date is when the lesson was learned/recorded, not today.
- Body is 2–5 sentences. No bullet lists inside an entry.

## `decisions.md` — architecture decisions (ADRs)

Each entry is:

```
## ADR-N: <decision name>

**Context:** <the forces / constraint that forced a choice>
**Decision:** <what was chosen>
**Consequence:** <what this buys and what it costs / defers>
```

- `## ADR-N: <name>` is the parse anchor; `N` is a stable integer, never reused.
- Keep the three labels **Context** / **Decision** / **Consequence**, in that order.
- Supersede rather than delete: if an ADR is reversed, add a new ADR and note "Supersedes ADR-N" in its Context.

## Adding an entry

1. Append (lessons) or add the next `N` (decisions).
2. Keep headings byte-for-byte in the formats above so tooling can parse them.
3. One fact, one home. If a decision is also a lesson, put the durable rule in `lessons.md` and the choice in `decisions.md`; don't duplicate prose.
