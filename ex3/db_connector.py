from datetime import date, datetime
 
from pymongo import MongoClient
from collections import Counter

import matplotlib.pyplot as plt
 
MONGO_URI = "mongodb://localhost:27017/"
DB_NAME = "cafe"
SALES_COLLECTION = "sales"
RECIPES_COLLECTION = "recipes"


def get_client(mongo_uri: str = MONGO_URI) -> MongoClient:
    client = MongoClient(mongo_uri)
    print(f"[db_connector] Connected to MongoDB at '{mongo_uri}'.")
    return client

def get_all_dates(mongo_uri: str = MONGO_URI,
                  db_name: str = DB_NAME,
                  collection_name: str = SALES_COLLECTION) -> list[date]:
    client = get_client(mongo_uri)
    collection = client[db_name][collection_name]

    pipeline = [
        {"$group": {"_id": "$Date"}},
        {"$sort": {"_id": 1}},
    ]

    results = collection.aggregate(pipeline)

    dates =[]

    for doc in results:
        raw = doc["_id"]
        if isinstance(raw, datetime):
            dates.append(raw.date())
        elif isinstance(raw, date):
            dates.append(raw)
        elif isinstance(raw, str):
            dates.append(date.fromisoformat(raw))
        else:
            print(f"[db_connector] WARNING: Unrecognised date format '{raw}' ({type(raw).__name__}), skipping.")
 
    print(f"[db_connector] Found {len(dates)} distinct dates in '{collection_name}'.")

    return dates

def get_coffees_sold_on_date(day: date, collection) -> list[tuple[str, int]]:
    start = datetime(day.year, day.month, day.day)
    end   = datetime(day.year, day.month, day.day, 23, 59, 59, 999999)

    pipeline = [
        {"$match": {"Date": {"$gte": start, "$lte": end}}},
        {"$group": {"_id": "$coffee_name", "count": {"$sum": 1}}},
        {"$sort": {"_id": 1}},
    ]

    results = collection.aggregate(pipeline)
    return [(doc["_id"], doc["count"]) for doc in results]



def get_ingredients_needed_on_date(
        day: date,
        mongo_uri: str = MONGO_URI,
        db_name: str = DB_NAME,
        sales_colection_name: str = SALES_COLLECTION,
        recipes_collection_name: str = RECIPES_COLLECTION,
) -> dict[str, int]:
    client = get_client(mongo_uri)

    sales = client[db_name][sales_colection_name]
    recipes = client[db_name][recipes_collection_name]

    coffees_sold = get_coffees_sold_on_date(day, sales)

    ingredients_needed = Counter()

    for coffee, amount in coffees_sold:
        recipe = recipes.find_one(
            {"name": coffee}
        )

        if recipe is None:
            print(f"[db_connector]: No recipe found for '{coffee}'")
            continue

        for ingredient in recipe["ingredients"]:
            ingredients_needed[ingredient["item"]] += (
                ingredient["amount"] * amount
            )
        
    return dict(ingredients_needed)

def get_ingredient_needed_on_date(
        day: date,
        ingredient_name: str,
        client: MongoClient,
        mongo_uri: str = MONGO_URI,
        db_name: str = DB_NAME,
        sales_colection_name: str = SALES_COLLECTION,
        recipes_collection_name: str = RECIPES_COLLECTION,
) -> int:
    sales = client[db_name][sales_colection_name]
    recipes = client[db_name][recipes_collection_name]

    coffees_sold = get_coffees_sold_on_date(day, sales)

    amount = 0

    for coffee, amount_sold in coffees_sold:
        recipe = recipes.find_one(
            {"name": coffee}
        )

        if recipe is None:
            print(f"[db_connector]: No recipe found for '{coffee}'")
            continue

        for ingredient in recipe["ingredients"]:
            if ingredient["item"].lower() == ingredient_name.lower():
                amount += (
                    ingredient["amount"] * amount_sold
                )
    
    return amount

def plot_ingredient(
        name_ingredient: str
):
    client = get_client(MONGO_URI)

    dates = get_all_dates()

    amounts = [
        get_ingredient_needed_on_date(day, name_ingredient, client)
        for day in dates
    ]

    plt.figure(figsize=(12, 6))
    plt.plot(dates, amounts)

    plt.title(f"Daily usage of {name_ingredient}")
    plt.xlabel("Date")
    plt.ylabel("Amount used")
    plt.grid(True)

    plt.tight_layout()
    plt.show()

if __name__ == '__main__':
    plot_ingredient("milk")
    
