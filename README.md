# NYC Motor Vehicle Collisions

Course project for CS 366 (Data Visualization) at NUST SEECS.

New York City police recorded 59.5% fewer crashes in 2025 than in 2019. Injuries fell 19.1% and deaths fell 6.1%. Reports with no injuries or deaths accounted for about 94% of the decline in reports. We cannot tell how much of that change came from reporting practices or how much risk per trip changed.

## Start here

* [Technical report](reports/NYC_Collisions_Group_Report.docx) - 17 pages covering the questions, cleaning, exploratory analysis, explanatory charts, and conclusions. Section 5.1 explains the drop in reports.
* [Presentation](reports/NYC_Collisions_Group_Presentation.pptx) - six slides with speaker notes for a 5-6 minute discussion. Slides 7-15 are hidden backups for questions.
* [Interactive dashboard](powerbi/farida_v5_v6_dashboard.pbix) - open the Dashboard page in Power BI Desktop. Select Brooklyn and set the date range to January 2021 through December 2025. The map, road-user bars and cards update together. Check for 378 deaths, then clear both filters.
* [Cleaning and cause labels](powerbi/musaab_v1_v2.pbix) - missing values, vehicle categories and changes in first-vehicle cause labels. A [static PDF](powerbi/musaab_v1_v2.pdf) is also available.

The dashboard injury card sums the total injury field. The bars sum three separate fields that do not always add up to that total. The map requires usable coordinates and the bars require a known borough. Use the report for the final dashboard views. Some earlier captures in `figures/` use different filters.

## Data

NYPD via NYC Open Data, downloaded 24 November 2026. The two tables share `collision_id` (text). Count crashes before any one-to-many join to people.

* [Crashes](https://data.cityofnewyork.us/Public-Safety/Motor-Vehicle-Collisions-Crashes/h9gi-nx95) - one report per collision, including injury and death counts.
* [Person](https://data.cityofnewyork.us/Public-Safety/Motor-Vehicle-Collisions-Person/f55k-p6yu) - individual records used for the age analysis.

| Scope | Crashes | Involved-person records |
| --- | ---: | ---: |
| Cleaned snapshot including partial November 2026 | 2,307,726 | 3,450,326 |
| Complete months, July 2012 through October 2026 | 2,303,037 | 3,441,249 |

The sample check uses the full snapshot. Annual trends use 2013-2025. Vehicle-cause comparisons end in March 2025 because the labels changed in April.

## Reproducing the analysis

1. Use Git LFS and run `git lfs pull` after cloning to retrieve the large dashboard. The saved Power BI files can be viewed without refreshing. Refreshing requires repointing local CSV paths in Power Query.
2. Use a Python environment with Jupyter and run `python -m pip install -r requirements.txt`. Open notebooks with their working directory set to `notebooks/`.
3. For the original results, put the team's dated `crashes_full_downloaded-2026-11-24.csv` and `persons_full_downloaded-2026-11-24.csv` in `data/raw/` and start at 01. With the original cleaned CSVs, start at 02. Neither set is in Git.
4. Notebook 00 retrieves live data. A new download may differ from this snapshot. For a new study, check the download date, partial-month rules, chart dates and Power BI filters before comparing results. The notebooks do not rebuild the Office documents or Power BI reports.

## Structure

    data/raw/       original downloads (never edited, gitignored)
    data/clean/     cleaned tables and cleaning log (gitignored)
    data/agg/       small summary tables committed for charts and verification
    notebooks/      numbered notebooks in run order (00 through 05)
    figures/        static charts and earlier Power BI captures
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
