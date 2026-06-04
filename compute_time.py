import csv
import pymongo
from collections import Counter

def get_coffees_sold_on_day(csv_path: str, date: str) -> list[tuple[str, int]]:
    """
    Returns a list of (coffee_name, occurrences) tuples for a given day.
    date format: 'YYYY-MM-DD'
    """

    counter = Counter()
    with open(csv_path, newline='', encoding='utf-8') as f:
        reader = csv.DictReader(f)
        for row in reader:
            if row['Date'].strip() == date:
                counter[row['coffee_name'].strip()] += 1

    return list(counter.items())

def get_time_for_recipe(coffee: str, collection) -> int | None:
    """
    Return the time for a given recipe from the db
    """

    recipe = collection.find_one({"name": {"$regex": f"^{coffee}$", "$options": "i"}})
    return recipe["time_minutes"] if recipe else None

def calc_coffee_time_per_day(coffees: list[tuple[str, int]], collection) -> int:
    """
    Returns the total amount of time to produce all the  coffee in the given list
    assuming the production times given in a db collection for coffee recipes
    """
    
    time = 0
    for tuple in coffees:
        coffee_time = get_time_for_recipe(tuple[0], collection) * tuple[1]
        time += coffee_time
    print(time, "\n")
    return time

def get_average_production_time(csv_path: str, collection) -> float:
    with open(csv_path, newline='', encoding='utf-8') as f:
        dates = {row['Date'].strip() for row in csv.DictReader(f)}
    
    total_time = 0
    for date in sorted(dates):
        total_time += calc_coffee_time_per_day(get_coffees_sold_on_day(csv_path, date), collection)

    return total_time / len(dates)

if __name__ == '__main__':
    client = pymongo.MongoClient("mongodb://localhost:27017/")
    collection = client["mydb"]["recipes"]
    print(get_average_production_time('./data/Coffe_sales.csv', collection))

    
