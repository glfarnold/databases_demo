from pymongo import MongoClient

#connect to MongoDB
client = MongoClient("mongodb://localhost:27017/")

db = client["mydb"]
collection = db["recipes"]

recipe = collection.find_one({"name": "Cappuccino"})

if(recipe):
    print("Recipe for Americano with Milk:")
    for ingredient in recipe.get("ingredients", []):
        item = ingredient["item"]
        amount = ingredient["amount"]
        unit = ingredient["unit"]

        print(f"- {amount} {unit} of {item}")
else:
    print("Recipe not found")

