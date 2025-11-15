# Pipeline de Données Météo avec Dagster et DBT

## 📌 Objectif du projet
Ce projet consiste à concevoir et déployer une **pipeline de données de bout en bout** pour récupérer, transformer et exploiter des données météorologiques à partir de l’API Open-Météo.  
L’objectif pédagogique est de découvrir et pratiquer **Dagster** comme orchestrateur et **DBT** pour les transformations ELT.

---

## 🛠 Technologies utilisées
- **Python 3.11**
- **Dagster** : orchestration de pipeline de données
- **DBT** : transformations ELT dans le Data Warehouse
- **Snowflake** : stockage des données (ou alternative locale pour tests)
- **Open-Météo API** : récupération des données météo
- **Logging & Exceptions** : suivi et debug des étapes
- **.env** : gestion des variables d’environnement

---

## 🔄 Fonctionnement du pipeline

### 1️⃣ Récupération des données
- Une fonction `get_weather_data` interroge l’API Open-Météo pour plusieurs villes (Paris, Lyon, Marseille, Lille).
- Les données sont récupérées au format **JSON brut**.
- Les logs suivent l’état de la récupération et les exceptions critiques sont levées en cas d’erreur.

### 2️⃣ Sauvegarde dans Snowflake
- Les données JSON sont insérées dans la table `weather_data_table` avec les champs :
  - `city` : nom de la ville
  - `weather_data` : JSON complet de l’API
  - `created_at` : timestamp de l’insertion
- Une fonction `save_to_snowflake` gère l’insertion et les erreurs critiques avec logs.

### 3️⃣ Orchestration avec Dagster
- La fonction principale `fetch_and_save_weather_data` est décorée avec `@op` et yield des `AssetMaterialization`.
- **Assets** : représentent les données météo brutes pour chaque ville.
- **Jobs** : exécutent la pipeline complète en respectant les dépendances.
- **Schedules & Sensors** : planification future des exécutions et déclenchement sur événement.
- **Partitions** : permet de gérer les traitements par segments (ex. par ville ou par jour).

### 4️⃣ Transformation avec DBT
- Une fois les données brutes dans Snowflake :
  - **Staging** : nettoyage et normalisation des données.
  - **Marts** : création de modèles finaux pour analyses et visualisations.
- DBT permet également de générer des tableaux de bord et rapports pour l’aide à la décision.

### 5️⃣ Visualisation et Monitoring
- Dagit (UI de Dagster) permet :
  - Suivi de l’exécution des jobs et assets.
  - Consultation des logs pour debug.
- Les erreurs et événements critiques sont loggés pour faciliter le suivi.

---


