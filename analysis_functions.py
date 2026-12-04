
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


# 1. Data loading
def load_data(file_path):
    try:
        return pd.read_csv(file_path)
    except FileNotFoundError:
        raise FileNotFoundError(
            f"Dataset not found: {file_path}"
        )


# 2. Data validation
def validate_data(data, required_columns):
    if not isinstance(data, pd.DataFrame):
        raise TypeError("Expected a Pandas DataFrame.")

    missing = set(required_columns) - set(data.columns)

    if missing:
        raise ValueError(f"Missing columns: {missing}")

    if data.empty:
        raise ValueError("Dataset is empty.")

    return True


# 3. Experience conversion
def clean_experience(column):
    mapping = {
        "Less than 1 year": 0.5,
        "More than 50 years": 51
    }

    result = pd.to_numeric(
        column.replace(mapping), errors="coerce"
    )

    return result.where(result.between(0, 51))


# 4. Complete data cleaning
def clean_data(data):
    validate_data(data, REQUIRED_COLUMNS)

    data = data.drop_duplicates().copy()

    if "ResponseId" in data.columns:
        data = data.drop_duplicates(
            subset="ResponseId", keep="first"
        )

    data = data[REQUIRED_COLUMNS].copy()

    for column in ["YearsCode", "YearsCodePro"]:
        data[column] = clean_experience(data[column])

    categorical_columns = [
        "AISelect", "AISent", "AIAcc",
        "DevType", "Country"
    ]

    for column in categorical_columns:
        data[column] = data[column].astype("string")
        data[column] = data[column].str.strip()
        data[column] = data[column].replace("", pd.NA)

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


# 5. Grouped percentage summary
def summarize_data(data, group_column, target_column):
    validate_data(data, [group_column, target_column])

    valid = data.dropna(
        subset=[group_column, target_column]
    )

    if valid.empty:
        raise ValueError("No valid observations.")

    summary = pd.crosstab(
        valid[group_column],
        valid[target_column],
        normalize="index"
    ) * 100

    return summary.round(2)


# 6. NumPy numerical analysis
def analyze_experience(data):
    paired = data[
        ["YearsCode", "YearsCodePro"]
    ].dropna()

    experience_array = paired.to_numpy(dtype=float)

    if len(experience_array) < 2:
        raise ValueError("Insufficient numerical data.")

    averages = np.mean(experience_array, axis=0)

    differences = (
        experience_array[:, 0]
        - experience_array[:, 1]
    )

    correlation = np.corrcoef(
        experience_array, rowvar=False
    )

    return {
        "array_shape": experience_array.shape,
        "average_total": float(averages[0]),
        "average_professional": float(averages[1]),
        "average_difference": float(np.mean(differences)),
        "correlation": correlation
    }


# 7. Base class
class AnalysisTask:

    def __init__(self, data):
        self.data = data

    def run(self):
        raise NotImplementedError(
            "Subclasses must implement run()."
        )


# 8. Adoption analysis subclass
class AdoptionAnalysis(AnalysisTask):

    def overall_adoption(self):
        valid = self.data["AISelect"].dropna()

        if valid.empty:
            raise ValueError("No AI adoption responses.")

        unexpected = set(valid.unique()) - ADOPTION_STATUS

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


# 9. Perception analysis subclass
class PerceptionAnalysis(AnalysisTask):

    def overall_sentiment(self):
        valid = self.data["AISent"].dropna()

        if valid.empty:
            raise ValueError("No valid AI sentiment responses.")

        return (
            valid.value_counts(normalize=True) * 100
        ).round(2)

    def perceived_accuracy(self):
        valid = self.data["AIAcc"].dropna()

        if valid.empty:
            raise ValueError("No valid AI accuracy responses.")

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

        positive_trust = np.mean(
            trusted[positive].to_numpy()
        ) * 100

        negative_trust = np.mean(
            trusted[negative].to_numpy()
        ) * 100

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
