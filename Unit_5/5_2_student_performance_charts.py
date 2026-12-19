# Name: Kuljeet Choure
# Roll Number: RU-25-10712
# Unit: Unit 5
# Question Number: 5.2 - Multi-Chart Student Performance Report

"""Computes subject averages, total scores, overall percentages, and grade
categories across 25 students in 5 subjects using Pandas, and saves three
high-DPI styled Matplotlib charts (.png)."""

from pathlib import Path
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import pandas as pd

BASE_DIR = Path(__file__).resolve().parent
BAR_CHART_PATH = BASE_DIR / "subject_averages_bar.png"
PIE_CHART_PATH = BASE_DIR / "grade_distribution_pie.png"
HIST_CHART_PATH = BASE_DIR / "percentage_histogram.png"

SUBJECTS = ["Mathematics", "Physics", "Python", "Data_Structures", "English"]


def assign_grade(pct: float) -> str:
    """Map overall percentage to letter grade A/B/C/D/F."""
    if pct >= 90.0:
        return "A"
    if pct >= 75.0:
        return "B"
    if pct >= 60.0:
        return "C"
    if pct >= 45.0:
        return "D"
    return "F"


def build_student_dataframe() -> pd.DataFrame:
    """Create a realistic 25-student dataset across 5 subjects."""
    records = [
        ("Kuljeet Choure", 94, 89, 97, 93, 88),
        ("Ananya Sharma", 91, 90, 92, 89, 93),
        ("Rohan Verma", 78, 74, 82, 79, 75),
        ("Priya Nair", 85, 81, 88, 84, 86),
        ("Aman Gupta", 62, 58, 66, 61, 65),
        ("Sneha Patel", 79, 76, 84, 80, 78),
        ("Vikram Joshi", 52, 48, 56, 51, 55),
        ("Neha Kulkarni", 95, 92, 96, 94, 90),
        ("Arjun Mehta", 68, 65, 72, 69, 71),
        ("Kavya Rao", 83, 80, 86, 82, 85),
        ("Siddharth Das", 41, 38, 44, 40, 46),
        ("Pooja Iyer", 88, 84, 91, 87, 89),
        ("Harsh Tiwari", 73, 70, 76, 74, 72),
        ("Meera Menon", 92, 88, 95, 91, 90),
        ("Karan Malhotra", 58, 54, 60, 57, 62),
        ("Divya Bansal", 77, 75, 81, 78, 79),
        ("Nikhil Kapoor", 64, 61, 69, 66, 63),
        ("Ritu Saxena", 81, 78, 85, 83, 80),
        ("Aditya Sen", 47, 45, 51, 49, 52),
        ("Tanvi Deshmukh", 89, 86, 93, 90, 87),
        ("Yash Chauhan", 39, 36, 42, 38, 44),
        ("Shreya Bose", 76, 72, 79, 77, 74),
        ("Manish Yadav", 66, 63, 70, 65, 68),
        ("Isha Chauhan", 90, 87, 94, 91, 88),
        ("Deepak Mishra", 55, 52, 59, 56, 58),
    ]
    df = pd.DataFrame(records, columns=["Student_Name", *SUBJECTS])
    df["Total_Score"] = df[SUBJECTS].sum(axis=1)
    df["Percentage"] = (df["Total_Score"] / (len(SUBJECTS) * 100.0) * 100.0).round(2)
    df["Grade"] = df["Percentage"].apply(assign_grade)
    return df


def save_subject_bar_chart(df: pd.DataFrame, output_path: Path) -> None:
    """(a) Save grouped/colored Bar Chart comparing average vs max marks per subject."""
    subject_means = df[SUBJECTS].mean().round(2)
    subject_max = df[SUBJECTS].max()
    x = range(len(SUBJECTS))
    width = 0.36

    fig, ax = plt.subplots(figsize=(10, 6))
    bars_avg = ax.bar(
        [i - width / 2 for i in x],
        subject_means.values,
        width=width,
        color="#2563eb",
        edgecolor="#1e3a8a",
        label="Class Average Marks",
    )
    bars_max = ax.bar(
        [i + width / 2 for i in x],
        subject_max.values,
        width=width,
        color="#10b981",
        edgecolor="#065f46",
        label="Highest Marks",
    )

    for bar in list(bars_avg) + list(bars_max):
        height = bar.get_height()
        ax.annotate(
            f"{height:.1f}",
            xy=(bar.get_x() + bar.get_width() / 2, height),
            xytext=(0, 5),
            textcoords="offset points",
            ha="center",
            va="bottom",
            fontsize=9,
            fontweight="bold",
            zorder=5,
            bbox={"facecolor": "white", "edgecolor": "none", "alpha": 0.85, "pad": 1.2},
        )

    ax.axhline(
        subject_means.mean(),
        color="#ef4444",
        linestyle="--",
        linewidth=1.5,
        zorder=2,
        label=f"Overall Subject Mean ({subject_means.mean():.1f})",
    )
    ax.set_xticks(list(x))
    ax.set_xticklabels([s.replace("_", " ") for s in SUBJECTS], fontsize=10)
    ax.set_ylim(0, 118)
    ax.set_ylabel("Marks (out of 100)", fontsize=11)
    ax.set_title("Subject-Wise Performance: Average vs. Highest Marks (N = 25)", fontsize=13, fontweight="bold", pad=14)
    ax.grid(axis="y", linestyle=":", alpha=0.6)
    ax.legend(loc="upper center", ncol=3, frameon=True)
    plt.tight_layout()
    fig.savefig(output_path, dpi=300, bbox_inches="tight")
    plt.close(fig)


