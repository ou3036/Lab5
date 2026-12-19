
import unittest

from reservation import (
    Evenement,
    ReservationException,
    CapaciteDepasseeException,
    NombreInvalideException,
    NomClientInvalideException
)


class TestReservation(unittest.TestCase):

    def setUp(self):
        self.event = Evenement("Concert", 5)

    # Test d'une réservation valide
    def test_reservation_valide(self):
        self.event.reserver("Amina", 2)

        self.assertEqual(self.event.places_reservees, 2)

    # Test du nom vide
    def test_nom_client_invalide(self):
        with self.assertRaises(NomClientInvalideException):
            self.event.reserver("", 2)

    # Test du nombre négatif
    def test_nombre_invalide(self):
        with self.assertRaises(NombreInvalideException):
            self.event.reserver("Amina", -2)

    # Test du nombre égal à zéro
    def test_nombre_zero(self):
        with self.assertRaises(NombreInvalideException):
            self.event.reserver("Amina", 0)

    # Test du dépassement de capacité
    def test_capacite_depassee(self):
        self.event.reserver("Amina", 4)

        with self.assertRaises(CapaciteDepasseeException):
            self.event.reserver("Youssef", 2)

    # Test de la capacité maximale exacte
    def test_capacite_exacte(self):
        self.event.reserver("Amina", 3)
        self.event.reserver("Youssef", 2)

        self.assertEqual(self.event.places_reservees, 5)

    # Vérifier que le compteur ne change pas après une erreur
    def test_compteur_apres_erreur(self):
        with self.assertRaises(NomClientInvalideException):
            self.event.reserver("", 2)

        self.assertEqual(self.event.places_reservees, 0)


if __name__ == "__main__":
    unittest.main()
