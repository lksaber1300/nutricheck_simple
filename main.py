from api import rechercher_aliment
from storage import charger_aliments, sauvegarder_aliments


def evaluer_aliment(aliment):
    """Donne un avis simple selon le Nutri-Score ou les calories."""
    score = str(aliment.get("nutriscore", "inconnu")).lower()
    if score in ("a", "b"):
        return f"Bon choix (Nutri-Score {score.upper()})"
    if score == "c":
        return "Moyen (Nutri-Score C)"
    if score in ("d", "e"):
        return f"À limiter (Nutri-Score {score.upper()})"

    calories = aliment.get("calories_100g")
    if isinstance(calories, (int, float)):
        if calories < 100:
            return "Peu calorique (bon choix)"
        if calories <= 250:
            return "Calories modérées"
        return "Assez calorique (à limiter)"

    return "Non évalué"


def afficher_un_aliment(numero, aliment):
    nom = aliment.get("nom", "Inconnu")
    marque = aliment.get("marque", "Inconnue")
    calories = aliment.get("calories_100g")
    kcal_texte = f"{calories} kcal / 100g" if isinstance(calories, (int, float)) else "non renseigné"
    avis = evaluer_aliment(aliment)
    print(f"  {numero}. {nom} ({marque})")
    print(f"     Calories : {kcal_texte} | Avis : {avis}")


def afficher_collection(aliments):
    print("\n--- Ma collection ---")
    if not aliments:
        print("Ta collection est vide.")
        return
    for i, aliment in enumerate(aliments, start=1):
        afficher_un_aliment(i, aliment)


def chercher_et_ajouter(aliments):
    nom = input("\nNom de l'aliment / repas : ").strip()
    if not nom:
        print("Saisie vide.")
        return

    print("Recherche en cours...")
    resultats, erreur = rechercher_aliment(nom, limite=5)
    if erreur:
        print(f"Erreur : {erreur}")
        return

    print(f"\n{len(resultats)} résultat(s) trouvé(s) :")
    for i, prod in enumerate(resultats, start=1):
        afficher_un_aliment(i, prod)

    choix = input("\nNuméro à ajouter dans la collection (Entrée pour annuler) : ").strip()
    if not choix:
        print("Annulé.")
        return
    if not choix.isdigit():
        print("Saisie invalide : entre un numéro.")
        return

    index = int(choix) - 1
    if index < 0 or index >= len(resultats):
        print("Numéro invalide.")
        return

    produit = resultats[index]
    aliments.append(produit)
    if sauvegarder_aliments(aliments):
        print(f"« {produit['nom']} » ajouté dans ta collection !")


def supprimer_aliment(aliments):
    print("\n--- Supprimer un aliment ---")
    if not aliments:
        print("Ta collection est vide.")
        return

    for i, aliment in enumerate(aliments, start=1):
        print(f"  {i}. {aliment.get('nom', 'Inconnu')}")

    choix = input("Numéro à supprimer (Entrée pour annuler) : ").strip()
    if not choix:
        print("Annulé.")
        return
    if not choix.isdigit():
        print("Saisie invalide : entre un numéro.")
        return

    index = int(choix) - 1
    if index < 0 or index >= len(aliments):
        print("Numéro invalide.")
        return

    retire = aliments.pop(index)
    if sauvegarder_aliments(aliments):
        print(f"« {retire.get('nom', 'Aliment')} » supprimé.")


def main():
    aliments = charger_aliments()
    print(f"Bienvenue dans NutriCheck ({len(aliments)} aliment(s) enregistré(s))")

    while True:
        print("\n=== NutriCheck ===")
        print("1. Afficher ma collection (avec calories et avis)")
        print("2. Rechercher un aliment (API) et l'ajouter")
        print("3. Supprimer un aliment")
        print("0. Quitter")

        choix = input("Votre choix : ").strip()
        if choix == "1":
            afficher_collection(aliments)
        elif choix == "2":
            chercher_et_ajouter(aliments)
        elif choix == "3":
            supprimer_aliment(aliments)
        elif choix == "0":
            print("Au revoir !")
            break
        else:
            print("Choix invalide. Tape 0, 1, 2 ou 3.")


if __name__ == "__main__":
    main()
