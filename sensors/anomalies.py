import os
import yaml


class AnomalyDetector:
    """
    Detects physiological anomalies based on sensor thresholds.
    Loads thresholds from producer_config.yaml.
    """

    def __init__(self, config_path=None):
        if config_path is None:
            # chemin relatif basé sur ce fichier
            config_path = os.path.join(os.path.dirname(__file__), "..", "config", "producer_config.yaml")
        
        with open(config_path, "r") as f:
            self.config = yaml.safe_load(f)

        # récupérer les seuils correctement
        self.thresholds = self.config["anomalies"]

    def detect(self, data: dict):
        """
        Returns:
            (bool, str or None)
            - True + anomaly_type if anomaly detected
            - False + None otherwise
        """

        # Tachycardia
        if data["Heart_Rate"] > self.thresholds["tachycardia_threshold"]:
            return True, "tachycardia"

        # Hyperthermia (fever)
        if data["Body_Temperature"] > self.thresholds["hyperthermia_threshold"]:
            return True, "hyperthermia"

        # Hypoxia (low oxygen)
        if data["Blood_Oxygen"] < self.thresholds["hypoxia_threshold"]:
            return True, "hypoxia"

        # Hypertension
        if (data["Systolic"] > self.thresholds["hypertension_systolic_threshold"] or 
                data["Diastolic"] > self.thresholds["hypertension_diastolic_threshold"]):
            return True, "hypertension"

        return False, None


# Helper function (utilisé par build_message.py)
def detect_anomalies(data, config_path=None):
    """
    Convenience function used by producer.
    """
    detector = AnomalyDetector(config_path)
    return detector.detect(data)
