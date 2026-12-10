# Spécifications du pipeline ETL – Forums Reddit santé

Binôme : ............................................

## 0. Paramètres de la fonction `etl()`
| Paramètre | Rôle | Valeur par défaut |
|---|---|---|
| `date_extraction` | | |
| `path_input` | | |
| `path_output` | | |
| `log_path` | | |

## 1. Extraction
- Fichiers lus : csv du dossier path_input/date_extraction/
- Colonnes ajoutées (et d'où viennent-elles) : 
  - forum : nom du fichier sans la date ni l'extension (weedDetox_2026-01-03.csv → weedDetox)
  - date_extraction : nom du dossier (2026-01-03)

- Anomalies à détecter (et niveau de log associé) : 
    - dossier de la date absent ERROR, on lève une exception et l'ETL s'arrête
  - fichier vide ou illisible WARN, fichier ignoré et on continue avec les autres
  - colonnes attendues manquantes WARN, fichier ignoré
  - noms de colonnes différents d'un forum à l'autre, corrigé à la transformation (INFO)



## 2. Transformation
| Règle | Pourquoi | Fonction pandas envisagée |
|---|---|---|
| Harmonisation des noms de colonnes | Les fichiers n'ont pas tous les mêmes noms (casse, espaces, synonymes), il faut pouvoir les concaténer | `df.columns.str.strip().str.lower()`, `df.rename(columns=...)` |
| Typage des dates et des compteurs | Les dates sont lues comme du texte et les compteurs peuvent contenir des valeurs non numériques ; sans typage on ne peut pas trier ni calculer | `pd.to_datetime(..., errors="coerce")`, `pd.to_numeric(..., errors="coerce").astype("Int64")` |
| Lignes rejetées | Sans `id_post`, ou avec une date invalide, un post ne peut pas être identifié ni fusionné | `df.dropna(subset=["id_post", ...])` + log WARN avec le nombre de lignes rejetées |
| Dé-duplication intra-extraction | Un même post peut apparaître deux fois dans une extraction, ce qui fausserait les comptes | `df.drop_duplicates(subset="id_post", keep="last")` |

## 3. Chargement (logique incrémentale)
- Fichier cible : path_output, un seul CSV cumulatif (créé s'il n'existe pas encore)
- Règle de fusion avec l'existant : on concatène l'existant et la nouvelle extraction, puis on dédoublonne sur `id_post`
- Quelle version garder quand un `id_post` existe déjà ? Pourquoi ? La plus récente (`date_extraction` la plus grande), parce que les compteurs (score, commentaires) évoluent dans le temps ; on garde donc l'état le plus à jour du post. Méthode : `sort_values("date_extraction")` puis `drop_duplicates("id_post", keep="last")`
- Que doit-il se passer si on relance deux fois la même date ? Rien ne doit changer : même nombre de posts, aucun doublon (ETL idempotent)


## 4. Logs
| Événement | Niveau | Message type |
|---|---|---|
| Début / fin de l'ETL | INFO | `Début de l'ETL pour 2026-01-06` / `Fin de l'ETL : 1234 posts au total (56 nouveaux)` |
| Dossier d'extraction absent | ERROR | `Dossier introuvable : ../data/2026-01-07` |
| Fichier illisible | WARN | `Fichier ignoré (illisible ou vide) : ../data/2026-01-06/forum_x.csv` |
| Aucune ligne nouvelle pour un forum | INFO | `Aucun nouveau post pour le forum forum_x` |


## 5. Jeu de test (`data_test/`)
- Cas couverts par chaque fichier : 
- Pièges repérés : 
- Résultat attendu après les 3 extractions (nombre de posts uniques, forums) : 

## 6. Fonctions
| Fonction | Entrée | Sortie | Fichier |
|---|---|---|---|
| `etl()` | | | `etl_pipeline.py` |
| `extract_data()`, `transform_data()`, `load_data()` | | | `etl_functions.py` |
| `get_logger()` | | | `log_functions.py` |
