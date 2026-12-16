# Football Analytics

A football data analytics portfolio project using Transfermarkt
datasets, Python, SQL, and data visualization.

## Project Status

In Progress - Data Understanding

## BigQuery ingestion

Target `football-analytics-517914.football_raw` in `asia-southeast2` (Jakarta).
The loader expects the 6 July 2026 snapshot under
`Transfermrkt Football (6 July 26)/`. Each CSV stem becomes a table name.
The following figures describe local files. Cloud validation is pending.

| Table | Bytes | Rows | Columns | Import considerations |
|---|---:|---:|---:|---|
| appearances | 198,398,405 | 1,894,350 | 13 | Two missing player names |
| club_games | 14,748,080 | 177,916 | 11 | Positions and managers can be empty |
| clubs | 208,374 | 796 | 17 | Empty total_market_value, formatted net_transfer_record |
| competitions | 12,247 | 65 | 11 | Missing country, league and club count fields |
| countries | 15,058 | 124 | 8 | No empty fields detected |
| game_events | 179,098,694 | 1,274,469 | 11 | Sparse assist and substitution IDs |
| game_lineups | 415,978,884 | 3,179,016 | 10 | Mixed numeric and text values in number |
| games | 28,965,132 | 88,958 | 23 | Missing positions and attendance |
| national_teams | 32,980 | 124 | 17 | Entire coach_name column empty |
| player_valuations | 39,647,280 | 656,301 | 6 | Missing domestic competition IDs |
| players | 19,624,138 | 50,149 | 26 | Gaps in international caps and goals |
| transfers | 18,112,063 | 175,165 | 10 | Missing fees and valuations |

See the [column names and inferred Pandas types](docs/data_understanding_findings.md).
All 163 raw fields use nullable STRING to preserve text formatting and avoid
type guessing. CSV quoting is parsed and empty string fields use BigQuery's
default CSV string handling. The script performs no cleaning or deduplication.

### Windows setup

Install the [Google Cloud CLI](https://cloud.google.com/sdk/docs/install#windows).
Use an account with BigQuery job creation permission in the project and
dataset metadata, table metadata, creation and write access on football_raw.
Keep credentials outside the repository. Run from the project root in PowerShell.

```powershell
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
gcloud auth login
gcloud auth application-default login
.\.venv\Scripts\python.exe scripts\ingest.py local
.\.venv\Scripts\python.exe scripts\ingest.py check
```

The Python client uses Application Default Credentials. The bq command is
optional. Local mode checks file names, UTF-8 CSV syntax, header uniqueness,
record widths and snapshot counts (7,497,433 rows). It prints SHA-256 hashes.
Check mode also reads the dataset location and reports existing target tables.
Resolve access or location errors before uploading. The script never creates a dataset.

### Load and verify

```powershell
.\.venv\Scripts\python.exe scripts\ingest.py upload
.\.venv\Scripts\python.exe scripts\ingest.py validate
```

Upload rechecks each source hash before loading, skips the header and allows
zero bad records. Existing targets receive read-only checks. WRITE_EMPTY
prevents appending to or replacing populated tables. Run one loader at a time.
Each file has its own job. If interrupted, check the printed job ID in BigQuery
before rerunning. Completed tables are skipped on retry.

For new loads the job output count must match the source. Validation compares
table row counts and ordered field names, types and modes with the source
headers and raw schema. A mismatch exits with an error and leaves tables
untouched. Matching counts and schemas alone cannot prove cell-level equality
or establish the origin of an existing table.
