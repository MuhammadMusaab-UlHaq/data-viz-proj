# Insights and data reduction

Analysis by Ammar (notebooks `02_aggregations`, `03_sample`, `04_zip_clusters`). Data: NYPD Motor Vehicle Collisions via NYC Open Data, downloaded 2026-11-24, cleaned in notebook `01`. Figures are in `figures/`, summary tables in `data/agg/`.

Every number below comes from the full data unless it says "sample". Causes are what the police recorded on the report, not proven causes.

---

## Data reduction

**Aggregation.** The 2,307,726 crashes are summarised into small tables: per day, per hour and weekday, per borough and year, per cause and vehicle group, and per ZIP code. The partial month of the download (November 2026, 4,689 crashes) is left out, so 2,303,037 crashes (99.8%) are used. All later work runs on these tables, not on the 2.3 million rows.

**Stratified sample.** A 10% sample (230,773 crashes), taken separately within every borough and year with a fixed random seed (42). Borough and year were used as strata because missing boroughs and the cause coding both changed over time.

- By construction the sample keeps the exact borough-year mix of the full data (largest difference: 0.000 percentage points; `figures/sample_check.png`).
- It also matches on measures it was **not** built on:

| | Full data | 10% sample |
|---|---|---|
| Injured per 100 crashes | 33.83 | 33.82 |
| Night crashes (10pm–6am, %) | 16.80 | 16.72 |
| Driver error (% of all crashes) | 29.49 | 29.41 |
| Killed per 1,000 crashes | 1.63 | 1.49 |

- Deaths are rare (about 3,760 in the full data, about 344 in the sample), so the sample's death rate differs by chance. The sample is used for exploration; totals and rates, especially deaths, are quoted from the full data.

**PCA and K-means on ZIP codes.** Each ZIP is described by 7 features: crashes (log10), injured per 100 crashes, killed per 1,000 crashes, pedestrians and cyclists as a share of everyone hurt, and the share of crashes at night and at weekends. Cause shares were left out because most causes from 2025 on are "Unknown".

- 179 ZIPs with at least 300 crashes are used. 56 smaller ZIPs (2,526 crashes, 0.12%) are too small for stable rates. ZIP 10000 is left out: NYPD uses it for crashes inside Central Park (confirmed by street names and coordinates), so it is not a postal area.
- Features are standardised first, because they are on very different scales (crashes log10 has a standard deviation of 0.35, pedestrian share 7.8).
- **PC1 (39.3% of variance) = who gets hurt:** high values mean more injuries and deaths per crash among people in vehicles, low values mean pedestrians and cyclists make up more of the hurt. **PC2 (21.8%) = when:** high values mean more night and weekend crashes. Together they explain 61.1%; K-means uses all 7 features, PCA is only for the 2D view.
- Choosing k: silhouette was highest at k = 2 (0.233) and 0.168 at k = 4. All scores are below 0.25, so the groups are regions of a continuum rather than sharply separate types. k = 2 only split a pedestrian-and-cyclist pattern (36 Manhattan ZIPs plus 28 in Brooklyn and Queens) from the rest. We use k = 4 because it also separates the vehicle-occupant ZIPs into three different patterns. The four clusters nest inside the k = 2 split, and they stayed the same when Central Park was removed (about 6 ZIPs moved), so the grouping is stable.

---

## Insights

### 1. Recorded crashes fell by 60% after 2020, but injuries and deaths did not
*Figures: V3 `V3_daily_trend.png`, V3b `V3b_crashes_vs_injuries.png`*

- Crashes rose from about 546 a day in 2012 to a peak of about 634 in 2017–2018, fell from 579 a day in 2019 to 309 in 2020 (COVID lockdown, the 10 lowest days are all in April 2020), and never recovered: about 231 a day in 2026.
- From 2018 to 2024, recorded crashes fell 61% (231,564 to 91,317), but injuries fell only 13% (61,940 to 54,030) and deaths did not fall (231 to 268).
- So injured per 100 crashes more than doubled, from 26.7 to 59.2.
- **Reading:** the drop is mostly in crashes where no one was hurt. That points to a change in which crashes get recorded after 2020, not to streets becoming 60% safer. The data cannot tell whether minor crashes stopped being reported, stopped being written up, or stopped happening.
- **Consequence for everyone:** crash counts and per-crash rates are not comparable before and after 2020. Compare places within the same period, or compare injuries and deaths directly.

### 2. Crashes follow the commute on weekdays and nightlife at weekends
*Figure: V4 (Hisham), data `hour_weekday.csv`*

- Weekdays have two peaks: 8am, and a bigger one at 4–5pm. The busiest hour of the week is Friday 4pm (26,448 crashes).
- Weekends have no morning peak: 22,624 crashes at 8am on Tuesdays against 7,173 on Sundays.
- Between 1am and 5am, Saturdays and Sundays average about 2.5 times as many crashes as weekdays (33,400 vs 13,300 per day of the week). These are Friday and Saturday nights.

### 3. Midnight is overstated because missing times are entered as 00:00
- 25,122 crashes are recorded at exactly 00:00, a third of all crashes in the midnight hour (77,307). The midnight hour has 3.4% of crashes against 1.8% at 1am and more than 11pm (64,838), which breaks the normal night-time decline.
- Times are also often rounded to the hour (all ten most common times end in :00), so analysis is done by hour, never by minute.
- About 20,000–25,000 crashes (about 1%) probably have no real time. The midnight row of V4 should carry a note.

