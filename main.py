import os
import requests
from dotenv import load_dotenv

# Charger les variables d'environnement
load_dotenv()

def lire_fichier_rib(nom_fichier="bankaccount.txt"):
    if not os.path.exists(nom_fichier):
        return None
    
    with open(nom_fichier, 'r', encoding='utf-8') as f:
        lignes = f.readlines()
    
    code_banque = ""
    code_agence = ""
    numero_compte = ""
    cle_rib = ""
    
    for ligne in lignes:
        ligne = ligne.strip()
        if not ligne:
            continue
        
        parts = ligne.split()
        if len(parts) >= 3:
            ligne_lower = ligne.lower()
            if 'code banque' in ligne_lower:
                code_banque = parts[-1]
            elif 'code agence' in ligne_lower:
                code_agence = parts[-1]
            elif 'numero de compte' in ligne_lower:
                numero_compte = parts[-1]
            elif 'chiffre' in ligne_lower and 'indicatif' in ligne_lower:
                cle_rib = parts[-1]
    
    return code_banque, code_agence, numero_compte, cle_rib

def construire_bban(banque, agence, compte, indicatif):
    code_banque = banque.zfill(5)[:5]
    code_agence = agence.zfill(5)[:5]
    numero_compte = compte.ljust(11)[:11]
    cle_rib = indicatif.zfill(2)[:2]
    return code_banque + code_agence + numero_compte + cle_rib

def convertir_lettres(texte):
    resultat = ""
    for char in texte:
        if char.isdigit():
            resultat += char
        else:
            resultat += str(ord(char.upper()) - ord('A') + 10)
    return resultat

def calculer_cle_controle(bban):
    temp = bban + "152700"
    numeric = convertir_lettres(temp)
    reste = int(numeric) % 97
    return f"{98 - reste:02d}"

def generer_iban(banque, agence, compte, indicatif):
    bban = construire_bban(banque, agence, compte, indicatif)
    cle = calculer_cle_controle(bban)
    return f"FR{cle}{bban}"

def formater_iban(iban):
    return ' '.join([iban[i:i+4] for i in range(0, len(iban), 4)])

def valider_api(iban):
    try:
        # Récupérer la clé API depuis les variables d'environnement
        api_key = os.getenv('API_KEY')
        if not api_key:
            print("Erreur: Clé API non trouvée. Vérifiez votre fichier .env")
            return False
        
        timeout = int(os.getenv('API_TIMEOUT', '10'))
        url = f"https://api.ibanapi.com/v1/validate/{iban}?api_key={api_key}"
        response = requests.get(url, timeout=timeout)
        
        if response.status_code == 200:
            data = response.json()
            return data.get('result') == 200
        return False
    except Exception as e:
        if os.getenv('DEBUG_MODE', 'false').lower() == 'true':
            print(f"Erreur API: {e}")
        return False

def demo_cles_incorrectes(banque, agence, compte, indicatif):
    bban = construire_bban(banque, agence, compte, indicatif)
    cle_correcte = int(calculer_cle_controle(bban))
    
    cles = [cle_correcte, (cle_correcte + 1) % 100, (cle_correcte - 1) % 100]
    resultats = []
    
    for cle in cles:
        iban = f"FR{cle:02d}{bban}"
        valide = valider_api(iban)
        resultats.append((cle, iban, valide))
    
    return resultats