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


def transform_data(df: pd.DataFrame) -> pd.DataFrame:
    """Nettoie une extraction :
    1. noms de colonnes en minuscules, sans espace
    2. date_heure_post en date-heure (pd.to_datetime, errors="coerce")
    3. suppression des lignes sans id_post ou sans date
    4. compteurs en entiers (pd.to_numeric(...).astype("Int64"))
    5. dédoublonnage sur id_post en gardant l'extraction la plus récente
    """
    # COMPLÉTEZ
    return df


def load_data(df: pd.DataFrame, fichier_sortie: Path) -> dict:
    """Fusionne avec posts_reddit.csv s'il existe, dédoublonne sur id_post, réécrit le fichier.

    Renvoie {forum: nombre de posts NOUVEAUX}.
    Question : quand un id_post existe déjà, quelle ligne gardez-vous ?
    """
    # COMPLÉTEZ
