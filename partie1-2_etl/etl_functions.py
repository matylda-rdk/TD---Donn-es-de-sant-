"""Fonctions d'extraction, de transformation et de chargement.

Une fonction = un rôle. Chacune se teste seule dans une console Python.
"""
from pathlib import Path

import pandas as pd

COLONNES_OBLIGATOIRES = {"id_post", "date_heure_post"}
COLONNES_ENTIERES = ["nb_commentaires", "nb_reactions"]


def nom_forum(fichier: Path) -> str:
    """'ADHD_2026-01-06.csv' -> 'ADHD' ; 'forum1.csv' -> 'forum1'."""
    # COMPLÉTEZ (indice : Path.stem)
    stem = Path(fichier).stem
    morceaux = stem.rsplit("_", 1)
    # on n'enlève la fin que si c'est bien une date AAAA-MM-JJ
    if len(morceaux) == 2 and re.fullmatch(r"\d{4}-\d{2}-\d{2}", morceaux[1]):
        return morceaux[0]
    return stem


def extract_data(dossier: Path, date_extraction: str, logger) -> tuple[pd.DataFrame, dict]:
    """Lit tous les CSV d'une extraction.

    Renvoie (données empilées avec les colonnes forum et date_extraction,
             {forum: nombre de lignes lues}).
    - dossier absent            -> lever une exception (l'appelant journalise en ERROR)
    - aucun fichier             -> WARN
    - fichier illisible / incomplet -> WARN, on passe au suivant
    Indice : pd.read_csv(..., dtype={"id_post": str}) ; que faire du séparateur ';' ?
    """
    # COMPLÉTEZ
    dossier = Path(dossier)
    if not dossier.is_dir():
        raise FileNotFoundError(f"Dossier d'extraction introuvable : {dossier}")

    fichiers = sorted(dossier.glob("*.csv"))
    if not fichiers:
        logger.warning(f"Aucun fichier CSV dans {dossier}")
        return pd.DataFrame(), {}

    morceaux = []
    lignes_lues = {}
    for fichier in fichiers:
        forum = nom_forum(fichier)
        try:
            # séparateur : on regarde la 1re ligne (certains fichiers sont en ';')
            with open(fichier, encoding="utf-8") as f:
                entete = f.readline()
            sep = ";" if entete.count(";") > entete.count(",") else ","
            # tout en texte : id_post garde ses 0 en tête, les types sont faits dans transform
            df = pd.read_csv(fichier, sep=sep, dtype=str, encoding="utf-8")
        except Exception as e:
            logger.warning(f"Fichier illisible, ignoré : {fichier.name} ({e})")
            continue

        df = nettoyer_colonnes(df)
        manquantes = COLONNES_OBLIGATOIRES - set(df.columns)
        if manquantes:
            logger.warning(f"Fichier incomplet, ignoré : {fichier.name} "
                           f"(colonnes manquantes : {', '.join(sorted(manquantes))})")
            continue

        df["forum"] = forum
        df["date_extraction"] = date_extraction
        morceaux.append(df)
        lignes_lues[forum] = lignes_lues.get(forum, 0) + len(df)

    if not morceaux:
        return pd.DataFrame(), lignes_lues
    return pd.concat(morceaux, ignore_index=True), lignes_lues


def transform_data(df: pd.DataFrame) -> pd.DataFrame:
    """Nettoie une extraction :
    1. noms de colonnes en minuscules, sans espace
    2. date_heure_post en date-heure (pd.to_datetime, errors="coerce")
    3. suppression des lignes sans id_post ou sans date
    4. compteurs en entiers (pd.to_numeric(...).astype("Int64"))
    5. dédoublonnage sur id_post en gardant l'extraction la plus récente
    """
    # COMPLÉTEZ
    if df.empty:
        return df
    df = nettoyer_colonnes(df.copy())

    # 2. dates
    df["date_heure_post"] = pd.to_datetime(df["date_heure_post"], errors="coerce")

    # 3. lignes rejetées : id_post vide / manquant ou date non convertible
    df["id_post"] = df["id_post"].str.strip()
    df = df[df["id_post"].notna() & (df["id_post"] != "") & df["date_heure_post"].notna()]

    # 4. compteurs
    for col in COLONNES_ENTIERES:
        if col in df.columns:
            df[col] = pd.to_numeric(df[col], errors="coerce").astype("Int64")

    # 5. dédoublonnage : tri stable par date d'extraction, on garde la dernière
    df = df.sort_values("date_extraction", kind="stable")
    df = df.drop_duplicates(subset="id_post", keep="last")
    return df.reset_index(drop=True)


def load_data(df: pd.DataFrame, fichier_sortie: Path) -> dict:
    """Fusionne avec posts_reddit.csv s'il existe, dédoublonne sur id_post, réécrit le fichier.

    Renvoie {forum: nombre de posts NOUVEAUX}.
    Question : quand un id_post existe déjà, quelle ligne gardez-vous ?
    """
    # COMPLÉTEZ
    fichier_sortie = Path(fichier_sortie)
    if df.empty:
        return {}

    if fichier_sortie.exists():
        existant = pd.read_csv(fichier_sortie, dtype={"id_post": str})
        ids_existants = set(existant["id_post"])
    else:
        existant = None
        ids_existants = set()

    # posts nouveaux = id_post jamais vus dans le fichier
    nouveaux = df[~df["id_post"].isin(ids_existants)]
    nb_nouveaux = {forum: 0 for forum in df["forum"].unique()}
    nb_nouveaux.update(nouveaux.groupby("forum").size().to_dict())

    if existant is None:
        total = df
    else:
        total = pd.concat([existant, df], ignore_index=True)
    # tri par date d'extraction : si on recharge une vieille date, la version récente reste
    total = total.sort_values("date_extraction", kind="stable")
    total = total.drop_duplicates(subset="id_post", keep="last")

    fichier_sortie.parent.mkdir(parents=True, exist_ok=True)
    total.to_csv(fichier_sortie, index=False)
    return nb_nouveaux
