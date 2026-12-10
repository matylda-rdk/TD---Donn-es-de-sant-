"""Partie 5, cas 3 : calculer une feature. À lancer depuis partie5_modelisation/ : python cas3_feature.py

Pour chaque séjour, rehospit_30j vaut 1 si le même patient est réadmis dans les 30 jours
qui suivent la sortie, 0 sinon. Une valeur par séjour.
Piste : trier par patient et date d'admission, puis regarder l'admission suivante du même patient
(groupby + shift en pandas, LEAD en SQL).
"""
import pandas as pd


def rehospit_30j(sejours: pd.DataFrame) -> pd.DataFrame:
    """Renvoie les séjours avec une colonne rehospit_30j (0 ou 1)."""
    # COMPLÉTEZ
    ...


if __name__ == "__main__":
    sejours = pd.read_csv("data/sejours.csv", parse_dates=["date_admission", "date_sortie"], dayfirst=True)
    resultat = rehospit_30j(sejours)
    if resultat is None:
        raise SystemExit("[À FAIRE] rehospit_30j() ne renvoie rien : complétez-la.")
    print(resultat.to_string(index=False))
    assert len(resultat) == len(sejours), "Il faut exactement une ligne par séjour"
    assert set(resultat["rehospit_30j"].unique()) <= {0, 1}, "rehospit_30j vaut 0 ou 1"
    print("Question : dans quelle couche de l'architecture du cours range-t-on cette variable ?")
