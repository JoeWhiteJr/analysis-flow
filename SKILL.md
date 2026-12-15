---
name: analysis-flow
description: Pick the analysis method before any analysis, using Joe's Five Questions flowchart for statistics and the 50 BABOK techniques for business analysis. Use when Joe has data to analyze, a research question to test, a study or experiment to design, a forecast to make, a business problem, process or decision to analyze, or asks "what analysis should we do".
---

# Analysis Flow

Every analysis with Joe starts here. The questions in [flowchart.md](flowchart.md) filter one big inventory of about 260 analyses (statistics plus the 50 BABOK techniques); you recommend from what is left, then run it only after his OK.

## 1. Route

1. **First, the claim.** Is Joe trying to describe, predict, or show cause (Hernán, Hsu & Healy 2019)? Infer it from his words ("drives," "because," "does X work" = cause). For a cause claim without a randomized experiment, the pick list starts with causal-diagram, and the methods come from the causal family: experiment, difference-in-differences, propensity-matching, regression-discontinuity, or regression with the controls the diagram names.
2. Read flowchart.md and turn what Joe asked into answers. **Infer** each one from his question and the data (`str()`, column types, ID/date/geo columns, number of levels, n).
3. Ask every answer you could not infer in ONE AskUserQuestion call, recommended option first. Treating a Likert scale as a number needs his OK.
4. Walk the inventory, once per objective that fits:
   ```
   python3 ~/.claude/skills/analysis-flow/route.py --obj explain --vars M --dv bin --dep ind
   python3 ~/.claude/skills/analysis-flow/route.py --obj understand      # business branch
   python3 ~/.claude/skills/analysis-flow/route.py --find "price"        # he named a topic or method
   ```
   Use `--vars T` when there are more than about 15 variables or fewer than 10 rows per predictor. Read the router's whole output. Leave out a flag you truly do not know; it widens the list. Relay any chart-rule or "no exact match" note it prints.
5. With data in hand, also run `--obj clean`. Every survey gets three checks before the main analysis: missing-data, likert-check, and survey-weighting (who answered vs who the claim is about; compare age, gender and role to the population and weight, or narrow the claim).

Data from a designed experiment (all factors at 2 levels plus one outcome) → fractional-factorial-2kp, not plain regression.

Done when the router has printed the candidates for every objective in the question.

## 2. Recommend

Reply with this block, then stop and wait for Joe's OK:

```
Path: data in hand → more than one variable → DV yes → independent rows → compare → "Multi-population tests"

| # | Method | The story | The concept | Why it fits here |
|---|---|---|---|---|
| 1 ★ pick | ANCOVA | The hidden pay gap | Remove the noise and the signal shows | Salary by Gender, controlling Years |
| 2 | ... up to 5 | | | |

Checks: homogeneity of regression slopes, Levene, normal residuals
Recipe: methods.md#ancova → ANCOVA/Ancova1a.Rmd
Chain: (if one applies)
Next step: (what this result sets up, if anything)
BABOK: (one technique before and/or after, only when it would change the analysis or what Joe does with it)
```

Keep every column, the concept included: the story and the concept are how Joe remembers the method. Recommend up to five from the router's list, best first; fewer when fewer fit. Rule out candidates on sample size, assumptions and what Joe will do with the answer. Lead with "JOE KNOWS THESE", and include one from "ALSO IN THE INVENTORY" when it truly fits better or he would learn something from it. Use the router's story; for a method with none, offer a one-line story marked "(new)". Read the card in [methods.md](methods.md) or the entry in [babok.md](babok.md) for anything you recommend. Story plus concept for each method: [playbook.md](playbook.md).

Add to Checks whenever they apply:
- **multiple-comparisons** when one question runs more than about 5 tests (Holm when each finding will be reported as real, BH when screening).
- **measurement-invariance** before comparing a scale's scores across groups or years.

End with: "N analyses fit; ask to see them all."

## 3. Chains

When the question needs more than one leaf, propose the chain in the Recommend block:

- **Survey with many items → theory:** EFA (or reliability with alpha/omega) → CFA → SEM, then SEM out-of-sample prediction.
- **Change over time in types:** latent-profile at each wave → measurement-invariance → latent-transition.
- **Open-ended answers:** text-analysis for a fast first pass → thematic-analysis with a second coder for what goes in the report.
- **Segments:** cluster (Ward) → discriminant or CHAID to describe and predict membership.
- **Drivers:** regression → dominance analysis to rank predictors; add NCA if the claim is "X is required for Y".
- **Group differences:** describe → compare (t/ANOVA/ANCOVA) → explain (regression with the covariates).
- **Two sets of variables:** canonical correlation instead of many separate regressions.
- **Forecast:** ARIMA and Prophet side by side, judged on a holdout.
- **Prediction models:** simple model first (regression or logistic) → elastic net → random forest → XGBoost, all on the same holdout (methods.md#classifier-comparison, #tree-ensembles). Keep the simplest one that is about as good.
- **Top vs bottom performers, many KPIs:** kpi-gap → regression or dominance analysis on the 10 survivors → test the top lever with an experiment.
- **Process problem:** root cause analysis (10.40) → fractional factorial on the suspected causes → KPIs (10.28) with control charts.
- **Investment decision:** business case (10.7) → financial analysis (10.20) → Monte Carlo on the uncertain inputs → decision analysis (10.16).

## 4. Run (after OK)

If `local.md` exists in this folder, read it: it maps P/ and J/ to course files and holds the R setup for this machine.


0. Write the plan first: one row in the Plans table of playbook.md (question, claim, method, outcome, controls, what counts as a finding). Anything decided after looking at the data gets labeled exploratory in the report.
1. Write R (Joe's courses use R; jamovi `.omv` files open in jamovi). Start from the source Rmd named in the card; swap in Joe's data and variable names. Replace `attach()` and `file.choose()` with explicit `data=` and paths. Run it with `Rscript`. Machine-specific setup (which R, where course files live) is in `local.md` if it exists; read it first. Check `installed.packages()` first and ask before installing any that are missing.
2. Check assumptions before you interpret anything. If one fails, switch to the fallback the card names and say so.
3. Report effect sizes and fit, not just p-values (cutoffs in methods.md, "Principles").
4. Causal language only for randomized experiments, a causal design with its assumptions checked, or a causal diagram whose controls were all measured. For everything else, say "associated with."

## 5. Grow the playbook

This flowchart is Joe's own and the Five Questions chart is only its base.

- **After a finished analysis:** add one row to the Log in playbook.md, with the result told as a one-line story, and mark the method ★. If the story beats the textbook one, swap it in.
- **When Joe learns a new method** (class, paper, post, screenshot): add its row to inventory.txt (with a leading + if it has no card) and a story row in playbook.md under its objective, plus a card in methods.md if he has code for it. Then run `route.py --check`; it must say "inventory OK". Use the story he was taught with. If there is none, propose one and let him pick.
- Check every number in a story against its source before writing it.
