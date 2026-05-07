import csv
from transactions import run_transaction

def import_csv(filepath, table, columns):
    with open(filepath, "r") as f:
        reader = csv.DictReader(f)
        queries = [
            (
                f"INSERT INTO {table} ({', '.join(columns)}) VALUES ({', '.join(['%s'] * len(columns))}) ON CONFLICT (email) DO NOTHING",
                tuple(row[col] for col in columns)
            )
            for row in reader
        ]
    run_transaction(queries)