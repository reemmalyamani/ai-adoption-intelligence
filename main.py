
from pathlib import Path

import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

from analysis_functions import (
    load_data,
    clean_data,
    analyze_experience,
    AdoptionAnalysis,
    PerceptionAnalysis
)


BASE = Path(__file__).resolve().parent
DATA = BASE / "data"
OUTPUTS = BASE / "outputs"
FIGURES = BASE / "visualizations"

OUTPUTS.mkdir(exist_ok=True)
FIGURES.mkdir(exist_ok=True)

sns.set_theme(style="whitegrid", palette="deep")


def save_chart(filename):
    plt.tight_layout()
    plt.savefig(
        FIGURES / filename,
        dpi=300,
        bbox_inches="tight"
    )
    plt.close()


def main():

    # ==========================================
    # 1. DATA LOADING AND EXPLORATION
    # ==========================================

    df = load_data(DATA / "survey_results_public.csv")

    print("\nOriginal Dataset Information:")
    print("Dataset shape:", df.shape)

    print("\nColumn data types:")
    print(df.dtypes)

    print("\nDuplicate records:")
    print(df.duplicated().sum())

    print("\nMissing values before cleaning:")
    print(df.isna().sum())


    # ==========================================
    # 2. DATA CLEANING
    # ==========================================

    data = clean_data(df)

    print("\nData Cleaning Results:")
    print("Original records:", len(df))
    print("Cleaned records:", len(data))
    print("Removed records:", len(df) - len(data))

    print("\nMissing values after cleaning:")
    print(data.isna().sum())

    data.to_csv(DATA / "cleaned_data.csv", index=False)


    # ==========================================
    # 3. OBJECT-ORIENTED ANALYSIS
    # ==========================================

    analysis_tasks = [
        AdoptionAnalysis(data),
        PerceptionAnalysis(data)
    ]

    analysis_results = {}

    # Polymorphism: each object executes its own run()
    for task in analysis_tasks:
        analysis_results[type(task).__name__] = task.run()

    adoption_results = analysis_results["AdoptionAnalysis"]
    perception_results = analysis_results["PerceptionAnalysis"]


    # ==========================================
    # 4. AI ADOPTION ANALYSIS
    # ==========================================

    overall = adoption_results["overall"]
    experience = adoption_results["experience"]
    roles = adoption_results["role"]

    print("\nOverall AI Adoption (%):")
    print(overall)

    print("\nAdoption by Experience (%):")
    print(experience)

    print("\nAdoption by Developer Role (%):")
    print(roles)

    # Export adoption results
    overall.to_csv(
        OUTPUTS / "overall_adoption.csv"
    )

    experience.to_csv(
        OUTPUTS / "adoption_by_experience.csv"
    )

    roles.to_csv(
        OUTPUTS / "adoption_by_role.csv"
    )


    # ==========================================
    # 5. AI PERCEPTION AND TRUST ANALYSIS
    # ==========================================

    print("\nOverall AI Sentiment:")
    print(perception_results["sentiment"])

    print("\nTrust in AI Output Accuracy:")
    print(perception_results["accuracy"])

    print("\nSentiment by Accuracy:")
    print(perception_results["relationship"])

    print("\nTrust by Sentiment:")
    print(perception_results["trust_by_sentiment"])

    # Additional sentiment comparisons
    print("\nAI Sentiment by Experience (%):")
    print(perception_results["sentiment_by_experience"])

    print("\nAI Sentiment by Developer Role (%):")
    print(perception_results["sentiment_by_role"])

    # Export perception results
    perception_results["sentiment"].to_csv(
        OUTPUTS / "overall_sentiment.csv",
        header=["Percentage"]
    )

    perception_results["accuracy"].to_csv(
        OUTPUTS / "trust_in_ai_accuracy.csv",
        header=["Percentage"]
    )

    perception_results["relationship"].to_csv(
        OUTPUTS / "sentiment_by_accuracy.csv"
    )

    pd.Series(
        perception_results["trust_by_sentiment"],
        name="Trust Percentage"
    ).to_csv(
        OUTPUTS / "trust_by_sentiment.csv"
    )

    # Export additional sentiment comparisons
    perception_results["sentiment_by_experience"].to_csv(
        OUTPUTS / "sentiment_by_experience.csv"
    )

    perception_results["sentiment_by_role"].to_csv(
        OUTPUTS / "sentiment_by_role.csv"
    )


    # ==========================================
    # 6. NUMPY NUMERICAL ANALYSIS
    # ==========================================

    stats = analyze_experience(data)

    print("\nNumPy Numerical Analysis:")

    for key, value in stats.items():
        print(key, ":", value)

    correlation = pd.DataFrame(
        stats["correlation"],
        index=[
            "Total Experience",
            "Professional Experience"
        ],
        columns=[
            "Total Experience",
            "Professional Experience"
        ]
    )

    correlation.to_csv(
        OUTPUTS / "correlation_matrix.csv"
    )


    # ==========================================
    # 7. DATA VISUALIZATIONS
    # ==========================================

    # Chart 1: Overall AI adoption

    plt.figure(figsize=(10, 6))

    ax = sns.barplot(
        x=overall.values,
        y=overall.index,
        color="#4679A8"
    )

    ax.bar_label(
        ax.containers[0],
        fmt="%.1f%%",
        padding=4
    )

    plt.title("AI Tool Adoption Among Software Developers")
    plt.xlabel("Percentage of valid responses (%)")
    plt.ylabel("")
    plt.xlim(0, 105)

    save_chart("01_ai_adoption.png")


    # Chart 2: Adoption by experience

    experience.plot(
        kind="bar",
        stacked=True,
        figsize=(11, 6),
        colormap="Set2"
    )

    plt.title("AI Adoption by Programming Experience")
    plt.xlabel("Experience Group")
    plt.ylabel("Percentage (%)")
    plt.xticks(rotation=0)

    plt.legend(
        bbox_to_anchor=(1.02, 1),
        loc="upper left"
    )

    save_chart("02_adoption_by_experience.png")


    # Chart 3: Adoption by developer role

    role_counts = data.dropna(
        subset=["DevType", "AISelect"]
    )["DevType"].value_counts()

    eligible_roles = role_counts[
        role_counts >= 100
    ].index

    top_roles = (
        roles.loc[
            roles.index.intersection(eligible_roles),
            "Yes"
        ]
        .nlargest(10)
        .sort_values()
    )

    if not top_roles.empty:

        plt.figure(figsize=(11, 7))

        ax = sns.barplot(
            x=top_roles.values,
            y=top_roles.index,
            color="#4679A8"
        )

        ax.bar_label(
            ax.containers[0],
            fmt="%.1f%%",
            padding=4
        )

        plt.title("Top Developer Roles by AI Adoption")
        plt.xlabel("Current AI users (%)")
        plt.ylabel("Developer Role")
        plt.xlim(0, 105)

        save_chart("03_adoption_by_role.png")


    # Chart 4: Experience distribution

    plt.figure(figsize=(10, 6))

    sns.histplot(
        data=data,
        x="YearsCode",
        bins=25,
        color="#4679A8"
    )

    plt.title("Distribution of Programming Experience")
    plt.xlabel("Years of Programming Experience")
    plt.ylabel("Number of Developers")

    save_chart("04_experience_distribution.png")


    # Chart 5: Correlation heatmap

    plt.figure(figsize=(7, 5))

    sns.heatmap(
        correlation,
        annot=True,
        fmt=".2f",
        cmap="Blues",
        vmin=-1,
        vmax=1,
        square=True
    )

    plt.title("Programming Experience Correlation")

    save_chart("05_correlation_heatmap.png")


    # Chart 6: Overall AI sentiment

    plt.figure(figsize=(10, 6))

    ax = sns.barplot(
        x=perception_results["sentiment"].values,
        y=perception_results["sentiment"].index,
        color="#4679A8"
    )

    ax.bar_label(
        ax.containers[0],
        fmt="%.1f%%",
        padding=4
    )

    plt.title("Developers' Sentiment Toward AI Tools")
    plt.xlabel("Percentage of responses (%)")
    plt.ylabel("")
    plt.xlim(0, 105)

    save_chart("06_ai_sentiment.png")


    # Chart 7: Perceived AI accuracy

    plt.figure(figsize=(10, 6))

    ax = sns.barplot(
        x=perception_results["accuracy"].values,
        y=perception_results["accuracy"].index,
        color="#4679A8"
    )

    ax.bar_label(
        ax.containers[0],
        fmt="%.1f%%",
        padding=4
    )

    plt.title("Developers' Trust in AI Output Accuracy")
    plt.xlabel("Percentage of responses (%)")
    plt.ylabel("")
    plt.xlim(0, 105)

    save_chart("07_trust_in_ai_accuracy.png")


    # Chart 8: Sentiment by perceived accuracy

    plt.figure(figsize=(11, 7))

    sns.heatmap(
        perception_results["relationship"],
        annot=True,
        fmt=".1f",
        cmap="Blues",
        linewidths=0.5
    )

    plt.title("AI Sentiment by Trust in Output Accuracy")
    plt.xlabel("Perceived AI Accuracy")
    plt.ylabel("AI Sentiment")

    save_chart("08_sentiment_trust_heatmap.png")


#messgage after completion

    print("\nAnalysis completed successfully.")
    print("Results saved in outputs/")
    print("Charts saved in visualizations/")


if __name__ == "__main__":
    main()

