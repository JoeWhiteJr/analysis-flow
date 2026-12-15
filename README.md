# analysis-flow

A Claude Code skill that picks the right analysis before you run one. Describe your problem in plain words. Claude walks it through the Five Questions flowchart, filters an inventory of 258 analyses (208 statistical methods plus the 50 BABOK business analysis techniques), and recommends up to five. Each pick comes with a story and a concept to help you remember it. Nothing runs until you say OK.

## How it works

```mermaid
flowchart TD
    A["You describe the problem<br/>'What drives revenue across 300 KPIs?'"] --> B{"Numbers, or people,<br/>process and decisions?"}
    B -- "People, process, decisions" --> BA["Business branch<br/>50 BABOK techniques"]
    B -- Numbers --> Q0{"Q0 What claim?<br/>describe, predict, or cause"}
    Q0 -- Cause --> DAG["Draw the causal diagram<br/>what to control for"]
    Q0 -- "Describe or predict" --> C{"Data yet?"}
    DAG --> C
    C -- No --> D["Design the study<br/>power, experiments"]
    C -- Yes --> CL["Clean first<br/>missing data, Likert, who answered"]
    CL --> Q1{"Q1 How many variables?<br/>one / several / way too many"}
    Q1 --> Q4{"Q4 Is one the outcome?"}
    Q4 -- Yes --> Q3["Q3 Outcome type<br/>number, yes/no, category, rank, count, time"]
    Q3 --> Q5["Q5 Are rows related?<br/>independent, repeated, time, place"]
    Q4 -- No --> Q2
    Q5 --> Q2{"Q2 Goal<br/>describe, classify, compare, predict, explain"}
    Q1 -- "Just one" --> Q2
    Q2 --> R
    D --> R
    BA --> R
    R["route.py filters inventory.txt<br/>258 analyses"] --> P["Up to 5 picks<br/>method, story, concept, why, checks, R recipe"]
    P --> OK{"You OK it?"}
    OK -- No --> A
    OK -- Yes --> PLAN["Plan written down first<br/>method, outcome, what counts"]
    PLAN --> RUN["Claude writes and runs the R"]
    RUN --> LOG["Result logged in playbook.md<br/>as a one-line story"]
    LOG -. "your flowchart grows" .-> R
```

Claude infers every answer it can from your question and your data, and asks only about what it can't tell.

## Install

Requires [Claude Code](https://docs.claude.com/en/docs/claude-code) and Python 3. To run the analyses you'll also need R with the packages each recipe names.

```bash
git clone https://github.com/JoeWhiteJr/analysis-flow ~/.claude/skills/analysis-flow
```

That's it. The skill starts by itself when you ask an analysis question, or you can type `/analysis-flow`. To make sure it always runs, add this line to `~/.claude/CLAUDE.md`:

```
Before any statistical analysis, study design, or business analysis, run the `analysis-flow` skill.
```

## Files

| File | What it is |
|---|---|
| `SKILL.md` | The steps Claude follows |
| `flowchart.md` | The questions, and how answers become router flags |
| `inventory.txt` | Every analysis, tagged by goal, variables, outcome type and row structure |
| `route.py` | Filters the inventory. Run `python3 route.py --check` after editing it |
| `methods.md` | Detailed cards: assumptions, fallbacks, R packages |
| `playbook.md` | A story and concept for each method, plus a log of finished analyses |
| `babok.md` | The 50 BABOK techniques, with pairings to statistics |

## Make it yours

The stories are Joe's: his classes, his projects. Cards cite course files as `P/` and `J/`, which you won't have; the package and function names on each card are enough for Claude to write the R. For your own setup (which R to call, where your course files live), create a `local.md` in the skill folder. It is git-ignored, and the skill reads it when it exists. Over time, swap in your own:

- After an analysis, say "log this" and the result becomes a story in `playbook.md`.
- When you learn a method, say "add this to my flowchart."

Base flowchart: Charlie Kufs, "Five Questions for Selecting a Statistical Method" (Stats With Cats, 2010).
