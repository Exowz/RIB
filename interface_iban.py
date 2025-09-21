import tkinter as tk
from tkinter import messagebox
import main

# Variables globales
var_banque = None
var_agence = None
var_compte = None
var_indicatif = None
zone_texte = None

def charger_fichier():
    try:
        donnees = main.lire_fichier_rib("bankaccount.txt")
        if donnees:
            banque, agence, compte, indicatif = donnees
            var_banque.set(banque)
            var_agence.set(agence)
            var_compte.set(compte)
            var_indicatif.set(indicatif)
            
            afficher_texte("=== FICHIER CHARGE ===\n")
            afficher_texte(f"Code banque: {banque}\n")
            afficher_texte(f"Code agence: {agence}\n")
            afficher_texte(f"Numero compte: {compte}\n")
            afficher_texte(f"Chiffre indicatif: {indicatif}\n\n")
        else:
            messagebox.showerror("Erreur", "Fichier introuvable")
    except:
        messagebox.showerror("Erreur", "Erreur lecture fichier")

def generer_iban_calcule():
    if not verifier_champs():
        return
    
    banque = var_banque.get()
    agence = var_agence.get()
    compte = var_compte.get()
    indicatif = var_indicatif.get()
    
    iban = main.generer_iban(banque, agence, compte, indicatif)
    iban_formate = main.formater_iban(iban)
    
    afficher_texte("=== IBAN CALCULE ===\n")
    afficher_texte(f"IBAN: {iban}\n")
    afficher_texte(f"IBAN formate: {iban_formate}\n\n")

def generer_ibans_fixes():
    if not verifier_champs():
        return
    
    banque = var_banque.get()
    agence = var_agence.get()
    compte = var_compte.get()
    indicatif = var_indicatif.get()
    
    bban = main.construire_bban(banque, agence, compte, indicatif)
    iban14 = f"FR14{bban}"
    iban76 = f"FR76{bban}"
    
    afficher_texte("=== IBANS FIXES ===\n")
    afficher_texte(f"IBAN cle 14: {main.formater_iban(iban14)}\n")
    afficher_texte(f"IBAN cle 76: {main.formater_iban(iban76)}\n\n")

def valider_iban():
    if not verifier_champs():
        return
    
    banque = var_banque.get()
    agence = var_agence.get()
    compte = var_compte.get()
    indicatif = var_indicatif.get()
    
    iban = main.generer_iban(banque, agence, compte, indicatif)
    valide = main.valider_api(iban)
    
    afficher_texte("=== VALIDATION API ===\n")
    afficher_texte(f"IBAN: {main.formater_iban(iban)}\n")
    if valide:
        afficher_texte("Resultat: VALIDE\n\n")
    else:
        afficher_texte("Resultat: INVALIDE\n\n")

def demonstration():
    if not verifier_champs():
        return
    
    banque = var_banque.get()
    agence = var_agence.get()
    compte = var_compte.get()
    indicatif = var_indicatif.get()
    
    afficher_texte("=== DEMONSTRATION ===\n")
    afficher_texte("Test de 3 cles de controle...\n\n")
    
    resultats = main.demo_cles_incorrectes(banque, agence, compte, indicatif)
    
    for i, (cle, iban, valide) in enumerate(resultats):
        if i == 0:
            desc = f"Cle correcte ({cle:02d})"
        elif i == 1:
            desc = f"Cle +1 ({cle:02d})"
        else:
            desc = f"Cle -1 ({cle:02d})"
        
        statut = "VALIDE" if valide else "INVALIDE"
        icon = "✓" if valide else "✗"
        
        afficher_texte(f"{desc}: {icon} {statut}\n")
        afficher_texte(f"IBAN: {main.formater_iban(iban)}\n\n")

def verifier_champs():
    if not all([var_banque.get(), var_agence.get(), var_compte.get(), var_indicatif.get()]):
        messagebox.showerror("Erreur", "Remplir tous les champs")
        return False
    return True

def afficher_texte(texte):
    zone_texte.insert(tk.END, texte)
    zone_texte.see(tk.END)

def effacer_texte():
    zone_texte.delete(1.0, tk.END)

def creer_interface():
    global var_banque, var_agence, var_compte, var_indicatif, zone_texte
    
    fenetre = tk.Tk()
    fenetre.title("Generateur IBAN")
    fenetre.geometry("700x600")
    
    # Variables
    var_banque = tk.StringVar()
    var_agence = tk.StringVar()
    var_compte = tk.StringVar()
    var_indicatif = tk.StringVar()
    
    # Titre
    tk.Label(fenetre, text="Generateur IBAN Francais", font=("Arial", 16, "bold")).pack(pady=10)
    
    # Champs de saisie
    frame_champs = tk.Frame(fenetre)
    frame_champs.pack(pady=10)
    
    tk.Label(frame_champs, text="Code banque:").grid(row=0, column=0, sticky="w", padx=5, pady=2)
    tk.Entry(frame_champs, textvariable=var_banque, width=20).grid(row=0, column=1, padx=5, pady=2)
    
    tk.Label(frame_champs, text="Code agence:").grid(row=1, column=0, sticky="w", padx=5, pady=2)
    tk.Entry(frame_champs, textvariable=var_agence, width=20).grid(row=1, column=1, padx=5, pady=2)
    
    tk.Label(frame_champs, text="Numero compte:").grid(row=2, column=0, sticky="w", padx=5, pady=2)
    tk.Entry(frame_champs, textvariable=var_compte, width=20).grid(row=2, column=1, padx=5, pady=2)
    
    tk.Label(frame_champs, text="Chiffre indicatif:").grid(row=3, column=0, sticky="w", padx=5, pady=2)
    tk.Entry(frame_champs, textvariable=var_indicatif, width=20).grid(row=3, column=1, padx=5, pady=2)
    
    # Boutons
    frame_boutons = tk.Frame(fenetre)
    frame_boutons.pack(pady=10)
    
    tk.Button(frame_boutons, text="Charger fichier", command=charger_fichier).pack(side=tk.LEFT, padx=5)
    tk.Button(frame_boutons, text="IBAN calcule", command=generer_iban_calcule).pack(side=tk.LEFT, padx=5)
    tk.Button(frame_boutons, text="IBANs fixes", command=generer_ibans_fixes).pack(side=tk.LEFT, padx=5)
    
    frame_boutons2 = tk.Frame(fenetre)
    frame_boutons2.pack(pady=5)
    
    tk.Button(frame_boutons2, text="Valider API", command=valider_iban).pack(side=tk.LEFT, padx=5)
    tk.Button(frame_boutons2, text="Demonstration", command=demonstration).pack(side=tk.LEFT, padx=5)
    tk.Button(frame_boutons2, text="Effacer", command=effacer_texte).pack(side=tk.LEFT, padx=5)
    
    # Zone de texte
    tk.Label(fenetre, text="Resultats:", font=("Arial", 12, "bold")).pack(pady=(10, 5))
    
    frame_texte = tk.Frame(fenetre)
    frame_texte.pack(fill=tk.BOTH, expand=True, padx=10, pady=5)
    
    zone_texte = tk.Text(frame_texte, height=15, width=80)
    scrollbar = tk.Scrollbar(frame_texte, orient=tk.VERTICAL, command=zone_texte.yview)
    zone_texte.configure(yscrollcommand=scrollbar.set)
    
    zone_texte.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)
    scrollbar.pack(side=tk.RIGHT, fill=tk.Y)
    
    return fenetre

if __name__ == "__main__":
    fenetre = creer_interface()
    fenetre.mainloop()