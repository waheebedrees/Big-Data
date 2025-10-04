import json
import os
import sys
from dotenv import load_dotenv
import time
sys.path.append(os.path.dirname(__file__))

load_dotenv()

from clients.kafka_client import  get_kafka_producer
from clients.mongo_client import get_mongo_client
from api.exchangers_api import get_exchange_rates


producer = get_kafka_producer()
_ ,collection = get_mongo_client()





while True:
    try:
        rates = get_exchange_rates()
        collection.insert_many(rates)
        for rate in rates:
            rate_to_send = {k: v for k, v in rate.items() if k != "_id"}
            producer.send(os.environ['TOPIC'], rate_to_send)
        producer.flush()
        time.sleep(120)  
    
    except KeyboardInterrupt:
        pass
    
    
    
    
