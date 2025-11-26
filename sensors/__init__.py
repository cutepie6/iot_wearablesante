"""
Sensor simulation package.
Contains modules for generating synthetic sensor data
and detecting anomalies for the athlete health IoT system.
"""

from .sensor_simulation import SensorSimulator
from .anomalies import detect_anomalies

__all__ = ["SensorSimulator", "detect_anomalies"]
