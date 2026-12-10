"""Pipeline ETL incrémental des forums Reddit : la fonction etl() orchestre les étapes."""
from pathlib import Path

from etl_functions import extract_data, load_data, transform_data
from log_functions import get_logger


def etl(date_extraction: str, path_input: str = "../data", path_output: str = "output",
        log_path: str = "log/etl.log") -> dict:
    logger = get_logger(log_path)

    # 1. Log : démarrage de l'ETL
    logger.info(f"Début de l'ETL pour {date_extraction}")

    # 2. Extraction : extract_data(Path(path_input) / date_extraction, date_extraction, logger)
    try:
        df, lignes_lues = extract_data(Path(path_input) / date_extraction, date_extraction, logger)
    except FileNotFoundError as e:
        logger.error(str(e))
        return {"statut": "échec", "nouvelles_lignes": 0}
    logger.info(f"{len(df)} ligne(s) lue(s) dans {len(lignes_lues)} fichier(s)")

    # 3. Transformation : transform_data(...)
    df = transform_data(df)
    logger.info(f"{len(df)} post(s) valides après transformation")

    # 4. Chargement : load_data(..., Path(path_output) / "posts_reddit.csv")
    nouveaux = load_data(df, Path(path_output) / "posts_reddit.csv")

    # 5. WARN pour chaque forum qui n'apporte aucune ligne nouvelle
    for forum in lignes_lues:
        if nouveaux.get(forum, 0) == 0:
            logger.warning(f"Aucune ligne nouvelle pour le forum {forum}")

    # 6. Log : fin de l'ETL avec le nombre de nouvelles lignes
    nb_nouvelles = sum(nouveaux.values())
    logger.info(f"Fin de l'ETL pour {date_extraction} : {nb_nouvelles} nouvelle(s) ligne(s)")

    # Partie 3 : tout encapsuler dans try / except / finally, et écrire
    #            output/chargement.csv et output/historique_chargement.csv
    return {"statut": "succès", "nouvelles_lignes": nb_nouvelles, "par_forum": nouveaux}
