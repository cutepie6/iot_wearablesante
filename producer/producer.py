"""
producer.py
-----------
Kafka Producer pour envoyer les messages simulés d’un dispositif IoT.
"""

import yaml
import time
from kafka import KafkaProducer
from .build_message import build_kafka_message


def load_config(config_path: str = "config/producer_config.yaml"):
    """Charge le fichier YAML de configuration"""
    with open(config_path, "r") as f:
        return yaml.safe_load(f)


def create_producer(config):
    """Crée un KafkaProducer basé sur la configuration"""
    producer = KafkaProducer(
        bootstrap_servers=config["kafka"]["bootstrap_servers"],
        value_serializer=lambda v: v.encode("utf-8"),
        key_serializer=lambda v: v.encode("utf-8") if v else None
    )
    return producer


def start_producing():
    """Boucle d’envoi des messages simulés vers Kafka"""

    # Charger config
    config = load_config()

    topic = config["kafka"]["topic"]
    athletes = config["producer_settings"]["athletes"]
    delay = config["producer_settings"]["send_interval_seconds"]


    producer = create_producer(config)

    print(f"[INFO] Kafka Producer démarré → topic: {topic}")

    try:
        while True:
            for device_id in athletes:
                message = build_kafka_message(device_id=device_id)

                # Envoi à Kafka
                producer.send(
                    topic,
                    key=device_id,       # clé = id du device (important pour partitionnement)
                    value=message
                )

            print(f"[SENT] {message}")

    except KeyboardInterrupt:
        print("\n[STOP] Arrêt manuel du Producer.")

    finally:
        producer.flush()
        producer.close()
        print("[INFO] Producer fermé.")


if __name__ == "__main__":
    start_producing()
