from csv_reader import (
    charger_csv,
    CsvException,
    FichierIntrouvableException,
    LigneInvalideException,
    PrixNegatifException
)


def main():

    chemin = "articles.csv"

    try:

        # Charger les articles
        articles = charger_csv(chemin)

        print("LISTE DES ARTICLES ")

        for article in articles:
            print(
                f"ID : {article['id']} | "
                f"Nom : {article['nom']} | "
                f"Prix : {article['prix']} DH"
            )

        print(f"\nNombre total d'articles : {len(articles)}")

    except FichierIntrouvableException as e:
        print("Erreur de fichier :", e)

    except LigneInvalideException as e:
        print("Erreur de format :", e)

    except PrixNegatifException as e:
        print("Erreur de prix :", e)

    except CsvException as e:
        print("Erreur CSV :", e)


if __name__ == "__main__":
    main()
