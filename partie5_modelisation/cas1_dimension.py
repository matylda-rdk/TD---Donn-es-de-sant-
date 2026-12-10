"""Partie 5, cas 1 : alimenter une dimension. À lancer depuis partie5_modelisation/ : python cas1_dimension.py

La dimension medicament de l'entrepôt a déjà des identifiants (id_medicament) auxquels des faits renvoient.
Le flux du jour contient des médicaments connus, des doublons et des nouveautés.
Objectif : ajouter les nouveautés sans doublon, sans jamais modifier un identifiant existant.
"""
import pandas as pd


def inserer_nouveautes(dimension: pd.DataFrame, flux: pd.DataFrame) -> pd.DataFrame:
    """Renvoie la dimension complétée (colonnes id_medicament, intitule, code).

    Étapes attendues : dédoublonner le flux, repérer les codes absents de la dimension,
    leur attribuer un identifiant qui suit le plus grand identifiant existant, concaténer.
    """
    # COMPLÉTEZ
    ...


if __name__ == "__main__":
    dimension = pd.read_csv("data/medicament_dimension.csv")
    flux = pd.read_csv("data/medicament_flux.csv")
    resultat = inserer_nouveautes(dimension, flux)
    if resultat is None:
        raise SystemExit("[À FAIRE] inserer_nouveautes() ne renvoie rien : complétez-la.")
    print(resultat.to_string(index=False))
    # Contrôles : aucun doublon de code, les 4 identifiants d'origine inchangés
    assert not resultat["code"].duplicated().any(), "Doublon de code dans la dimension"
    assert resultat.merge(dimension, on=["id_medicament", "intitule", "code"]).shape[0] == len(dimension), \
        "Un identifiant existant a changé"
    print("Contrôles passés : quel identifiant ont reçu Med E et Med F ?")
