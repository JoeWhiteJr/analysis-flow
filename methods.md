# Method cards

Detailed cards for the methods Joe has course code or project code for. inventory.txt is the full list; a method with no card here still counts.

Paths: **P/** = the professor's special-topics course files, **J/** = Jaggia & Kelly 4e (MGMT 2340) chapter files. Where they live is in `local.md`; without them, write the R from the card. Read the source Rmd before writing code, when you have it.

## Clean: before any survey or messy data

### missing-data
Count it (`naniar::miss_var_summary`), then ask why it is missing. `naniar::mcar_test`: p < .05 means it is not random, so dropping rows can bias the answer. Under about 5% and random: drop rows. Otherwise: `mice::mice(m=20)`, fit with `with()`, combine with `pool()`. For CFA/SEM use `missing="fiml"` in lavaan (not with `ordered=`). With more columns than rows, plain `mice` breaks down: limit each column's helpers with `mice::quickpred(mincor=.3)`, and drop columns missing more than about 40%. Never fill in the mean. Report how many rows were lost.

### likert-check
One Likert item is ranked, not a number; several items averaged into a scale can be treated as a number once reliability holds. Item-level work with fewer than 5 points, or lopsided answers: polychoric correlations (`psych::polychoric`, `psych::fa(cor="poly")`) and `lavaan::cfa(ordered=names(items))`. One item as the outcome: ordinal regression (`MASS::polr`). On the `bfi` items, Pearson said .49 and polychoric .56: plain correlation runs low on Likert data. Reverse-code before anything else.

## Before you claim anything

### causal-diagram
Use whenever the claim is "X causes Y" or "X drives Y" and the data was not a randomized experiment. Draw an arrow from each variable to what it affects (`dagitty::dagitty("dag { Income -> Trust; Income -> SWLS; Trust -> SWLS }")`), then `adjustmentSets(dag, exposure="Trust", outcome="SWLS")` lists what to control for. Control for common causes (confounders). Do NOT control for things the cause produces (mediators) or things both cause (colliders): that adds bias. If a needed confounder was never measured, say the claim stays "associated with." Source: Hernán, Hsu & Healy (2019), "A second chance to get causal inference right," *Chance*.

### analysis-plan
Before touching the data, add a row to the Plans table at the bottom of playbook.md: the question, the claim (describe, predict or cause), the method, the outcome, the controls, and what result counts as a finding. Anything decided after looking at the data is reported as exploratory. For a paper, use the OSF preregistration template. Reason: with enough choices, some analysis always "works" (Gelman & Loken 2013, "The garden of forking paths").

### multiple-comparisons
Use when one question runs many tests: many group pairs, many items, many segments, many KPIs. `p.adjust(p, method="holm")` when each finding will be reported as real (controls the chance of any false hit); `method="BH"` when screening for leads (controls the share of false hits). Decide which tests form one family before running them. Report raw and adjusted p, and word findings that do not survive as "a pattern in this sample." Planned contrasts written in the analysis-plan need no correction.

## Reduce: themes and scales

### thematic-analysis
Use for open-ended answers or interviews when the meaning matters more than word counts. Braun & Clarke (2006), six steps: read everything, code each comment, group codes into themes, check themes against the data, name them, write them up with quotes. Then have a second person code a random 20% or more blind and report agreement (`irr::kappa2`, aim for kappa ≥ .70). Text-analysis (word counts, sentiment) is the fast first pass; this is the careful one. Count how many comments fall in each theme so the write-up is not just vivid quotes.

### measurement-invariance
Use before comparing scale scores across groups or years (SWLS 2025 vs 2026, Thriving vs Distressed). Otherwise a gap could mean the questions were read differently. Fit the CFA in steps with `lavaan::cfa(group="g")`: configural (same shape), then `group.equal="loadings"` (metric), then `c("loadings","intercepts")` (scalar; thresholds for ordered items). Accept each step if CFI drops by less than .01 (Cheung & Rensvold 2002). Scalar holds: compare means. Only metric: compare correlations, not means. `semTools::measEq.syntax` writes the models. Needs about 200 per group.

### latent-transition
Use for "did people move between types over time": the same people, the same items, at two or more waves. Find the types at each wave first (latent-profile or latent-class), check that they mean the same thing at each wave (measurement-invariance), then estimate the chance of moving from each type to each other type. R: the `LMest` package (latent Markov models) or `depmixS4`; Mplus is the standard tool. Needs a panel (the same people re-contacted), and a few hundred people who answered every wave.

## Regularized and tree-based regression

### regularized-regression
Covers lasso, ridge, elastic-net. Use when there are many predictors, they overlap, or there are few rows per predictor. R: `cv.glmnet(X, y, alpha=)` with alpha 1 = lasso (drops predictors), 0 = ridge (keeps all, shrinks them), 0.5 = elastic net (drops, but keeps correlated ones together). `family=` gaussian, binomial, poisson, multinomial, cox. X must be a numeric matrix: `model.matrix(y ~ ., d)[,-1]`. Use `lambda.min` to predict, `lambda.1se` for a shorter list. Checks:
- glmnet gives no p-values, and refitting `lm` on the survivors gives p-values that are too good. Use stability-selection, or a holdout.
- With correlated predictors the lasso's pick changes from sample to sample. Do not tell the story "these are THE drivers" from one run.

### tree-ensembles
Covers random-forest, xgboost and their cousins. Use to predict when the pattern bends or interacts and nobody needs an equation. Random forest first: `ranger::ranger(importance="permutation")`, almost no tuning. Then `xgboost::xgb.cv` (eta .05, max_depth 3, early stopping) and `xgb.train`. Explain with shapley-importance. Under a few hundred rows, expect little or no gain over elastic net. Always compare on the same holdout as plain regression.

Tested 2026-12-11 on caret's BloodBrain data (208 drugs, 127 predictors, 10 random splits, holdout RMSE, lower is better): random forest .53, XGBoost .53, ridge .60, elastic net .60, lasso .61, guessing the average .79, ordinary regression 1.40. The lasso kept anywhere from 22 to 46 predictors depending on the split.

## Describe and compare (MGMT 2340 core)

### descriptives
Leaf: Describe. R: `summary`, `psych::describe`, `pastecs::stat.desc`, `scale` (z-scores), `boxplot`, `hist`, ggplot. Source: J/Jaggia4eChapter2.Rmd, J/Jaggia4eChapter3.Rmd. Checks: outliers, skew before choosing mean vs median.

### probability-and-distributions
Leaf: Describe (single). R: `dbinom/pbinom`, `dpois`, `pnorm/qnorm`, `pexp`, `plnorm`, Bayes' theorem. Source: J/Jaggia4eChapter4-6.Rmd.

### one-sample-tests-and-CIs
Leaf: Compare (one population). R: `z.test`, `t.test(x, mu=)`, `tsum.test`, `prop.test`, sampling SE/FPC, control charts (`qcc`). Effect size `lsr::cohensD(x, mu)`. Source: J/Jaggia4eChapter7-9.Rmd, P/Stat Review/StatsReview1a.Rmd.

### two-group-tests
Leaf: Compare (Q4 yes). Independent `t.test(y ~ g)`, paired `t.test(a, b, paired=TRUE)`, `var.test`. Effect: `cohensD`, point-biserial r² (`ltm::biserial.cor`). Fallback: Wilcoxon/Mann-Whitney. Source: P/Stat Review/StatsReview1a.Rmd.

### chi-square
Leaf: Describe/Compare, both variables nominal. R: `chisq.test(table)`, `fisher.test` (expected counts < 5), `vcd::assocstats` (Cramér's V). Source: P/Stat Review/StatsReview1a.Rmd.

### correlation
Leaf: Describe (Q4 no). Pearson (continuous), Spearman/Kendall (ordinal): `cor.test(method=)`. Source: J/Jaggia4eChapter3.Rmd.

### anova
Leaf: Compare, multi-population. R: `afex::aov_ez("id","dv",data,between=c(...))`, post hoc `emmeans`/`lsmeans` + `contrast(method="pairwise")`, interaction plot. Checks: Levene, normal residuals. Fallback: Kruskal-Wallis. MANOVA for several DVs: `manova(cbind(...) ~ g)`. Source: P/Stat Review/StatsReview1a.Rmd (Anova1b.csv).

### kpi-gap
Leaf: Compare, best vs worst performers on many KPIs (Dr. J: 300 down to 10). Take the top and bottom groups on ONE outcome (top and bottom 25-27% is a good start), then rank every KPI by standardized gap, since raw gaps are not comparable across units. R: `d <- sapply(kpis, function(x) (mean(x[good])-mean(x[bad]))/sqrt((var(x[good])+var(x[bad]))/2))`, Welch `t.test` p-values, `p.adjust(p, "BH")`, then keep the 10 largest |d| that pass. Checks:
- Both groups are needed; good reps alone show nothing.
- Drop KPIs that are the outcome under another name (calls closed vs revenue).
- With 300 KPIs about 15 pass p < .05 by luck, so use the adjusted p and confirm the 10 on a holdout or the next quarter.
- Extreme groups inflate the gap. Report d as a ranking, not as the effect to expect, and test the top lever before calling it a cause.

### ancova
Leaf: Compare with a continuous covariate. R: `jmv::ancova(data, dep, factors, covs, effectSize="eta", homo=TRUE, postHoc=)`; check slopes with `lm(y ~ g*cov)` (interaction should be ns). Source: P/ANCOVA/Ancova1a.Rmd (Salary1.xlsx), jamovi P/ANCOVA/ANCOVAj1a.omv.

### partial-correlation
Leaf: Compare/Explain, "is X-Y real once Z is held constant?" (ice cream, crime, temperature). R: `ppcor::pcor.test(x, y, z)`. Source: P/ANCOVA/Ancova1a.Rmd, P/ANCOVA/pcor1a.omv.

### nested-anova
Leaf: Compare, factors nested in factors (classes in schools). R: `aov(Y ~ A + A/B + A/B/C)`, `car::Anova(type=2)`, `lsr::etaSquared`, `TukeyHSD(model, "A:B")`. Source: P/Nested/Nested2a.Rmd.

### bayesian-tests
Leaf: Compare, beside any frequentist test (gives the evidence for H0 too). Source: P/Bayes/bayes.docx, `Stats/Bayes1a.png`. See Principles.

## Explain and predict a continuous DV

### regression
Leaf: Predict/Explain, continuous DV. R: `lm`, `summary`, `lm.beta` (standardized betas), `gvlma` (assumption check), `anova(m1, m2)`, `predict`. Checks: linearity, normal residuals, homoscedasticity, VIF. Source: J/Jaggia4eChapter14.Rmd.

### dominance-analysis
Leaf: Explain, "which predictor matters most?" after regression. R: `dominanceanalysis::dominanceAnalysis(lm_model)`, `summary`, `plot`. Source: P/DominanceAnalysis/Dominance analysis1a.Rmd.

### nca
Leaf: Explain, "X is necessary for Y" (no Y without enough X), next to regression's "on average" claim. R: `NCA::nca_analysis(data, x_cols, y_col, ceilings=c("ce_fdh","cr_fdh"), test.rep=10000)`, `nca_output(model, bottlenecks=TRUE, test=TRUE)`. Source: P/NCA/NCA2025.Rmd, P/NCA/nca2024.Rmd, quick-start PDF in P/NCA/.

### canonical-correlation
Leaf: Explain, two SETS of variables (work items vs home items). R: `candisc::cancor(X, Y)`, `coef(type="both", standardize=TRUE)`, Wilks per function, structure coefficients, redundancy. Source: P/Canonical/2025Canonical.Rmd (full write-up), P/Canonical/Canonicalb.Rmd (Omega_SurveyData.csv).

### neural-net-regression
Leaf: Predict, continuous DV, nonlinear. R: `neuralnet(y ~ ., hidden=c(5,3), linear.output=TRUE)`. Scale inputs; judge on holdout. Source: P/unfiled/Neural1a.Rmd.

## Classify and predict a discrete DV

### logistic-regression
Leaf: Predict/Explain, discrete DV. R: `glm(family=binomial)`, odds ratios, confusion matrix. No course Rmd; the default first model to compare the others against.

### discriminant-analysis
Leaf: Classify/Predict group membership from continuous predictors. R: `MASS::lda(g ~ ., data)`, `lda(..., CV=TRUE)` + `table()` for the hit rate, `predict(model, newdata)`, Wilks via `manova`, `ade4::discrimin`, classification functions. Checks: equal covariance matrices, multivariate normality. Source: P/Discriminant/discrim2025a.Rmd, Discriminant1a.Rmd, Discriminant.Rmd (predict sample.csv).

### chaid-decision-tree
Leaf: Classify/Predict, discrete DV, readable rules. R: `rpart(y ~ ., method="class", control=rpart.control(minsplit=20, cp=0.01))`, `printcp`, `rpart.plot`. Source: P/CHAID/CHAID1a.Rmd (Titanic).

### naive-bayes
Leaf: Predict, discrete DV. Fast baseline for many predictors, small n, or text. Assumes predictors are independent within each class. R: `caret::train(method="nb")` (klaR) or `e1071::naiveBayes`. No course Rmd.

### knn
Leaf: Predict, discrete or continuous DV. Classifies by the nearest cases; good for irregular boundaries, weak with many predictors. Always scale first. R: `train(method="knn", preProcess=c("center","scale"), tuneLength=10)`. No course Rmd.

### svm
Leaf: Predict, discrete DV. Strong with many predictors and a nonlinear boundary; gives no readable coefficients. Scale first; tune cost and gamma. R: `e1071::svm(kernel="radial")`, or `train(method="svmRadial")` (needs kernlab). No course Rmd.

### classifier-comparison
Same split, same seed, 10-fold CV for every model. Compare to the **majority-class baseline**, and report kappa, sensitivity and specificity, never accuracy alone. Tested on ConcussionData1 (255 No, 34 Yes): logistic, LDA, tree, nnet, KNN and naive Bayes all scored .887 accuracy with kappa 0, which is exactly the baseline. They found nobody with a concussion. With an imbalanced DV, tune on ROC (`metric="ROC"`, `classProbs=TRUE`, `summaryFunction=twoClassSummary`) and resample (`sampling="up"`) inside `trainControl`.

### neural-net-classifier
Leaf: Predict, discrete DV. R: `caret::createDataPartition(p=.75)`, `train(method="nnet", preProc=c("center","scale"))`, `confusionMatrix`. Source: P/Forecasting/Forecasting1.Rmd (concussion data). Deep learning (torch via reticulate): P/Neural_Deep/pythonr10a.Rmd. A perceptron is the one-layer version of this: a straight-line boundary, so use logistic instead. Gradient descent is how these models are fit, not a method to pick; if a net does not converge, scale the inputs or lower the learning rate.

## Methods from Joe's own projects

### count-regression
Leaf: Compare/Explain, DV is a count with many zeros. R: `MASS::glm.nb(y ~ a*b)`, likelihood-ratio test against the nested model, Holm correction on contrasts. Poisson only if variance is close to the mean. Used: Prisoner's Dilemma Study 3.

### mixed-models
Leaf: Compare/Explain with repeated measures or people inside groups. R: `lme4::lmer(y ~ x + (1|id))`, `glmer` for yes/no DVs; report the ICC. Planned: Apex Lab.

### latent-profile
Leaf: Classify, continuous indicators, hidden groups. R: `tidyLPA::estimate_profiles(1:6)`; choose by BIC, entropy and smallest class size. Runner-up to cluster. Used: DSIT/DBIT.

### maxdiff
Leaf: Describe preferences, rank many items by forced choice. Hierarchical Bayes utilities in Sawtooth Lighthouse Studio. Zero-center each person's utilities before clustering. Used: Growth Summit 2025.

### conjoint
Leaf: Predict choices and willingness to pay across product features. Choice-based design, then multinomial logit or hierarchical Bayes. R: `logitr`, `bayesm`. Planned: a startup's baby monitor.

## Way too many variables

### pca-efa
Leaf: Way too many / Explain (Q4 no). R: `princomp(cor=TRUE)` + `screeplot`, `factanal(data, k, rotation="varimax", scores="Bartlett")`, `psych::principal(nfactors, rotate="varimax")`, print loadings with cutoff .3. Factor scores can feed a regression. Source: P/Exploratory Factor/factor1a.Rmd.

### reliability
Leaf: Way too many, before averaging items into a scale. R: `psych::alpha`, `psych::omega(nfactors=)`. Source: P/Exploratory Factor/factor1a.Rmd.

### cfa
Leaf: confirm a factor structure from theory or an EFA. R: `lavaan::cfa`/`lavaan(model, orthogonal=FALSE, auto.fix.first=TRUE)`, `summary(fit.measures=TRUE)`, `modificationIndices`, `semTools::miPowerFit`, `anova(fit1, fit2)`, `semPlot::semPaths(what="stand")`. Source: P/Confirmatory Factor Analysis/ConfirmatoryFactor1a.Rmd, jamovi P/Exploratory Factor/NGO Confirmatory1a.omv.

### cluster
Leaf: Classify / Way too many. R: `scale`, `dist`, `hclust(method="ward.D2")`, `cutree(k)`, `rect.hclust`, PCA plot of clusters; k-means as runner-up. Source: P/CHAID/CHAID1a.Rmd (second half, mtcars).

### text-analysis
Leaf: Way too many (free text → variables). R: tidytext `unnest_tokens` (words, bigrams), `stop_words`, `bind_tf_idf`, sentiment (`afinn`, `bing`, `nrc`), bigram networks (igraph/ggraph), wordcloud, `tm` + `topicmodels` (LDA). Source: P/Text analysis/Text1a.Rmd, Text1b.Rmd, Text1c.Rmd, TextAnalysis.Rmd.

## SEM

### sem
Leaf: Explain, latent variables with theorized paths (chain after CFA). R: `lavaan::sem(model, data)`, `summary(standardized=TRUE, fit.measures=TRUE, rsquare=TRUE)`, MIs > 3.84, `anova(fit, fit2)`, `semPaths`. Change the model only with a theory reason. Source: P/SEM/SEM.Rmd (PoliticalDemocracy).

### sem-out-of-sample
Leaf: Predict with an SEM; compare models by 10-fold CV prediction error, not just fit. R: `predicty.lavaan()` defined in the Rmd. Source: P/SEM/OutofSample1a.Rmd + paper in P/SEM/.

## Time-dependent

### forecasting-arima
Leaf: Time → Predict/Explain. R: `forecast::auto.arima`, `forecast()`, `accuracy()` on a holdout; check stationarity (ADF) and residual ACF. No course Rmd; data P/Forecasting/dowjones1.xlsx.

### prophet
Leaf: Time → Predict, daily data with seasonality/holidays. R: df with columns `ds`, `y`; `prophet(df)`, `make_future_dataframe(m, periods=)`, `predict`, `prophet_plot_components`, `dyplot.prophet`. Stock data via `tidyquant::tq_get`. Source: P/Forecasting/Prophet/Forecasting2.Rmd (peyton.xlsx), sp500forecast1a.Rmd, P/unfiled/getsymbolsprophet1a.Rmd.

### spectral-analysis
Leaf: Time → Describe, find hidden cycles. R: `TSA::periodogram`, `astsa::mvspec`, `fft` with a mean+2SD power threshold. Source: P/Canonical/Sunspot2025.Rmd, Canonicalb.Rmd (second half).

## Design and simulation

### fractional-factorial-2kp
Leaf: Q0 design, screen many 2-level factors in few runs. R: `FrF2::FrF2(nruns, nfactors, factor.names=list(...))`, `export.design`; analyze with `lm(y ~ (A+B+...)^2)`, `MEPlot`, `DanielPlot(half=TRUE)`, `IAPlot(show.alias=TRUE)`. Watch the alias structure (resolution). Source: P/2kp/2kp.Rmd (Cycling.xlsx), FrF2 paper P/2kp/v56i01.pdf.

### monte-carlo
Leaf: Q0 design or Predict under uncertainty (profit, risk). R: `set.seed`, `rnorm` draws per input, compute outcome, `quantile(c(.05,.95))`, P(loss). Source: P/MonteCarlo/MonteCarlo1a.Rmd.

## Principles
From the professor's guidance files in P/Extras, P/Bayes, P/SEM, P/NCA, P/2kp.

- **Report effect size with every p-value.** Say how big the difference is, in plain words. Cohen's d: .2 small, .5 medium, .8 large. (Outline Guide)
- **SEM/CFA fit:** report chi-square, RMSEA, CFI, SRMR (Kline's minimum set). Good fit: CFI ≥ .95, TLI ≥ .90-.95, RMSEA ≤ .06, SRMR ≤ .08. Chi-square is sensitive to N. Prefer TLI for small samples. R: `lavaan::fitMeasures()`. (SEM_fit.pdf)
- **Explaining and predicting are different goals.** Judge prediction models on holdout or k-fold CV, not in-sample fit. (SEM out-of-sample paper)
- **Bayes factors (BF10):** 1-3 anecdotal, 3-10 moderate, 10-30 strong, 30-100 very strong, >100 extreme. Below 1 favors H0. R: `bayestestR`, `BayesFactor`. Always include the base rate: a rare condition plus a good test still gives mostly false positives (Bayes1a.png: P(cancer | positive) ≈ 0.3%).
- **NCA effect size d:** <.1 small, .1-.3 medium, .3-.5 large, ≥.5 very large. Require permutation p < .05 (`test.rep=10000`) and report both d and p. Use CE-FDH for discrete data, CR-FDH for continuous data.
- **2^k-p designs:** choose by resolution and minimum aberration. Resolution IV keeps main effects clear of two-way interactions. Use `pb()` (Plackett-Burman) to screen many factors. Randomize run order. Read unreplicated designs with a half-normal (Daniel) plot.
- **Regression, trees and clustering are the workhorses** (top 3 in every Rexer survey since 2007). Check Auto-ML output by hand; never take it as is. Check privacy and consent limits on the data. (Rexer 2020)
- **Rater studies:** report consensus or interrater agreement before testing accuracy, and keep target data and rater data separate. (Shoes.pdf)
- **Correlation vs causation:** check temporality (the cause comes first), dose-response, consistency, strength and plausibility (Bradford Hill) before using causal language. (Vocativ PDF; its text could not be extracted, so this is the standard list.)
