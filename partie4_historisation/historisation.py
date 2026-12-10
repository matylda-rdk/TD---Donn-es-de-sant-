"""Historisation des posts en SCD type 2.

Chaque version d'un post porte : version, date_debut_validite,
date_fin_validite (vide = version en cours) et is_current.
"""
from pathlib import Path

import pandas as pd

COLONNES_METIER = ["titre", "auteur", "texte", "categorie",
                   "nb_commentaires", "nb_reactions", "date_heure_post"]
COLONNES_VERSION = ["version", "date_debut_validite", "date_fin_validite", "is_current"]


def has_changed(nouveau: pd.Series, ancien: pd.Series) -> bool:
    """Vrai si au moins une colonne métier diffère (deux valeurs manquantes sont égales)."""
    # COMPLÉTEZ
    ...


def create_new_version(post: pd.Series, version: int, date_extraction: str) -> dict:
    # COMPLÉTEZ
    ...


def close_version(historique: pd.DataFrame, index, date_fin: str) -> None:
    # COMPLÉTEZ
    ...


def get_current_version(historique: pd.DataFrame, id_post: str):
    """Renvoie (index, ligne) de la version en cours, ou (None, None)."""
    # COMPLÉTEZ
    ...


def historiser_batch(nouveaux: pd.DataFrame, historique: pd.DataFrame, date_extraction: str) -> pd.DataFrame:
    """Intègre une extraction :
    - post inconnu           -> version 1
    - post inchangé          -> rien
    - post modifié           -> fermer la version courante, créer la suivante
    Un post absent n'est PAS fermé : il peut réapparaître."""
    # COMPLÉTEZ
    ...


def etat_a_date(historique: pd.DataFrame, date: str) -> pd.DataFrame:
    """Photographie de la table telle qu'elle était à une date donnée."""
    # COMPLÉTEZ
    ...


if __name__ == "__main__":
    hist = pd.DataFrame(columns=["id_post", *COLONNES_METIER, *COLONNES_VERSION])
    for dossier in sorted(Path("data_test").iterdir()):
        for fichier in dossier.glob("*.csv"):
            hist = historiser_batch(pd.read_csv(fichier, dtype={"id_post": str}), hist, dossier.name)
            if hist is None:
                raise SystemExit("[À FAIRE] historiser_batch() ne renvoie rien : complétez-la "
                                 "(elle doit renvoyer l'historique mis à jour).")
    hist["is_current"] = hist["is_current"].astype(bool)
    Path("output").mkdir(exist_ok=True)
    hist.to_csv("output/posts_historises.csv", index=False)

    # Contrôles attendus (voir le sujet) :
    #   10 versions au total, 5 versions en cours,
    #   post_3 version 2 valide du 2020-01-02 au 2020-01-03, post_4 : 1 seule version
    print(hist.groupby("id_post")["version"].max())
    # COMPLÉTEZ : nb de réactions de post_3 le 2020-01-02 avec etat_a_date()
