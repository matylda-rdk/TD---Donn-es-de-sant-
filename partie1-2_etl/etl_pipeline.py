"""Pipeline ETL incrémental des forums Reddit : la fonction etl() orchestre les étapes."""
from pathlib import Path

from etl_functions import extract_data, load_data, transform_data
from log_functions import get_logger


def etl(date_extraction: str, path_input: str = "../data", path_output: str = "output",
        log_path: str = "log/etl.log") -> dict:
    logger = get_logger(log_path)

    # 1. Log : démarrage de l'ETL

    # 2. Extraction : extract_data(Path(path_input) / date_extraction, date_extraction, logger)

    # 3. Transformation : transform_data(...)

    # 4. Chargement : load_data(..., Path(path_output) / "posts_reddit.csv")

    # 5. WARN pour chaque forum qui n'apporte aucune ligne nouvelle

    # 6. Log : fin de l'ETL avec le nombre de nouvelles lignes

    # Partie 3 : tout encapsuler dans try / except / finally, et écrire
    #            output/chargement.csv et output/historique_chargement.csv

    return {"statut": "succès", "nouvelles_lignes": 0}  # COMPLÉTEZ
