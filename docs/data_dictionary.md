# Football Analytics - Data Dictionary

## 1. Overview

This document describes the structure, attributes, data types,
keys, and data quality observations of the Transfermarkt datasets.

- Data Source: Transfermarkt
- Dataset Snapshot: 6 July 2026
- Total Datasets: 12

## 2. Dataset Dictionary

### 2.1 Clubs

**File Name:** clubs.csv

**Description:** Contains club-level information, including club
identity, squad characteristics, stadium information, and
transfer-related attributes.

**Total Records:** 796

**Total Columns:** 17

**Data Granularity:** One row represents one football club.

**Primary Key:** club_id

**Foreign Key Candidate:** domestic_competition_id

| Column Name | Data Type | Description | Key | Contains Null |
|---|---|---|---|---|
| club_id | int64 | Unique identifier for each club | PK | No |
| club_code | str | Club identifier in text format | - | No |
| name | str | Official or recorded club name | - | No |
| domestic_competition_id | str | Identifier of the domestic competition | FK* | No |
| total_market_value | float64 | Total market value of the club squad | - | Yes |
| squad_size | int64 | Number of players in the squad | - | No |
| average_age | float64 | Average age of squad members | - | Yes |
| foreigners_number | int64 | Number of foreign players | - | No |
| foreigners_percentage | float64 | Percentage of foreign players | - | Yes |
| national_team_players | int64 | Number of national team players | - | No |
| stadium_name | str | Name of the club stadium | - | No |
| stadium_seats | int64 | Stadium seating capacity | - | No |
| net_transfer_record | str | Recorded net transfer balance | - | No |
| coach_name | str | Name of the recorded club coach | - | Yes |
| last_season | int64 | Last recorded season in the dataset | - | No |
| filename | str | Original source file path | - | No |
| url | str | Transfermarkt club profile URL | - | No |

#### Relationships

| Foreign Key | Referenced Table | Referenced Column | Cardinality |
|---|---|---|---|
| domestic_competition_id | competitions | competition_id | N:1 |

#### Data Quality Notes

- No duplicate records were found.
- Primary key uniqueness and completeness: 100%.
- total_market_value contains 100% missing values.
- coach_name contains 49.37% missing values.
- foreigners_percentage contains 7.54% missing values.
- average_age contains 4.77% missing values.
- 42 clubs have a squad size of zero.
- 4 clubs have an average age of zero.
- 1 club has a stadium capacity of zero.
- 20 records have unmatched foreign key values (COL1).

#### Validation Status

- Primary Key: Validated
- Foreign Key: Candidate, with referential integrity issues
- Relationship: Proposed many-to-one (N:1)
- Data Cleaning: Pending

*Column descriptions are preliminary interpretations based on
the available dataset structure.*