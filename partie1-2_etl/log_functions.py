"""Journalisation du pipeline.

Format attendu d'une ligne :
    [2026-12-10 14:42:07] [INFO] Début de l'ETL pour 2026-01-06
Chaque ligne est AJOUTÉE au fichier log_path ET affichée en console.
"""
import logging
from pathlib import Path

logging.addLevelName(logging.WARNING, "WARN")  # le cours parle de WARN, pas de WARNING

FORMAT = "[%(asctime)s] [%(levelname)s] %(message)s"
DATEFMT = "%Y-%m-%d %H:%M:%S"


def get_logger(log_path: str, level: int = logging.INFO) -> logging.Logger:
    """Renvoie un logger qui écrit dans log_path (mode ajout) et dans la console.

    Utilisation : logger.info(...), logger.warning(...), logger.error(...)
    """
    Path(log_path).parent.mkdir(parents=True, exist_ok=True)
    logger = logging.getLogger(f"etl.{Path(log_path).resolve()}")
    logger.setLevel(level)
    logger.propagate = False
    if not logger.handlers:  # sinon chaque appel à etl() ajouterait des handlers en double
        # COMPLÉTEZ : créer un logging.FileHandler(log_path, encoding="utf-8")
        #             et un logging.StreamHandler(), leur appliquer
        #             logging.Formatter(FORMAT, DATEFMT), puis les ajouter au logger
        formatter = logging.Formatter(FORMAT, DATEFMT)

        fichier = logging.FileHandler(log_path, mode="a", encoding="utf-8")
        fichier.setFormatter(formatter)

        console = logging.StreamHandler()
        console.setFormatter(formatter)

        logger.addHandler(fichier)
        logger.addHandler(console)
    return logger