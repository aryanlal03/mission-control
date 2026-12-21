# Dataset

Mission Control uses the cumulative Kepler Objects of Interest
(KOI) dataset provided by the NASA Exoplanet Archive.

## Data Source

- [NASA Exoplanet Archive](https://exoplanetarchive.ipac.caltech.edu/)
- [Kepler KOI Data Resources](https://exoplanetarchive.ipac.caltech.edu/docs/Kepler_KOI_docs.html)
- [Column Definitions](https://exoplanetarchive.ipac.caltech.edu/docs/API_kepcandidate_columns.html)

## Data Acquisition

1. Open the Kepler KOI Data Resources link above.
2. Select the cumulative table under Current KOI Tables.
3. Download the dataset in CSV format.
4. Rename the downloaded file to `cumulative.csv`.
5. Place the file inside the `data/` directory.

Ensure that the first row of the CSV contains the column names.

## Dataset Used

The dataset used throughout this project contains 9,564
observations and 50 columns.

| Disposition | Observations |
|-------------|-------------:|
| CONFIRMED | 2,293 |
| FALSE POSITIVE | 5,023 |
| CANDIDATE | 2,248 |
| **Total** | **9,564** |

These figures can be used to check that the downloaded dataset
is consistent with the version used to produce the results
in this repository.

Column selection and subsequent updates to the source data
may result in differences between downloaded datasets.

## Version Control

The original dataset is excluded from version control through
`.gitignore` and must be downloaded separately before running
the notebooks.