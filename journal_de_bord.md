# Journal de bord — NutriCheck (DS2 ECUEF132)

## 1. Qui a fait quoi
- **[saber]** : `api.py` (appels API Open Food Facts et gestion des erreurs réseau).
- **[saber]** : `storage.py` (lecture/écriture JSON) et `data/aliments.json`.
- **[saber]** : `main.py` (menu console, affichage, ajout, suppression) et tests.
- **[saber]** : `README.md`, dépôt GitHub et capture du graphe Git.

## 2. Difficultés rencontrées et solutions
- **Erreur HTTP 503 sur l'ancienne API** : `503 Server Error: Service Temporarily Unavailable` avec `world.openfoodfacts.org/cgi/search.pl`.  
  *Cause* : l'ancien endpoint de recherche subit souvent des surcharges / indisponibilités.  
  *Solution* : migration vers la nouvelle API `https://search.openfoodfacts.org/search` (paramètre `q` et clé `hits`).
- **Exécution depuis le mauvais dossier** : `can't open file '...\data\main.py'`.  
  *Cause* : terminal VS Code ouvert dans le sous-dossier `data/`.  
  *Solution* : ouverture du dossier racine du projet (`cd ..` puis `python main.py`).
- **Calories en kJ au lieu de kcal** : certains produits n'ont pas `energy-kcal_100g`.  
  *Solution* : conversion de secours `energy_100g / 4.184`.

## 3. Nos choix techniques
- **3 fichiers simples** (`api.py`, `storage.py`, `main.py`) : structure demandée, facile à lire et à expliquer.
- **JSON** : pratique pour sauvegarder des listes de dictionnaires Python avec des nombres et des valeurs nulles.
- **API Open Food Facts** : gratuite, sans clé, et fournit les calories + le Nutri-Score.

## 4. Ce que nous ajouterions avec plus de temps
- Calculer le total calorique d'un repas complet selon le poids en grammes.
- Ajouter une recherche locale dans la collection et des statistiques simples.
