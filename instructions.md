# Product OS — Human Guide

A coordination layer above the RedInk portfolio projects. This workspace handles strategy, roadmap, tracking, analysis, and content. Code lives in the project folders — decisions, backlog, and recaps live here.

---

## How to Use This System

### Daily
1. Brain-dump anything into `BACKLOG.md` — no structure needed
2. Say `"what should I work on today?"` → Claude reads your tasks and goals
3. At end of day: `"mark [task] as done"`

### Weekly (Friday or Sunday)
- `"weekly recap"` → Claude generates `reports/weekly/[YYYY-WW].md`
- `"process my backlog"` → turns raw notes into prioritized task files
- `"show me blocked tasks"` → surface anything stalled

### Monthly
- `"monthly recap"` → Claude generates `reports/monthly/[YYYY-MM].md`
- `"roadmap risk scan"` → review ROADMAP.md for slippage or new blockers
- `"run competitive analysis on [competitor]"` → adds to `analysis/competitive/`

### As Needed
- `"analyze user feedback"` → synthesize feedback files in `analysis/user-feedback/`
- `"write release notes for [redink-ui v1.2]"` → Sheldon's voice, saved to `releases/`
- `"draft linkedin post about [topic]"` → uses VOICE.md + anti-slop rules

---

## Folder Map

```
product-os/
├── CLAUDE.md           — Instructions for Claude Code (this workspace)
├── instructions.md     — This file (human guide)
├── AGENTS.md           — Detailed agent behavior rules
├── GOALS.md            — 4 strategic goals with success criteria
├── BACKLOG.md          — Ranked project backlog + raw capture inbox
├── ROADMAP.md          — Living roadmap across all 3 active projects
├── VOICE.md            — Sheldon's writing voice (run voice interview to fill)
├── ProgressBoard.md    — Kanban board (open in Obsidian for visual view)
│
├── Projects/           — Per-project status, decisions, blockers
│   ├── redink.md
│   ├── qqq-eval-suite.md
│   └── 10k-anomaly.md
│
├── Tasks/              — Individual task files (YAML frontmatter)
├── Knowledge/          — Research, background, strategy docs
│
├── analysis/           — Analysis outputs (lesson 10 & 14)
│   ├── competitive/    — Competitor analyses
│   ├── user-feedback/  — Synthesized user feedback
│   ├── usage/          — Usage data interpretations
│   └── roadmap/        — Roadmap analyses and snapshots
│
├── releases/           — Release notes by project + version
├── reports/            — Weekly and monthly recaps
│   ├── weekly/
│   └── monthly/
│
├── .claude/
│   └── skills/         — Reusable skill prompts for Claude
│       ├── brand-voice.md
│       ├── release-notes.md
│       ├── competitive-analysis.md
│       └── weekly-review.md
│
├── examples/           — Workflow templates (backlog, content, weekly review)
├── core/               — System components (evals, integrations, MCP)
└── Knowledge/          — Background docs, resume, research, voice samples
```

---

## Obsidian Integration

This workspace is designed to open in Obsidian as a vault. Key Obsidian views:
- **ProgressBoard.md** — Kanban board of all tasks (requires Kanban plugin)
- **Tasks/** — Each task is a note with YAML frontmatter
- **Knowledge/** — Reference notes with internal links

Claude Code and Obsidian read the same files — no sync needed. Claude writes files, Obsidian displays them.

**Obsidian plugins recommended:**
- Kanban (for ProgressBoard.md)
- Dataview (for task queries)
- Templater (for task creation from templates)

---

## The Three Active Projects

All three are aspects of the same portfolio — the RedInk ecosystem for equity analysts.

| Project | What It Is | Current Focus |
|---------|-----------|---------------|
| **redink-ui** | React UI for anomaly review dashboard | Brick 4 — analyst-facing UI |
| **qqq-eval-suite** | LLM eval framework (Hamel course) | HW2 — golden dataset (20 labeled traces) |
| **10k-anomaly** | 10-K RAG pipeline (on hold) | Waiting: upload to Cloud Shell, configure .env |

---

## Adding Skills

Skills in `.claude/skills/` are reusable prompt snippets. To use one:
- Reference it in a prompt: `"use the brand-voice skill to write a linkedin post about..."`
- Or tell Claude to `"read .claude/skills/release-notes.md and write release notes for..."`

To add a new skill: create a `.md` file in `.claude/skills/` following the existing pattern.

---

## Connecting to External Tools

Planned integrations (add as connectors become available):
- **GitHub** — automated release notes from PRs/commits
- **Linear / Jira** — sync task status
- **Granola** — meeting notes → task extraction (see `core/integrations/granola/`)
- **Analytics** — usage data imports into `analysis/usage/`

---

## Key Commands Reference

| Trigger | What Happens |
|---------|-------------|
| `process my backlog` | Parses BACKLOG.md → creates Tasks/, clears inbox |
| `what should I work on?` | Reads tasks + goals → suggests top 3 |
| `show roadmap` | Summarizes ROADMAP.md |
| `update roadmap` | Updates ROADMAP.md from recent progress |
| `roadmap risk scan` | Identifies blockers and timeline risks |
| `weekly recap` | Generates reports/weekly/[date].md |
| `monthly recap` | Generates reports/monthly/[date].md |
| `analyze user feedback` | Synthesizes analysis/user-feedback/ |
| `run competitive analysis on [X]` | Web search + output to analysis/competitive/ |
| `write release notes for [X]` | Generates releases/[date]-[X].md using VOICE.md |
| `draft linkedin post about [X]` | Uses VOICE.md + anti-slop rules |
| `what moved me closer to Google this week?` | Goal-aligned progress summary |
