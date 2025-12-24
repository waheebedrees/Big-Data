### Big Data – Event-Driven Streaming System

This project implements an **event-driven data processing pipeline** built with **Apache Kafka, MongoDB, and Python**, fully containerized using **Docker Compose**.

The system is designed to simulate real-world **streaming workloads**, where producers publish structured events to Kafka topics, consumers process and persist the data into MongoDB, and analytics tools can access the stored data for further insights.

Key engineering highlights include:

* Kafka running in **KRaft mode** (without Zookeeper)
* Message serialization using JSON
* Consumer groups and offset management
* Container-native service communication via Docker networks
* Environment-based configuration for portability and deployment readiness

This project demonstrates practical experience with **big data streaming architectures**, **microservice-style communication**, and **containerized system design**.
---