### 4. Manhattan has many crashes but the fewest injuries per crash
*Data: `borough_year.csv`*

| Borough | Crashes | Injured per 100 crashes | Killed per 1,000 crashes |
|---|---|---|---|
| Bronx | 316,622 | 38.3 | 1.9 |
| Brooklyn | 643,780 | 37.3 | 1.6 |
| Queens | 595,477 | 34.9 | 1.7 |
| Staten Island | 103,685 | 32.8 | 1.9 |
| Manhattan | 439,745 | 25.3 | 1.3 |

- Raw counts mostly reflect borough size, so rates are compared. The Bronx and Staten Island have the highest recorded death rate per crash.
- 203,728 crashes (8.8%) still have no borough because they have no usable coordinates.

### 5. Trucks are recorded with a vehicle defect five times as often as cars
*Figure: V7 `V7_cause_by_vehicle.png`. Base: crashes before April 2025 with a known cause and vehicle (1,414,095 crashes; 34.7% of crashes in the period are left out because the cause or vehicle was not recorded).*

- Driver error and distraction together account for about 75–80% of crashes for every vehicle type.
- Vehicle defect: trucks and commercial vehicles 7.9%, emergency vehicles 5.6%, buses 5.3%, cars 1.6%.
- Motorcycles and mopeds have the highest share of driver error (52.5%). E-bikes and e-scooters have the highest share of distraction (38.0%) and the lowest of impairment (1.1%).

### 6. Taxi crashes involve alcohol half as often as car crashes, but medical episodes twice as often
Taxis and for-hire vehicles have a higher "impairment" share than cars (11.6% vs 9.0%), but the group hides very different causes. As shares of crashes with a known cause (same base as insight 5):

| | Taxi / for-hire | Car |
|---|---|---|
| Alcohol involvement | 1.0% | 1.9% |
| Fatigued / drowsy | 4.5% | 3.4% |
| Lost consciousness | 2.5% | 1.3% |
| Prescription medication | 1.6% | 1.0% |

The higher impairment share comes from fatigue and medical episodes, not alcohol. The data does not say why (long shifts and driver age are possible explanations, not tested here).

### 7. ZIP areas fall into four crash patterns
*Figure: V9 `V9_zip_clusters.png`, data `zip_clusters.csv` (used for the dashboard map)*

| Cluster | ZIPs | Mostly in | Pattern | Typical ZIPs |
|---|---|---|---|---|
| Manhattan: pedestrians & cyclists | 29 | Manhattan (all 29) | Lowest injury rate (21.6 per 100) and death rate (1.1 per 1,000), but pedestrians are 31% and cyclists 20% of the hurt (city average 20% and 10%) | 10017, 10028, 10018 |
| Night & weekend, high injury | 44 | Queens 19, Bronx 11, Brooklyn 11 | Highest injury rate (40.1 per 100), most night (19.9%) and weekend (29.0%) crashes | 10466, 11369, 10452; busiest 11207 |
| Outer residential: fewer but deadlier crashes | 44 | Queens 26, Staten Island 11 | Fewest crashes (about 5,000 per ZIP), highest recorded death rate (1.9 per 1,000), mostly people in vehicles hurt, fewest night crashes (14.2%) | 10310, 11379, 10312 |
| Typical | 62 | Brooklyn 26, Queens 15 | Close to the city average on every feature; sits across the k = 2 boundary | 10035, 11223, 10462 |

- The model was never told where a ZIP is, yet one cluster is entirely Manhattan. The features capture real differences between places.
- **Trade-off:** Manhattan crashes hurt fewer people per crash, but those hurt are far more often pedestrians and cyclists. In outer residential ZIPs, crashes are rarer but more often deadly.

### 8. The ZIPs that fit no pattern are special places
The ZIPs furthest from any cluster centre are not ordinary neighbourhoods:
- **Central Park (ZIP 10000, not clustered):** cyclists are 54% of the hurt, the highest anywhere, and only 8.5% of crashes are at night.
- **JFK Airport (11430):** almost no pedestrians (1.3%) or cyclists (0.1%) hurt, the most night crashes (29.4%), and 4.5 deaths per 1,000 crashes.
- **City Island / Pelham Bay (10464):** 40.8% of crashes at weekends, the highest of any ZIP.
- **Battery Park City (10280) and a Penn Station building ZIP (10119):** tiny areas with just over 300 crashes each.

---

## What the data cannot tell us

- **Causes are recorded, not proven.** They are the officer's judgement on the report.
- **No exposure data.** Rates are per crash, not per resident, vehicle or mile driven, so we cannot say which place or vehicle is riskier to be in, only how crashes there differ.
- **Recording changed over time.** Fewer minor crashes are recorded after 2020 (insight 1), causes are mostly "Unknown" from April 2025, and the persons table only lists everyone involved from April 2016.
- **Deaths are small numbers.** Per-ZIP death rates rest on a few dozen deaths at most, so they are noisy; we say "highest recorded".
- **Missing data:** 34.7% of pre-2025 crashes have no usable cause or vehicle, 8.8% have no borough, about 9% have no ZIP, and about 1% have no real time.