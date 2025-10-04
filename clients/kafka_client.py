from kafka import KafkaProducer, KafkaConsumer
import json
import os
import sys


sys.path.append(os.path.dirname(__file__))


def get_kafka_producer(broker='localhost:9092'):
    producer = KafkaProducer(
        bootstrap_servers=broker,
        value_serializer=lambda v: json.dumps(v).encode('utf-8')

    )
    return producer


def get_kafka_consumer(topic='exchange_rates'):

    consumer = KafkaConsumer(
        topic,
        bootstrap_servers='localhost:9092',
        value_deserializer=lambda m: json.loads(m.decode('utf-8')),
        auto_offset_reset="earliest",
        enable_auto_commit=True,
        group_id="currency-consumers",
    )
    return consumer
