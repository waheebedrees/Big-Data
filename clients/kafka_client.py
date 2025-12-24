from kafka import KafkaProducer, KafkaConsumer
import json
import os
import sys


sys.path.append(os.path.dirname(__file__))
broker = os.getenv("KAFKA_BROKER", "broker:9092")
topic = os.getenv("topic", "exchange_rates")


def get_kafka_producer(broker=broker):
    producer = KafkaProducer(
        bootstrap_servers=broker,
        value_serializer=lambda v: json.dumps(v).encode('utf-8')

    )
    return producer


def get_kafka_consumer(topic=topic):

    consumer = KafkaConsumer(
        topic,
        bootstrap_servers='localhost:9092',
        value_deserializer=lambda m: json.loads(m.decode('utf-8')),
        auto_offset_reset="earliest",
        enable_auto_commit=True,
        group_id="currency-consumers",
    )
    return consumer
