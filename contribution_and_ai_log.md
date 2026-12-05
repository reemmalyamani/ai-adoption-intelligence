# Contribution and AI Usage Log

## Team Contributions

### Reem Alyamani (446202251) — AI Adoption Analysis
**Implemented:**
- `AdoptionAnalysis` class: `overall_adoption()`, `adoption_by_experience()`, `adoption_by_role()`, and its overridden `run()`.
- Figures 1–3: overall AI adoption, adoption by programming experience, adoption by developer role.
- Figures 4–5: programming experience distribution and experience correlation heatmap.

**Reviewed:**
- All project work, including Abeer's `PerceptionAnalysis` class, the sentiment and trust results, and figures 6–8.

### Abeer Alsadhan (446202526) — AI Perception and Trust Analysis
**Implemented:**
- `PerceptionAnalysis` class: `overall_sentiment()`, `perceived_accuracy()`, `sentiment_by_accuracy()`, `trust_by_sentiment()`, `sentiment_by_experience()`, `sentiment_by_role()`, and its overridden `run()`.
- Figures 6–8: AI sentiment, trust in AI accuracy, sentiment–trust heatmap.

**Reviewed:**
- All project work, including Reem's `AdoptionAnalysis` class, the adoption results, and figures 1–5.

### Shared work (implemented together)
- Data loading, validation and cleaning: `load_data()`, `validate_data()`, `clean_experience()`, `clean_data()`, including the derived `ExperienceGroup` attribute.
- Grouped summaries: `summarize_data()`, `group_sample_sizes()`.
- NumPy analysis: `analyze_experience()` (2D array, vectorized means and differences, correlation matrix).
- Base class `AnalysisTask` and the polymorphic loop in `main.py`.
- Improved empty-subgroup handling: groups without valid responses are excluded from grouped summaries, while empty sentiment subgroups return NaN instead of 0%.
- Research questions, overall analysis approach, and interpretation of results.
- Integration and testing of `main.py` and `analysis.ipynb`.
- Final report and presentation.

## AI Tool Usage

| Tool | Purpose | Summary of output | What the team changed | How correctness was checked |
|---|---|---|---|---|
| Claude | Reviewing the report: proofreading, language correction, and checking the report against the project requirements | Grammar and wording corrections, and a list of requirement items missing or unclear in the report | Reviewed each suggestion and applied the corrections that matched our analysis; the findings and interpretations remained our own | Every number in the report was compared against the program's output CSV files in `outputs/` |
| Claude | Final review of code, notebook and report against the project requirements | Identified missing files (empty log and license file, report not in package, cleaned data not saved to `outputs/`) | Wrote `data/source_and_license.md`; changed `main.py` to save cleaned data to `outputs/cleaned_data.csv`| Reran `main.py` and confirmed the numerical results were unchanged (array shape (51555, 2), correlation 0.9208) |
| ChatGPT | Technical guidance and implementation support | Suggested approaches, provided code drafts and explanations, and assisted with debugging | Adapted the suggestions and applied relevant corrections | Tested the program using the original dataset and verified the results against the generated outputs |
