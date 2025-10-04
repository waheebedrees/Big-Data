from pymongo import MongoClient


import os
import sys

sys.path.append(os.path.dirname(__file__))


def get_mongo_client(db='currency_db', collections='exchange_rates'):
    uri = "mongodb://localhost:27017"
    client = MongoClient(uri)
    db = client[db]

    collection = db[collections]
    return client,   collection


if __name__ == "__main__":

    collection = get_mongo_client()

    for doc in collection.find():
        print(doc)
