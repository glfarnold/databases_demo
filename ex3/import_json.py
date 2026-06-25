import json
from db_connector import get_client, MONGO_URI, DB_NAME

JSON_PATH = "recipes_array.json"
COLLECTION_NAME = "recipes"

with open(JSON_PATH, "r") as f:
    recipes = json.load(f)

client = get_client(MONGO_URI)
collection = client[DB_NAME][COLLECTION_NAME]

collection.drop()
collection.insert_many(recipes)

print(f"Inserted {len(recipes)} recipes")