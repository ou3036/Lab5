
import csv
import logging


# 1. Configuration du logger

logging.basicConfig(
    filename="erreurs.log",
    level=logging.ERROR,
    format="%(asctime)s - %(levelname)s - %(message)s",
    encoding="utf-8"
)

logger = logging.getLogger(__name__)


# 2. Exceptions personnalisées

class CsvException(Exception):
    def __init__(self, message):
        super().__init__(message)


class FichierIntrouvableException(CsvException):
    pass


class LigneInvalideException(CsvException):
    pass


class PrixNegatifException(CsvException):
    pass


# 3. Fonction charger_csv()

def charger_csv(chemin):

    articles = []

    try:
        with open(chemin, "r", encoding="utf-8-sig", newline="") as fichier:

            lecteur = csv.reader(fichier, delimiter=";")

            for numero, ligne in enumerate(lecteur, start=1):

                # Ignorer les lignes vides
                if not ligne or all(not colonne.strip() for colonne in ligne):
                    continue

                # Vérifier le nombre de colonnes
                if len(ligne) != 3:
                    raise LigneInvalideException(
                        f"Ligne {numero} : exactement 3 colonnes sont attendues."
                    )

                identifiant, nom, prix_texte = [
                    colonne.strip() for colonne in ligne
                ]

                # Ignorer éventuellement l'en-tête
                if numero == 1 and (
                    identifiant.lower(),
                    nom.lower(),
                    prix_texte.lower()
                ) == ("id", "nom", "prix"):
                    continue

                # Vérifier l'identifiant et le nom
                if not identifiant or not nom:
                    raise LigneInvalideException(
                        f"Ligne {numero} : identifiant ou nom manquant."
                    )

                # Vérifier si le prix est numérique
                try:
                    prix = float(prix_texte)
                except ValueError:
                    raise LigneInvalideException(
                        f"Ligne {numero} : le prix doit être numérique."
                    )

                # Vérifier si le prix est strictement positif
                if prix <= 0:
                    raise PrixNegatifException(
                        f"Ligne {numero} : le prix doit être strictement positif."
                    )

                # Ajouter l'article à la liste
                article = {
                    "id": identifiant,
                    "nom": nom,
                    "prix": prix
                }

                articles.append(article)

    except FileNotFoundError:
        message = f"Le fichier '{chemin}' est introuvable."
        logger.error(message)
        raise FichierIntrouvableException(message)

    except CsvException as erreur:
        logger.error(str(erreur))
        raise

    return articles
