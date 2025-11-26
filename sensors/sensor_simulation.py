import os
import random
import yaml
from datetime import datetime


class SensorSimulator:
    """
    Simulates athlete physiological sensors:
    - Heart Rate
    - Body Temperature
    - Blood Oxygen
    - Step Count
    - Systolic Pressure
    - Diastolic Pressure
    """

    def __init__(self, config_path=None):
        if config_path is None:
            # construit le chemin absolu par rapport à ce fichier
            config_path = os.path.join(os.path.dirname(__file__), "..", "config", "producer_config.yaml")
        
        with open(config_path, "r") as f:
            self.config = yaml.safe_load(f)

        self.sensor_cfg = self.config["sensor_settings"]

        # Track step count for each athlete
        self.step_counters = {
            athlete: 0 for athlete in self.config["producer_settings"]["athletes"]
        }

    # ----- Sensor Simulation Methods ----- #

    def simulate_heart_rate(self):
        return int(random.uniform(
            self.sensor_cfg["heart_rate"]["min"],
            self.sensor_cfg["heart_rate"]["max"]
        ))

    def simulate_body_temperature(self):
        return round(random.uniform(
            self.sensor_cfg["body_temperature"]["min"],
            self.sensor_cfg["body_temperature"]["max"]
        ), 2)

    def simulate_blood_oxygen(self):
        return int(random.uniform(
            self.sensor_cfg["blood_oxygen"]["min"],
            self.sensor_cfg["blood_oxygen"]["max"]
        ))

    def simulate_step_count(self, athlete_id):
        increment = random.randint(0, self.sensor_cfg["step_count"]["max_increment"])
        self.step_counters[athlete_id] += increment
        return self.step_counters[athlete_id]

    def simulate_systolic(self):
        return int(random.uniform(
            self.sensor_cfg["systolic"]["min"],
            self.sensor_cfg["systolic"]["max"]
        ))

    def simulate_diastolic(self):
        return int(random.uniform(
            self.sensor_cfg["diastolic"]["min"],
            self.sensor_cfg["diastolic"]["max"]
        ))

    # ----- Main Data Builder ----- #

    def generate_sensor_packet(self, athlete_id: str):
        """
        Build a JSON-like dict containing all simulated sensor values.
        """

        packet = {
            "athlete_id": athlete_id,
            "timestamp": datetime.utcnow().isoformat() + "Z",

            "Heart_Rate": self.simulate_heart_rate(),
            "Body_Temperature": self.simulate_body_temperature(),
            "Blood_Oxygen": self.simulate_blood_oxygen(),
            "Step_Count": self.simulate_step_count(athlete_id),
            "Systolic": self.simulate_systolic(),
            "Diastolic": self.simulate_diastolic()
        }

        return packet
