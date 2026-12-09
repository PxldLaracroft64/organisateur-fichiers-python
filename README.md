# Organisateur Automatique de Fichiers (Python)

Script d'automatisation développé en Python permettant de trier et ranger automatiquement les fichiers d'un répertoire dans des sous-dossiers thématiques selon leur extension.

## Aperçu

**Avant le tri (dossier en vrac) :**
![Dossier avant le tri](avant.png)

**Après l'exécution du script :**
![Exécution dans le terminal](apres.png)

## Fonctionnalités
- Analyse automatique du contenu d'un dossier cible via le module `os`
- Classification des fichiers par extension (`.png`, `.pdf`, `.txt`, `.zip`, etc.) grâce à un dictionnaire de correspondance
- Création automatique des sous-dossiers de destination (`Images`, `Documents`, `Archives`, `Scripts_Python`) avec `os.makedirs()`
- Déplacement sécurisé des fichiers via `shutil.move()` en ignorant les dossiers existants et le script lui-même

## Installation et lancement
Aucune bibliothèque externe n'est requise (les modules `os` et `shutil` sont intégrés par défaut dans Python).

1. Placez le fichier `organisateur.py` dans le dossier à trier.
2. Ouvrez un terminal dans ce répertoire et exécutez la commande :

```bash
python organisateur.py
```
