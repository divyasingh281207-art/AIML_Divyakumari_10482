# Artificial Intelligence & Machine Learning Practicals — Units 1 to 5

This repository contains solutions for all **30 practical experiments** listed in the uploaded
“AIML Practicals Tutorials UnitWise” spreadsheet. Files are organized unit-wise and each
experiment has its own source file.

## Folder structure

- `Unit_1/` — Experiments 1–6: Knowledge bases, recursion, lists, timetable, student rules, routes (Prolog)
- `Unit_2/` — Experiments 7–12: BFS, DFS, hill climbing, diagnosis, water jug, Tic-Tac-Toe (Prolog)
- `Unit_3/` — Experiments 13–18: Blocks World, course advisory, resolution, semantic network, eligibility, Bayes theorem
- `Unit_4/` — Experiments 19–24: Bayesian network, uncertain reasoning, Naive Bayes, weather, student performance, Iris labeling
- `Unit_5/` — Experiments 25–30: Loan classification, bias/variance, scaling, visualization, symptom rules, evaluation metrics

## Requirements

- Python 3.9 or later
- SWI-Prolog for `.pl` files
- Python packages used by selected experiments:

```bash
pip install numpy matplotlib scikit-learn
```

## How to run

### Prolog experiments
Open a terminal in the relevant unit folder and run:

```bash
swipl -s Exp01_Student_Course_Knowledge_Base.pl
```

At the Prolog prompt, enter one of the example queries written in the file, ending with a period.
Use `halt.` to exit. The `.pl` programs use standard SWI-Prolog syntax.

### Python experiments
Run a Python file from its folder:

```bash
python Exp14_Course_Advisory.py
```

For Experiment 28, generated chart images are saved in the current working directory.

## Important notes

1. The spreadsheet contains a few mismatches between the practical **Task / Title** and its **Experiment Description** (notably Experiments 10–13). To keep the implementation traceable to the sheet, the code follows the detailed **Experiment Description** for those experiments:
   - Exp 10: Fault Diagnosis Expert System
   - Exp 11: Tic-Tac-Toe agent
   - Exp 12: Water Jug state-space search
   - Exp 13: Blocks World
2. Experiments 15 and 16 are primarily theory/logic exercises in the sheet; Exp 15 is supplied as a worked resolution proof and Exp 16 as an executable Prolog semantic-network inference example.
3. The Bayesian values, thresholds, and sample records are illustrative teaching data, not real-world medical, legal, financial, or weather advice.
4. These are practical demonstration programs. You can change the sample facts and inputs to test other cases.

## Experiment index

| Unit | Experiments | Main topics |
|---|---:|---|
| 1 | 1–6 | Prolog fundamentals and rule-based reasoning |
| 2 | 7–12 | Search and problem solving |
| 3 | 13–18 | Knowledge representation, inference and probability |
| 4 | 19–24 | Probabilistic ML foundations |
| 5 | 25–30 | Classification, preprocessing, visualization and evaluation |
