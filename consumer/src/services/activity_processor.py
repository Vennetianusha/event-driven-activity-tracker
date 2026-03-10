from pymongo import MongoClient
import os
import datetime

DATABASE_URL = os.getenv(
    "DATABASE_URL",
    "mongodb://user:password@localhost:27017/activity_db?authSource=admin"
)

client = MongoClient(DATABASE_URL)

db = client["activity_db"]
collection = db["activities"]


def process_activity(activity):

    activity["processedAt"] = datetime.datetime.utcnow()

    collection.insert_one(activity)

    print("Activity stored in MongoDB:", activity)