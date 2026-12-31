# i-stats-lite requirements

## Goal
Answer summary and two-group comparison questions about the UCI Heart Disease dataaset with correct numbers and the name of the test used.

## Data
Table 'patients' in Azure Postgres: 303 rows, 15 columns. Read-only access.

Columns:
- age: years
- sex: 1 = male, 0 = female
- cp: chest pain type (4 categories)
- trestbps: resting blood pressure (mm Hg)
- chol: serum cholestrol (mg/dl)
- fbs: fasting blood sugar > 120 mg/dl (1 = yes)
- restecg: resting ECG result (coded)
- thalach: maximum heart rate achieved
- exang: exercise-induced angina (1 = yes)
- oldpeak: ST depression during exercise
- slope: slope of the peak exercise ST segment (coded)
- ca: number of major vessels (0-3), some missing
- thal: thallium test result (coded), some missing
- num: original diagnosis (0-4)
- disease: 1 if num > 0, else 0

## In scope
- Summaries of a column (mean, median, standard deviation, count, missing)
- Two groups: Mann-Whitney U (numeric), chi-square (categorical)
- Filters, such as "patients over 60"

## Must refuse
- Medical advice or diagnosis for a person
- Questions the data cannot answer
- Any request to change data

## Functional requirements
- FR1: Every number comes from a tool result
- FR2: Name the test used and n per group
- FR3: Choose the right test for the column type
- FR4: If p >= 0.05, say "not statistically significant", never "no difference"
- FR5: Refuse out-of-scope questions in one sentence
- FR6: State how many rows were excluded for missing values
- FR7: For more than two groups, say it is not supported yet

## Targets
- At least 85% of held-out questions correct, over 3 runs
- Zero invented numbers
- p95 latency under 15 seconds, cost under $0.05 per question
- At most 8 agent steps, errors under 5%