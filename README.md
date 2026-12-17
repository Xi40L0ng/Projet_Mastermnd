# Mastermind

Le jeu Mastermind en deux versions : une version web jouable dans le navigateur et la version console d'origine en Python.

**▶ Jouer en ligne : https://xi40l0ng.github.io/Projet_Mastermnd/**

## Version web (`index.html`)

- Plateau cliquable : on choisit les couleurs dans la palette, puis on valide
- Pions noirs pour les couleurs bien placées, pions blancs pour les couleurs mal placées
- Réglages : de 3 à 8 couleurs, de 2 à 8 pions, de 3 à 20 essais, avec ou sans répétitions, avec ou sans aide
- Aide : affiche les pions bien placés et masque les autres (`[ * | b | * | * ]`)
- Jouable au clavier : initiale de la couleur, `Retour arrière`, `Entrée`
- Statistiques et réglages enregistrés dans le navigateur
- Un seul fichier HTML, sans dépendance ni build

## Version console (`Mastermind.py`)

```bash
python Mastermind.py               # lancer le jeu
python -m doctest -v Mastermind.py # lancer les tests
```

Le menu propose la version de base, la version avec aide et une version personnalisée (alphabet, taille, répétitions, aide).

## Calcul des mal placés

Pour chaque couleur, on prend le minimum entre son nombre d'occurrences dans l'essai et dans le code secret. On additionne ces minimums, puis on retire les bien placés :

```python
communs = sum((Counter(essai) & Counter(secret)).values())
mal_places = communs - bien_places
```

Ce calcul reste juste quand le code contient des répétitions. Par exemple, `bbbb` contre `jjoj` donne 0 mal placé.

## Publier sur GitHub Pages

Settings → Pages → Source : *Deploy from a branch* → branche `main`, dossier `/ (root)`.
