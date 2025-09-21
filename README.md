# Projet Générateur IBAN
## Analyse RIB et Génération d'IBAN Français

### 📖 Description du Projet

Ce projet implémente un système complet de génération et validation d'IBAN (International Bank Account Number) français à partir de données RIB (Relevé d'Identité Bancaire). Le programme calcule automatiquement les clés de contrôle selon la norme ISO 13616 et valide les résultats via une API externe.

### ✨ Fonctionnalités Principales

- **Lecture de données RIB** : Parsing automatique avec méthode split()
- **Génération IBAN automatique** : Calcul de clé de contrôle selon ISO 13616
- **Validation externe** : Vérification via API ibanapi.com
- **Démonstration éducative** : Comparaison clés correctes vs incorrectes
- **Interface graphique** : Interface Tkinter simple et intuitive

### 🛠️ Prérequis

- Python 3.7 ou supérieur
- Les bibliothèques Python suivantes :
  ```
  requests
  tkinter
  ```
- **Clé API** : Compte sur ibanapi.com pour la validation externe

### 📦 Installation

1. **Cloner le projet :**
   ```bash
   git clone <repository-url>
   cd RIB
   ```

2. **Installer les dépendances :**
   ```bash
   pip install requests
   # tkinter est généralement inclus avec Python
   ```

3. **Configuration de l'API :**
   ```bash
   # Copier le fichier de configuration
   cp .env.example .env
   
   # Éditer .env et ajouter votre clé API
   nano .env
   ```

4. **Vérifier l'installation :**
   ```bash
   python -c "import requests, tkinter; print('Dépendances installées avec succès')"
   ```

### 🔑 Configuration API

1. **Obtenir une clé API :**
   - Créer un compte sur [ibanapi.com](https://ibanapi.com)
   - Récupérer votre clé API

2. **Configurer l'environnement :**
   ```bash
   # Dans le fichier .env
   API_KEY=votre_cle_api_ici
   ```

### 🚀 Utilisation

#### Méthode 1 : Interface Graphique (Recommandée)
```bash
python interface_iban.py
```

#### Méthode 2 : Backend Seul
```bash
python main.py
```

#### Guide d'Utilisation Interface

1. **Charger les données :**
   - Cliquer sur "Charger fichier"
   - Le fichier `bankaccount.txt` sera lu automatiquement

2. **Générer IBAN :**
   - "IBAN calculé" : Génération avec clé de contrôle automatique
   - "IBANs fixes" : Génération avec clés prédéfinies (14, 76)

3. **Valider :**
   - "Valider API" : Vérification externe du l'IBAN généré
   - "Démonstration" : Test comparatif de 3 clés différentes

4. **Gestion :**
   - "Effacer" : Nettoyer la zone de résultats
   - Modification manuelle des champs possible

### 📁 Structure du Projet

```
RIB/
├── main.py              # Backend - logique de calcul IBAN
├── interface_iban.py    # Interface graphique Tkinter
├── bankaccount.txt      # Données bancaires d'exemple
├── rapport.md           # Rapport technique détaillé
├── README.md            # Ce fichier
├── .env.example         # Exemple de configuration
└── .gitignore           # Fichiers à exclure de Git
```

### 📊 Format des Données

Le fichier `bankaccount.txt` doit contenir :
```
Code banque 20041
Code agence 01005
Numéro de compte bancaire 0500013M026
Chiffre d'indicatif national 06
```

**Format flexible :** L'ordre des lignes peut varier, le parsing utilise la méthode split() pour identifier les champs.

### 🔧 Fonctionnalités Techniques

#### Calcul IBAN (ISO 13616)
1. **Construction BBAN :**
   - Code banque : 5 chiffres
   - Code agence : 5 chiffres
   - Numéro de compte : 11 caractères
   - Clé RIB : 2 chiffres

2. **Calcul clé de contrôle :**
   - Algorithme modulo 97
   - Conversion alphanumérique (A=10, B=11, etc.)
   - Calcul : 98 - (BBAN + "152700") mod 97

#### Validation API
- Service : ibanapi.com
- Méthode : GET request avec clé API
- Réponse : JSON avec statut de validation

### 🔍 Exemple de Résultats

Avec les données d'exemple :
```
Input:  Code banque: 20041
        Code agence: 01005
        Numéro compte: 0500013M026
        Chiffre indicatif: 06

Output: BBAN: 20041010050500013M02606
        IBAN: FR1420041010050500013M02606
        Formaté: FR14 2004 1010 0505 0001 3M02 606
```

### 🎓 Démonstration Éducative

Le programme démontre l'importance des clés de contrôle :
```
Clé correcte (14): ✓ VALIDE
Clé +1 (15): ✗ INVALIDE  
Clé -1 (13): ✗ INVALIDE
```

### 🐛 Dépannage

**Problème : Erreur API**
```bash
# Vérifier la clé API dans .env
cat .env
# Tester la connectivité
curl "https://api.ibanapi.com/v1/validate/FR1420041010050500013M02606?api_key=VOTRE_CLE"
```

**Problème : Fichier non trouvé**
```bash
# Vérifier la présence du fichier
ls -la bankaccount.txt
# Vérifier l'encodage
file -i bankaccount.txt
```

**Problème : Tkinter ne s'affiche pas**
```bash
# Sur Ubuntu/Debian
sudo apt-get install python3-tk
# Sur macOS avec Homebrew
brew install python-tk
```

### ⚙️ Configuration Avancée

Variables d'environnement disponibles :
```bash
# Clé API (obligatoire)
API_KEY=votre_cle_api_ici

# Timeout API (optionnel)
API_TIMEOUT=10

# Mode debug (optionnel)
DEBUG_MODE=false

# Fichier de données par défaut (optionnel)
DEFAULT_RIB_FILE=bankaccount.txt
```

### 🔒 Sécurité

- **Clé API protégée** : Stockée dans .env, exclue de Git
- **Validation des données** : Vérification des formats d'entrée
- **Gestion d'erreurs** : Traitement des cas d'échec API

### 📈 Limitations

- **API externe** : Dépendant de la disponibilité du service
- **Crédits API** : Limités selon votre plan ibanapi.com
- **Format français** : Optimisé pour les RIB français uniquement
- **Connexion réseau** : Requise pour la validation externe

### 🤝 Contribution

Pour contribuer au projet :
1. Fork le repository
2. Créer une branche feature
3. Respecter le format .env pour les clés sensibles
4. Tester avec votre propre clé API
5. Créer une Pull Request

### 📝 Notes Importantes

- **Ne jamais committer** de vraies clés API
- **Utiliser .env.example** comme template
- **Tester la validation** avec des IBAN connus
- **Respecter les limites** de l'API externe

### 📄 Licence

Ce projet est à des fins éducatives dans le cadre du cursus ECE.

### 📞 Support

- **Documentation technique** : Voir `rapport.md`
- **Configuration API** : Consulter [ibanapi.com/docs](https://ibanapi.com/docs)
- **Issues GitHub** : Pour signaler des problèmes

---

**Développé dans le cadre du projet ECE B3 - Générateur IBAN**