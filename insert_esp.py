from pymongo import MongoClient

#connect to MongoDB
client = MongoClient("mongodb://localhost:27017/")

db = client["mydb"]
collection = db["recipes"]

espresso_entry = {
    "id": "espresso",
    "name": "Espresso",
    "category": "Espresso",
    "time_minutes": 6,
    "servings": 1,
    "ingredients": [
      {
        "item": "Espresso",
        "amount": 1,
        "unit": "shots"
      }
    ],
    "equipment": [
      "Espresso machine"
    ],
    "steps": [
      "Brew 1 espresso shots into a large cup."
    ]
  }

collection.insert_one(espresso_entry)