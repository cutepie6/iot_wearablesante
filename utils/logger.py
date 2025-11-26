"""
logger.py
---------
Fichier utilitaire pour créer un logger centralisé.
Peut être utilisé dans tous les modules du projet.
"""

import logging
import sys

def get_logger(name: str, level: str = "INFO"):
    """
    Crée et retourne un logger configuré.
    
    Args:
        name: nom du logger (souvent __name__)
        level: niveau de logging ("DEBUG", "INFO", "WARNING", "ERROR", "CRITICAL")
    
    Returns:
        logging.Logger
    """

    logger = logging.getLogger(name)

    # Eviter la duplication si logger déjà configuré
    if not logger.handlers:
        logger.setLevel(getattr(logging, level.upper(), logging.INFO))

        # Formatter lisible
        formatter = logging.Formatter(
            '[%(asctime)s] [%(levelname)s] [%(name)s] %(message)s',
            datefmt='%Y-%m-%d %H:%M:%S'
        )

        # Handler console
        ch = logging.StreamHandler(sys.stdout)
        ch.setLevel(getattr(logging, level.upper(), logging.INFO))
        ch.setFormatter(formatter)

        logger.addHandler(ch)

        # Optionnel : désactiver propagation pour éviter duplication
        logger.propagate = False

    return logger
