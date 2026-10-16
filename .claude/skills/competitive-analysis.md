# Skill: Competitive Analysis

Run a structured competitive analysis for any product or competitor. Output is saved to `analysis/competitive/`.

## When to Use

- A competitor ships something new that affects the RedInk roadmap
- Before defining a positioning angle for a LinkedIn post or demo
- Quarterly roadmap review (scan competitive landscape)
- When evaluating a new product idea against existing tools

## Process

### Step 1: Define the frame
Before researching, confirm:
- What product are we analyzing? (Specific tool, not a category)
- What question are we trying to answer? (e.g., "Does [tool] already solve the trust problem?" or "Where is our gap vs. Bloomberg?")
- Which users overlap with our target? (Junior equity analyst, PM, etc.)

### Step 2: Research (use web search)
Search for:
- Product website and feature list
- Recent product announcements (last 6 months)
- User reviews (G2, Trustpilot, Reddit, Twitter/X)
- Pricing and access model
- Any published eval frameworks or transparency claims

Do NOT use AI-generated summaries as facts. Cite sources.

### Step 3: Build the output

```markdown
# Competitive Analysis: [Product Name]
Date: YYYY-MM-DD
Question: [the question we're answering]

## Overview
[1 paragraph: what they do, who they're for, key value prop]

## Feature Comparison
| Feature | [Competitor] | RedInk | Gap |
|---------|-------------|--------|-----|
| ...     | ...         | ...    | ... |

## Positioning Map
[ASCII or text description of where they sit vs. us on 2 axes that matter]

## What They Do Better
- [Specific advantage]

## What We Do Better (or don't have yet)
- [Specific gap or advantage]

## Threat Level to RedInk
Low / Medium / High — [1-sentence reason]

## Implications for Roadmap
- [Specific action or decision this analysis suggests]

## Sources
- [URL + date accessed]
```

### Step 4: Save and update
Save to `analysis/competitive/[YYYY-MM-DD]-[product-name].md`
If this changes a roadmap decision, update `ROADMAP.md`.

## Recommended Cadence

- Monthly: scan for new competitor announcements
- Quarterly: full analysis of top 2–3 competitors
- On trigger: whenever a competitor ships something significant
