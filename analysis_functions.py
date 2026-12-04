
import pandas as pd
import numpy as np

REQUIRED_COLUMNS = [
    "AISelect", "AISent", "AIAcc",
    "DevType", "Country",
    "YearsCode", "YearsCodePro"
]

ADOPTION_STATUS = {
    "Yes",
    "No, but I plan to soon",
    "No, and I don't plan to"
}

NUMERICAL_COLUMNS = [
    "YearsCode", "YearsCodePro"
]

CATEGORICAL_COLUMNS = [
    "AISelect", "AISent", "AIAcc",
    "DevType", "Country"
]


# Load the survey dataset
def load_data(file_path):
    try:
        return pd.read_csv(file_path)

    except FileNotFoundError:
        raise FileNotFoundError(
            f"Dataset not found: {file_path}"
        )

    except pd.errors.EmptyDataError:
        raise ValueError("The dataset file is empty.")

    except pd.errors.ParserError:
        raise ValueError("The CSV file could not be parsed.")


# Make sure we have the columns needed for the analysis
def validate_data(data, required_columns):

    if not isinstance(data, pd.DataFrame):
        raise TypeError("Expected a Pandas DataFrame.")

    missing = set(required_columns) - set(data.columns)

    if missing:
        raise ValueError(f"Missing columns: {missing}")

    if data.empty:
        raise ValueError("Dataset is empty.")

    return True


def clean_experience(column):

    # Some experience values are written as text
    mapping = {
        "Less than 1 year": 0.5,
        "More than 50 years": 51
    }

    result = pd.to_numeric(
        column.replace(mapping),
        errors="coerce"
    )

    return result.where(result.between(0, 51))


def clean_data(data):

    validate_data(data, REQUIRED_COLUMNS)

    data = data.drop_duplicates().copy()

    # Make sure each respondent is counted once
    if "ResponseId" in data.columns:
        data = data.drop_duplicates(
            subset="ResponseId",
            keep="first"
        )

    # Keep only the columns relevant to our questions
    data = data[REQUIRED_COLUMNS].copy()

    for column in NUMERICAL_COLUMNS:
        data[column] = clean_experience(data[column])

        if not pd.api.types.is_numeric_dtype(data[column]):
            raise TypeError(
                f"{column} must contain numerical values."
            )

    for column in CATEGORICAL_COLUMNS:
        data[column] = data[column].astype("string")
        data[column] = data[column].str.strip()
        data[column] = data[column].replace("", pd.NA)

    unexpected = (
        set(data["AISelect"].dropna().unique())
        - ADOPTION_STATUS
    )

    if unexpected:
        raise ValueError(
            f"Unexpected adoption categories: {unexpected}"
        )

    # Group developers by experience to make comparisons easier
    data["ExperienceGroup"] = pd.cut(
        data["YearsCode"],
        bins=[0, 2, 5, 10, 20, np.inf],
        labels=[
            "Beginner",
            "Intermediate",
            "Experienced",
            "Advanced",
            "Veteran"
        ],
        include_lowest=True
    )

    return data


def summarize_data(data, group_column, target_column):

    validate_data(data, [group_column, target_column])

    # Keep responses that are valid for this specific comparison
    valid = data.dropna(
        subset=[group_column, target_column]
    )

    if valid.empty:
        raise ValueError(
            "No valid observations for grouped analysis."
        )

    counts = pd.crosstab(
        valid[group_column],
        valid[target_column]
    )

    denominators = counts.sum(axis=1)

    # Avoid dividing by zero
    counts = counts.loc[denominators > 0]

    if counts.empty:
        raise ValueError("No groups with valid responses.")

    # Calculate percentages separately for each group
    summary = counts.div(
        counts.sum(axis=1),
        axis=0
    ) * 100

    return summary.round(2)


# Count the valid responses used in each group
def group_sample_sizes(data, group_column, target_column):

    validate_data(data, [group_column, target_column])

    valid = data.dropna(
        subset=[group_column, target_column]
    )

    if valid.empty:
        raise ValueError("No valid observations.")

    counts = valid.groupby(
        group_column,
        observed=True
    )[target_column].count()

    return counts.rename("Valid Responses")


