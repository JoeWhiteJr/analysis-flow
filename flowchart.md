# The flowchart

Base: Charlie Kufs, "Five Questions for Selecting a Statistical Method" (statswithcats.net, 2010). The questions are his. The boxes at the end are Joe's: each answer filters [inventory.txt](inventory.txt) through `route.py`.

```
What are they asking?
├─ People, process, or a decision ──► business branch (--obj only)
└─ Numbers ──► Q0 What claim? describe / predict / cause
   │            (cause, not a randomized experiment ──► causal-diagram first)
   ├─ No data yet ──► --obj design
   └─ Data in hand ──► --obj clean first, then:
      Q1 How many variables?
      ├─ WAY TOO MANY (T) ──► --obj reduce, then come back to Q1 with fewer
      │                       (or keep them all: --vars T --obj predict)
      ├─ JUST ONE (1) ──► Q2
      └─ MORE THAN ONE (M) ──► Q4 Is one of them the outcome?
         ├─ NO (--dv none) ──► Q2
         └─ YES ──► Q3 its scale (--dv) ──► Q5 Are the rows related? (--dep) ──► Q2
      Q2 Objective: describe / classify / compare / predict / explain
```

## Turn the question into answers

| What they say | --obj |
|---|---|
| "What does it look like?" "How many?" "Are these related?" | describe |
| "What types are there?" "Who is alike?" "Which group is this?" | classify |
| "Is A different from B?" "Did it change?" "Is it above target?" | compare |
| "What will happen?" "Who will quit?" "How much next month?" | predict |
| "What drives it?" "Why?" "Does X cause Y?" "Through what?" | explain |
| "I have 60 survey items" "What themes are there?" | reduce |
| "Can I trust this data?" "Some of it is missing" | clean |
| "How should I set up the study?" "How many people?" | design |
| "Which option?" "What if?" "What is the best mix or price?" | decide |
| "What is going wrong here?" "Where do we stand?" | understand |
| "How do I find out what people think or need?" | collect |
| "What do these terms or fields mean?" | define |
| "How does it work today?" "Who does what?" | model |
| "What should we build, and how good must it be?" | specify |
| "Is it working?" "What is left to do?" | track |

A question can match two rows. Run both.

| The outcome (Q3) | --dv | | The rows (Q5) | --dep |
|---|---|---|---|---|
| no outcome variable | none | | different, unrelated people or things | ind |
| a number | cont | | same person measured again, or people inside teams/classes | rep |
| yes/no | bin | | ordered by date or sequence | ts |
| categories | nom | | tied to places | geo |
| ranked levels, one Likert item | ord | | | |
| a count | count | | | |
| a percent | prop | | | |
| time until something happens | time | | | |
| several outcomes at once | multi | | | |

Q0 is Joe's addition, from Hernán, Hsu & Healy (2019): the same data shape needs different methods for describing, predicting and showing cause. `rep` is also Joe's addition: the 2010 chart only asks about time and location. Classify with a percent, time-until, or multi outcome has no method; that question is really compare or predict.
