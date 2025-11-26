"""
build_message.py
-----------------
Construit le message final JSON envoyé vers Kafka :
- Génère les valeurs simulées
- Ajoute les anomalies si détectées
- Structure un message propre pour Kafka
"""

import json
from datetime import datetime
from sensors.sensor_simulation import SensorSimulator
from sensors.anomalies import detect_anomalies
# créer une instance du simulateur
simulator = SensorSimulator()

def build_kafka_message(device_id: str = "athlete_001") -> str:
    """
    Construit un message JSON final contenant :
    - device_id
    - timestamp ISO
    - sensor_readings
    - anomalies (si existantes)

    Retourne : string JSON
    """

    # 1. valeurs simulées  
    sensor_data = simulator.generate_sensor_packet(device_id)

    # 2. détection anomalies
    anomalies = detect_anomalies(sensor_data)

    # 3. construction message
    message = {
        "device_id": device_id,
        "timestamp": datetime.utcnow().isoformat(),
        "sensor_readings": sensor_data,
        "anomalies": anomalies if anomalies else None
    }

    # 4. retour JSON formaté
    return json.dumps(message, ensure_ascii=False)
