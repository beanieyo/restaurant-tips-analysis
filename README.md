# Restaurant Tips Analysis

A small data analysis project in Python. It looks at 244 restaurant bills to find what
affects the tip a customer leaves.

## Data
`tips.csv` — 244 bills with total bill, tip, day, meal time, group size, smoker and sex.
It is the public "tips" sample dataset (source: github.com/mwaskom/seaborn-data).

## Questions
1. Which day has the highest average tip percentage?
2. Does a bigger bill mean a bigger tip?
3. Do smokers tip differently from non-smokers?
4. Do larger groups tip more?
5. Do people tip more at lunch or dinner?

## What the data says
- **Best day:** Friday has the highest average tip percentage (17.0%), Saturday the lowest (15.3%).
- **Bill size:** total bill and tip amount go up together (correlation 0.68). But bigger bills
  leave a slightly lower tip percentage (correlation -0.34).
- **Smoking:** almost no difference. Smokers left 16.3%, non-smokers 15.9%.
- **Group size:** single customers left the highest tip percentage (21.7%). Tables of 5 left the
  lowest (14.1%).
- **Lunch vs dinner:** lunch 16.4%, dinner 16.0%. Almost the same.

## Tools
Python, pandas (data cleaning and grouping), matplotlib (charts).
Steps in `analysis.py`: load CSV, check missing values and duplicates, add a tip percentage
column, group and compare, draw 2 charts, write the findings.

## How to run
```
pip install pandas matplotlib
python analysis.py
```

## Output
- `findings.md` — short written findings
- `chart_tip_pct_by_day.png` — average tip percentage by day
- `chart_bill_vs_tip.png` — total bill vs tip
