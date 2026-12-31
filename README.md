# NutriCheck — Projet Python (DS2 ECUEF132)

Application console simple en Python qui recherche un aliment via l'API **Open Food Facts**, affiche ses **calories pour 100g** et un **avis santé** (selon le Nutri-Score), l'enregistre dans un fichier JSON et permet de le supprimer.

## Structure du projet

```text
nutricheck_simple/
├── api.py             # Accès à l'API Open Food Facts (Search-a-licious)
├── storage.py         # Lecture et écriture de data/aliments.json
├── main.py            # Programme principal et menu console
├── data/
│   └── aliments.json  # Collection d'aliments d'exemple
├── requirements.txt   # Dépendance (requests)
├── journal_de_bord.md # Journal de bord de l'équipe
├── declaration_ia.md  # Déclaration obligatoire d'usage de l'IA
└── README.md          # Ce fichier
```

## API utilisée

- **URL** : `https://search.openfoodfacts.org/search` (gratuite, sans clé API).
- Envoie un `User-Agent` simple pour respecter les bonnes pratiques d'Open Food Facts.

## Installation et lancement

```bash
pip install -r requirements.txt
python main.py
```

## Fonctionnalités

1. **Afficher ma collection** : voir les aliments enregistrés, leurs calories et un avis simple.
2. **Rechercher (API) et ajouter** : taper le nom d'un aliment/repas, voir les résultats et choisir lequel sauvegarder.
3. **Supprimer un aliment** : retirer un aliment de la collection (et sauvegarder automatiquement).
0. **Quitter**.

## Gestion des erreurs

- Pas de connexion, timeout ou erreur HTTP (ex. `503`) : message clair sans planter.
- Aliment introuvable : message explicite et retour au menu.
- Saisie invalide ou numéro hors plage : contrôle avant exécution.
- Fichier JSON absent ou corrompu : démarrage avec une liste vide.
