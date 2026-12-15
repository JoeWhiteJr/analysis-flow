# Joe's playbook: the story behind each method

Joe remembers stories, not method names. Every method recommended to him comes with its story and concept from here. Grouped by the objectives on the Five Questions chart.

★ = Joe has used it on a real project. ☆ = planned in one. Cards: methods.md. 10.x = babok.md.

## Way too many variables: shrink them first
| Method | Story | Concept |
|---|---|---|
| pca-efa ★ | **The Omega survey:** ten questions about life are really two, home and work. | Many questions, few themes |
| reliability ★ | **The bathroom scale:** step on twice, get the same number. | Do the items agree with each other? |
| cfa ★ | **The sequel to EFA:** you called the themes; now prove it on new people. Done on split halves in DSIT/DBIT. | Confirm, don't explore |
| text-analysis ★ | **Harry Potter:** count the words, and the mood of each book shows up. Joe did this on Growth Summit open-ends. | Turn words into numbers |
| thematic-analysis | **The suggestion box:** read every note, pile the similar ones, name each pile, then have a friend sort them without seeing your piles. (new) | Read, pile, name, check |
| measurement-invariance | **The stretchy ruler:** if the 2026 ruler is a different length than the 2025 one, a taller reading means nothing. (new) | Same question, same meaning, before comparing |

## Clean
| Method | Story | Concept |
|---|---|---|
| missing-data | **The bombers that came back:** the planes with holes in the engine never returned, so nobody saw them. | Ask why it is missing |
| likert-check | **Race places:** 1st, 2nd and 3rd don't tell you how many seconds apart they were. | Ranks are not distances |

## Describe
| Method | Story | Concept |
|---|---|---|
| descriptives ★ | **The tool study:** most of the collected tools lacked the data to analyze. The finding was the missing data. | Look before you test |
| correlation | **Ice cream and crime** rise together, r = .78. | Moving together is not causing |
| chi-square | **Smokers and exercise:** do the two checkboxes travel together? | Counts against counts |
| maxdiff ★ | **Growth Summit:** everything is "important" until you must pick best and worst. | Force the trade-off |
| spectral-analysis | **Sunspots** come back about every 11 years. | Find the hidden heartbeat |

## Classify
| Method | Story | Concept |
|---|---|---|
| cluster ★ | **Growth Summit:** four kinds of residents, and the biggest was the Silent Majority. | Who looks alike? |
| latent-profile ★ | **DSIT/DBIT:** are there hidden types of reasoners? | Clustering with probabilities and fit statistics |
| latent-transition ☆ | **The two counties, a year later:** how many residents crossed the street from Distressed to Thriving? Growth Summit panel. | Hidden types, tracked over time |
| discriminant-analysis | **Target knew she was pregnant** from her shopping cart. Class version: name the iris from its petals, 98% right. | Which group do you belong to? |
| chaid-decision-tree | **The Titanic:** first question, man or woman? Then, which class? 93% of women outside 3rd class lived. | Twenty questions |

## Compare
| Method | Story | Concept |
|---|---|---|
| kpi-gap | **Good reps vs bad reps** (Dr. J): line up the best and the worst on all 300 KPIs and keep the 10 biggest gaps. | Biggest gap = biggest lever |
| two-group-tests ★ | **The tool study:** one machine ran its tools about twice as far past the alarm as the other. Operator incentives, not the machine. | Two groups, one gap |
| anova | **The crowd:** does crowd size matter, and does it matter differently for men and women? | Three or more groups, plus interactions |
| ancova ★ | **The hidden pay gap:** 22.4 between men and women, p = .18. Account for years worked: same gap, p = .0002. | Remove the noise and the signal shows |
| nested-anova | **Students inside classrooms inside schools:** is it the teacher or the school? | Groups inside groups |
| mixed-models ☆ | **Apex Lab:** matches in one night are related, so 10 matches are not 10 independent facts. | Repeated measures on the same person |
| partial-correlation | **Ice cream and crime again:** hold temperature still and r falls from .78 to .02. It was the heat. | Is the link real once Z is fixed? |
| bayesian-tests | **The mammogram:** a positive test, and still only a 0.3% chance of cancer, because it is so rare at that age. | Start from the base rate |
| multiple-comparisons | **Twenty lottery tickets:** buy enough and one wins. That is luck, not skill. (new) | More tests, more lucky hits |

