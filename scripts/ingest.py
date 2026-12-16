"""Inspect the July snapshot and optionally load it into BigQuery."""

import argparse
import csv
import hashlib
from pathlib import Path

from google.api_core.exceptions import NotFound
from google.auth.exceptions import DefaultCredentialsError
from google.cloud import bigquery

PROJECT = "football-analytics-517914"
DATASET = f"{PROJECT}.football_raw"
REGION = "asia-southeast2"
SOURCE = Path(__file__).resolve().parents[1] / "Transfermrkt Football (6 July 26)"
EXPECTED = {
    "appearances": 1894350, "club_games": 177916, "clubs": 796,
    "competitions": 65, "countries": 124, "game_events": 1274469,
    "game_lineups": 3179016, "games": 88958, "national_teams": 124,
    "player_valuations": 656301, "players": 50149, "transfers": 175165,
}


def inspect_file(path):
    with path.open(encoding="utf-8-sig", newline="") as stream:
        reader = csv.reader(stream, strict=True)
        columns = next(reader, [])
        if not columns or len(set(c.lower() for c in columns)) != len(columns):
            raise ValueError(f"{path.name}: empty or duplicate header")
        count = 0
        for count, row in enumerate(reader, 1):
            if len(row) != len(columns):
                raise ValueError(f"{path.name}: invalid width at record {count}")
    if count != EXPECTED[path.stem]:
        raise ValueError(f"{path.name}: unexpected row count {count}")
    with path.open("rb") as stream:
        digest = hashlib.file_digest(stream, "sha256").hexdigest()
    print(f"{path.name}: {path.stat().st_size:,} bytes, {count:,} rows, "
          f"{len(columns)} columns, SHA256 {digest}")
    return columns, digest


def load(client, path, columns, digest):
    target = f"{DATASET}.{path.stem}"
    config = bigquery.LoadJobConfig(
        source_format="CSV", encoding="UTF-8", skip_leading_rows=1,
        schema=[bigquery.SchemaField(name, "STRING") for name in columns],
        autodetect=False, allow_quoted_newlines=True, max_bad_records=0,
        allow_jagged_rows=False, ignore_unknown_values=False,
        write_disposition="WRITE_EMPTY",
    )
    with path.open("rb") as stream:
        if hashlib.file_digest(stream, "sha256").hexdigest() != digest:
            raise ValueError(f"{path.name}: changed after inspection")
        stream.seek(0)
        job = client.load_table_from_file(
            stream, target, job_config=config, location=REGION,
            job_id_prefix=f"football_{path.stem}_{digest[:12]}_",
        )
        print(f"{target}: job {job.job_id}", flush=True)
        job.result()
    if job.output_rows != EXPECTED[path.stem] or job.errors:
        raise RuntimeError(f"{target}: check load job {job.job_id}")


def run_cloud(files, mode):
    client = bigquery.Client(project=PROJECT, location=REGION)
    dataset = client.get_dataset(DATASET)
    if dataset.location.lower() != REGION:
        raise ValueError(f"Unexpected dataset location: {dataset.location}")
    print(f"Connected to {DATASET} in {dataset.location}")
    existing = set()
    for path in files:
        try:
            client.get_table(f"{DATASET}.{path.stem}")
        except NotFound:
            continue
        existing.add(path.stem)
    print("Existing targets:", sorted(existing))
    if mode == "check":
        return

    failures = []
    for path, (columns, digest) in files.items():
        name = path.stem
        if name not in existing:
            if mode == "validate":
                failures.append(f"{name}: missing")
                continue
            load(client, path, columns, digest)
        else:
            print(f"{name}: existing table, read-only validation")
        table = client.get_table(f"{DATASET}.{name}")
        actual = [(field.name, field.field_type, field.mode) for field in table.schema]
        expected = [(column, "STRING", "NULLABLE") for column in columns]
        if table.table_type != "TABLE" or table.num_rows != EXPECTED[name] or actual != expected:
            failures.append(f"{name}: rows={table.num_rows}, schema match={actual == expected}")
        else:
            print(f"{name}: verified {table.num_rows:,} rows and {len(columns)} fields")
    if failures:
        raise RuntimeError("\n".join(failures))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("mode", nargs="?", default="local",
                        choices=["local", "check", "upload", "validate"])
    mode = parser.parse_args().mode
    paths = sorted(SOURCE.glob("*.csv"))
    if len(paths) != len(EXPECTED) or {p.stem for p in paths} != set(EXPECTED):
        raise SystemExit("Expected the 12 July snapshot CSV files.")
    files = {path: inspect_file(path) for path in paths}
    if mode != "local":
        try:
            run_cloud(files, mode)
        except DefaultCredentialsError:
            raise SystemExit("Missing ADC. Run gcloud auth application-default login.") from None


if __name__ == "__main__":
    main()
