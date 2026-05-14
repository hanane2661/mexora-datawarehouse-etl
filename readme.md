# Mexora Analytics — Pipeline ETL & Data Warehouse

## 📌 Description du projet

Ce projet a été réalisé dans le cadre du module de **Data Engineering**.

L’objectif principal est de concevoir et implémenter une chaîne décisionnelle complète pour l’entreprise fictive **Mexora**, une marketplace e-commerce marocaine spécialisée dans :

- l’électronique ;
- la mode ;
- l’alimentation.

Le projet couvre l’ensemble du processus décisionnel :

- extraction des données ;
- transformation et nettoyage ;
- chargement dans un Data Warehouse PostgreSQL ;
- analyse SQL ;
- création d’un dashboard Power BI.

---

## 🎯 Objectifs du projet

Le projet vise à :

- concevoir un pipeline ETL complet ;
- nettoyer et transformer des données hétérogènes ;
- construire un Data Warehouse dimensionnel ;
- implémenter des Slowly Changing Dimensions (SCD) ;
- analyser les données avec SQL ;
- visualiser les indicateurs métier avec Power BI.

---

## 🏗️ Architecture du projet

Le projet suit une architecture ETL modulaire organisée comme suit :

```bash
mexora_etl/
│
├── config/
│   └── __init__.py
│
├── data/
│   ├── commandes_mexora.csv
│   ├── clients_mexora.csv
│   ├── produits_mexora.json
│   └── regions_maroc.csv
│
├── extract/
│   ├── __init__.py
│   └── extractor.py
│
├── transform/
│   ├── __init__.py
│   ├── clean_commandes.py
│   ├── clean_clients.py
│   ├── clean_produits.py
│   ├── build_dimensions.py
│   └── build_facts.py
│
├── load/
│   ├── __init__.py
│   └── loader.py
│
├── utils/
│   └── __init__.py
│
├── logs/
│
├── generate_data.py
├── main.py
├── requirements.txt
└── README.md
```

---

## 🧰 Technologies utilisées

Les technologies suivantes ont été utilisées dans ce projet :

- Python
- Pandas
- NumPy
- PostgreSQL
- SQLAlchemy
- Power BI
- VS Code
- Git & GitHub

---

## ⭐ Modélisation du Data Warehouse

Le Data Warehouse a été conçu selon un modèle dimensionnel en étoile (Star Schema).

### 📌 Table de faits

- FAIT_VENTES

### 📌 Dimensions

- DIM_CLIENT
- DIM_PRODUIT
- DIM_REGION
- DIM_TEMPS
- DIM_LIVREUR

Cette modélisation permet d’optimiser les analyses décisionnelles et les performances des requêtes SQL.

---

## 🔄 Pipeline ETL

Le pipeline ETL se compose de trois étapes principales :

### 1️⃣ Extraction

Chargement des données depuis plusieurs fichiers :

- CSV
- JSON

Les données simulées représentent :

- les commandes ;
- les clients ;
- les produits ;
- les régions.

### 2️⃣ Transformation

Les principales transformations effectuées sont :

#### ✔️ Nettoyage des données

- suppression des doublons ;
- correction des formats de dates ;
- suppression des valeurs invalides ;
- standardisation des catégories.

#### ✔️ Harmonisation des données

- uniformisation des villes ;
- normalisation des statuts de commandes ;
- gestion des valeurs manquantes.

#### ✔️ Segmentation métier

Segmentation des clients :

- Bronze ;
- Silver ;
- Gold.

### 3️⃣ Chargement

Les données transformées sont chargées automatiquement dans PostgreSQL :

- dimensions ;
- table de faits.

---

## 🕓 Slowly Changing Dimensions (SCD)

Le projet implémente des stratégies SCD Type 2 pour :

- DIM_CLIENT ;
- DIM_PRODUIT.

Cette approche permet :

- de conserver l’historique des changements ;
- de maintenir la cohérence analytique ;
- d’assurer une meilleure qualité décisionnelle.

---

## 📊 Dashboard Power BI

Un dashboard décisionnel a été développé avec Power BI afin de visualiser les principaux indicateurs métier.

Le dashboard permet :

- l’analyse du chiffre d’affaires ;
- l’analyse des ventes par région ;
- l’identification des produits les plus vendus ;
- l’analyse des segments clients ;
- le suivi des retours produits.

---

## 🗄️ Base de données PostgreSQL

### 📌 Base utilisée

```text
mexora_dwh
```

### 📌 Tables créées

#### Dimensions

- dim_client
- dim_produit
- dim_region
- dim_temps
- dim_livreur

#### Table de faits

- fait_ventes

---

## ⚙️ Installation et exécution

### 1️⃣ Cloner le projet

```bash
git clone https://github.com/votre-repository/mexora-etl.git
```

### 2️⃣ Accéder au dossier

```bash
cd mexora_etl
```

### 3️⃣ Installer les dépendances

```bash
pip install -r requirements.txt
```

### 4️⃣ Générer les données

```bash
python generate_data.py
```

### 5️⃣ Exécuter le pipeline ETL

```bash
python main.py
```

---

## 📈 Requêtes analytiques réalisées

Les analyses SQL réalisées permettent notamment :

- le calcul du chiffre d’affaires par région ;
- l’identification des produits les plus vendus ;
- l’analyse des segments clients ;
- l’analyse des retours produits ;
- l’étude des performances logistiques.

---

## 🚀 Perspectives d’amélioration

Le projet peut être amélioré par :

- l’intégration d’Apache Spark ;
- l’automatisation du pipeline ;
- l’ajout d’API temps réel ;
- l’intégration d’outils Big Data ;
- l’utilisation d’un orchestrateur comme Airflow.

---

## 👩‍💻 Auteur

### Réalisé par

- Hanane Elhaimer

### Module

- Data Engineering

### Université

- FSTT

---

## 📌 Remarque

Ce projet a été réalisé dans un objectif pédagogique afin de mettre en pratique les concepts fondamentaux du Data Engineering et des systèmes décisionnels.