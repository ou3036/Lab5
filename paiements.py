
from abc import ABC, abstractmethod


# 1. Classe abstraite Paiement
class Paiement(ABC):

    def __init__(self, montant):
        if montant <= 0:
            raise ValueError("Le montant doit être positif.")

        self._montant = montant

    @abstractmethod
    def payer(self):
        pass


# 2. Sous-classe CarteBancaire
class CarteBancaire(Paiement):

    def __init__(self, montant, numero, cvv):
        super().__init__(montant)
        self.numero = numero
        self.cvv = cvv

    def payer(self):
        return f"Paiement par Carte bancaire de {self._montant} DH effectué."


# 3. Sous-classe PayPal
class PayPal(Paiement):

    def __init__(self, montant, email, token):
        super().__init__(montant)
        self.email = email
        self.token = token

    def payer(self):
        return f"Paiement par PayPal de {self._montant} DH effectué."


# 4. Sous-classe Crypto
class Crypto(Paiement):

    def __init__(self, montant, wallet_id, reseau):
        super().__init__(montant)
        self.wallet_id = wallet_id
        self.reseau = reseau

    def payer(self):
        return f"Paiement par Crypto de {self._montant} DH sur le réseau {self.reseau} effectué."


# 5. Fonction utilitaire
def traiter_paiements(liste):
    for paiement in liste:
        print(paiement.payer())


# 6. Programme principal
if __name__ == "__main__":

    paiements = [

        CarteBancaire(500, "1234567890123456", "123"),
        CarteBancaire(250, "9876543210987654", "456"),

        PayPal(300, "amina@gmail.com", "TOKEN123"),
        PayPal(150, "test@gmail.com", "TOKEN456"),

        Crypto(400, "WALLET001", "BTC"),
        Crypto(600, "WALLET002", "ETH")

    ]

    print(" TRAITEMENT DES PAIEMENTS")
    traiter_paiements(paiements)
