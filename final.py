
class Matiere:
    def __init__(self, code, libelle, coefficient):
        if coefficient <= 0:
            raise ValueError("Le coefficient doit etre positif.")

        self.code = code
        self.libelle = libelle
        self.coefficient = coefficient

    def afficher(self):
        print(
            f"{self.code} - {self.libelle} "
            f"(Coefficient : {self.coefficient})"
        )

class Etudiant:
    def __init__(self, matricule, nom, prenom):
        self.matricule = matricule
        self.nom = nom
        self.prenom = prenom
        self.notes = {}

    # Ajouter ou modifier une note
    def ajouter_note(self, matiere, note):
        if not 0 <= note <= 20:
            raise ValueError("La note doit etre entre 0 et 20.")

        self.notes[matiere.code] = note

    # Calculer la moyenne ponderee
    def calculer_moyenne(self, matieres):
        total_points = 0
        total_coefficients = 0

        for matiere in matieres:
            if matiere.code in self.notes:
                note = self.notes[matiere.code]

                total_points += note * matiere.coefficient
                total_coefficients += matiere.coefficient

        if total_coefficients == 0:
            return None

        return total_points / total_coefficients

    # Verifier si toutes les notes sont saisies
    def est_complet(self, matieres):
        return all(
            matiere.code in self.notes
            for matiere in matieres
        )

    # Determiner la mention
    def determiner_mention(self, moyenne):
        if moyenne is None:
            return "Non disponible"
        elif moyenne >= 16:
            return "Tres bien"
        elif moyenne >= 14:
            return "Bien"
        elif moyenne >= 12:
            return "Assez bien"
        elif moyenne >= 10:
            return "Passable"
        else:
            return "Ajourné"

    # Determiner le resultat
    def determiner_resultat(self, moyenne):
        if moyenne is None:
            return "Non disponible"

        return "Admis" if moyenne >= 10 else "Ajourné"

    # Afficher les informations
    def afficher(self, matieres):
        moyenne = self.calculer_moyenne(matieres)

        print("\n----------------------------")
        print("Matricule :", self.matricule)
        print("Nom :", self.nom)
        print("Prenom :", self.prenom)

        for matiere in matieres:
            note = self.notes.get(matiere.code, "Non saisie")
            print(matiere.libelle, ":", note)

        if moyenne is not None:
            print("Moyenne :", round(moyenne, 2))
            print("Mention :", self.determiner_mention(moyenne))
            print("Resultat :", self.determiner_resultat(moyenne))
        else:
            print("Moyenne : Non disponible")

class Promotion:
    def __init__(self, nom):
        self.nom = nom
        self.etudiants = []
        self.matieres = []

    # Ajouter un etudiant
    def ajouter_etudiant(self, etudiant):
        if any(e.matricule == etudiant.matricule
               for e in self.etudiants):
            print("Ce matricule existe deja.")
            return

        self.etudiants.append(etudiant)
        print("Etudiant enregistre avec succes.")

    # Ajouter une matiere
    def ajouter_matiere(self, matiere):
        if any(m.code == matiere.code for m in self.matieres):
            print("Ce code de matiere existe deja.")
            return

        self.matieres.append(matiere)
        print("Matiere ajoutee avec succes.")

    # Rechercher un etudiant
    def rechercher_etudiant(self, matricule):
        for etudiant in self.etudiants:
            if etudiant.matricule == matricule:
                return etudiant

        return None

    # Classer les etudiants par moyenne
    def classer_etudiants(self):
        resultats = []

        for etudiant in self.etudiants:
            if etudiant.est_complet(self.matieres):
                moyenne = etudiant.calculer_moyenne(self.matieres)
                resultats.append((etudiant, moyenne))

        resultats.sort(key=lambda x: x[1], reverse=True)

        return resultats

    # Afficher le classement
    def afficher_classement(self):
        print("\n========== CLASSEMENT ==========")
        print("Promotion :", self.nom)

        classement = self.classer_etudiants()

        for rang, (etudiant, moyenne) in enumerate(classement, 1):
            print(
                f"{rang}. {etudiant.nom} {etudiant.prenom} "
                f"- Moyenne : {moyenne:.2f}/20 "
                f"- {etudiant.determiner_mention(moyenne)}"
            )

        if not classement:
            print("Aucun resultat complet disponible.")

import statistics


class GestionAcademique:
    def __init__(self, promotion):
        self.promotion = promotion

    def calculer_statistiques(self):
        resultats = self.promotion.classer_etudiants()

        moyennes = [moyenne for _, moyenne in resultats]

        total = len(self.promotion.etudiants)
        complets = len(resultats)
        incomplets = total - complets

        if not moyennes:
            print("Aucune statistique disponible.")
            return

        admis = sum(1 for m in moyennes if m >= 10)
        ajournes = complets - admis

        moyenne_generale = statistics.mean(moyennes)

        taux_reussite = (admis / complets) * 100

        print("\n====== ANALYSE STATISTIQUE ======")
        print("Promotion :", self.promotion.nom)
        print("Effectif total :", total)
        print("Resultats complets :", complets)
        print("Resultats incomplets :", incomplets)
        print("Nombre d'admis :", admis)
        print("Nombre d'ajournes :", ajournes)

        print("Moyenne generale :",
              round(moyenne_generale, 2))

        print("Meilleure moyenne :",
              round(max(moyennes), 2))

        print("Plus faible moyenne :",
              round(min(moyennes), 2))

        print("Mediane :",
              round(statistics.median(moyennes), 2))

        print("Taux de reussite :",
              round(taux_reussite, 2), "%")

    # Afficher tous les resultats
    def afficher_resultats(self):
        print("\n====== RESULTATS ACADEMIQUES ======")

        for etudiant in self.promotion.etudiants:
            etudiant.afficher(self.promotion.matieres)

