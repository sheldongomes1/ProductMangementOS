# Skill: Release Notes

Generate release notes for any project milestone using Sheldon's voice.

## Inputs Required

Before generating, confirm:
1. Which project? (redink-ui / qqq-eval-suite / 10k-anomaly)
2. What version or milestone? (e.g., "Brick 4 launch", "HW2 complete", "v1.0")
3. What changed? (list the changes, or point to git log / task files)
4. Any breaking changes?
5. Audience: internal (just Sheldon) or external (LinkedIn, GitHub release, stakeholders)?

## Template

```markdown
# [Project Name] — [Version/Milestone]
Released: [YYYY-MM-DD]

## What's New
- [User benefit in one line] — [1 sentence description]
- ...

## What Changed
- [Changed behavior] — [why]

## Known Issues
- [Issue] — [workaround if any]

## What's Next
- [Next milestone]
```

## Voice Rules (from VOICE.md)

- Lead with user benefit, not implementation detail
- "Analysts can now filter by ticker" not "Added ticker filter to left panel"
- Be specific: name the feature, not "various improvements"
- Note breaking changes in their own section — never bury them
- Use present tense ("you can now" not "we have added")
- Max 2 sentences per bullet

## For External Release Notes (GitHub / LinkedIn)

After generating, run the brand-voice self-check from `.claude/skills/brand-voice.md`.

For GitHub README / release page: tighten to 3–5 bullets max. Cut anything that doesn't directly affect the user.

## Output Location

Save to `releases/[project]/[YYYY-MM-DD]-[milestone].md`
