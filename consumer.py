import json
import os
import sys
from dotenv import load_dotenv

sys.path.append(os.path.dirname(__file__))
from clients.kafka_client import get_kafka_consumer

load_dotenv()
consumer = get_kafka_consumer(topic=os.environ['TOPIC'])
for message in consumer:
    print(message.value)
