# 🎓 API de Gestion d'Événements Académiques

![Django](https://img.shields.io/badge/Django-5.2-green)
![DRF](https://img.shields.io/badge/Django_REST_Framework-3.15-blue)
![Python](https://img.shields.io/badge/Python-3.8%2B-yellow)

Une API REST complète développée avec **Django** et **Django REST Framework** pour la gestion d'événements universitaires.

## 🚀 Fonctionnalités

### 📋 Gestion des Départements
- Création et administration des départements universitaires
- Recherche par nom et code de département

### 🎯 Organisation d'Événements
- Gestion des conférences, séminaires, ateliers
- Système de capacité maximale et places restantes
- Filtrage par type et département

### 👨‍🎓 Gestion des Étudiants
- Profils étudiants avec niveaux d'études
- Recherche par nom, prénom, email ou numéro étudiant
- Filtrage par niveau d'études

### 📝 Système d'Inscription
- Inscriptions aux événements avec statuts (Confirmée/En attente/Annulée)
- Gestion des présences
- Actions personnalisées (confirmer, annuler, marquer présent)

## 🛠️ Technologies Utilisées

- **Backend** : Django 5.2, Django REST Framework
- **Base de données** : SQLite3 (Développement)
- **Authentification** : Django Admin
- **Filtres** : Django Filter, Search Filter
- **Validation** : Serializers Django REST Framework

## 📋 Modèles de Données

### Département
- `nom` (CharField, unique)
- `code` (CharField, 10 caractères max, unique)
- `email_contact` (EmailField)
- `telephone` (CharField, 15 caractères max)

### Événement
- `titre` (CharField)
- `description` (TextField)
- `date_debut`, `date_fin` (DateTimeField)
- `lieu` (CharField)
- `capacite_max` (PositiveIntegerField)
- `type_evenement` (Choices: CONFERENCE, SEMINAIRE, ATELIER, AUTRE)
- `cout_participation` (DecimalField, optionnel)
- `departement` (ForeignKey)

### Étudiant
- `numero_etudiant` (CharField, unique, 10 caractères)
- `nom`, `prenom` (CharField)
- `email` (EmailField)
- `niveau_etudes` (Choices: L1, L2, L3, M1, M2, DOCTORAT)
- `date_inscription` (DateField, auto)

### Inscription
- `etudiant` (ForeignKey)
- `evenement` (ForeignKey)
- `date_inscription` (DateTimeField, auto)
- `statut` (Choices: CONFIRMEE, EN_ATTENTE, ANNULEE)
- `present` (BooleanField, default=False)

## 🔗 API Endpoints

### Départements
- `GET/POST /api/departements/` - Lister/Créer départements
- `GET/PUT/DELETE /api/departements/{id}/` - Détail département
- **Filtres** : Recherche par `nom` ou `code`

### Événements
- `GET/POST /api/evenements/` - Lister/Créer événements
- `GET/PUT/DELETE /api/evenements/{id}/` - Détail événement
- **Actions personnalisées** :
  - `GET /api/evenements/{id}/participants/` - Participants confirmés
  - `GET /api/evenements/a_venir/` - Événements à venir
  - `GET /api/evenements/{id}/nombre_participants/` - Nombre participants
- **Filtres** : Par `type_evenement`, `departement`
- **Recherche** : Par `titre`, `description`, `lieu`

### Étudiants
- `GET/POST /api/etudiants/` - Lister/Créer étudiants
- `GET/PUT/DELETE /api/etudiants/{id}/` - Détail étudiant
- `GET /api/etudiants/{id}/inscriptions/` - Inscriptions d'un étudiant
- **Filtres** : Par `niveau_etudes`
- **Recherche** : Par `nom`, `prenom`, `email`, `numero_etudiant`

### Inscriptions
- `GET/POST /api/inscriptions/` - Lister/Créer inscriptions
- `GET/PUT/DELETE /api/inscriptions/{id}/` - Détail inscription
- **Actions personnalisées** :
  - `POST /api/inscriptions/{id}/confirmer/` - Confirmer inscription
  - `POST /api/inscriptions/{id}/annuler/` - Annuler inscription
  - `POST /api/inscriptions/{id}/marquer_present/` - Marquer présent
- **Filtres** : Par `statut`, `present`
- **Recherche** : Par nom étudiant ou titre événement

## 🚀 Installation et Démarrage

### Prérequis
- Python 3.8+
- pip

### Installation
```bash
# Cloner le repository
git clone https://github.com/Kawla123/api-evenements-universitaires.git
cd api-evenements-universitaires

# Créer un environnement virtuel
python -m venv env
source env/bin/activate  # Linux/Mac
# ou
.\env\Scripts\activate   # Windows

# Installer les dépendances
pip install -r requirements.txt

# Appliquer les migrations
python manage.py migrate

# Créer un superutilisateur (optionnel)
python manage.py createsuperuser

# Lancer le serveur
python manage.py runserver
