# daily-build-idea — 2026-10-30 (05:00 EDT run)

## KB scan
- Read `~/workspace/user/github/sheldon-ai-work.md` (12 public repos + 3 private;
  KB last scanned 2026-10-26).
- Prior pitches Oct 2–29 reviewed; nothing repeated. Most recent anchors:
  Oct 22 scoring-pipeline, Oct 23 coherence-gate, Oct 24 qqq-anomaly-lab,
  Oct 25 pm-confessional, Oct 26 qqq-eval-suite, Oct 27 skill-gate,
  Oct 28 coherence-gate, Oct 29 redink-ui. portfolio-brief-gate last
  pitched Oct 21 (rested 9 days). ProductMangementOS has NEVER been a
  chosen anchor in the October run logs — freshest ripe anchor, and the
  repo the task body's unresolved "psis" shorthand most plausibly points
  to (still unconfirmed by Sheldon; this pitch treats it as the third
  area without asserting the identification).
- Cloned `sheldongomes1/ProductMangementOS` (depth 1) to verify anchor facts today.

## Anchor chosen: ProductMangementOS (AI personal task OS)
Repo facts (verified in clone today):
- `core/mcp/server.py` — an MCP server (stdio transport, `mcp.server`
  SDK) over the task store: tools read `Tasks/*.md` (YAML frontmatter +
  body), with duplicate detection (`SequenceMatcher`, 0.6 threshold,
  same-category boost), ambiguity detection + clarification-question
  generation, category guessing, and task-content generation.
- `core/evals/` — session evals: Claude Code sessions captured, turned
  into evals with AI-suggested judgement + manual review, improvements
  fed back into AGENTS.md. The repo already has an audit habit — for
  sessions, not for agent actions.
- `GOALS.md` / `core/templates/AGENTS.md` — goal-driven prioritization
  is the product: brain dump into BACKLOG.md, assistant processes it
  into prioritized tasks against GOALS.md.
- Ripe gap confirmed: the whole thing is single-assistant, single-user,
  stdio-only. There is no persistent agent with its own identity, no
  way for ANOTHER agent to delegate work to it, and no record of what
  the agent did — the evals judge sessions, but nothing logs
  task-created / task-prioritized / task-deduped as agent-attributed
  actions. MCP is the tool layer; the agent layer is missing.
- Honesty note: the repo is largely a fork of amanaiproduct/product-os
  (README credits it). The A2A wrapper below is the new, ownable layer
  on top of the fork's tool layer — worth stating plainly, not hiding.

## 7-day release scan (Oct 23–30, via web search today)
- ServiceNow + Google Cloud expanded partnership (announced Oct 28,
  2026): ServiceNow Action Fabric workflows exposed headlessly into
  Gemini Enterprise via MCP servers + Agent2Agent (A2A) connectivity;
  initial integrations (retail, telecom, CRM, IT) expected GA to mutual
  customers early 2027. The pattern, not the partnership, is the usable
  part: workflows as MCP tools + agents delegating to agents over A2A.
- Gemini agent / coworker agents (Gemini at Work, Oct 8; re-covered
  Oct 28): persistent agents with their own Workspace identity (email,
  calendar, Drive), acting under that identity, with per-agent audit
  trails and OAuth-propagated permissions; multi-model orchestration
  (Gemini + Claude). The governance half — identity + audit trail —
  is the part today's idea borrows.
- Agent Compute Engine (Oct 22) and Gemini 4 Carbon (Oct 28) already
  used in Oct 28–29 pitches — not repeated. A2A itself: Google protocol
  (Apr 2025, Linux Foundation, v1.0 stable), official `a2a-sdk` on pip,
  ADK exposes agents over A2A via `to_a2a()` — all GA/usable today.

