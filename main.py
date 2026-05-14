import logging
from extract.extractor import (
    extract_commandes,
    extract_clients,
    extract_produits,
    extract_regions
)

from transform.clean_commandes import (
    transform_commandes
)

from transform.clean_clients import (
    transform_clients
)

from transform.clean_produits import (
    transform_produits
)

from transform.build_dimensions import (
    build_dim_temps,
    build_dim_client,
    build_dim_produit,
    build_dim_region,
    build_dim_livreur,
    build_fait_ventes
)

from load.loader import (
    get_engine,
    load_table
)

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s"
)

print("=" * 50)
print("DÉMARRAGE PIPELINE ETL MEXORA")
print("=" * 50)

# -----------------------------
# EXTRACT
# -----------------------------

df_commandes = extract_commandes(
    "data/commandes_mexora.csv"
)

df_clients = extract_clients(
    "data/clients_mexora.csv"
)

df_produits = extract_produits(
    "data/produits_mexora.json"
)

df_regions = extract_regions(
    "data/regions_maroc.csv"
)

print("\nEXTRACTION TERMINÉE AVEC SUCCÈS")

# -----------------------------
# TRANSFORM COMMANDES
# -----------------------------

print("\n--- PHASE TRANSFORM COMMANDES ---")

df_commandes_clean = transform_commandes(
    df_commandes
)

print("\nTRANSFORMATION COMMANDES TERMINÉE")


# -----------------------------
# TRANSFORM CLIENTS
# -----------------------------

print("\n--- PHASE TRANSFORM CLIENTS ---")

df_clients_clean = transform_clients(
    df_clients
)

print("\nTRANSFORMATION CLIENTS TERMINÉE")

# -----------------------------
# TRANSFORM PRODUITS
# -----------------------------

print("\n--- PHASE TRANSFORM PRODUITS ---")

df_produits_clean = transform_produits(
    df_produits
)

print("\nTRANSFORMATION PRODUITS TERMINÉE")

# -----------------------------
# BUILD DIM TEMPS
# -----------------------------

print("\n--- CONSTRUCTION DIM_TEMPS ---")

dim_temps = build_dim_temps()

print(dim_temps.head())

print("\nDIM_TEMPS CONSTRUITE")

# -----------------------------
# BUILD DIM CLIENT
# -----------------------------

print("\n--- CONSTRUCTION DIM_CLIENT ---")

dim_client = build_dim_client(
    df_clients_clean
)

print(dim_client.head())

print("\nDIM_CLIENT CONSTRUITE")

# -----------------------------
# BUILD DIM PRODUIT
# -----------------------------

print("\n--- CONSTRUCTION DIM_PRODUIT ---")

dim_produit = build_dim_produit(
    df_produits_clean
)

print(dim_produit.head())

print("\nDIM_PRODUIT CONSTRUITE")

# -----------------------------
# BUILD DIM REGION
# -----------------------------

print("\n--- CONSTRUCTION DIM_REGION ---")

dim_region = build_dim_region(
    df_regions
)

print(dim_region.head())

print("\nDIM_REGION CONSTRUITE")

# -----------------------------
# BUILD DIM LIVREUR
# -----------------------------

print("\n--- CONSTRUCTION DIM_LIVREUR ---")

dim_livreur = build_dim_livreur(
    df_commandes_clean
)

print(dim_livreur.head())

print("\nDIM_LIVREUR CONSTRUITE")

# -----------------------------
# BUILD FAIT_VENTES
# -----------------------------

print("\n--- CONSTRUCTION FAIT_VENTES ---")

fait_ventes = build_fait_ventes(
    df_commandes_clean,
    dim_client,
    dim_produit,
    dim_region
)

print(fait_ventes.head())

print("\nFAIT_VENTES CONSTRUITE")


# -----------------------------
# LOAD POSTGRESQL
# -----------------------------

print("\n--- CHARGEMENT POSTGRESQL ---")

engine = get_engine()

load_table(
    dim_temps,
    "dim_temps",
    engine
)

load_table(
    dim_client,
    "dim_client",
    engine
)

load_table(
    dim_produit,
    "dim_produit",
    engine
)

load_table(
    dim_region,
    "dim_region",
    engine
)

load_table(
    dim_livreur,
    "dim_livreur",
    engine
)

load_table(
    fait_ventes,
    "fait_ventes",
    engine
)

print("\nTOUTES LES TABLES ONT ÉTÉ CHARGÉES")
