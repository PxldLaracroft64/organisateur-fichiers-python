import tkinter as tk

# --- 1. LES FONCTIONS (LE CERVEAU) ---


def ajouter_caractere(valeur):
    """Ajoute le chiffre ou le signe cliqué à la fin de l'écran."""
    ecran.insert(tk.END, valeur)


def effacer_ecran():
    """Vide complètement l'écran."""
    ecran.delete(0, tk.END)


def calculer_resultat():
    """Calcule l'opération affichée à l'écran."""
    try:
        expression = ecran.get()  # Récupère le texte (ex: "12+5")
        resultat = eval(expression)  # Calcule le résultat (ex: 17)
        effacer_ecran()  # Efface l'ancien calcul
        ecran.insert(tk.END, resultat)  # Affiche le résultat
    except Exception:
        # Si l'utilisateur divise par 0 ou tape une erreur (ex: "12++5")
        effacer_ecran()
        ecran.insert(tk.END, "Erreur")


# --- 2. LA FENÊTRE PRINCIPALE ---

fenetre = tk.Tk()
fenetre.title("Calculatrice")

# L'écran d'affichage en haut (ligne 0, étendu sur 4 colonnes)
ecran = tk.Entry(fenetre, font=("Arial", 22), justify="right", bd=5)
ecran.grid(row=0, column=0, columnspan=4, padx=10, pady=10, sticky="nsew")


# --- 3. LES BOUTONS ---

# On liste nos boutons avec : (Texte affiché, Ligne, Colonne)
boutons = [
    ("7", 1, 0),
    ("8", 1, 1),
    ("9", 1, 2),
    ("/", 1, 3),
    ("4", 2, 0),
    ("5", 2, 1),
    ("6", 2, 2),
    ("*", 2, 3),
    ("1", 3, 0),
    ("2", 3, 1),
    ("3", 3, 2),
    ("-", 3, 3),
    ("C", 4, 0),
    ("0", 4, 1),
    ("=", 4, 2),
    ("+", 4, 3),
]

# Boucle pour créer et placer chaque bouton automatiquement
for texte, ligne, colonne in boutons:
    if texte == "=":
        action = calculer_resultat
    elif texte == "C":
        action = effacer_ecran
    else:
        # lambda permet de passer le texte du bouton (ex: "7") à la fonction
        action = lambda val=texte: ajouter_caractere(val)

    bouton = tk.Button(
        fenetre, text=texte, font=("Arial", 18), width=5, height=2, command=action
    )
    bouton.grid(row=ligne, column=colonne, padx=5, pady=5)


# --- 4. LANCEMENT DU PROGRAMME ---

fenetre.mainloop()