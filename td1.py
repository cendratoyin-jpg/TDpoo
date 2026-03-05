
class Etudiant:
    # Constructeur
    def __init__(self, matricule, nom, prenom, filiere):
        self.matricule = matricule
        self.nom = nom
        self.prenom = prenom
        self.filiere = filiere
        self.notes = []

    # Afficher les informations de l'étudiant
    def afficher_informations(self):
        print("Matricule :", self.matricule)
        print("Nom :", self.nom)
        print("Prénom :", self.prenom)
        print("Filière :", self.filiere)
        print("Notes :", self.notes)
        print("Moyenne :", self.calculer_moyenne())

    # Ajouter une note
    def ajouter_note(self, note):
        if 0 <= note <= 20:
            self.notes.append(note)
            print("Note ajoutée avec succès !")
        else:
            print("Erreur : la note doit être comprise entre 0 et 20.")

    # Calculer la moyenne
    def calculer_moyenne(self):
        if len(self.notes) == 0:
            return 0
        return sum(self.notes) / len(self.notes)

    # Déterminer si l'étudiant est admis
    def est_admis(self):
        return self.calculer_moyenne() >= 10


# Exemple d'utilisation
etudiant1 = Etudiant("ETU001", "KOFFI", "Jean", "Informatique")

etudiant1.ajouter_note(15)
etudiant1.ajouter_note(12)
etudiant1.ajouter_note(14)

etudiant1.afficher_informations()

if etudiant1.est_admis():
    print("Résultat : Admis")
else:
    print("Résultat : Non admis")
