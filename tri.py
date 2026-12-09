import os
import shutil

# 1. Dossier à trier (ici le dossier courant "." pour tester sans risque)
dossier_cible = "."

# 2. Dictionnaire des catégories et extensions associées
categories = {
    "Images": [".png", ".jpg", ".jpeg", ".gif"],
    "Documents": [".pdf", ".docx", ".txt", ".xlsx"],
    "Scripts_Python": [".py"],
    "Archives": [".zip", ".rar"],
}

# 3. Parcours de tous les éléments du dossier
for fichier in os.listdir(dossier_cible):
    chemin_fichier = os.path.join(dossier_cible, fichier)

    # On ignore les dossiers et le script lui-même
    if os.path.isdir(chemin_fichier) or fichier == "organisateur.py":
        continue

    # On récupère l'extension en minuscules (ex: ".pdf")
    _, extension = os.path.splitext(fichier)
    extension = extension.lower()

    # On cherche la bonne catégorie
    for dossier_dest, extensions in categories.items():
        if extension in extensions:
            chemin_dest = os.path.join(dossier_cible, dossier_dest)
            # Crée le sous-dossier s'il n'existe pas encore
            os.makedirs(chemin_dest, exist_ok=True)
            # Déplace le fichier
            shutil.move(chemin_fichier, os.path.join(chemin_dest, fichier))
            print(f"Déplacé : {fichier} -> {dossier_dest}/")
            break

print("Tri terminé !")