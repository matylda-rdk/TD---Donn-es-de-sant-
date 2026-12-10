# Données du TD

Huit extractions quotidiennes (du 2026-01-03 au 2026-01-10) des derniers posts publics de sept forums
Reddit consacrés à la santé : `addiction`, `ADHD`, `BPD`, `mentalhealth`, `stopbullying`, `weedDetox`, `zoloft`.
Un dossier par date, un fichier CSV par forum (`<forum>_<date>.csv`).

**Pseudonymisation.** La colonne `auteur` a été remplacée par un pseudonyme stable (`auteur_00001`, …) :
un même auteur garde le même pseudonyme dans tous les fichiers. Les autres colonnes sont celles de la source.

**Usage.** Ces posts traitent de sujets sensibles (santé mentale, addictions). Ils servent uniquement à
l'exercice : on ne les rediffuse pas en dehors du TD et on ne cherche pas à identifier leurs auteurs.

| Colonne | Contenu |
|---|---|
| `id_post` | identifiant Reddit du post (clé métier, à lire comme du texte) |
| `titre`, `texte` | contenu du post (`texte` souvent vide) |
| `auteur` | pseudonyme |
| `categorie` | étiquette du forum, `[NA]` si aucune |
| `nb_commentaires`, `nb_reactions` | compteurs au moment de l'extraction |
| `date_heure_post` | date et heure de publication (UTC) |
