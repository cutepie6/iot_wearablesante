"""
time_utils.py
-------------
Fonctions utilitaires pour la gestion du temps dans le projet IoT.
"""

from datetime import datetime, timezone, timedelta

def get_utc_timestamp():
    """
    Retourne le timestamp ISO 8601 en UTC avec 'Z' à la fin.
    
    Exemple : '2025-11-22T19:55:23.123Z'
    """
    return datetime.now(timezone.utc).isoformat(timespec='milliseconds').replace('+00:00', 'Z')


def convert_to_datetime(timestamp: str):
    """
    Convertit une chaîne ISO en objet datetime (UTC).
    
    Args:
        timestamp: string ISO 8601
    
    Returns:
        datetime.datetime en UTC
    """
    return datetime.fromisoformat(timestamp.replace('Z', '+00:00')).astimezone(timezone.utc)


def add_seconds(timestamp: str, seconds: int):
    """
    Ajoute des secondes à un timestamp ISO et retourne un nouveau timestamp ISO.
    
    Args:
        timestamp: string ISO 8601
        seconds: int, nombre de secondes à ajouter
    
    Returns:
        string ISO 8601 mis à jour
    """
    dt = convert_to_datetime(timestamp)
    new_dt = dt + timedelta(seconds=seconds)
    return new_dt.isoformat(timespec='milliseconds').replace('+00:00', 'Z')


def add_milliseconds(timestamp: str, ms: int):
    """
    Ajoute des millisecondes à un timestamp ISO.
    
    Args:
        timestamp: string ISO 8601
        ms: int, millisecondes à ajouter
    
    Returns:
        string ISO 8601 mis à jour
    """
    dt = convert_to_datetime(timestamp)
    new_dt = dt + timedelta(milliseconds=ms)
    return new_dt.isoformat(timespec='milliseconds').replace('+00:00', 'Z')
