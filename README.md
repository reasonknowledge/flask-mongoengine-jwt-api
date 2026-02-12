# Flask MongoEngine JWT API

API RESTful pour la gestion des administrateurs et étudiants avec authentification JWT et base de données MongoDB via MongoEngine.

## 🚀 Fonctionnalités

- **Authentification JWT** avec tokens
- **Gestion des Admins** : CRUD complet
- **Gestion des Étudiants** : CRUD complet
- **Sécurité** : Hashage des mots de passe avec bcrypt
- **Validation** : Validation des données d'entrée
- **Base MongoDB** : Persistance via MongoEngine

## 📋 Prérequis

### Logiciels requis

- **Python 3.8+**
- **MongoDB 4.4+** ou **MongoDB Atlas**
- **Git** (pour le versioning)
- **Node.js 16+** (optionnel, pour Postman Desktop)

### Plateformes supportées

- **Windows 10/11**
- **Linux** (Ubuntu 18.04+, Debian 10+, CentOS 7+)
- **macOS** 10.15+

## 🛠️ Installation

### 1. Cloner le repository

```bash
git clone https://github.com/votre-username/flask-mongoengine-jwt-api.git
cd flask-mongoengine-jwt-api
```

### 2. Installation des dépendances

#### Windows

```powershell
# Vérifier Python
python --version

# Créer environnement virtuel
python -m venv venv

# Activer l'environnement
venv\Scripts\activate

# Installer les dépendances
pip install -r requirements.txt
```

#### Linux/macOS

```bash
# Vérifier Python
python3 --version

# Créer environnement virtuel
python3 -m venv venv

# Activer l'environnement
source venv/bin/activate

# Installer les dépendances
pip install -r requirements.txt
```

### 3. Configuration de MongoDB

#### Option 1 : Installation locale MongoDB + Compass (recommandé)

```bash
# Ubuntu/Debian
wget -qO - https://www.mongodb.org/static/pgp/server-6.0.asc | sudo apt-key add -
echo "deb [ arch=amd64,arm64 ] https://repo.mongodb.org/apt/ubuntu focal/mongodb-org/6.0 multiverse" | sudo tee /etc/apt/sources.list.d/mongodb-org-6.0.list
sudo apt-get update
sudo apt-get install -y mongodb-org

# CentOS/RHEL
sudo yum install -y mongodb-org

# macOS (avec Homebrew)
brew tap mongodb/brew
brew install mongodb-community@6.0

# Windows
# Télécharger depuis https://www.mongodb.com/try/download/community
```

#### Démarrer MongoDB local

```bash
# Linux (systemd)
sudo systemctl start mongod
sudo systemctl enable mongod

# macOS
brew services start mongodb-community

# Windows
# Démarrer le service MongoDB depuis le Panneau de configuration
```

#### Installation et configuration de MongoDB Compass (interface graphique)

1. Télécharger MongoDB Compass depuis https://www.mongodb.com/try/download/compass
2. Installer Compass selon votre plateforme
3. Lancer Compass
4. Se connecter à votre base locale : `mongodb://localhost:27017/flask_jwt_api`
5. Visualiser et gérer vos collections graphiquement

#### Option 2 : Configuration MongoDB Atlas (cloud)

1. Créer un compte sur https://www.mongodb.com/atlas
2. Créer un cluster gratuit (M0 Sandbox)
3. Obtenir la chaîne de connexion
4. Ajouter l'IP dans la liste blanche (Network Access → Add IP Address)
5. Créer un utilisateur de base de données (Database Access)
6. Utiliser Compass pour se connecter à votre cluster Atlas

### 4. Configuration des variables d'environnement

Créer le fichier `.env` :

```env
# MongoDB
MONGODB_URI=mongodb://localhost:27017/flask_jwt_api
# Ou pour MongoDB Atlas
# MONGODB_URI=mongodb+srv://username:password@cluster.mongodb.net/flask_jwt_api?retryWrites=true&w=majority

# JWT
JWT_SECRET_KEY=votre_clé_secrète_très_longue_et_sécurisée

# Application
PORT=3000
NODE_ENV=development
FRONTEND_URL=http://localhost:3001
```

## 🧪 Tests avec Postman

### 1. Installation de Postman

#### Windows

1. Télécharger Postman depuis https://www.postman.com/downloads/
2. Installer `Postman-x64-x.x.x.exe`
3. Lancer Postman

#### Linux

```bash
# Via Snap
sudo snap install postman

# Via Flatpak
flatpak install flathub com.getpostman.Postman

# Manuel
wget https://dl.pstmn.io/download/latest/linux64 -O postman.tar.gz
sudo tar -xzf postman.tar.gz -C /opt
sudo ln -s /opt/Postman/Postman /usr/bin/postman
```

#### macOS

```bash
# Via Homebrew
brew install --cask postman

# Manuel
# Télécharger depuis https://www.postman.com/downloads/
```

