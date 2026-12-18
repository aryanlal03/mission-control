# Mission Control

## Overview

Mission Control is a self-initiated project that analyses observational
data from NASA's Kepler mission to classify exoplanet candidates.

The project aims to investigate whether the physical and statistical
characteristics of previously classified Kepler Objects of Interest
(KOIs) can be used to distinguish genuine exoplanets from false positives.

The eventual objective is to develop a machine learning model capable
of ranking unresolved exoplanet candidates according to their predicted
likelihood of being genuine exoplanets, potentially helping astronomers
prioritise candidates for further scientific investigation.

This is an ongoing project.

## Project Objectives

- Explore and analyse real-world astronomical data.
- Identify potentially informative features for exoplanet classification.
- Develop a reproducible data preprocessing pipeline.
- Investigate and compare different classification algorithms.
- Evaluate model performance and generalisation to previously unseen stars.
- Investigate the trade-off between precision and recall.
- Rank unresolved exoplanet candidates using predicted probabilities.
- Understand the mathematical and statistical reasoning behind each
  modelling decision.

## Dataset

The project utilises the Kepler Objects of Interest (KOI) dataset
provided by the [NASA Exoplanet Archive](https://exoplanetarchive.ipac.caltech.edu/).

The dataset contains 9,564 observations and 50 columns, including
measurements relating to orbital period, planetary radius, transit
depth and stellar effective temperature.

| Disposition | Observations |
|-------------|-------------:|
| Confirmed | 2,293 |
| False Positive | 5,023 |
| Candidate | 2,248 |
| **Total** | **9,564** |

Confirmed exoplanets and false positives are used to construct the
labelled dataset for supervised learning. Unresolved candidates are
retained separately for future inference and ranking.

## Current Progress

### Exploratory Data Analysis

- Assessed data integrity, missing values and duplicate observations.
- Investigated the distribution of target classifications.
- Selected eleven potentially informative features for classification.
- Analysed feature distributions, skewness and extreme observations.
- Compared feature distributions between confirmed exoplanets and
  false positives.
- Investigated relationships between features using Pearson and
  Spearman correlation coefficients.
- Investigated whether missing measurements were disproportionately
  associated with particular classifications.

### Dataset Partitioning

Multiple Kepler Objects of Interest can be associated with the same
host star. A conventional random train-test split could therefore
introduce group leakage through shared stellar characteristics.

To mitigate this, I used `GroupShuffleSplit`, grouping observations
by their Kepler stellar identifier (`kepid`).

| Dataset | Observations | Unique host stars |
|---------|-------------:|------------------:|
| Training | 5,843 | 5,164 |
| Testing | 1,473 | 1,291 |

Additional validation checks were implemented to ensure that no
stellar identifiers were shared between the training and testing
datasets and that all labelled observations were accounted for.

### Data Preprocessing

#### Missing Data Handling

Further investigation revealed that all incomplete training and
candidate observations were missing either eight or nine of the
eleven selected features.

Although median imputation was initially considered, this would have
resulted in the majority of measurements for these observations being
estimated.

For the initial modelling approach, incomplete training observations
were excluded, whilst incomplete candidates were retained separately
and flagged as having insufficient information for prediction.

| Dataset | Complete | Incomplete |
|---------|---------:|-----------:|
| Training | 5,597 | 246 |
| Candidates | 2,185 | 63 |

Missing measurements were considerably more common among false
positives than confirmed exoplanets. The potential selection bias
introduced by excluding these observations will be considered
during model evaluation.

#### Logarithmic Feature Transformations

Four features exhibited particularly high positive skewness.
Logarithmic transformations were applied using `np.log1p()` to
compress extreme values whilst accommodating zero-valued observations.

| Feature | Original Skewness | Transformed Skewness |
|---------|------------------:|---------------------:|
| koi_prad | 53.63 | 1.20 |
| koi_insol | 48.73 | 0.12 |
| koi_impact | 21.99 | 3.77 |
| koi_srad | 20.15 | 4.23 |

The original features have been preserved to allow comparison
with alternative preprocessing approaches.

#### Feature Scaling

RobustScaler was applied to all eleven selected features to bring
them onto comparable numerical scales.

The scaler was selected because it uses the median and interquartile
range, reducing the influence of extreme observations on the scaling
statistics.

The scaler was fitted exclusively on the training dataset to prevent
preprocessing leakage.

The effectiveness of these preprocessing decisions will be assessed
during subsequent model training and evaluation.

## Getting Started

## Technologies

- Python
- Pandas
- NumPy
- scikit-learn
- Matplotlib
- Seaborn
- Jupyter Notebook
- Git

Clone the repository:

    git clone https://github.com/aryanlal03/mission-control.git
    cd mission-control

Install the required dependencies:

    pip install -r requirements.txt

Download the dataset by following the instructions in
[data/README.md](data/README.md).

## Notebooks

| Notebook | Description |
|----------|-------------|
| [01 — Data Exploration](notebooks/01_data_exploration.ipynb) | Data quality assessment, feature selection, group-aware partitioning, statistical analysis and visualisation. |
| [02 — Data Preprocessing](notebooks/02_data_preprocessing.ipynb) | Missing data handling, logarithmic transformations, robust scaling and data integrity verification. |

## Development Roadmap

- [x] Dataset acquisition
- [x] Exploratory data analysis
- [x] Data quality assessment
- [x] Initial feature selection
- [x] Group-aware dataset partitioning
- [x] Statistical and correlation analysis
- [x] Missing data investigation and handling
- [x] Logarithmic feature transformations
- [x] Robust feature scaling
- [x] Initial preprocessing validation
- [ ] Establish baseline classification models
- [ ] Evaluate classification performance
- [ ] Implement group-aware cross-validation
- [ ] Compare alternative preprocessing strategies
- [ ] Compare classification algorithms
- [ ] Hyperparameter optimisation
- [ ] Evaluate probability calibration
- [ ] Final model evaluation on held-out test data
- [ ] Generate candidate probability rankings
- [ ] Refactor implementation into reusable Python modules

## Future Development

I will continue developing Mission Control alongside my studies
in machine learning, statistics and data science.

As my understanding develops, I intend to revisit previous
engineering decisions, experiment with alternative methodologies
and evaluate their impact on model performance and reliability.