## Predict
| Method | Story | Concept |
|---|---|---|
| logistic-regression | **The S-curve:** from 0% to 100%, steepest in the middle. | Odds of yes |
| naive-bayes | **The spam filter:** each word votes on its own. | Independent clues added up |
| knn | **You are your neighbors:** ask the 3 closest. | Nearest cases decide |
| svm | **The widest street** between two neighborhoods. | Biggest margin |
| neural-net-classifier | **The concussion trap:** 89% accurate, and it never found one concussion. | Powerful, but check against the baseline |
| prophet | **Peyton Manning's Wikipedia page** jumps every football season. | Trend + season + holidays |
| forecasting-arima | **The Dow Jones:** today starts from yesterday. | The past carries forward |
| sem-out-of-sample | **The practice test:** any theory fits the answers it has already seen. | Prove it on new data |
| conjoint ☆ | **The baby monitor:** nobody can tell you what a feature is worth, so watch what they trade for it. | Price the trade-offs |

## Predict with many predictors
| Method | Story | Concept |
|---|---|---|
| lasso | **The 127-clue case:** 208 drugs, 127 clues each. Ordinary regression did worse than guessing the average. Lasso threw out most clues and beat both. | Pack light: drop what doesn't help |
| ridge | **The group project:** nobody gets kicked off, but nobody gets to dominate. | Keep everyone, quiet them all |
| elastic-net | **Roster cuts with a buddy rule:** weak players go, but teammates who play alike stay together. | Lasso plus ridge |
| random-forest | **Guess the jelly beans:** one guess is bad, the average of 500 guesses is close. | Many independent trees vote |
| xgboost | **Reviewing game film:** each game you fix only what you got wrong in the last one. | Each tree fixes the last one's mistakes |

## Explain
| Method | Story | Concept |
|---|---|---|
| regression ★ | **Growth Summit:** what keeps people in Utah Valley? Life satisfaction came out strongest. | Each driver, holding the others still |
| count-regression ★ | **Prisoner's Dilemma:** most people cooperated 0 or 1 times. ANOVA said nothing was there; negative binomial found it. | Counts full of zeros need their own model |
| dominance-analysis | **Splitting the dinner bill:** for gas mileage, weight owes the most, then engine size, then horsepower. | Who deserves the credit? |
| nca | **No flour, no cake:** more flour won't make it great, but none means no cake. | Must-have, not nice-to-have |
| nca bottleneck table | **The recipe's minimums:** to reach this Y, you need at least this much X. | The floor for each ingredient |
| canonical-correlation | **Two families at a wedding:** work life on one side, relationships on the other. How are the families connected? | A set against a set |
| sem | **Does industry build democracy?** Wealth in 1960 → democracy in 1960 → democracy in 1965. | A map of hidden causes |

## Design a study or simulate
| Method | Story | Concept |
|---|---|---|
| fractional-factorial-2kp ☆ | **The bike ride:** 7 changes, only 8 rides instead of 128. Gear and dynamo mattered; the raincoat did not. Joe's version: Apex Lab. | Test many things at once, and earn the word "cause" |
| monte-carlo | **Living next year 10,000 times:** profit averages about $50,000, with a 5% chance of a loss. | A range of futures, not one guess |
| causal-diagram | **The firefighters:** more firefighters at a fire, more damage. Draw the arrows: big fires bring both. (new) | Draw what causes what, then control for the right things |
| analysis-plan | **Calling your shot:** point at the bleachers before you swing, not after the ball lands. (new) | Decide the test before seeing the data |

## Decide (babok.md)
| Method | Story | Concept |
|---|---|---|
| 10.16 Decision Analysis | **Five doors in a hallway.** | Pick one door, under uncertainty |
| 10.20 Financial Analysis | **Five questions, each adding what the last one ignored.** | Is it worth the money? |
| 10.33 Prioritization | **Packing a carry-on.** | It won't all fit |
| 10.17 Decision Modelling | **I call DIBS on this decision.** | The same decision every time |

## Option: the four analytics levels (MKTG 4610, Dr. J)
A lens to offer when it fits (sales, KPIs, coaching people), never a step in the routing. Story: a doctor's visit.
- **Descriptive:** lowest level, variable against variable. No decisions on it.
- **Diagnostic:** good reps vs bad reps, 300 KPIs down to the 10 biggest gaps. This is the big one: use kpi-gap.
- **Predictive:** correlation vs causation. Causal means an experiment: treatment plus time.
- **Prescriptive:** one rep at a time. Prescribe for where that person is weak (DNA map / IEP), like a doctor prescribing vitamins.

## Log
Finished analyses, newest first. Feeds the ★ and replaces textbook stories with Joe's own.
| Date | Question | Method | What it found, as a story |
|---|---|---|---|

## Plans
Written before the data is touched (methods.md#analysis-plan). Anything decided later is reported as exploratory.
| Date | Question | Claim (describe / predict / cause) | Method | Outcome | Controls | What counts as a finding |
|---|---|---|---|---|---|---|
