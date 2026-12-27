# Nature experiences and daily visitor spending in Finland

How does daily spending differ between holiday visitors who reported a nature experience and those who did not? This analysis uses Visit Finland border interview data for Exercise 1.1 of Statistical Methods in Business Analytics (2026).

Among 13,834 visitors on personal trips for vacation, leisure or recreation with a known nature response, those who reported experiencing nature spent **€29.56 more per day at the median**. The survey shows an association. It cannot establish whether the nature experience caused the difference.

| Reported a nature experience | Visitors | Median daily spending | Mean daily spending |
| --- | ---: | ---: | ---: |
| Yes | 7,260 | €138.96 | €163.24 |
| No | 6,574 | €109.40 | €133.68 |

![Daily spending distributions by reported nature experience, with dashed lines at the group medians](nature_experience_daily_spending_histograms.png)

The chart stops at the 99th percentile of the filtered sample. The summary statistics include observations above that limit.

## Run the analysis

Place the course-provided `VFBorderInterviewData.csv` beside the Python script. The survey data is excluded from this repository. Run these commands from the project directory using Python 3.

```sh
python -m pip install pandas matplotlib
python daily_spending_by_nature_experience.py
```

The script prints descriptive statistics before and after filtering, compares the groups, and saves the histogram shown above.

## Exercise 1.2

The [written answers](SMBA26-Exercises-1.2-Answer-sheet_Bardiya%20Javadi.pdf) explain how to represent categorical features in a linear model and why treating ordinal star ratings as numeric values can be misleading.
