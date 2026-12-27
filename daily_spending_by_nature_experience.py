import matplotlib.pyplot as plt
import pandas as pd
from pathlib import Path


DATA_FILE = Path(__file__).with_name("VFBorderInterviewData.csv")
FIGURE_FILE = Path(__file__).with_name(
    "nature_experience_daily_spending_histograms.png"
)

Y = "EUR_expenditure_total_per_day"
X = "Experienced_nature?"


def print_descriptive_statistics(label: str, values: pd.Series) -> None:
    values = values.dropna()
    statistics = values.describe(percentiles=[0.25, 0.50, 0.75]).rename(
        {
            "count": "observations",
            "mean": "mean (EUR/day)",
            "std": "standard deviation",
            "min": "minimum",
            "25%": "25th percentile",
            "50%": "median",
            "75%": "75th percentile",
            "max": "maximum",
        }
    )
    print(f"\n{label}")
    print(statistics.round(2).to_string())


def main() -> None:
    data = pd.read_csv(DATA_FILE, low_memory=False)

    # 1. Descriptive statistics for Y in the complete dataset.
    print_descriptive_statistics(
        "Descriptive statistics: daily expenditure for all respondents", data[Y]
    )

    # 2. Keep holiday visitors and rows where the nature-experience response is
    # known.  The two X groups are then directly comparable.
    holiday_visitors = data.loc[
        (data["Trip_primary_purpose"] == "Personal trip")
        & (data["Trip_secondary_purpose"] == "Vacation leisure or recreation")
        & (data[X].isin([0.0, 1.0])),
        [Y, X],
    ].copy()

    print_descriptive_statistics(
        "Descriptive statistics after filtering to personal vacation/leisure visitors",
        holiday_visitors[Y],
    )

    # Group statistics quantify the relationship plotted below.
    group_statistics = (
        holiday_visitors.assign(
            Nature_experience=holiday_visitors[X].map(
                {0.0: "Did not experience nature", 1.0: "Experienced nature"}
            )
        )
        .groupby("Nature_experience", observed=True)[Y]
        .agg(observations="count", mean="mean", median="median", std="std")
        .reindex(["Did not experience nature", "Experienced nature"])
    )
    print("\nDaily expenditure by nature experience (filtered sample)")
    print(group_statistics.round(2).to_string())
    no_nature_median = group_statistics.loc["Did not experience nature", "median"]
    nature_median = group_statistics.loc["Experienced nature", "median"]
    median_difference = nature_median - no_nature_median

    # 3. Compare the distributions
    # Normalized histograms
    groups = [
        holiday_visitors.loc[holiday_visitors[X] == 0.0, Y],
        holiday_visitors.loc[holiday_visitors[X] == 1.0, Y],
    ]
    display_lower_limit = holiday_visitors[Y].min()
    display_upper_limit = holiday_visitors[Y].quantile(0.99)

    fig, ax = plt.subplots(figsize=(8, 5.5))
    histogram_options = {
        "bins": 35,
        "range": (display_lower_limit, display_upper_limit),
        "density": True,
        "alpha": 0.60,
        "edgecolor": "white",
    }
    ax.hist(
        groups[0],
        color="#3182bd",
        label="No reported nature experience",
        **histogram_options,
    )
    ax.hist(
        groups[1],
        color="#31a354",
        label="Reported nature experience",
        **histogram_options,
    )
    ax.axvline(
        no_nature_median,
        color="#08519c",
        linestyle="--",
        linewidth=2,
        label=f"No-nature median: EUR {no_nature_median:.0f}",
    )
    ax.axvline(
        nature_median,
        color="#006d2c",
        linestyle="--",
        linewidth=2,
        label=f"Nature median: EUR {nature_median:.0f}",
    )
    ax.set_title("Holiday visitors: daily spending by nature experience")
    ax.set_xlabel("Total expenditure per day (EUR)")
    ax.set_ylabel("Density")
    ax.set_xlim(display_lower_limit, display_upper_limit)
    ax.grid(axis="y", alpha=0.3)
    ax.legend(fontsize=8)
    ax.text(
        0.5,
        -0.18,
        "Histogram is limited at the 99th percentile; all observations are retained in statistics.",
        ha="center",
        va="top",
        transform=ax.transAxes,
        fontsize=9,
    )
    fig.tight_layout()
    fig.savefig(FIGURE_FILE, dpi=200, bbox_inches="tight")
    plt.close(fig)
    print(f"\nVisualization saved to: {FIGURE_FILE.name}")

    print(
        "\nInterpretation:\n"
        f"Among personal vacation/leisure visitors, the histogram for the nature "
        f"experience group is shifted toward higher daily spending: its median is EUR {nature_median:.2f}, "
        f"compared with EUR {no_nature_median:.2f} for visitors without a reported "
        f"nature experience (a EUR {median_difference:.2f} difference). This demonstrates "
        "a potential association between experiencing nature and higher daily spending; "
        "it does not establish that the activity caused the spending difference.\n"
        "Filtering to personal vacation/leisure visitors makes the comparison clearer "
        "because it excludes work-related trips, whose spending may be employer-funded "
        "and whose travel purpose is different from leisure activity choices."
    )


if __name__ == "__main__":
    main()
