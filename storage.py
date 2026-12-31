import json
from pathlib import Path

FICHIER_DONNEES = Path(__file__).resolve().parent / "data" / "aliments.json"


def charger_aliments():
    """Charge la liste des aliments depuis data/aliments.json."""
    if not FICHIER_DONNEES.exists():
        return []

    try:
        with FICHIER_DONNEES.open("r", encoding="utf-8") as f:
            donnees = json.load(f)
        if isinstance(donnees, list):
            return donnees
        return []
    except (json.JSONDecodeError, OSError):
        print("Avertissement : fichier JSON illisible, démarrage avec une liste vide.")
        return []


def sauvegarder_aliments(aliments):
    """Enregistre la liste des aliments dans data/aliments.json."""
    try:
        FICHIER_DONNEES.parent.mkdir(parents=True, exist_ok=True)
        with FICHIER_DONNEES.open("w", encoding="utf-8") as f:
            json.dump(aliments, f, ensure_ascii=False, indent=2)
        return True
    except OSError as err:
        print(f"Erreur lors de la sauvegarde : {err}")
        return False
