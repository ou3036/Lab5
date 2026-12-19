
import unittest
import os
import tempfile

from csv_reader import (
    charger_csv,
    FichierIntrouvableException,
    LigneInvalideException,
    PrixNegatifException
)


class TestCSV(unittest.TestCase):

    def setUp(self):
        # Créer un fichier temporaire pour chaque test
        self.fichier = tempfile.NamedTemporaryFile(
            mode="w",
            encoding="utf-8",
            suffix=".csv",
            delete=False
        )

        self.chemin = self.fichier.name
        self.fichier.close()

    def tearDown(self):
        # Supprimer le fichier temporaire
        if os.path.exists(self.chemin):
            os.remove(self.chemin)

    def ecrire_csv(self, contenu):
        with open(self.chemin, "w", encoding="utf-8") as fichier:
            fichier.write(contenu)

    # Test 1 : fichier valide
    def test_csv_valide(self):

        self.ecrire_csv(
            "id;nom;prix\n"
            "1;Ordinateur;7500\n"
            "2;Clavier;250\n"
            "3;Souris;120\n"
        )

        articles = charger_csv(self.chemin)

        self.assertEqual(len(articles), 3)
        self.assertEqual(articles[0]["nom"], "Ordinateur")
        self.assertEqual(articles[0]["prix"], 7500.0)

    # Test 2 : fichier introuvable
    def test_fichier_introuvable(self):

        with self.assertRaises(FichierIntrouvableException):
            charger_csv("fichier_inexistant.csv")

    # Test 3 : colonne manquante
    def test_colonne_manquante(self):

        self.ecrire_csv(
            "1;Ordinateur\n"
        )

        with self.assertRaises(LigneInvalideException):
            charger_csv(self.chemin)

    # Test 4 : colonne supplémentaire
    def test_colonne_supplementaire(self):

        self.ecrire_csv(
            "1;Ordinateur;7500;Informatique\n"
        )

        with self.assertRaises(LigneInvalideException):
            charger_csv(self.chemin)

    # Test 5 : prix non numérique
    def test_prix_non_numerique(self):

        self.ecrire_csv(
            "1;Ordinateur;abc\n"
        )

        with self.assertRaises(LigneInvalideException):
            charger_csv(self.chemin)

    # Test 6 : prix négatif
    def test_prix_negatif(self):

        self.ecrire_csv(
            "1;Ordinateur;-500\n"
        )

        with self.assertRaises(PrixNegatifException):
            charger_csv(self.chemin)

    # Test 7 : prix égal à zéro
    def test_prix_zero(self):

        self.ecrire_csv(
            "1;Ordinateur;0\n"
        )

        with self.assertRaises(PrixNegatifException):
            charger_csv(self.chemin)

    # Test 8 : lignes vides ignorées
    def test_lignes_vides(self):

        self.ecrire_csv(
            "id;nom;prix\n"
            "\n"
            "1;Ordinateur;7500\n"
            "\n"
            "2;Clavier;250\n"
        )

        articles = charger_csv(self.chemin)

        self.assertEqual(len(articles), 2)


if __name__ == "__main__":
    unittest.main()
