# Chicken Growth Gompertz Model with Python

This project uses Python to fit a Gompertz growth model to chicken weight data across treatment groups. The goal is to estimate growth parameters, compare model fit, and present the fitted curves in a clear visual form.

## Questions explored

- How does average weight change over time for each treatment group?
- Can the Gompertz model describe the observed growth pattern?
- Which treatments show stronger model fit based on R² and RMSE?

## Methods used

- Data loading and preparation with Pandas
- Non-linear curve fitting with SciPy
- Model evaluation using R² and RMSE
- Growth curve visualization with Matplotlib

## Repository structure

```text
├── data/raw/abo_growth_data.csv
├── notebooks/01_gompertz_growth_model.ipynb
├── reports/figures/gompertz_growth_fit_by_treatment.png
├── reports/tables/gompertz_fit_results.csv
├── src/gompertz_growth_analysis.py
├── requirements.txt
└── README.md
```

## How to run

```bash
pip install -r requirements.txt
python src/gompertz_growth_analysis.py
```

## What I practised

This project helped me practise reading structured data, fitting a non-linear model, evaluating the fit, and presenting a statistical result in a way that is easy to review.
