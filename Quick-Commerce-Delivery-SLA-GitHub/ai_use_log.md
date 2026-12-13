| Tool    | Task                                                         | Prompt summary / use                                                     | What it got wrong / risk                                                         | What I changed / verification                                                                     |
|:--------|:-------------------------------------------------------------|:-------------------------------------------------------------------------|:---------------------------------------------------------------------------------|:--------------------------------------------------------------------------------------------------|
| ChatGPT | Help structure the notebook, draft code and explain analysis | Project plan, coding guidance, analysis interpretation and documentation | AI can make coding or interpretation mistakes; generated claims are not evidence | Executed the code in Colab, checked all A1 checkpoints, compared SQL/pandas and verified formulas |

Validation note
Sources: The supplied capstone brief and its unchanged seeded synthetic-data generator.
AI Usage: AI assistance was used for code drafting, explanation and documentation; it was not treated as evidence.
Manual Checks: Re-ran the generator and cleaning steps; checked all six A1 reconciliation checkpoints; compared SQL and pandas baseline figures; checked formulas and segment denominators.
Changes Made: Corrected unsupported claims, labelled causal explanations as Hypothesis, and used only columns present in the dataset.
Analysis Limits: Synthetic data; no rider, staffing, weather, traffic or process-stage fields. Statistical intervals follow the assignment's stated normal approximation.
