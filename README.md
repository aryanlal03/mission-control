# Mission Control

Which Kepler signals should astronomers investigate first? I'm using data from NASA's Kepler mission to see how well 11 measurements distinguish confirmed exoplanets from false positives. My aim is to rank unresolved Kepler Objects of Interest (KOIs) so that, given limited time, astronomers can prioritise the most promising candidates.

## Results so far

My first logistic regression model achieved **83.40% mean accuracy** and a **ROC AUC of 0.8947** across 5 validation folds. I used 5,597 complete observations from 4,953 host stars. Within each fold, the stars used for validation were all unseen during training.

| Mean validation score | Dummy classifier | Logistic regression |
|---|---:|---:|
| Accuracy | 67.61% | 83.40% |
| Precision | Undefined¹ | 72.64% |
| Recall | 0.00% | 78.49% |
| F1 score | 0.0000 | 0.7541 |
| ROC AUC | 0.5000 | 0.8947 |
| Average precision | 0.3239 | 0.7274 |
| Log loss | 0.6298 | 0.3773 |

¹ The dummy classifier predicted every KOI as a false positive. It made no positive predictions, so precision was undefined. I recorded it as 0 in the notebook.

What stood out to me was that I could get **67.61% accuracy without identifying a single planet**. The dummy classifier gave every KOI in a fold the same score, so it couldn't tell me which one to investigate first.

Logistic regression more than doubled average precision. However, around 27% of the KOIs it classified as planets were false positives on average. If an astronomer could follow up only 50 KOIs, I'd want to know how many of the 50 highest-ranked signals were genuine planets. That's the next ranking question I'll investigate.

These are cross-validation results on previously classified KOIs. I've reserved 1,473 labelled observations for the final test. A high model score alone cannot confirm a planet.

[View the full benchmark, including fold results and coefficients](notebooks/03_baseline_modelling.ipynb)

## Data and modelling decisions

The [NASA Exoplanet Archive](https://exoplanetarchive.ipac.caltech.edu/) dataset I used contains 9,564 KOIs and 50 columns. Of these KOIs, 2,293 were confirmed planets, 5,023 were false positives and 2,248 were unresolved candidates.

- **Splitting by star.** Several KOIs can share a host star and therefore share measurements such as stellar temperature and radius. I grouped the 7,316 labelled KOIs by `kepid` using `GroupShuffleSplit` and checked that the training and test sets had no stars in common.
- **Missing measurements.** Of the 5,843 training KOIs, 246 were missing 8 or 9 of the 11 selected features. I excluded them from the benchmark because I'd have had to estimate most of their measurements. Missing data was more common amongst false positives, so this decision may affect how well the results generalise.
- **Preprocessing.** I applied `log1p` to planetary radius, insolation flux, impact parameter and stellar radius to reduce skew. The logistic regression pipeline fits `RobustScaler` on the training rows of each fold, then applies the same scaling to its validation rows.
- **Model comparison.** I used the same 5 `StratifiedGroupKFold` splits for both classifiers. This kept the proportions of confirmed planets similar across folds whilst keeping each star's KOIs together.

I kept all unresolved candidates separate from training. Of these, 2,185 have complete measurements for ranking. I'll flag the remaining 63 as having insufficient data.

## Notebooks

| Notebook | What I investigated |
|---|---|
| [01 — Data exploration](notebooks/01_data_exploration.ipynb) | Which measurements might help distinguish planets from false positives? |
| [02 — Data preprocessing](notebooks/02_data_preprocessing.ipynb) | How much information is missing, and how should I handle extreme values? |
| [03 — Baseline modelling](notebooks/03_baseline_modelling.ipynb) | How much do the measurements improve predictions on unseen stars? |

The [Python modules](src/) contain the shared configuration, data checks, preprocessing, model pipelines and evaluation functions.

## Running the project

I used Python, pandas, NumPy, scikit-learn, Matplotlib and Seaborn. To set up the project in Windows PowerShell, run the following commands.

```powershell
git clone https://github.com/aryanlal03/mission-control.git
cd mission-control
py -3.12 -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
```

1. Follow the [dataset instructions](data/README.md) and save the CSV as `data/cumulative.csv`. The first row should contain the column names, including `kepid`, `kepoi_name` and `koi_disposition`.
2. Open the project in VS Code with the Python and Jupyter extensions. Select the project's `.venv` as the notebook kernel.
3. To reproduce the benchmark, open Notebook 03 and run all cells in order. It loads the CSV directly. If you also run Notebooks 01 and 02, start their kernels in the `notebooks/` directory so their relative data paths resolve.

## Development roadmap

- [x] Explore the data and benchmark logistic regression on unseen stars.
- [ ] Compare a random forest and an alternative preprocessing approach on the same folds.
- [ ] Check precision among the top 50 KOIs per fold, review errors and assess probability calibration.
- [ ] Evaluate the chosen model on the held-out test set, rank eligible candidates and package training and scoring for reuse.
