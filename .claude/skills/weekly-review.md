# Skill: Weekly Review

Run this every Friday afternoon or Sunday evening. Takes 15–30 minutes.

## Step 1: Completed work

Read all task files in `Tasks/` with `status: done` and a `modified` date in the past 7 days.
If no dates are available, ask the user to list what they finished.

Output:
```
This week you completed [N] tasks:

By goal:
- Goal 1 (Google Readiness): [tasks]
- Goal 2 (Portfolio): [tasks]
- Goal 3 (LinkedIn): [tasks]
- Goal 4 (AI Fluency): [tasks]
- Admin/other: [tasks]

Highlights:
- [Most significant completion and why it matters]
```

## Step 2: Goal progress

Read `GOALS.md` and check each active key result.
Flag any goal that has had no progress this week.

Output:
```
Goal progress (week [N] of [quarter]):
| Goal | Status | Notes |
...
```

## Step 3: Blockers and stalled items

Find tasks with `status: blocked` or tasks that have `status: started` but haven't been updated in 7+ days.

Output:
```
Blocked:
- [Task] — blocked on [what] — suggested next step

Stalled (started but no progress this week):
- [Task] — started [N] days ago — still a priority?
```

## Step 4: Next week's plan

Based on goal progress, blockers, and upcoming deadlines from `ROADMAP.md`:
- Suggest top 3 focus tasks (max)
- Flag any deadline approaching in the next 7 days
- Ask: "Does this feel right, or should we reprioritize?"

## Step 5: "What moved me closer to Google this week?"

One-paragraph summary connecting the week's work to the Google hiring mission. Keep it honest — don't spin a slow week.

## Step 6: Generate and save

Save the full recap to `reports/weekly/[YYYY-WNN].md`

## Quick Version (5 minutes)

```
Quick weekly review: what did I finish, what's blocked, what's most important next week?
```
