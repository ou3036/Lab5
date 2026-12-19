
import logging

# 1. Configuration du logger


logging.basicConfig(
    filename="reservations.log",
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s",
    encoding="utf-8"
)


# 2. Définition des exceptions


class ReservationException(Exception):

    def __init__(self, message):
        super().__init__(message)


class CapaciteDepasseeException(ReservationException):
    pass


class NombreInvalideException(ReservationException):
    pass


class NomClientInvalideException(ReservationException):
    pass


# 3. Classe Evenement

class Evenement:

    def __init__(self, nom, capacite):

        if not isinstance(nom, str) or not nom.strip():
            raise ValueError("Nom de l'événement invalide.")

        if not isinstance(capacite, int) or isinstance(capacite, bool) or capacite <= 0:
            raise ValueError("La capacité doit être un entier positif.")

        self.nom = nom
        self.capacite = capacite
        self.places_reservees = 0

    # Méthode de réservation
    def reserver(self, nom_client, nb_places):

        try:

            # Vérifier le nom du client
            if not isinstance(nom_client, str) or not nom_client.strip():
                raise NomClientInvalideException(
                    "Nom du client requis."
                )

            # Vérifier le nombre de places
            if not isinstance(nb_places, int) or isinstance(nb_places, bool) or nb_places <= 0:
                raise NombreInvalideException(
                    "Nombre de places invalide."
                )

            # Vérifier la capacité disponible
            if self.places_reservees + nb_places > self.capacite:
                raise CapaciteDepasseeException(
                    "Capacité dépassée."
                )

            # Effectuer la réservation
            self.places_reservees += nb_places

            message = (
                f"Réservation confirmée pour {nom_client} "
                f"({nb_places} places)."
            )

            print(message)

            logging.info(message)

        except ReservationException as erreur:

            logging.error(
                f"Échec de réservation pour {nom_client!r} : {erreur}"
            )

            raise

    # Méthode d'affichage
    def afficher(self):

        print(
            f"Événement : {self.nom} — "
            f"{self.places_reservees}/{self.capacite} "
            f"places réservées"
        )


# 4. Programme principal


if __name__ == "__main__":

    event = Evenement("Concert", 5)

    # Première réservation
    try:
        event.reserver("Amina", 2)

    except ReservationException as e:
        print("Erreur :", e)

    # Deuxième réservation
    try:
        event.reserver("Youssef", 2)

    except ReservationException as e:
        print("Erreur :", e)

    # Troisième réservation : dépassement
    try:
        event.reserver("Sara", 2)

    except ReservationException as e:
        print("Erreur :", e)

    # Quatrième réservation : nom vide
    try:
        event.reserver("", 1)

    except ReservationException as e:
        print("Erreur :", e)

    # Cinquième réservation : nombre invalide
    try:
        event.reserver("Omar", -1)

    except ReservationException as e:
        print("Erreur :", e)

    # Afficher l'état final
    print("\n ÉTAT FINAL ")
    event.afficher()
