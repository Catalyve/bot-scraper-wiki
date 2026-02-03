# BotScraperWiki

Il s'agit d'un **bot Discord développé en Python** combiné à un **script de scraping**.  
Le bot permet d’automatiser la récupération d’informations depuis le web et de les exploiter directement via Discord.

Projet conçu pour démontrer des compétences en **automatisation**, **programmation Python**, **gestion de données** et **bonnes pratiques de sécurité**.

---

## Objectif du projet

Ce projet a été réalisé afin de démontrer :

- la création d’un **bot Discord fonctionnel**
- l’utilisation d’un **script de scraping web**
- la séparation claire entre logique du bot et logique de collecte de données
- la gestion sécurisée des informations sensibles (`.env`)
- une structure de projet simple, claire et exploitable

---

## Fonctionnalités

- Connexion automatique à un bot Discord
- Récupération de données via scraping
- Traitement et exploitation des données récupérées
- Interaction avec les utilisateurs depuis Discord
- Séparation des responsabilités :
  - bot Discord → `bot.py`
  - scraping → `scraper.py`

---

## Logique de fonctionnement

- Le bot Discord est lancé depuis `bot.py`
- Les données sont récupérées via `scraper.py`
- Le token Discord est stocké dans un fichier `.env`
- Les informations sensibles ne sont **pas versionnées**
- Le projet reste facilement testable et maintenable

---

## Structure du projet

```text
BotScraperWiki/
│
├── bot.py               # Bot Discord principal
├── scraper.py           # Script de scraping
├── requirements.txt     # Dépendances Python
├── README.md
├── .env                 # Variables d’environnement (token Discord)
│
└── env/                 # Environnement virtuel local (non versionné)
```

---

## Technologies utilisées

- **Python 3**
- **Discord API**
- **Web scraping**
- **python-dotenv**
- **Environnement virtuel Python**

---

##  Installation

### Installation rapide

```bash
pip install -r requirements.txt
```

### Installation recommandée (venv)

**Windows (PowerShell)**

```bash
python -m venv env
.\env\Scripts\Activate.ps1
pip install -r requirements.txt
```

**macOS / Linux**

```bash
python3 -m venv env
source env/bin/activate
pip install -r requirements.txt
```

---

## Configuration

Créer un fichier `.env` à la racine du projet :

```text
DISCORD_TOKEN=VOTRE_TOKEN_DISCORD
```

Ce fichier est volontairement exclu du dépôt Git pour des raisons de sécurité.

---

##  Lancer le projet

```bash
python bot.py
```

Le bot se connecte automatiquement à Discord.

---

## Remarques 

- Le projet met en avant une **démarche professionnelle**
- La gestion des secrets est volontairement séparée du code
- Le projet peut évoluer vers une architecture plus complexe

---

## Améliorations possibles

- Ajout de nouvelles commandes Discord
- Stockage des données en base (SQLite / JSON)
- Interface web de visualisation
- Hébergement du bot sur un serveur distant
- Modularisation avancée du scraping

---

## Licence

License MIT
