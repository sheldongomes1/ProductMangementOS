# Release Notes

Release notes generated with Sheldon's voice (from `VOICE.md`). Organized by project.

## File Naming

```
releases/
├── redink-ui/
│   ├── 2026-04-15-brick4-launch.md
│   └── 2026-05-01-v1-launch.md
├── qqq-eval-suite/
│   └── 2026-04-01-hw2-complete.md
└── 10k-anomaly/
    └── (future)
```

## Trigger Command

```
write release notes for [project] [version or milestone]
```

Examples:
- `"write release notes for redink-ui brick 4 launch"`
- `"write release notes for qqq-eval-suite HW2 complete"`

## Release Notes Format

Each file follows this structure:
```markdown
# [Project] — [Version/Milestone]
Date: YYYY-MM-DD

## What's New
- [User benefit] — brief description
- ...

## What Changed
- [Changed behavior] — why it changed

## Known Issues
- ...

## Next Up
- ...
```

Voice rules (from VOICE.md):
- Lead with user benefit, not technical detail
- Be specific — name the feature, not "improvements were made"
- One sentence per bullet — scannable
- Note breaking changes prominently

## Automated Release Notes (Future)

When GitHub connector is available, Claude can pull from PRs/commits automatically. See `core/integrations/` for planned connectors.