def save_grade_pie_chart(df: pd.DataFrame, output_path: Path) -> None:
    """(b) Save Pie Chart displaying percentage grade distribution with exploded top slice."""
    grade_order = ["A", "B", "C", "D", "F"]
    grade_counts = df["Grade"].value_counts().reindex(grade_order, fill_value=0)
    grade_counts = grade_counts[grade_counts > 0]

    max_grade = grade_counts.idxmax()
    explode = [0.09 if grade == max_grade else 0.0 for grade in grade_counts.index]
    colors = ["#16a34a", "#2563eb", "#f59e0b", "#f97316", "#dc2626"][: len(grade_counts)]

    fig, ax = plt.subplots(figsize=(8.8, 6))
    wedges, texts, autotexts = ax.pie(
        grade_counts.values,
        labels=[f"Grade {g}" for g in grade_counts.index],
        autopct="%1.1f%%",
        startangle=140,
        explode=explode,
        colors=colors,
        pctdistance=0.65,
        labeldistance=1.12,
        wedgeprops={"edgecolor": "white", "linewidth": 2.0},
    )
    for auto in autotexts:
        auto.set_color("white")
        auto.set_fontweight("bold")

    ax.set_title(
        f"Student Grade Distribution (Top Grade: {max_grade}, N = {len(df)})",
        fontsize=13,
        fontweight="bold",
        pad=14,
    )
    ax.legend(
        wedges,
        [f"Grade {g}: {cnt} students" for g, cnt in grade_counts.items()],
        title="Grade Breakdown",
        loc="center left",
        bbox_to_anchor=(1.12, 0.5),
    )
    plt.tight_layout()
    fig.savefig(output_path, dpi=300, bbox_inches="tight")
    plt.close(fig)


def save_percentage_histogram(df: pd.DataFrame, output_path: Path) -> None:
    """(c) Save Histogram showing the distribution of overall percentages."""
    percentages = df["Percentage"]
    mean_pct = percentages.mean()
    median_pct = percentages.median()

    fig, ax = plt.subplots(figsize=(9, 5.5))
    ax.hist(
        percentages,
        bins=[30, 45, 60, 75, 90, 100],
        color="#6366f1",
        edgecolor="#1e1b4b",
        alpha=0.85,
        rwidth=0.9,
        label="Student Count",
    )
    ax.axvline(mean_pct, color="#dc2626", linestyle="--", linewidth=2, label=f"Mean ({mean_pct:.1f}%)")
    ax.axvline(median_pct, color="#059669", linestyle="-.", linewidth=2, label=f"Median ({median_pct:.1f}%)")

    ax.set_xlabel("Overall Percentage (%)", fontsize=11)
    ax.set_ylabel("Number of Students", fontsize=11)
    ax.set_title("Distribution of Student Overall Percentages (N = 25)", fontsize=13, fontweight="bold", pad=14)
    ax.set_xticks([30, 45, 60, 75, 90, 100])
    ax.grid(axis="y", linestyle=":", alpha=0.6)
    ax.legend(loc="upper left", frameon=True)
    plt.tight_layout()
    fig.savefig(output_path, dpi=300, bbox_inches="tight")
    plt.close(fig)


def main() -> None:
    """Compute student performance analytics and export all three PNG charts."""
    df = build_student_dataframe()

    print("=" * 68)
    print("       UNIT 5.2: MULTI-CHART STUDENT PERFORMANCE REPORT")
    print("=" * 68)
    print(f"Total Students : {len(df)}")
    print("\nSubject-Wise Average Marks:")
    print(df[SUBJECTS].mean().round(2).to_string())
    print("\nGrade Distribution:")
    print(df["Grade"].value_counts().sort_index().to_string())
    print("\nTop 5 Students:")
    print(
        df.sort_values(by="Percentage", ascending=False)
        .head(5)[["Student_Name", "Total_Score", "Percentage", "Grade"]]
        .to_string(index=False)
    )

    save_subject_bar_chart(df, BAR_CHART_PATH)
    save_grade_pie_chart(df, PIE_CHART_PATH)
    save_percentage_histogram(df, HIST_CHART_PATH)

    print("\nSaved High-DPI Charts:")
    for chart in (BAR_CHART_PATH, PIE_CHART_PATH, HIST_CHART_PATH):
        print(f"  - {chart.name}")


if __name__ == "__main__":
    main()
