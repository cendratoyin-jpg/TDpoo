
# Classe mère
class Employe:
    def __init__(self, nom, prenom, salaire_base):
        self.nom = nom
        self.prenom = prenom
        self.salaire_base = salaire_base

    def calculer_salaire(self):
        return self.salaire_base


# Première classe fille
class Developpeur(Employe):
    def __init__(self, nom, prenom, salaire_base, prime_projet):
        super().__init__(nom, prenom, salaire_base)
        self.prime_projet = prime_projet

    def calculer_salaire(self):
        return self.salaire_base + self.prime_projet


# Deuxième classe fille
class DataAnalyst(Employe):
    def __init__(self, nom, prenom, salaire_base, prime_analyse):
        super().__init__(nom, prenom, salaire_base)
        self.prime_analyse = prime_analyse

    def calculer_salaire(self):
        return self.salaire_base + self.prime_analyse


# Création des employés
dev = Developpeur("KOFFI", "Jean", 200000, 50000)

analyste = DataAnalyst("DOSSOU", "Marie", 250000, 30000)


# Affichage des salaires
print("Développeur :", dev.nom, dev.prenom)
print("Salaire :", dev.calculer_salaire(), "FCFA")

print("-------------------------")

print("Data Analyst :", analyste.nom, analyste.prenom)
print("Salaire :", analyste.calculer_salaire(), "FCFA")
