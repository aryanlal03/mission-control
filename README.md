# Mission Control

## Overview

Mission Control is a self initiated project that analyses data from NASA’s Kepler mission in order to classify exoplanet candidates. The project aims to analyse the physical and statistical characteristics of exoplanet candidates and determine if these can be used to differentiate between genuine exoplanets and false positives.

This is an ongoing project.

## Motivation

As a graduate in Computer Science and Mathematics, I am keen to further my skills in machine learning and data science by working on a project related to my interest in astronomy.

Whilst I wish to further my knowledge of machine learning, I am particularly keen to deepen my comprehension of the maths and logic underpinning various machine learning methodologies.

I will analyse a range of methodologies to assess their benefits and drawbacks and determine their suitability for my project.

## Project Objectives

- To examine and analyse actual data from astronomy.
- To determine which features may be of value when classifying exoplanets.
- To create a replicable data preparation process.
- To analyse and contrast various classification methodologies.
- To assess the performance of models and their generalisability.
- To comprehend the logic behind my project decisions.

## Dataset

The project utilises the Kepler Objects of Interest (KOI) dataset collated by NASA’s Exoplanet Archive.

This comprises 9,564 data points and 50 columns. Information relating to both the planet and its host star is included, such as orbital period, planet radius, transit depth and stellar effective temperature.

As the project at present centres around supervised learning, only confirmed exoplanets and false positives are included in the labelled training and test data. Unconfirmed exoplanet candidates are not therefore included.

## Current Progress

### Exploratory Data Analysis

- I analysed the data to firstly assess its integrity and identify any missing and/or repeated data points. I then analysed the data to compare the confirmed exoplanet and false positive distributions.
- Eleven features were chosen for further investigation as they were deemed potentially valuable for exoplanet classification.
- Analysis was undertaken to assess the distribution of data for each feature, including identification of skew and outliers.
- Feature distributions were then compared for confirmed exoplanets and false positives.
- Pearson and Spearman’s correlation was used to analyse feature co-relation.

### Dataset Partitioning

As more than one exoplanet candidate can exist for a given host star, there is a possibility that both the training and test data will include data points relating to the same star if a standard random train/test data division is performed.

In order to minimise the risk of data leakage I employed GroupShuffleSplit. The grouping variable was the Kepler star identifier (kepid). Further validation was conducted to ensure that no common stellar groups were present in both the training and test data.

### Data Preprocessing

Median imputation and robust scaling are initially used to manage missing data and to normalise the scale of features. Furthermore, robust scaling minimises the effect of outliers.

As with the data division, data preparation is performed solely on the training data so that test data does not affect the data preparation.

This is currently under development.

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

Open `notebooks/01_data_exploration.ipynb` using Jupyter
Notebook or Visual Studio Code.

## Development Roadmap

- [x] Dataset acquisition
- [x] Initial data exploration
- [x] Initial feature selection
- [x] Group-aware dataset partitioning
- [ ] Complete data preprocessing
- [ ] Establish baseline classification models
- [ ] Model evaluation and comparison
- [ ] Cross-validation
- [ ] Hyperparameter optimisation
- [ ] Final model evaluation
- [ ] Refactor implementation into reusable Python modules

## Future Development

I will continue to work on this project in parallel with my studies in machine learning, statistics and data science. As my knowledge evolves I plan to re-examine past decisions and analyse whether differing methodologies might be applied to further enhance the dependability and efficacy of my models.