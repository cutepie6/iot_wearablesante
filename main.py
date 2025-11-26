"""
main.py
-------
Point d'entrée de la partie 'capteurs simulés + Kafka Producer'.
Gère simplement la fréquence d'envoi et démarre le producer.
"""

import time
from producer.producer import start_producing


if __name__ == "__main__":
    print("🚀 Démarrage du système de simulation IoT + Kafka Producer...")
    start_producing()
