# Lab5
Lab5 : Exceptions

Description

Ce laboratoire contient 3 exercices pratiques pour bien apprendre les Exceptions dans POO Python.

Exercices réalisés

1. Programme qui traite plusieurs modes de paiement (carte bancaire, PayPal,ccrypto) à travers une interface commune, grâce à une classe abstraite et au polymorphisme.

2. Un système de réservation permet à des clients de réserver des places pour un événement. Il faut vérifier :
que le nombre de places est suffisant ;
que l’entrée du client est valide (non vide) ;
que la réservation ne dépasse pas la capacité maximale.

3. Un script doit lire un fichier CSV d’articles 
vérifier l’existence du fichier ;
contrôler le format de chaque ligne ;
lever des exceptions spécifiques si : le fichier est introuvable ;
une colonne manque ou dépasse la valeur attendue ;
le prix n’est pas numérique ou est négatif.

Fichiers du projet

paiements.py
test_paiements.py
reservation.py
test_reservation.py
csv_reader.py
main.py
tests_csv.py