import csv


class RapportCSV:

    # Exporter les resultats academiques
    @staticmethod
    def exporter_resultats(promotion, fichier="resultats_academiques.csv"):

        with open(fichier, "w", newline="", encoding="utf-8-sig") as csvfile:

            writer = csv.writer(csvfile, delimiter=";")

            entetes = [
                "Matricule",
                "Nom",
                "Prenom"
            ]

            for matiere in promotion.matieres:
                entetes.append(matiere.libelle)

            entetes.extend([
                "Moyenne",
                "Mention",
                "Resultat"
            ])

            writer.writerow(entetes)

            for etudiant in promotion.etudiants:

                moyenne = etudiant.calculer_moyenne(
                    promotion.matieres
                )

                ligne = [
                    etudiant.matricule,
                    etudiant.nom,
                    etudiant.prenom
                ]

                for matiere in promotion.matieres:
                    ligne.append(
                        etudiant.notes.get(matiere.code, "")
                    )

                ligne.extend([
                    round(moyenne, 2) if moyenne is not None else "",
                    etudiant.determiner_mention(moyenne),
                    etudiant.determiner_resultat(moyenne)
                ])

                writer.writerow(ligne)

        print("Rapport exporte :", fichier)

    # Exporter le classement
    @staticmethod
    def exporter_classement(promotion, fichier="classement_promotion.csv"):

        with open(fichier, "w", newline="", encoding="utf-8-sig") as csvfile:

            writer = csv.writer(csvfile, delimiter=";")

            writer.writerow([
                "Rang",
                "Matricule",
                "Nom",
                "Prenom",
                "Moyenne",
                "Mention",
                "Resultat"
            ])

            classement = promotion.classer_etudiants()

            for rang, (etudiant, moyenne) in enumerate(classement, 1):

                writer.writerow([
                    rang,
                    etudiant.matricule,
                    etudiant.nom,
                    etudiant.prenom,
                    round(moyenne, 2),
                    etudiant.determiner_mention(moyenne),
                    etudiant.determiner_resultat(moyenne)
                ])

        print("Classement exporte :", fichier)

def menu_principal(promotion):
    gestion = GestionAcademique(promotion)

    while True:
        print("\n================================")
        print(" GESTION DES RESULTATS ACADEMIQUES")
        print("================================")
        print("1. Enregistrer un etudiant")
        print("2. Afficher les etudiants")
        print("3. Ajouter une matiere")
        print("4. Saisir une note")
        print("5. Afficher les resultats")
        print("6. Afficher le classement")
        print("7. Analyse statistique")
        print("8. Exporter les resultats CSV")
        print("9. Exporter le classement CSV")
        print("0. Quitter")

        choix = input("Votre choix : ")

        if choix == "1":
            matricule = input("Matricule : ")
            nom = input("Nom : ")
            prenom = input("Prenom : ")

            promotion.ajouter_etudiant(
                Etudiant(matricule, nom, prenom)
            )

        elif choix == "2":
            for e in promotion.etudiants:
                print(e.matricule, e.nom, e.prenom)

        elif choix == "3":
            code = input("Code matiere : ")
            libelle = input("Libelle : ")
            coefficient = float(input("Coefficient : "))

            try:
                promotion.ajouter_matiere(
                    Matiere(code, libelle, coefficient)
                )
            except ValueError as erreur:
                print(erreur)

        elif choix == "4":
            matricule = input("Matricule de l'etudiant : ")
            etudiant = promotion.rechercher_etudiant(matricule)

            if etudiant is None:
                print("Etudiant introuvable.")
                continue

            code = input("Code de la matiere : ")

            matiere = next(
                (m for m in promotion.matieres if m.code == code),
                None
            )

            if matiere is None:
                print("Matiere introuvable.")
                continue

            try:
                note = float(input("Note sur 20 : "))
                etudiant.ajouter_note(matiere, note)
                print("Note enregistree.")
            except ValueError as erreur:
                print("Erreur :", erreur)

        elif choix == "5":
            gestion.afficher_resultats()

        elif choix == "6":
            promotion.afficher_classement()

        elif choix == "7":
            gestion.calculer_statistiques()

        elif choix == "8":
            RapportCSV.exporter_resultats(promotion)

        elif choix == "9":
            RapportCSV.exporter_classement(promotion)

        elif choix == "0":
            print("Fermeture de l'application.")
            break

        else:
            print("Choix invalide. Reessayez.")


# Lancer le menu
menu_principal(promotion)
