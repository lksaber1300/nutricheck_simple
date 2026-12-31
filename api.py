import requests

API_URL = "https://search.openfoodfacts.org/search"
HEADERS = {"User-Agent": "NutriCheckDS2/1.0 (projet-etudiant)"}


def rechercher_aliment(nom, limite=5):
    """Cherche un aliment sur Open Food Facts (Search-a-licious).

    Retourne (liste_produits, message_erreur).
    """
    nom = nom.strip()
    if not nom:
        return [], "Le nom de l'aliment ne peut pas être vide."

    params = {
        "q": nom,
        "page_size": limite,
        "fields": "product_name,brands,nutriments,nutriscore_grade,nutrition_grades",
    }

    try:
        reponse = requests.get(API_URL, params=params, headers=HEADERS, timeout=10)
        reponse.raise_for_status()
        donnees = reponse.json()
    except requests.exceptions.ConnectionError:
        return [], "Pas de connexion Internet."
    except requests.exceptions.Timeout:
        return [], "Le serveur met trop de temps à répondre."
    except requests.exceptions.HTTPError as err:
        return [], f"Erreur HTTP de l'API : {err}"
    except ValueError:
        return [], "Réponse JSON invalide."
    except requests.exceptions.RequestException as err:
        return [], f"Erreur réseau : {err}"

    produits_bruts = donnees.get("hits", donnees.get("products", []))
    resultats = []

    for item in produits_bruts:
        nom_produit = str(item.get("product_name") or "").strip()
        if not nom_produit:
            continue

        nutriments = item.get("nutriments") or {}
        calories = nutriments.get("energy-kcal_100g")
        if calories is None:
            energie_kj = nutriments.get("energy_100g")
            if isinstance(energie_kj, (int, float)):
                calories = round(energie_kj / 4.184, 1)
        elif isinstance(calories, (int, float)):
            calories = round(float(calories), 1)
        else:
            calories = None

        nutriscore = str(item.get("nutriscore_grade") or item.get("nutrition_grades") or "").strip().lower()
        if nutriscore not in ("a", "b", "c", "d", "e"):
            nutriscore = "inconnu"

        marque_brute = item.get("brands")
        if isinstance(marque_brute, list):
            marque = ", ".join(str(m) for m in marque_brute if m) or "Inconnue"
        else:
            marque = str(marque_brute or "Inconnue").strip() or "Inconnue"

        resultats.append({
            "nom": nom_produit,
            "marque": marque,
            "calories_100g": calories,
            "nutriscore": nutriscore,
        })

    if not resultats:
        return [], f"Aucun aliment trouvé pour « {nom} »."

    return resultats, None
