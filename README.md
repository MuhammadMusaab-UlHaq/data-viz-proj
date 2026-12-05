# NYC Motor Vehicle Collisions

Course project for CS 366 (Data Visualization) at NUST SEECS.

We analyze NYPD motor vehicle collision reports for New York City from July 2012 through October 2026 (2.30 million full-month crashes and 3.45 million involved-person records, downloaded 2026-11-24). The project covers data profiling, cleaning, data reduction, static and interactive visuals, accessibility checks, a group report, and a presentation.

## Data

Two tables from NYC Open Data, linked on `collision_id` (text):

* Crashes: https://data.cityofnewyork.us/Public-Safety/Motor-Vehicle-Collisions-Crashes/h9gi-nx95
* Person: https://data.cityofnewyork.us/Public-Safety/Motor-Vehicle-Collisions-Person/f55k-p6yu

Raw and cleaned CSVs are too large for git (`data/raw/` and `data/clean/` are gitignored). Run `notebooks/00_download_data.ipynb` to download the raw monthly tables, then run `01` through `05` in order.

## Setup

    pip install -r requirements.txt

## Structure

    data/raw/       original downloads (never edited, gitignored)
    data/clean/     cleaned tables and cleaning log (gitignored)
    data/agg/       small summary tables committed for charts and verification
    notebooks/      numbered notebooks in run order (00 through 05)
    figures/        final static charts and Power BI dashboard captures
    powerbi/        Power BI files (musaab_v1_v2.pbix, farida_v5_v6_dashboard.pbix via Git LFS)
    design/         shared colourblind-safe theme and V4 contrast/CVD checks
    reports/        group report (.docx) and final presentation (.pptx)

## Notebooks (run order)

1. `notebooks/00_download_data.ipynb` - monthly resumable download from NYC Open Data
2. `notebooks/01_cleaning.ipynb` - profiling, cleaning, k-NN borough/ZIP fill, cleaning log
3. `notebooks/02_aggregations.ipynb` - daily, hourly, borough, cause x vehicle, and ZIP summaries (V3, V3b, V7)
4. `notebooks/03_sample.ipynb` - 10% stratified sample by borough and year with validation chart
5. `notebooks/04_zip_clusters.ipynb` - PCA, K-means ZIP clustering, and seed/outlier stability checks (V9)
6. `notebooks/05_hisham_visuals.ipynb` - hour x weekday heatmap (V4), CVD/contrast audit, victim age chart (V8)

## Team

* Muhammad Musaab Ul Haq - data download, profiling, cleaning, V1/V1b, V2
* Ammar Ahmed Chisti - aggregations, stratified sampling, PCA + K-means, V3/V3b, V7, V9
* Farida Muhammadi - interactive Power BI dashboard, V5 hotspot map, V6 road users by borough
* Hisham Mahmood - accessible theme, colour-vision checks, V4, V8, report and presentation
