# Football Analytics | Data understanding findings

**Transfermarkt snapshot · 6 July 2026**

[Source notebook](../notebooks/01_data_understanding.ipynb) · [Data dictionary](data_dictionary.md)

## What stands out

The 12 CSV files contain **7,497,433 rows** across different kinds of records, from player appearances to transfers. The row total measures file volume. A player or game can appear many times.

- **Missing values are concentrated in a few fields.** Of 163 columns, 111 are complete, 50 are partially populated and two are entirely empty. The empty columns are `clubs.total_market_value` and `national_teams.coach_name`.
- **The highest rate and the largest count occur in different files.** `players` has the highest proportion of missing cells (15.29%). `game_events` accounts for 1,823,270 of the 2,433,428 missing cells across all files (74.93%).
- **No file contains an exact duplicate row.** Individual values still repeat. For example, the 656,301 valuation rows cover 41,528 distinct player IDs.

## Dataset overview

Select a dataset to read its findings and expand the full column profile. **Missing %** uses all cells in that file. **Columns with gaps** counts columns with at least one missing value.

| Dataset | Rows | Columns | Columns with gaps | Missing cells | Missing % | Duplicate rows | Memory (MiB) |
|---|---:|---:|---:|---:|---:|---:|---:|
| [appearances](#appearances) | 1,894,350 | 13 | 1 | 2 | 0.000008 | 0 | 562.573 |
| [club_games](#club_games) | 177,916 | 11 | 4 | 104,884 | 5.36 | 0 | 42.237 |
| [clubs](#clubs) | 796 | 17 | 4 | 1,287 | 9.51 | 0 | 0.522 |
| [competitions](#competitions) | 65 | 11 | 3 | 39 | 5.45 | 0 | 0.037 |
| [countries](#countries) | 124 | 8 | 0 | 0 | 0 | 0 | 0.037 |
| [game_events](#game_events) | 1,274,469 | 11 | 3 | 1,823,270 | 13.01 | 0 | 465.097 |
| [game_lineups](#game_lineups) | 3,179,016 | 10 | 1 | 3 | 0.000009 | 0 | 1259.031 |
| [games](#games) | 88,958 | 23 | 12 | 81,774 | 4.00 | 0 | 85.128 |
| [national_teams](#national_teams) | 124 | 17 | 4 | 137 | 6.50 | 0 | 0.072 |
| [player_valuations](#player_valuations) | 656,301 | 6 | 1 | 92,973 | 2.36 | 0 | 124.644 |
| [players](#players) | 50,149 | 26 | 17 | 199,373 | 15.29 | 0 | 57.378 |
| [transfers](#transfers) | 175,165 | 10 | 2 | 129,686 | 7.40 | 0 | 57.972 |

## Reading the profiles

- **Missing %** in a column table divides missing entries by the number of rows. Pandas used its default CSV missing markers. Recorded zeros count as present.
- **Distinct** counts different non-null values. **Uniqueness %** divides this count by the non-null count. A dash means the column has no observed values. Check the counts for exact equality because percentages are rounded.
- **Dtype** shows how pandas read the data. It inferred 85 text columns (`str`), 54 integer columns (`int64`) and 24 floating-point columns (`float64`). Date fields such as `games.date` and `transfers.transfer_date` remain text.
- **Duplicate rows** counts repeated rows after the first occurrence, comparing every column within each file. **Memory** estimates the loaded DataFrame size including its index. Peak memory during processing can be higher.

Equal missing counts in two columns do not establish that the same rows are affected. The profiles measure completeness and repetition. They cannot establish why a value is missing or whether a recorded value is accurate.

## Findings by dataset

### appearances

Only `player_name` has missing values, in two of 1,894,350 rows. The file contains 29,531 distinct `player_id` values and 28,911 distinct recorded names. Counting distinct names and counting distinct IDs give different results.

<details>
<summary>View all 13 columns</summary>

| Column | Dtype | Non-null | Missing | Missing % | Distinct | Uniqueness % |
|---|---|---:|---:|---:|---:|---:|
| `appearance_id` | `str` | 1,894,350 | 0 | 0 | 1,894,350 | 100 |
| `game_id` | `int64` | 1,894,350 | 0 | 0 | 73,426 | 3.88 |
| `player_id` | `int64` | 1,894,350 | 0 | 0 | 29,531 | 1.56 |
| `player_club_id` | `int64` | 1,894,350 | 0 | 0 | 1,231 | 0.06 |
| `player_current_club_id` | `int64` | 1,894,350 | 0 | 0 | 1,148 | 0.06 |
| `date` | `str` | 1,894,350 | 0 | 0 | 4,108 | 0.22 |
| `player_name` | `str` | 1,894,348 | 2 | 0.000106 | 28,911 | 1.53 |
| `competition_id` | `str` | 1,894,350 | 0 | 0 | 48 | 0.002534 |
| `yellow_cards` | `int64` | 1,894,350 | 0 | 0 | 3 | 0.000158 |
| `red_cards` | `int64` | 1,894,350 | 0 | 0 | 2 | 0.000106 |
| `goals` | `int64` | 1,894,350 | 0 | 0 | 7 | 0.000370 |
| `assists` | `int64` | 1,894,350 | 0 | 0 | 7 | 0.000370 |
| `minutes_played` | `int64` | 1,894,350 | 0 | 0 | 123 | 0.006493 |

</details>

### club_games

Both `own_position` and `opponent_position` are missing in 50,754 rows each (28.53%). The two manager fields each lack 1,688 entries (0.95%). Both goal columns are complete.

<details>
<summary>View all 11 columns</summary>

| Column | Dtype | Non-null | Missing | Missing % | Distinct | Uniqueness % |
|---|---|---:|---:|---:|---:|---:|
| `game_id` | `int64` | 177,916 | 0 | 0 | 88,958 | 50.00 |
| `club_id` | `int64` | 177,916 | 0 | 0 | 3,274 | 1.84 |
| `own_goals` | `int64` | 177,916 | 0 | 0 | 18 | 0.01 |
| `own_position` | `float64` | 127,162 | 50,754 | 28.53 | 21 | 0.02 |
| `own_manager_name` | `str` | 176,228 | 1,688 | 0.95 | 7,031 | 3.99 |
| `opponent_id` | `int64` | 177,916 | 0 | 0 | 3,274 | 1.84 |
| `opponent_goals` | `int64` | 177,916 | 0 | 0 | 18 | 0.01 |
| `opponent_position` | `float64` | 127,162 | 50,754 | 28.53 | 21 | 0.02 |
| `opponent_manager_name` | `str` | 176,228 | 1,688 | 0.95 | 7,031 | 3.99 |
| `hosting` | `str` | 177,916 | 0 | 0 | 2 | 0.001124 |
| `is_win` | `int64` | 177,916 | 0 | 0 | 2 | 0.001124 |

</details>

### clubs

All 796 entries in `total_market_value` are missing. The other gaps are in `coach_name` (393), `foreigners_percentage` (60) and `average_age` (38). Pandas reads `net_transfer_record` as text.

**Existing manual checks from notebook Section 6.1**

- The notebook validated `club_id` as the primary key. All 796 values are present and distinct.
- The candidate reference from `domestic_competition_id` to `competitions.competition_id` matched 776 of 796 rows (97.49%). All 20 unmatched rows contain `COL1`.
- All 42 clubs with `squad_size` equal to zero have a `last_season` before 2025. Within this group, 38 have a missing `average_age` and four have a recorded age of zero.
- Deportivo Pereira is the only club with zero recorded `stadium_seats`. The reason for that value is unknown.

The [data dictionary](data_dictionary.md#21-clubs) gives the existing field descriptions and validation status.

<details>
<summary>View all 17 columns</summary>

| Column | Dtype | Non-null | Missing | Missing % | Distinct | Uniqueness % |
|---|---|---:|---:|---:|---:|---:|
| `club_id` | `int64` | 796 | 0 | 0 | 796 | 100 |
| `club_code` | `str` | 796 | 0 | 0 | 796 | 100 |
| `name` | `str` | 796 | 0 | 0 | 796 | 100 |
| `domestic_competition_id` | `str` | 796 | 0 | 0 | 32 | 4.02 |
| `total_market_value` | `float64` | 0 | 796 | 100 | 0 | — |
| `squad_size` | `int64` | 796 | 0 | 0 | 43 | 5.40 |
| `average_age` | `float64` | 758 | 38 | 4.77 | 84 | 11.08 |
| `foreigners_number` | `int64` | 796 | 0 | 0 | 33 | 4.15 |
| `foreigners_percentage` | `float64` | 736 | 60 | 7.54 | 279 | 37.91 |
| `national_team_players` | `int64` | 796 | 0 | 0 | 24 | 3.02 |
| `stadium_name` | `str` | 796 | 0 | 0 | 760 | 95.48 |
| `stadium_seats` | `int64` | 796 | 0 | 0 | 658 | 82.66 |
| `net_transfer_record` | `str` | 796 | 0 | 0 | 482 | 60.55 |
| `coach_name` | `str` | 403 | 393 | 49.37 | 395 | 98.01 |
| `last_season` | `int64` | 796 | 0 | 0 | 14 | 1.76 |
| `filename` | `str` | 796 | 0 | 0 | 14 | 1.76 |
| `url` | `str` | 796 | 0 | 0 | 796 | 100 |

</details>

### competitions

The 65 competition IDs are distinct, while `name` and `competition_code` each have 62 distinct values. `total_clubs` is missing in 15 rows. `country_name` and `domestic_league_code` each have 12 missing entries.

<details>
<summary>View all 11 columns</summary>

| Column | Dtype | Non-null | Missing | Missing % | Distinct | Uniqueness % |
|---|---|---:|---:|---:|---:|---:|
| `competition_id` | `str` | 65 | 0 | 0 | 65 | 100 |
| `competition_code` | `str` | 65 | 0 | 0 | 62 | 95.38 |
| `name` | `str` | 65 | 0 | 0 | 62 | 95.38 |
| `sub_type` | `str` | 65 | 0 | 0 | 16 | 24.62 |
| `type` | `str` | 65 | 0 | 0 | 5 | 7.69 |
| `country_id` | `int64` | 65 | 0 | 0 | 32 | 49.23 |
| `country_name` | `str` | 53 | 12 | 18.46 | 31 | 58.49 |
| `domestic_league_code` | `str` | 53 | 12 | 18.46 | 31 | 58.49 |
| `confederation` | `str` | 65 | 0 | 0 | 5 | 7.69 |
| `total_clubs` | `float64` | 50 | 15 | 23.08 | 7 | 14.00 |
| `url` | `str` | 65 | 0 | 0 | 65 | 100 |

</details>

### countries

All eight columns are complete across 124 rows. `country_id`, `country_name` and `country_code` each have 124 distinct values. The file contains four distinct `confederation` values.

<details>
<summary>View all 8 columns</summary>

| Column | Dtype | Non-null | Missing | Missing % | Distinct | Uniqueness % |
|---|---|---:|---:|---:|---:|---:|
| `country_id` | `int64` | 124 | 0 | 0 | 124 | 100 |
| `country_name` | `str` | 124 | 0 | 0 | 124 | 100 |
| `country_code` | `str` | 124 | 0 | 0 | 124 | 100 |
| `confederation` | `str` | 124 | 0 | 0 | 4 | 3.23 |
| `total_clubs` | `int64` | 124 | 0 | 0 | 14 | 11.29 |
| `total_players` | `int64` | 124 | 0 | 0 | 105 | 84.68 |
| `average_age` | `float64` | 124 | 0 | 0 | 46 | 37.10 |
| `url` | `str` | 124 | 0 | 0 | 124 | 100 |

</details>

### game_events

The file contains four event types. `player_assist_id` is missing in 85.23% of rows and `player_in_id` in 50.52%. Some event types may have no applicable assist or incoming player. The profile does not distinguish those cases from unrecorded information.

<details>
<summary>View all 11 columns</summary>

| Column | Dtype | Non-null | Missing | Missing % | Distinct | Uniqueness % |
|---|---|---:|---:|---:|---:|---:|
| `game_event_id` | `str` | 1,274,469 | 0 | 0 | 1,274,469 | 100 |
| `date` | `str` | 1,274,469 | 0 | 0 | 4,443 | 0.35 |
| `game_id` | `int64` | 1,274,469 | 0 | 0 | 88,813 | 6.97 |
| `minute` | `int64` | 1,274,469 | 0 | 0 | 121 | 0.009494 |
| `type` | `str` | 1,274,469 | 0 | 0 | 4 | 0.000314 |
| `club_id` | `int64` | 1,274,469 | 0 | 0 | 3,170 | 0.25 |
| `club_name` | `str` | 1,274,469 | 0 | 0 | 3,439 | 0.27 |
| `player_id` | `int64` | 1,274,469 | 0 | 0 | 74,555 | 5.85 |
| `description` | `str` | 1,181,312 | 93,157 | 7.31 | 8,930 | 0.76 |
| `player_in_id` | `float64` | 630,547 | 643,922 | 50.52 | 67,926 | 10.77 |
| `player_assist_id` | `float64` | 188,278 | 1,086,191 | 85.23 | 30,356 | 16.12 |

</details>

### game_lineups

This is the largest file by row count and estimated DataFrame memory. Only three `position` entries are missing. Pandas reads `number` as text, with 169 distinct values.

<details>
<summary>View all 10 columns</summary>

| Column | Dtype | Non-null | Missing | Missing % | Distinct | Uniqueness % |
|---|---|---:|---:|---:|---:|---:|
| `game_lineups_id` | `str` | 3,179,016 | 0 | 0 | 3,179,016 | 100 |
| `date` | `str` | 3,179,016 | 0 | 0 | 3,967 | 0.12 |
| `game_id` | `int64` | 3,179,016 | 0 | 0 | 81,197 | 2.55 |
| `player_id` | `int64` | 3,179,016 | 0 | 0 | 114,893 | 3.61 |
| `club_id` | `int64` | 3,179,016 | 0 | 0 | 3,144 | 0.10 |
| `player_name` | `str` | 3,179,016 | 0 | 0 | 111,045 | 3.49 |
| `type` | `str` | 3,179,016 | 0 | 0 | 2 | 0.000063 |
| `position` | `str` | 3,179,013 | 3 | 0.000094 | 18 | 0.000566 |
| `number` | `str` | 3,179,016 | 0 | 0 | 169 | 0.005316 |
| `team_captain` | `int64` | 3,179,016 | 0 | 0 | 2 | 0.000063 |

</details>

### games

Both score columns are complete. Each of `home_club_position` and `away_club_position` has 25,377 missing entries (28.53%). Attendance is recorded for 78,155 of 88,958 games. A calculation using observed attendance alone would exclude 10,803 games.

<details>
<summary>View all 23 columns</summary>

| Column | Dtype | Non-null | Missing | Missing % | Distinct | Uniqueness % |
|---|---|---:|---:|---:|---:|---:|
| `game_id` | `int64` | 88,958 | 0 | 0 | 88,958 | 100 |
| `competition_id` | `str` | 88,958 | 0 | 0 | 70 | 0.08 |
| `season` | `int64` | 88,958 | 0 | 0 | 18 | 0.02 |
| `round` | `str` | 88,958 | 0 | 0 | 128 | 0.14 |
| `date` | `str` | 88,958 | 0 | 0 | 4,445 | 5.00 |
| `home_club_id` | `int64` | 88,958 | 0 | 0 | 2,980 | 3.35 |
| `away_club_id` | `int64` | 88,958 | 0 | 0 | 2,634 | 2.96 |
| `home_club_goals` | `int64` | 88,958 | 0 | 0 | 16 | 0.02 |
| `away_club_goals` | `int64` | 88,958 | 0 | 0 | 18 | 0.02 |
| `home_club_position` | `float64` | 63,581 | 25,377 | 28.53 | 21 | 0.03 |
| `away_club_position` | `float64` | 63,581 | 25,377 | 28.53 | 21 | 0.03 |
| `home_club_manager_name` | `str` | 88,114 | 844 | 0.95 | 6,137 | 6.96 |
| `away_club_manager_name` | `str` | 88,114 | 844 | 0.95 | 5,756 | 6.53 |
| `stadium` | `str` | 88,716 | 242 | 0.27 | 2,968 | 3.35 |
| `attendance` | `float64` | 78,155 | 10,803 | 12.14 | 33,301 | 42.61 |
| `referee` | `str` | 88,280 | 678 | 0.76 | 3,135 | 3.55 |
| `url` | `str` | 88,958 | 0 | 0 | 88,958 | 100 |
| `home_club_formation` | `str` | 80,758 | 8,200 | 9.22 | 57 | 0.07 |
| `away_club_formation` | `str` | 80,885 | 8,073 | 9.08 | 68 | 0.08 |
| `home_club_name` | `str` | 88,872 | 86 | 0.10 | 2,901 | 3.26 |
| `away_club_name` | `str` | 88,922 | 36 | 0.04 | 2,600 | 2.92 |
| `aggregate` | `str` | 88,958 | 0 | 0 | 119 | 0.13 |
| `competition_type` | `str` | 87,744 | 1,214 | 1.36 | 5 | 0.005698 |

</details>

### national_teams

All 124 `coach_name` entries are missing. Pandas infers `float64` for this empty column, so its dtype gives no evidence about the format of a coach's name. `last_season` has one distinct value across all 124 rows.

<details>
<summary>View all 17 columns</summary>

| Column | Dtype | Non-null | Missing | Missing % | Distinct | Uniqueness % |
|---|---|---:|---:|---:|---:|---:|
| `national_team_id` | `int64` | 124 | 0 | 0 | 124 | 100 |
| `name` | `str` | 124 | 0 | 0 | 124 | 100 |
| `team_code` | `str` | 124 | 0 | 0 | 124 | 100 |
| `country_id` | `int64` | 124 | 0 | 0 | 124 | 100 |
| `country_name` | `str` | 124 | 0 | 0 | 124 | 100 |
| `country_code` | `str` | 124 | 0 | 0 | 124 | 100 |
| `confederation` | `str` | 123 | 1 | 0.81 | 6 | 4.88 |
| `team_image_url` | `str` | 124 | 0 | 0 | 124 | 100 |
| `squad_size` | `int64` | 124 | 0 | 0 | 12 | 9.68 |
| `average_age` | `float64` | 124 | 0 | 0 | 54 | 43.55 |
| `foreigners_number` | `int64` | 124 | 0 | 0 | 29 | 23.39 |
| `foreigners_percentage` | `float64` | 116 | 8 | 6.45 | 71 | 61.21 |
| `total_market_value` | `float64` | 120 | 4 | 3.23 | 120 | 100 |
| `coach_name` | `float64` | 0 | 124 | 100 | 0 | — |
| `fifa_ranking` | `int64` | 124 | 0 | 0 | 123 | 99.19 |
| `last_season` | `int64` | 124 | 0 | 0 | 1 | 0.81 |
| `url` | `str` | 124 | 0 | 0 | 124 | 100 |

</details>

### player_valuations

All 656,301 rows have a `player_id`, a `date` and a `market_value_in_eur`. The file covers 41,528 distinct player IDs and 5,749 distinct dates. Only `player_club_domestic_competition_id` has missing entries (92,973).

<details>
<summary>View all 6 columns</summary>

| Column | Dtype | Non-null | Missing | Missing % | Distinct | Uniqueness % |
|---|---|---:|---:|---:|---:|---:|
| `player_id` | `int64` | 656,301 | 0 | 0 | 41,528 | 6.33 |
| `date` | `str` | 656,301 | 0 | 0 | 5,749 | 0.88 |
| `market_value_in_eur` | `int64` | 656,301 | 0 | 0 | 426 | 0.06 |
| `current_club_name` | `str` | 656,301 | 0 | 0 | 8,055 | 1.23 |
| `current_club_id` | `int64` | 656,301 | 0 | 0 | 5,424 | 0.83 |
| `player_club_domestic_competition_id` | `str` | 563,328 | 92,973 | 14.17 | 32 | 0.005681 |

</details>

### players

Of 50,149 players, 3,260 have a recorded `current_national_team_id`. Both `international_caps` and `international_goals` have 30,793 missing values each. A missing entry alone cannot establish whether a player has ever represented a national team.

<details>
<summary>View all 26 columns</summary>

| Column | Dtype | Non-null | Missing | Missing % | Distinct | Uniqueness % |
|---|---|---:|---:|---:|---:|---:|
| `player_id` | `int64` | 50,149 | 0 | 0 | 50,149 | 100 |
| `first_name` | `str` | 46,985 | 3,164 | 6.31 | 10,800 | 22.99 |
| `last_name` | `str` | 50,149 | 0 | 0 | 33,876 | 67.55 |
| `name` | `str` | 50,149 | 0 | 0 | 48,825 | 97.36 |
| `last_season` | `int64` | 50,149 | 0 | 0 | 14 | 0.03 |
| `current_club_id` | `int64` | 50,149 | 0 | 0 | 1,852 | 3.69 |
| `player_code` | `str` | 50,149 | 0 | 0 | 48,738 | 97.19 |
| `country_of_birth` | `str` | 44,264 | 5,885 | 11.74 | 211 | 0.48 |
| `city_of_birth` | `str` | 44,541 | 5,608 | 11.18 | 12,335 | 27.69 |
| `country_of_citizenship` | `str` | 49,880 | 269 | 0.54 | 202 | 0.40 |
| `date_of_birth` | `str` | 50,100 | 49 | 0.10 | 10,359 | 20.68 |
| `sub_position` | `str` | 49,563 | 586 | 1.17 | 13 | 0.03 |
| `position` | `str` | 50,149 | 0 | 0 | 5 | 0.009970 |
| `foot` | `str` | 44,256 | 5,893 | 11.75 | 3 | 0.006779 |
| `height_in_cm` | `float64` | 45,784 | 4,365 | 8.70 | 58 | 0.13 |
| `contract_expiration_date` | `str` | 31,580 | 18,569 | 37.03 | 241 | 0.76 |
| `agent_name` | `str` | 26,853 | 23,296 | 46.45 | 3,954 | 14.72 |
| `image_url` | `str` | 50,149 | 0 | 0 | 41,061 | 81.88 |
| `international_caps` | `float64` | 19,356 | 30,793 | 61.40 | 159 | 0.82 |
| `international_goals` | `float64` | 19,356 | 30,793 | 61.40 | 68 | 0.35 |
| `current_national_team_id` | `float64` | 3,260 | 46,889 | 93.50 | 123 | 3.77 |
| `url` | `str` | 50,149 | 0 | 0 | 50,149 | 100 |
| `current_club_domestic_competition_id` | `str` | 47,163 | 2,986 | 5.95 | 32 | 0.07 |
| `current_club_name` | `str` | 47,163 | 2,986 | 5.95 | 793 | 1.68 |
| `market_value_in_eur` | `float64` | 41,528 | 8,621 | 17.19 | 121 | 0.29 |
| `highest_market_value_in_eur` | `float64` | 41,528 | 8,621 | 17.19 | 206 | 0.50 |

</details>

### transfers

Of 175,165 transfers, 113,639 have a recorded `transfer_fee` and 107,005 have a recorded `market_value_in_eur`. The two counts do not show how many rows contain both figures. A missing fee alone cannot establish that a transfer was free.

<details>
<summary>View all 10 columns</summary>

| Column | Dtype | Non-null | Missing | Missing % | Distinct | Uniqueness % |
|---|---|---:|---:|---:|---:|---:|
| `player_id` | `int64` | 175,165 | 0 | 0 | 23,379 | 13.35 |
| `transfer_date` | `str` | 175,165 | 0 | 0 | 5,634 | 3.22 |
| `transfer_season` | `str` | 175,165 | 0 | 0 | 35 | 0.02 |
| `from_club_id` | `int64` | 175,165 | 0 | 0 | 17,408 | 9.94 |
| `to_club_id` | `int64` | 175,165 | 0 | 0 | 13,208 | 7.54 |
| `from_club_name` | `str` | 175,165 | 0 | 0 | 18,285 | 10.44 |
| `to_club_name` | `str` | 175,165 | 0 | 0 | 14,086 | 8.04 |
| `transfer_fee` | `float64` | 113,639 | 61,526 | 35.12 | 1,503 | 1.32 |
| `market_value_in_eur` | `float64` | 107,005 | 68,160 | 38.91 | 191 | 0.18 |
| `player_name` | `str` | 175,165 | 0 | 0 | 23,036 | 13.15 |

</details>

## Reproduce the figures

Run the [data understanding notebook](../notebooks/01_data_understanding.ipynb) from the `notebooks/` directory with the project environment and the same snapshot. This report used Python 3.14.3 and pandas 3.1.2. Section 6.1 contains the manual club checks. Section 7 produces `dataset_summary` and `column_summary` for all 12 files.

Use these calls after running Section 7 to examine a single file.

```python
show_columns("transfers")
inspect_dataset("transfers", include_columns=False)
```

The first call shows the column profile. The second adds sample rows, dimensions, duplicate count, data types and descriptive statistics. Neither call writes to the CSV files.