## Candidates (ranked)
1. CHOSEN — ProductMangementOS: A2A coworker agent for the task OS.
   Depends on actual repo code: server.py's tool set is the wrapped
   surface, Tasks/*.md frontmatter is the artifact format, GOALS.md is
   the prioritization contract, core/evals is the audit-trail pattern
   being extended to actions. Novel twist is A2A delegation — he has
   MCP everywhere, A2A nowhere.
2. portfolio-brief-gate: drafter and judge as separate A2A agents
   (judge already runs in a different model — formalize as delegation).
   Passed over: rested 9 days and tempting, but the different-model
   judge already exists, so A2A is a thinner delta than PMOS's
   missing agent layer entirely.
3. scoring-pipeline: divergence step as an A2A remote agent.
   Passed over: pitched Oct 22, too soon; divergence code uncommitted.
4. pm-confessional: coach agent delegating retrieval to a specialist
   over A2A. Passed over: Oct 25 pitch recent; retrieval market already
   owns the multi-agent slot there.

## Chosen idea (ranked #1 of 4 candidates)
Title: [build] Give the task OS a coworker: an A2A agent for ProductMangementOS

## Issue draft (saved, NOT filed — hard rule 2026-10-18)
- Title: `[build] Give the task OS a coworker: an A2A agent for ProductMangementOS`
- Labels: muse + build
- Target repo: sheldongomes1/ProductMangementOS (the idea's own repo)
- Body sections: Pitched (2026-10-30), Where, What, Novel aspect,
  Why it matters, Smallest next step — full text in the chat message below.

## Chat message delivered (via run result; filing NOT attempted)
**Build idea for today** — Give the task OS a coworker: an A2A agent for ProductMangementOS.
- Where: ProductMangementOS — new `core/a2a/agent.py` (ADK agent wrapping the existing MCP tools in `core/mcp/server.py`, exposed over A2A with `to_a2a()`), an agent card at `/.well-known/agent-card.json` advertising skills like "process backlog" and "prioritize against GOALS.md", a new `core/a2a/audit.py` action log, and a Cloud Run deployment so the agent is reachable over HTTP — the current MCP server is stdio-only, so nothing else can talk to it today.
- What: Today the task OS only works when Sheldon says "process my backlog" to one assistant in one session — the MCP server has the tools (task reads, 0.6-threshold dedup, ambiguity checks, category guessing) but no agent of its own. Wrap it as a persistent coworker agent: another agent (a Gemini agent, a future coherence-gate triage agent, anything speaking A2A) discovers the card, sends a task like "process this brain dump against GOALS.md", and gets back the prioritized task files as task artifacts through the A2A lifecycle (submitted → working → completed, with input-required when a dump is ambiguous — the server already generates clarification questions, so that state maps onto real code). Every action the agent takes — task created, deduped, reprioritized — lands in the audit log with the agent's identity, extending the repo's existing session-eval habit from judging sessions to attributing actions.
- Novel aspect: Agent-to-agent delegation — the one agentic layer he hasn't built with yet. His stack is thick with MCP (coherence-gate's booking tool, this repo's own server) but MCP only connects an agent to its tools; A2A connects an agent to other agents. This is also the exact pattern from this week's news: ServiceNow exposed Action Fabric workflows into Gemini Enterprise via MCP + A2A on Oct 28, and Google's coworker agents carry their own identity with per-agent audit trails. The twist is concrete, not garnish: the A2A server, the card, and the audit log are the build, and ADK's `to_a2a()` plus the `a2a-sdk` make it shippable today, not a preview wait.
- Why it matters: The frontier lesson is that agents are becoming each other's users — MCP gave agents hands, A2A gives them colleagues, and the governance half (identity + audit trail) is what makes a coworker agent deployable rather than demo-able. To a Google hiring manager it reads as: he took the week's flagship enterprise-agent pattern and built it into his own task OS, eval habits included — and stated plainly that the A2A layer is his addition on top of the fork, not the fork itself.
- Smallest next step: Don't deploy yet — write the agent card first. One `/.well-known/agent-card.json` describing the two skills ("process backlog", "prioritize against GOALS.md") plus a local A2A server that answers a single "process this one brain-dump line" task by calling the existing MCP tool path, and log that one action to the audit file. If the card + one delegated task + one audit row work end to end, the coworker exists.
GitHub issue draft saved — it'll be filed on your next tap.
