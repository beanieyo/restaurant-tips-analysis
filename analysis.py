"""Restaurant tips analysis.

Data: tips.csv (244 restaurant bills, from the seaborn sample data).
Questions:
1. Which day has the highest average tip percentage?
2. Does a bigger bill mean a bigger tip?
3. Do smokers tip differently from non-smokers?
4. Do larger groups tip more?

Run: python analysis.py
Outputs: findings.md, chart_tip_pct_by_day.png, chart_bill_vs_tip.png
"""

from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
import pandas as pd

BASE = Path(__file__).parent


def main() -> None:
    df = pd.read_csv(BASE / "tips.csv")
    df["tip_pct"] = df["tip"] / df["total_bill"] * 100

    rows, cols = df.shape
    missing = int(df.isna().sum().sum())
    duplicates = int(df.duplicated().sum())

    by_day = df.groupby("day")["tip_pct"].mean().sort_values(ascending=True)
    bill_corr = df["total_bill"].corr(df["tip"])
    tip_pct_corr = df["total_bill"].corr(df["tip_pct"])
    by_smoker = df.groupby("smoker")["tip_pct"].mean()
    by_size = df.groupby("size")["tip_pct"].mean()
    by_time = df.groupby("time")["tip_pct"].mean()

    # Chart 1: average tip percentage by day
    fig, ax = plt.subplots(figsize=(7, 4.2))
    bars = ax.bar(by_day.index, by_day.values, color="#0a66c2")
    ax.bar_label(bars, fmt="%.1f%%", padding=3)
    ax.set_title("Average tip percentage by day")
    ax.set_xlabel("Day")
    ax.set_ylabel("Average tip (%)")
    ax.set_ylim(0, by_day.max() * 1.2)
    ax.spines[["top", "right"]].set_visible(False)
    fig.tight_layout()
    fig.savefig(BASE / "chart_tip_pct_by_day.png", dpi=150)
    plt.close(fig)

    # Chart 2: bill vs tip
    fig, ax = plt.subplots(figsize=(7, 4.2))
    ax.scatter(df["total_bill"], df["tip"], s=18, alpha=0.65, color="#0a66c2")
    ax.set_title("Total bill vs tip")
    ax.set_xlabel("Total bill ($)")
    ax.set_ylabel("Tip ($)")
    ax.spines[["top", "right"]].set_visible(False)
    fig.tight_layout()
    fig.savefig(BASE / "chart_bill_vs_tip.png", dpi=150)
    plt.close(fig)

    lines = [
        "# Findings",
        "",
        f"Data: {rows} bills, {cols} original columns. Missing values: {missing}. Duplicate rows: {duplicates}.",
        "",
        "## 1. Best day for tips",
        f"Average tip percentage by day: {', '.join(f'{d} {v:.1f}%' for d, v in by_day.items())}.",
        f"Highest: {by_day.idxmax()} at {by_day.max():.1f}%.",
        "",
        "## 2. Bill size and tip",
        f"Correlation between total bill and tip amount: {bill_corr:.2f} (strong positive).",
        f"Correlation between total bill and tip percentage: {tip_pct_corr:.2f} (weak negative).",
        "Bigger bills bring bigger tips in dollars, but slightly lower tip percentage.",
        "",
        "## 3. Smokers vs non-smokers",
        f"Average tip percentage: smokers {by_smoker['Yes']:.1f}%, non-smokers {by_smoker['No']:.1f}%.",
        "",
        "## 4. Group size",
        "Average tip percentage by table size: "
        + ", ".join(f"{int(k)} people {v:.1f}%" for k, v in by_size.items())
        + ".",
        "",
        "## 5. Lunch vs dinner",
        f"Average tip percentage: lunch {by_time['Lunch']:.1f}%, dinner {by_time['Dinner']:.1f}%.",
        "",
        "Charts: chart_tip_pct_by_day.png, chart_bill_vs_tip.png",
        "",
    ]
    (BASE / "findings.md").write_text("\n".join(lines), encoding="utf-8")
    print("\n".join(lines))


if __name__ == "__main__":
    main()
