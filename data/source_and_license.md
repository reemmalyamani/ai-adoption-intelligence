# Data Source and License

## Source
- **Dataset:** Stack Overflow Developer Survey 2024
- **Publisher:** Stack Overflow
- **URL:** https://survey.stackoverflow.co/2024/
- **Access date:** 13 November 2026
- **Size:** 65,437 responses, 114 attributes
- **One row represents:** one survey respondent

## License
- **License:** Open Database License (ODbL) v1.0
- **License URL:** https://opendatacommons.org/licenses/odbl/1-0/
- **Attribution:** Data © Stack Overflow, used under ODbL v1.0.

## Retrieval instructions
1. Download the 2024 survey data from https://survey.stackoverflow.co/
   (direct CSV: https://github.com/StackExchange/Survey/raw/refs/heads/main/packages/archive/2024/results.csv)
2. Save it as `data/survey_results_public.csv`.
3. Verify the file has 65,437 rows and 114 columns before running the analysis.

## Privacy
The survey data is anonymised by the publisher. No direct personal
identifiers are used in the analysis; only the 7 selected attributes
are kept in the cleaned dataset.
