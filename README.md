# NYC Motor Vehicle Collisions

Data visualization project for CS 366 (Data Visualization) at NUST SEECS.

We look at NYPD motor vehicle collision reports for New York City from July 2012 onwards: where and when crashes happen, what the police record as their causes, and who gets hurt.

## Data

Two tables from NYC Open Data, linked by `collision_id`:

* Crashes: https://data.cityofnewyork.us/Public-Safety/Motor-Vehicle-Collisions-Crashes/h9gi-nx95
* Person: https://data.cityofnewyork.us/Public-Safety/Motor-Vehicle-Collisions-Person/f55k-p6yu

The CSVs are too big for git. Run `notebooks/00_download_data.ipynb` to download them into `data/raw/`. The data is updated daily, so the file names include the download date.

## Structure

    data/raw/      original downloads (never edited)
    data/clean/    cleaned data
    notebooks/     notebooks, numbered in the order they should be run

## Team

* Muhammad Musaab Ul Haq
* Ammar Ahmed Chisti
* Farida Muhammadi
* Hisham
