# Analysis Hub

Analysis outputs organized by type. Claude generates files here when you run analysis commands.

## Subfolders

| Folder | Trigger Command | Purpose |
|--------|----------------|---------|
| `competitive/` | `run competitive analysis on [product]` | Competitor benchmarking, positioning maps, feature comparisons |
| `user-feedback/` | `analyze user feedback` | Synthesized feedback from users, interviews, LinkedIn comments |
| `usage/` | `analyze usage` | Usage data interpretation, DAU/MAU trends, drop-off analysis |
| `roadmap/` | `analyze roadmap` or `roadmap risk scan` | Roadmap health checks, dependency maps, timeline risk reports |

## File Naming

```
competitive/   2026-03-25-perplexity-finance.md
user-feedback/ 2026-03-25-redink-beta-feedback.md
usage/         2026-03-25-redink-ui-usage.md
roadmap/       2026-03-25-roadmap-risk-scan.md
```

## Analysis Template (Competitive)

When running a competitive analysis, Claude will use `../.claude/skills/competitive-analysis.md` as the skill prompt. Outputs include:
- Competitor overview (1 paragraph)
- Feature comparison matrix
- Positioning map (ASCII)
- Gaps and opportunities
- Executive summary (1 page)

## Connecting Real Data

To make analyses data-driven rather than speculative:
- **User feedback:** Drop raw feedback files (CSV, text, notes) into `user-feedback/` then say `"analyze user feedback"`
- **Usage data:** Drop CSV exports from analytics into `usage/` then say `"analyze usage"`
- **Competitor data:** Paste URLs or feature lists when running competitive analysis
