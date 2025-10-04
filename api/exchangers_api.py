from pymongo import MongoClient
import time
import requests
import os
import sys
from dotenv import load_dotenv

sys.path.append(os.path.dirname(__file__))
load_dotenv(override=True)


def get_exchange_rates():
    url = f"https://api.exchangerate.host/live?access_key={os.environ['API_KEY']}"
    response = requests.get(url)
    data = response.json()
    usd_rate = data['quotes']['USDYER']
    sar_rate = data['quotes']['USDSAR']
    return [
        {"pair": "USD/YER", "rate": usd_rate, "timestamp": time.time()},
        {"pair": "SAR/YER", "rate": sar_rate, "timestamp": time.time()}
    ]
