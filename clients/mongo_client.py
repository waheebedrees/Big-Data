from pymongo import MongoClient


import os
import sys

sys.path.append(os.path.dirname(__file__))

uri = os.getenv("MONGO_URI", "mongodb://mongo:27017")
collections = os.getenv("MONGO_COLLECTIONS", 'exchange_rates')
db = os.getenv("MONGO_DB", 'currency_db')


def get_mongo_client(db=db, collections=collections):
    client = MongoClient(uri)
    db = client[db]

    collection = db[collections]
    return client,   collection


if __name__ == "__main__":
    collection = get_mongo_client()

    for doc in collection.find():
        print(doc)
