# The 50 BABOK techniques (MGMT 4260)

Fuller course notes, if you have them, are listed in `local.md`. Read the technique's section before applying it.

**(n)** = produces numbers; hand the result to the Five Questions. *Italics* = Joe's own memory hook from his notes; say it when recommending the technique.

## Understand the problem: why is this happening, what is true today?
- 10.40 Root Cause Analysis: one problem, find the underlying cause (fishbone, five whys) · *pull the weed by the root*
- 10.34 Process Analysis: find waste and gaps in how work is done (SIPOC, value stream map) (n) · *a pit stop review*
- 10.46 SWOT: internal strengths/weaknesses, external opportunities/threats · *window then mirror*
- 10.4 Benchmarking and Market Analysis: compare to best in class; customers, competitors, trends (n) · *you cannot benchmark your way to first place*
- 10.6 Business Capability Analysis: what the business can do, where the gaps are (heat map) · *WHAT, not HOW*
- 10.18 Document Analysis: learn from existing documents, especially when experts are unavailable · *four questions a detective asks a witness*
- 10.14 Data Mining: patterns in large data (descriptive, diagnostic, predictive) (n) · *a doctor's visit*

## Collect information: who do we ask, and how?
- 10.45 Survey or Questionnaire: many people, quickly (n) · *a restaurant comment card*
- 10.25 Interviews: one-on-one depth
- 10.21 Focus Groups: 6-12 people, attitudes, moderated discussion
- 10.31 Observation: watch what people do, active or passive (n) · *a nature documentary*
- 10.50 Workshops: a facilitated group creates or decides together · *Thanksgiving dinner with an agenda*
- 10.5 Brainstorming: many ideas fast, no criticism · *before, during, and after the storm*
- 10.10 Collaborative Games: shared understanding through play (product box, affinity map, fishbowl) · *opening, middlegame, endgame*
- 10.29 Mind Mapping: capture and organize loose thoughts · *a tree seen from above*
- 10.43 Stakeholder List, Map, or Personas: who matters, by influence and impact; fictional typical user · *planning a wedding*

## Define terms and data: what do the variables mean?
- 10.12 Data Dictionary: standard definition of every data element · *it really is a dictionary*
- 10.23 Glossary: shared definitions of business terms
- 10.11 Concept Modelling: the domain's nouns, verbs and how they relate · *diagramming a sentence*
- 10.15 Data Modelling: entities, attributes, relationships (ERD) · *napkin, blueprint, building*
- 10.13 Data Flow Diagrams: where data comes from, moves, and is stored · *boxes are people, circles do work*

## Model how it works
- 10.35 Process Modelling: draw the workflow (BPMN, flowchart, swimlane) · *a recipe card*
- 10.44 State Modelling: life cycle of ONE entity · *a package tracking page*
- 10.42 Sequence Diagrams: messages between objects in time order · *a group chat read top to bottom*
- 10.47 Use Cases and Scenarios: an actor reaching a goal, with alternate flows · *the whole adventure book*
- 10.24 Interface Analysis: connections between systems and people
- 10.41 Scope Modelling: what is in and out · *a fence around a yard*
- 10.22 Functional Decomposition: break a whole into smaller parts
- 10.32 Organizational Modelling: reporting lines, roles, structure · *a family tree*
- 10.39 Roles and Permissions Matrix: who can do what
- 10.9 Business Rules Analysis: the policies that guide or constrain work · *D is for Dictionary, B is for Bouncer*
- 10.8 Business Model Canvas: the whole business in nine blocks · *kitchen, dish, dining room*

## Decide: which option?
- 10.16 Decision Analysis: one-off choice under uncertainty (decision tree, weighted matrix) (n) · *five doors in a hallway*
- 10.17 Decision Modelling: repeatable decision logic (decision table) · *I call DIBS on this decision*
- 10.20 Financial Analysis: ROI, NPV, IRR, payback (n) · *five questions, each adding what the last ignored*
- 10.7 Business Cases: justify the investment · *Noah's ark*
- 10.19 Estimation: forecast cost and effort (PERT, three-point, Delphi) (n) · *a committee of six voters*
- 10.38 Risk Analysis and Management: what could go wrong, how likely, what we do (n)
- 10.33 Prioritization: grouping, ranking, time boxing, negotiation (n) · *packing a carry-on*
- 10.49 Vendor Assessment: can this supplier deliver · *check the KLiMaTE*

## Specify and build
- 10.1 Acceptance and Evaluation Criteria: pass/fail minimum, or scoring for several solutions · *the bouncer and the judges*
- 10.30 Non-Functional Requirements Analysis: how WELL it must work (speed, security, usability) · *a car spec sheet*
- 10.48 User Stories: as a ___ I want ___ so that ___ · *who, what, why on a sticky note*
- 10.36 Prototyping: mock it up to test the idea early · *sketch first, build later*
- 10.2 Backlog Management: ordered list of remaining work · *the grocery conveyor belt*

## Track and learn
- 10.28 Metrics and KPIs: indicators tied to goals, with baseline and target (n) · *a car dashboard*
- 10.3 Balanced Scorecard: financial, customer, internal process, learning and growth (n) · *a four-legged stool*
- 10.26 Item Tracking: log issues to closure · *a package tracking number*
- 10.37 Reviews: evaluate a work product (inspection, walkthrough)
- 10.27 Lessons Learned: look back at successes and failures · *reviewing my Apex game play*

## Pairings with statistics
| Technique | Statistical partner (methods.md) |
|---|---|
| 10.45 Survey | reliability → EFA → CFA → SEM; text-analysis for open-ends |
| 10.21 Focus Groups, 10.25 Interviews | text-analysis on transcripts; themes become survey items |
| 10.31 Observation | interrater agreement, chi-square, ANOVA |
| 10.4 Benchmarking | one-sample tests against the benchmark |
| 10.34 Process Analysis, 10.28 KPIs | control charts (qcc), forecasting, fractional factorial to improve the process |
| 10.40 Root Cause Analysis | fishbone causes become the factors: fractional factorial to test, regression + dominance analysis if observational |
| 10.16 Decision Analysis, 10.20 Financial Analysis, 10.19 Estimation, 10.38 Risk | Monte Carlo on the uncertain inputs |
| 10.33 Prioritization | dominance analysis or NCA to rank by impact |
| 10.43 Personas | cluster analysis, then discriminant or CHAID |
| 10.14 Data Mining | cluster, CHAID, classifiers |