def analyze_experience(data):

    validate_data(data, NUMERICAL_COLUMNS)

    # Use respondents who answered both experience questions
    paired = data[NUMERICAL_COLUMNS].dropna()

    for column in NUMERICAL_COLUMNS:
        if not pd.api.types.is_numeric_dtype(paired[column]):
            raise TypeError(
                f"{column} must be numerical."
            )

    # Each row is a developer, and each column is an experience value
    experience_array = paired.to_numpy(dtype=float)

    if len(experience_array) < 2:
        raise ValueError("Insufficient numerical data.")

    if not np.isfinite(experience_array).all():
        raise ValueError("Invalid numerical values.")

    # Average total and professional experience
    averages = np.mean(
        experience_array,
        axis=0
    )

    # Difference between total and professional experience
    differences = (
        experience_array[:, 0]
        - experience_array[:, 1]
    )

    # Correlation is undefined if all values in a column are the same
    if np.any(np.ptp(experience_array, axis=0) == 0):
        raise ValueError(
            "Correlation cannot be calculated for constant columns."
        )

    correlation = np.corrcoef(
        experience_array,
        rowvar=False
    )

    return {
        "array_shape": experience_array.shape,
        "valid_observations": len(experience_array),
        "average_total": float(averages[0]),
        "average_professional": float(averages[1]),
        "average_difference": float(np.mean(differences)),
        "correlation": correlation
    }


# Parent class shared by both analyses
class AnalysisTask:

    def __init__(self, data):
        self.data = data

    def run(self):
        raise NotImplementedError(
            "Subclasses must implement run()."
        )


# Analyze who uses AI tools
class AdoptionAnalysis(AnalysisTask):

    def overall_adoption(self):

        valid = self.data["AISelect"].dropna()

        if valid.empty:
            raise ValueError("No AI adoption responses.")

        unexpected = (
            set(valid.unique()) - ADOPTION_STATUS
        )

        if unexpected:
            raise ValueError(
                f"Unexpected adoption categories: {unexpected}"
            )

        return (
            valid.value_counts(normalize=True) * 100
        ).round(2)

    def adoption_by_experience(self):

        return summarize_data(
            self.data,
            "ExperienceGroup",
            "AISelect"
        )

    def adoption_by_role(self):

        return summarize_data(
            self.data,
            "DevType",
            "AISelect"
        )

    def run(self):

        return {
            "overall": self.overall_adoption(),
            "experience": self.adoption_by_experience(),
            "role": self.adoption_by_role()
        }


# Analyze how developers feel about AI and how much they trust it
class PerceptionAnalysis(AnalysisTask):

    def overall_sentiment(self):

        valid = self.data["AISent"].dropna()

        if valid.empty:
            raise ValueError(
                "No valid AI sentiment responses."
            )

        return (
            valid.value_counts(normalize=True) * 100
        ).round(2)

    def perceived_accuracy(self):

        valid = self.data["AIAcc"].dropna()

        if valid.empty:
            raise ValueError(
                "No valid AI accuracy responses."
            )

        return (
            valid.value_counts(normalize=True) * 100
        ).round(2)

    def sentiment_by_accuracy(self):

        return summarize_data(
            self.data,
            "AISent",
            "AIAcc"
        )

    def trust_by_sentiment(self):

        valid = self.data[
            ["AISent", "AIAcc"]
        ].dropna()

        if valid.empty:
            raise ValueError(
                "No valid sentiment and accuracy responses."
            )

        # Separate developers with positive and negative opinions
        positive = valid["AISent"].isin([
            "Favorable",
            "Very favorable"
        ])

        negative = valid["AISent"].isin([
            "Unfavorable",
            "Very unfavorable"
        ])

        trusted = valid["AIAcc"].isin([
            "Somewhat trust",
            "Highly trust"
        ])

        # A missing group has no meaningful trust percentage
        if positive.any():
            positive_trust = np.mean(
                trusted[positive].to_numpy()
            ) * 100
        else:
            positive_trust = np.nan

        if negative.any():
            negative_trust = np.mean(
                trusted[negative].to_numpy()
            ) * 100
        else:
            negative_trust = np.nan

        return {
            "Positive sentiment": round(positive_trust, 2),
            "Negative sentiment": round(negative_trust, 2)
        }

    def sentiment_by_experience(self):

        return summarize_data(
            self.data,
            "ExperienceGroup",
            "AISent"
        )

    def sentiment_by_role(self):

        return summarize_data(
            self.data,
            "DevType",
            "AISent"
        )

    def run(self):

        return {
            "sentiment": self.overall_sentiment(),
            "accuracy": self.perceived_accuracy(),
            "relationship": self.sentiment_by_accuracy(),
            "trust_by_sentiment": self.trust_by_sentiment(),
            "sentiment_by_experience": self.sentiment_by_experience(),
            "sentiment_by_role": self.sentiment_by_role()
        }
