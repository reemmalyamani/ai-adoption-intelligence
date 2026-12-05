# AI Adoption Intelligence

Understanding AI adoption, developer attitudes, and trust across the software development workforce.

## Overview

AI Adoption Intelligence is a data analysis project based on the 2024 Stack Overflow Developer Survey, containing 65,437 responses.

The project examines how AI adoption varies across programming experience levels and professional roles, as well as the relationship between developers' attitudes toward AI and their confidence in its accuracy.

The findings aim to help software engineering managers make informed decisions about AI integration.

## Key Findings

| Metric | Result |
|---|---:|
| Original survey responses | 65,437 |
| Current AI users | 61.84% |
| Planning to adopt AI | 13.80% |
| Positive attitudes toward AI | 71.97% |
| Trust in AI accuracy | 43.04% |
| Experience correlation | 0.9208 |

Percentages are based on valid responses to the relevant survey questions.

- Intermediate developers have the highest adoption rate among the defined experience groups, at 71.94%, compared with 48.81% among veterans.
- Adoption varies across professional roles, suggesting that AI integration strategies should consider different workplace needs.
- Developers with positive attitudes toward AI report substantially higher trust in its accuracy than developers with negative attitudes.

## Visualizations

### Overall AI Adoption

![AI Adoption](visualizations/01_ai_adoption.png)

### Adoption by Programming Experience

![Adoption by Experience](visualizations/02_adoption_by_experience.png)

### Adoption by Developer Role

![Adoption by Role](visualizations/03_adoption_by_role.png)

### Programming Experience Distribution

![Experience Distribution](visualizations/04_experience_distribution.png)

### Programming Experience Correlation

![Correlation Matrix](visualizations/05_correlation_heatmap.png)

### Developer Attitudes Toward AI

![AI Sentiment](visualizations/06_ai_sentiment.png)

### Trust in AI Accuracy

![AI Accuracy](visualizations/07_trust_in_ai_accuracy.png)

### Relationship Between Sentiment and Trust

![Sentiment and Trust](visualizations/08_sentiment_trust_heatmap.png)

## Technologies

- Python
- Pandas
- NumPy
- Matplotlib
- Seaborn
- Jupyter Notebook

## Methodology

1. Explore and validate the original survey dataset.
2. Clean and transform relevant attributes.
3. Create programming experience groups.
4. Analyze AI adoption, sentiment, and trust.
5. Perform vectorized numerical calculations and correlation analysis.
6. Visualize and interpret the results.

Missing responses are excluded only from the analyses that require them. Group percentages are calculated using valid responses within each group.

## Object-Oriented Design

The project uses a shared parent class, `AnalysisTask`, and two subclasses:

- `AdoptionAnalysis`: analyzes AI usage across developer groups.
- `PerceptionAnalysis`: analyzes developer attitudes and trust in AI outputs.

Both subclasses override the `run()` method, demonstrating inheritance, method overriding, and polymorphism.

## Project Structure

| File or directory | Description |
|---|---|
| `main.py` | Runs the complete analysis pipeline |
| `analysis_functions.py` | Reusable functions and analysis classes |
| `analysis.ipynb` | Reproducible notebook with results and interpretations |
| `data/` | Raw survey dataset (download separately) |
| `data/source_and_license.md` | Dataset source, license and retrieval instructions |
| `outputs/` | Cleaned dataset, statistical results and group sample sizes |
| `visualizations/` | Generated figures |
| `requirements.txt` | Project dependencies |
| `report.pdf` | Final project report |
| `contribution_and_ai_log.md` | Team contributions and AI usage log |


**Note on file organization:** `analysis_functions.py` is equivalent to `analysis_tasks.py` in the course template. Figures are saved in `visualizations/` instead of `outputs/figures/`. Statistical results are stored in separate CSV files in `outputs/` instead of a single summary_results.csv file.

## Getting Started

### Clone the repository

```bash
git clone https://github.com/reemmalyamani/ai-adoption-intelligence.git
cd ai-adoption-intelligence
```

### Install dependencies

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

On Windows, activate the environment using `.venv\Scripts\activate`.

### Prepare the dataset

Download the Stack Overflow Developer Survey 2024 dataset from the official survey website.

Create a directory named `data` and place the dataset inside it as `survey_results_public.csv`.

### Run the analysis

```bash
python main.py
```

The program automatically generates the cleaned dataset, statistical summaries, sample sizes, and visualizations.

Alternatively, open `analysis.ipynb` in Jupyter Notebook, select the appropriate Python kernel, restart it, and run all cells.

## Recommendations

- Consider role-specific and experience-specific AI training when introducing AI tools into software development teams.
- Establish verification practices, including code reviews and testing, when using AI-generated outputs.

## Limitations

- The survey relies on self-reported responses.
- Respondents may not represent the entire software development workforce.
- Missing responses lead to different sample sizes across analyses.
- Open-ended experience categories are represented by approximate numerical values.
- Observed relationships do not establish causation or directly measure productivity improvements.
- The data quality checks identified 504 responses in which professional programming experience exceeded total programming experience. These records were retained to preserve the original survey responses. However, this inconsistency should be considered when interpreting experience-related statistics.

## Data Source

[Stack Overflow Developer Survey 2024](https://survey.stackoverflow.co/2024/)

The original dataset is not included in this repository. It is licensed under the Open Database License (ODbL) v1.0. See `data/source_and_license.md` for the dataset source, access date and reuse conditions.

## Contributors

- **Reem Alyamani** — AI Adoption Analysis
- **Abeer Alsadhan** — AI Perception and Trust Analysis

Developed as part of CSC216 — Programming with Python, King Saud University.

## Environment Versions

- Python: 3.9.6
- Pandas: 2.3.3
- NumPy: 2.0.2
- Matplotlib: 3.9.4
- Seaborn: 0.13.2
