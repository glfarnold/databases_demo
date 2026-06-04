from pymongo import MongoClient

#connect to MongoDB
client = MongoClient("mongodb://localhost:27017/")

db = client["mydb"]
collection = db["recipes"]

cappuccino_entry = {
    "id": "cappuccino",
    "name": "Cappuccino",
    "category": "Cappuccino",
    "time_minutes": 6,
    "servings": 1,
    "ingredients": [
      {
        "item": "Espresso",
        "amount": 1,
        "unit": "shots"
      },
      {
        "item": "Milk",
        "amount": 250,
        "unit": "ml"
      }
    ],
    "equipment": [
      "Espresso machine",
      "Milk pitcher",
      "Steam wand"
    ],
    "steps": [
      "Brew 1 espresso shots into a large cup.",
      "Steam milk to about 55�65�C (creamy foam).",
      "Pour steamed milk over the espresso, holding back a little foam, then finish with the remaining microfoam."
    ]
  }

collection.insert_one(cappuccino_entry)