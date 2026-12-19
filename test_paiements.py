
import unittest
from paiements import CarteBancaire, PayPal, Crypto, traiter_paiements


class TestPaiements(unittest.TestCase):

    def test_carte_bancaire(self):
        paiement = CarteBancaire(500, "1234567890123456", "123")
        resultat = paiement.payer()

        self.assertIn("500", resultat)
        self.assertIn("Carte bancaire", resultat)

    def test_paypal(self):
        paiement = PayPal(200, "test@gmail.com", "TOKEN123")
        resultat = paiement.payer()

        self.assertIn("200", resultat)
        self.assertIn("PayPal", resultat)

    def test_crypto(self):
        paiement = Crypto(300, "wallet123", "BTC")
        resultat = paiement.payer()

        self.assertIn("300", resultat)
        self.assertIn("Crypto", resultat)

    def test_montant_negatif(self):
        with self.assertRaises(ValueError):
            CarteBancaire(-100, "1234567890123456", "123")


if __name__ == "__main__":
    unittest.main()