### 2. Importer la collection

1. Ouvrir Postman
2. Cliquer sur **Import** en haut à gauche
3. Sélectionner le fichier `flask-mongoengine-api.json`
4. La collection "Flask MongoEngine API" apparaîtra dans l'onglet Collections

### 3. Configurer les variables

Dans Postman, modifier les variables d'environnement :

- `base_url` : `http://localhost:3000`
- `admin_id` : `1` (après création)
- `student_id` : `1` (après création)

### 4. Workflow de test

#### Étape 1 : Créer le premier admin

```
POST /api/admins/signup
{
    "nom": "Admin Principal",
    "email": "admin@ecole.com",
    "pass": "password123"
}
```

#### Étape 2 : Se connecter

```
POST /api/admins/signin
{
    "email": "admin@ecole.com",
    "pass": "password123"
}
```

Le token JWT sera retourné dans la réponse.

#### Étape 3 : Tester les endpoints admin

- `GET /api/admins/` - Lister tous les admins
- `GET /api/admins/1` - Récupérer l'admin ID 1
- `PUT /api/admins/1` - Mettre à jour l'admin
- `DELETE /api/admins/1` - Supprimer l'admin

#### Étape 4 : Tester les endpoints étudiants

- `POST /api/students/` - Créer un étudiant
- `GET /api/students/` - Lister tous les étudiants
- `GET /api/students/1` - Récupérer l'étudiant ID 1
- `PUT /api/students/1` - Mettre à jour l'étudiant
- `DELETE /api/students/1` - Supprimer l'étudiant

## 🏃‍♂️ Lancement de l'application

### Windows

```powershell
# Activer l'environnement
venv\Scripts\activate

# Lancer l'application
python app.py
```

### Linux/macOS

```bash
# Activer l'environnement
source venv/bin/activate

# Lancer l'application
python app.py
```

L'API sera disponible sur `http://localhost:3000`

## 📚 Structure du projet

```
flask-mongoengine-jwt-api/
├── app.py                 # Application Flask principale
├── config/
│   └── db.py            # Configuration MongoDB
├── controllers/
│   ├── admin_controller.py # Logique métier admins
│   └── student_controller.py # Logique métier étudiants
├── models/
│   ├── admin.py          # Modèle Admin
│   └── student.py       # Modèle Student
├── routes/
│   ├── admin_routes.py    # Routes Admin
│   └── student_routes.py # Routes Student
├── requirements.txt       # Dépendances Python
├── .env                # Variables d'environnement
├── .gitignore          # Fichiers ignorés par Git
├── tables.sql           # Structure des collections
└── README.md           # Ce fichier
```

## 🔧 Points de terminaison (Endpoints)

### Admin

- `POST /api/admins/signup` - Créer un admin
- `POST /api/admins/signin` - Connexion admin
- `POST /api/admins/logout` - Déconnexion
- `GET /api/admins/` - Lister les admins
- `GET /api/admins/{id}` - Récupérer un admin
- `PUT /api/admins/{id}` - Mettre à jour un admin
- `DELETE /api/admins/{id}` - Supprimer un admin

### Student

- `POST /api/students/` - Créer un étudiant
- `GET /api/students/` - Lister les étudiants
- `GET /api/students/{id}` - Récupérer un étudiant
- `PUT /api/students/{id}` - Mettre à jour un étudiant
- `DELETE /api/students/{id}` - Supprimer un étudiant

## 🐛 Dépannage

### Erreurs communes

#### "Connection refused"

```bash
# Vérifier si MongoDB est en cours d'exécution
sudo systemctl status mongod

# Démarrer MongoDB si nécessaire
sudo systemctl start mongod
```

#### "Authentication failed"

```bash
# Vérifier les identifiants MongoDB
mongo flask_jwt_api
```

#### "name 'datetime' is not defined"

```python
# Ajouter l'import dans models/admin.py
from datetime import datetime, timedelta
```

### Vérifier l'installation

```bash
# Vérifier Python
python --version

# Vérifier les dépendances
pip list

# Vérifier MongoDB
mongod --version

# Tester la connexion
python -c "from config.db import connect_db; print('OK')"
```

## 📝 Notes importantes

- Le premier admin peut être créé sans authentification
- Les admins suivants nécessitent un token JWT valide
- Tous les endpoints étudiants nécessitent une authentification admin
- Les tokens JWT expirent après 1 heure
- Les mots de passe sont hashés avec bcrypt
- MongoDB utilise des documents JSON natifs

## 🤝 Contribution

1. Fork le projet
2. Créer une branche `git checkout -b feature/nouvelle-fonctionnalite`
3. Commit les changements `git commit -am 'Ajout nouvelle fonctionnalité'`
4. Push la branche `git push origin feature/nouvelle-fonctionnalite`
5. Créer une Pull Request

## 📄 Licence

MIT License - voir le fichier LICENSE pour les détails
