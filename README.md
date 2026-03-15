# Weather Pipeline — dbt + Airflow + PostgreSQL

Pipeline de données météo qui récupère des données via l'API Weatherstack, les insère dans PostgreSQL, et les transforme avec dbt, le tout orchestré par Apache Airflow.

---

## Stack technique

- **Python** — collecte et insertion des données météo
- **PostgreSQL** — stockage des données brutes
- **dbt** — transformation et modélisation des données
- **Apache Airflow** — orchestration des tâches
- **Docker / Docker Compose** — infrastructure locale

---

## Structure du projet

```
weather_dbt_airflow/
├── app/
│   ├── api_request.py       # Appel à l'API Weatherstack
│   ├── insert_data.py       # Insertion dans PostgreSQL
│   ├── requirements.txt
│   └── Dockerfile
├── dags/
│   └── insert_dag.py        # DAG Airflow
├── dbt/
│   └── my_project/
│       ├── models/
│       │   ├── sources/     # Définition des sources
│       │   └── staging/     # Modèles de staging
│       └── dbt_project.yml
├── config/                  # Configuration Airflow
├── init.sql                 # Initialisation de la base
├── docker-compose.yml
└── Dockerfile
```

---

## Installation et lancement

### 1. Prérequis

- Docker et Docker Compose installés
- Une clé API [Weatherstack](https://weatherstack.com/) (plan gratuit suffisant)

### 2. Configuration des variables d'environnement

Copier le fichier d'exemple et remplir les valeurs :

```bash
cp .env.example .env
```

Contenu de `.env` à remplir :

```env
# API Weatherstack
WEATHERSTACK_API_KEY=your_api_key_here

# PostgreSQL
POSTGRES_USER=your_user
POSTGRES_PASSWORD=your_password
POSTGRES_DB=your_db

# Airflow
AIRFLOW_UID=50000
AIRFLOW__CORE__FERNET_KEY=your_fernet_key
AIRFLOW__API_AUTH__JWT_SECRET=your_jwt_secret
_AIRFLOW_WWW_USER_USERNAME=airflow
_AIRFLOW_WWW_USER_PASSWORD=airflow
```

Pour générer une Fernet key :

```bash
python -c "from cryptography.fernet import Fernet; print(Fernet.generate_key().decode())"
```

### 3. Configurer dbt

Créer le fichier `dbt/profiles.yml` (ne **jamais** versionner ce fichier) :

```yaml
my_project:
  outputs:
    dev:
      type: postgres
      host: postgres
      user: "{{ env_var('POSTGRES_USER') }}"
      pass: "{{ env_var('POSTGRES_PASSWORD') }}"
      dbname: "{{ env_var('POSTGRES_DB') }}"
      schema: public
      port: 5432
      threads: 4
  target: dev
```

### 4. Lancer les services

```bash
docker-compose up -d
```

Accès aux interfaces :

- **Airflow UI** : [http://localhost:8080](http://localhost:8080)
- **PostgreSQL** : `localhost:5432`

---

## Fonctionnement du pipeline

1. Le DAG Airflow (`insert_dag.py`) se déclenche selon la planification configurée
2. Il appelle `api_request.py` qui interroge l'API Weatherstack pour plusieurs villes
3. Les données sont insérées brutes dans PostgreSQL via `insert_data.py`
4. dbt transforme les données brutes en modèles propres (staging)

---

## Sécurité — ce qui ne doit JAMAIS être versionné

| Fichier | Raison |
|--------|--------|
| `.env` | Toutes les variables secrètes |
| `app/api_request.py` (version avec clé en dur) | Clé API Weatherstack exposée |
| `dbt/profiles.yml` | Identifiants de base de données |
| `config/airflow.cfg` | Fernet key Airflow |
| `dbt/.user.yml` | ID utilisateur dbt |
| `venv/` | Environnement virtuel (lourd, inutile) |
| `dbt/my_project/target/` | Fichiers compilés dbt |
| `dbt/my_project/logs/` | Logs dbt |
| `logs/` | Logs Airflow |

---

## Modèles dbt

### Sources

Définie dans `models/sources/sources.yml` — pointe vers la table brute `weather_data` dans PostgreSQL.

### Staging

Le modèle `staging.sql` nettoie et normalise les données brutes (typage, renommage de colonnes, filtrage).

---

## Développement local sans Docker

```bash
cd app
python -m venv venv
source venv/bin/activate  # Windows : venv\Scripts\activate
pip install -r requirements.txt
export WEATHERSTACK_API_KEY=your_key
python api_request.py
```
