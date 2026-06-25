"""
import_csv.py
------------
One-time script to import Coffee_sales.csv into MongoDB.
Run this before anything else in the pipeline.

Target collection: `sales`
"""

import pandas as pd
from pymongo import MongoClient, ASCENDING
from db_connector import get_client, MONGO_URI, DB_NAME

CSV_PATH = "Coffee_sales.csv"
COLLECTION_NAME = "sales"


def import_csv(
    csv_path: str = CSV_PATH,
    mongo_uri: str = MONGO_URI,
    db_name: str = DB_NAME,
    collection_name: str = COLLECTION_NAME,
) -> None:
    """
    Read the CSV and insert all rows into the MongoDB sales collection.

    Drops and recreates the collection on each run, so it is safe
    to re-run if the CSV changes.

    Args:
        csv_path:         Path to Coffee_sales.csv.
        mongo_uri:        MongoDB connection string.
        db_name:          Target database name.
        collection_name:  Target collection name.
    """
    print(f"[import_csv] Reading '{csv_path}'...")

    df = pd.read_csv(
        csv_path,
        dtype={
            "hour_of_day":  int,
            "cash_type":    str,
            "money":        float,
            "coffee_name":  str,
            "Time_of_Day":  str,
            "Weekday":      str,
            "Month_name":   str,
            "Weekdaysort":  int,
            "Monthsort":    int,
        },
        parse_dates=["Date"],   # parsed to datetime
    )

    # Store Date as a proper datetime object and Time as a plain string
    df["Date"] = pd.to_datetime(df["Date"])
    df["Time"] = df["Time"].astype(str)

    print(f"[import_csv] {len(df)} rows loaded. Date range: {df['Date'].min().date()} → {df['Date'].max().date()}")

    records = df.to_dict(orient="records")

    client = get_client(mongo_uri)
    collection = client[db_name][collection_name]

    # Drop existing data so re-runs are clean
    collection.drop()
    print(f"[import_csv] Dropped existing '{collection_name}' collection.")

    collection.insert_many(records)
    print(f"[import_csv] Inserted {len(records)} documents into '{collection_name}'.")

    # Indexes for the queries used in db_connector.py
    collection.create_index([("Date", ASCENDING)])
    collection.create_index([("Date", ASCENDING), ("coffee_name", ASCENDING)])
    print("[import_csv] Indexes created on 'Date' and 'Date + coffee_name'.")

    print("[import_csv] Import complete.")


if __name__ == "__main__":
    import sys
    csv_path = sys.argv[1] if len(sys.argv) > 1 else CSV_PATH
    import_csv(csv_path=csv_path)