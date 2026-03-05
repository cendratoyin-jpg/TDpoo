
class CompteBancaire:

    # Constructeur : création du compte
    def __init__(self, numero_compte, titulaire, solde_initial=0):
        self.numero_compte = numero_compte
        self.titulaire = titulaire
        self.__solde = solde_initial  # Attribut privé

    # Effectuer un dépôt
    def effectuer_depot(self, montant):
        if montant > 0:
            self.__solde += montant
            print("Dépôt effectué avec succès !")
        else:
            print("Erreur : le montant doit être positif.")

    # Effectuer un retrait
    def effectuer_retrait(self, montant):
        if montant <= 0:
            print("Erreur : le montant doit être positif.")
        elif montant > self.__solde:
            print("Retrait impossible : solde insuffisant.")
        else:
            self.__solde -= montant
            print("Retrait effectué avec succès !")

    # Consulter le solde
    def consulter_solde(self):
        print("Solde disponible :", self.__solde, "FCFA")

    # Afficher les informations du compte
    def afficher_compte(self):
        print("Numéro de compte :", self.numero_compte)
        print("Titulaire :", self.titulaire)
        print("Solde disponible :", self.__solde, "FCFA")


# Exemple d'utilisation

compte1 = CompteBancaire("CPT001", "Jean KOFFI", 50000)

# Afficher les informations
compte1.afficher_compte()

# Effectuer un dépôt
compte1.effectuer_depot(20000)

# Effectuer un retrait
compte1.effectuer_retrait(10000)

# Consulter le solde
compte1.consulter_solde()

# Tester un retrait supérieur au solde
compte1.effectuer_retrait(100000)
