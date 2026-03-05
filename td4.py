
# ==============================
# CLASSE ETUDIANT
# ==============================

class Etudiant:
    def __init__(self, matricule, nom, prenom, filiere):
        self.matricule = matricule
        self.nom = nom
        self.prenom = prenom
        self.filiere = filiere
        self.cours_inscrits = []
        self.notes = {}

    def ajouter_note(self, cours, note):
        if cours not in self.cours_inscrits:
            print("L'etudiant n'est pas inscrit a ce cours.")
            return

        if 0 <= note <= 20:
            if cours.code not in self.notes:
                self.notes[cours.code] = []
            self.notes[cours.code].append(note)
            print("Note ajoutee avec succes.")
        else:
            print("La note doit etre comprise entre 0 et 20.")

    def calculer_moyenne(self):
        toutes_les_notes = [
            note
            for notes_cours in self.notes.values()
            for note in notes_cours
        ]

        if not toutes_les_notes:
            return 0

        return sum(toutes_les_notes) / len(toutes_les_notes)

    def afficher_informations(self):
        print("\n--- INFORMATIONS ETUDIANT ---")
        print("Matricule :", self.matricule)
        print("Nom :", self.nom)
        print("Prenom :", self.prenom)
        print("Filiere :", self.filiere)
        print("Moyenne generale :", round(self.calculer_moyenne(), 2))

        print("Cours inscrits :")
        for cours in self.cours_inscrits:
            print("-", cours.intitule)


# ==============================
# CLASSE ENSEIGNANT
# ==============================

class Enseignant:
    def __init__(self, matricule, nom, prenom, specialite):
        self.matricule = matricule
        self.nom = nom
        self.prenom = prenom
        self.specialite = specialite
        self.cours = []

    def affecter_cours(self, cours):
        if cours.enseignant is not None and cours.enseignant != self:
            print("Ce cours est deja affecte a un autre enseignant.")
            return

        if cours not in self.cours:
            self.cours.append(cours)

        cours.enseignant = self
        print("Cours affecte avec succes.")

    def afficher_informations(self):
        print("\n--- INFORMATIONS ENSEIGNANT ---")
        print("Matricule :", self.matricule)
        print("Nom :", self.nom)
        print("Prenom :", self.prenom)
        print("Specialite :", self.specialite)
        print("Cours dispenses :")

        for cours in self.cours:
            print("-", cours.intitule)


# ==============================
# CLASSE COURS
# ==============================

class Cours:
    def __init__(self, code, intitule, coefficient):
        self.code = code
        self.intitule = intitule
        self.coefficient = coefficient
        self.enseignant = None
        self.etudiants = []

    def inscrire_etudiant(self, etudiant):
        if etudiant not in self.etudiants:
            self.etudiants.append(etudiant)

        if self not in etudiant.cours_inscrits:
            etudiant.cours_inscrits.append(self)

        print("Etudiant inscrit au cours avec succes.")

    def afficher_cours(self):
        print("\n--- INFORMATIONS COURS ---")
        print("Code :", self.code)
        print("Intitule :", self.intitule)
        print("Coefficient :", self.coefficient)

        if self.enseignant:
            print("Enseignant :", self.enseignant.nom,
                  self.enseignant.prenom)
        else:
            print("Aucun enseignant affecte.")

        print("Nombre d'etudiants :", len(self.etudiants))


# ==============================
# CLASSE DEPARTEMENT
# ==============================

class Departement:
    def __init__(self, nom):
        self.nom = nom
        self.etudiants = []
        self.enseignants = []
        self.cours = []

    def ajouter_etudiant(self, etudiant):
        if etudiant not in self.etudiants:
            self.etudiants.append(etudiant)
            print("Etudiant ajoute au departement.")

    def ajouter_enseignant(self, enseignant):
        if enseignant not in self.enseignants:
            self.enseignants.append(enseignant)
            print("Enseignant ajoute au departement.")

    def ajouter_cours(self, cours):
        if cours not in self.cours:
            self.cours.append(cours)
            print("Cours ajoute au departement.")

    def afficher_departement(self):
        print("\n=== DEPARTEMENT :", self.nom, "===")

        print("ETUDIANTS :")
        for etudiant in self.etudiants:
            print(etudiant.nom, etudiant.prenom)

        print("ENSEIGNANTS :")
        for enseignant in self.enseignants:
            print(enseignant.nom, enseignant.prenom)

        print("COURS :")
        for cours in self.cours:
            print(cours.intitule)


# ==============================
# CLASSE UNIVERSITE
# ==============================

class Universite:
    def __init__(self, nom, adresse):
        self.nom = nom
        self.adresse = adresse
        self.departements = []

    def ajouter_departement(self, departement):
        if departement not in self.departements:
            self.departements.append(departement)
            print("Departement ajoute a l'universite.")

    def afficher_universite(self):
        print("\n================================")
        print("UNIVERSITE :", self.nom)
        print("ADRESSE :", self.adresse)
        print("NOMBRE DE DEPARTEMENTS :",
              len(self.departements))
        print("================================")

        for departement in self.departements:
            departement.afficher_departement()

