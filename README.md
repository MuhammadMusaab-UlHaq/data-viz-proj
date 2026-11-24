# NYC Traffic Crashes 2025-26 (CS 366 Data Visualization Project)

## Team
- Muhammad Musaab Ul Haq
- Ammar Ahmed Chisti
- Farida Muhammadi
- Hisham

## Data
Two linked tables from NYC Open Data (NYPD crash reports), crash dates from 1 Jan 2025 onward:

| Table | Dataset ID | Link |
| --- | --- | --- |
| Crashes | h9gi-nx95 | https://data.cityofnewyork.us/Public-Safety/Motor-Vehicle-Collisions-Crashes/h9gi-nx95 |
| Person | f55k-p6yu | https://data.cityofnewyork.us/Public-Safety/Motor-Vehicle-Collisions-Person/f55k-p6yu |

The CSVs are not in git (too big). Get them by running `notebooks/00_download_data.ipynb`.

Files land in `data/raw/` with the download date in the name. The data updates daily, so quote that date in the report.

Credit: NYPD and NYC Open Data.

## Layout
- `data/raw/` original downloads, never edited
- `data/clean/` cleaned outputs
- `notebooks/` all work, numbered in run order (00_download, 01_cleaning, ...)
