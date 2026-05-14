import pandas as pd
import random
import json
from faker import Faker
from datetime import datetime, timedelta

fake = Faker('fr_FR')

# -----------------------------
# REGIONS MAROC
# -----------------------------

regions = [
    ["TNG", "Tanger", "Tanger-Assilah",
        "Tanger-Tétouan-Al Hoceïma", "Nord", 1200000, "90000"],
    ["CAS", "Casablanca", "Casablanca",
        "Casablanca-Settat", "Centre", 3500000, "20000"],
    ["RAB", "Rabat", "Rabat", "Rabat-Salé-Kénitra", "Centre", 1800000, "10000"],
    ["MRK", "Marrakech", "Marrakech", "Marrakech-Safi", "Sud", 1500000, "40000"],
]

df_regions = pd.DataFrame(regions, columns=[
    "code_ville", "nom_ville_standard", "province",
    "region_admin", "zone_geo", "population", "code_postal"
])

df_regions.to_csv("data/regions_maroc.csv", index=False)

print("regions_maroc.csv créé")


# -----------------------------
# PRODUITS
# -----------------------------

categories = ["Electronique", "Mode", "Alimentation"]

produits = []

for i in range(1, 31):
    categorie = random.choice(categories)

    produit = {
        "id_produit": f"P{i:03}",
        "nom": fake.word().capitalize(),
        "categorie": random.choice([
            categorie.lower(),
            categorie.upper(),
            categorie
        ]),
        "sous_categorie": fake.word(),
        "marque": fake.company(),
        "fournisseur": fake.company(),
        "prix_catalogue": round(random.uniform(50, 15000), 2),
        "origine_pays": random.choice(["Maroc", "France", "USA", "Chine"]),
        "date_creation": str(fake.date_between(start_date='-2y', end_date='today')),
        "actif": random.choice([True, True, True, False])
    }

    # Quelques prix NULL
    if random.random() < 0.1:
        produit["prix_catalogue"] = None

    produits.append(produit)

with open("data/produits_mexora.json", "w", encoding="utf-8") as f:
    json.dump({"produits": produits}, f, ensure_ascii=False, indent=4)

print("produits_mexora.json créé")


# -----------------------------
# CLIENTS
# -----------------------------

clients = []

villes_incorrectes = [
    "tanger", "TANGER", "Tnja",
    "Casa", "Rabat", "Marrakech"
]

for i in range(1, 201):

    email = fake.email()

    # Mauvais emails
    if random.random() < 0.05:
        email = fake.first_name()

    sexe = random.choice([
        "m", "f", "Homme", "Femme", "1", "0"
    ])

    client = {
        "id_client": f"C{i:03}",
        "nom": fake.last_name(),
        "prenom": fake.first_name(),
        "email": email,
        "date_naissance": str(fake.date_of_birth(minimum_age=15, maximum_age=110)),
        "sexe": sexe,
        "ville": random.choice(villes_incorrectes),
        "telephone": fake.phone_number(),
        "date_inscription": str(fake.date_between(start_date='-3y', end_date='today')),
        "canal_acquisition": random.choice([
            "Facebook", "Instagram", "Google Ads", "Email"
        ])
    }

    clients.append(client)

df_clients = pd.DataFrame(clients)

# Ajouter doublons
df_clients = pd.concat([df_clients, df_clients.sample(10)])

df_clients.to_csv("data/clients_mexora.csv", index=False)

print("clients_mexora.csv créé")


# -----------------------------
# COMMANDES
# -----------------------------

commandes = []

statuts = [
    "livré", "DONE", "OK",
    "annulé", "KO", "retourné"
]

villes_commandes = [
    "tanger", "TNG", "TANGER",
    "Tnja", "Casa", "Rabat"
]

for i in range(1, 2001):

    date_cmd = fake.date_between(start_date='-2y', end_date='today')

    # formats dates mélangés
    format_date = random.choice([
        "%d/%m/%Y",
        "%Y-%m-%d",
        "%b %d %Y"
    ])

    commande = {
        "id_commande": f"CMD{i:05}",
        "id_client": f"C{random.randint(1,200):03}",
        "id_produit": f"P{random.randint(1,30):03}",
        "date_commande": date_cmd.strftime(format_date),
        "quantite": random.choice([
            random.randint(1, 5),
            -1
        ]),
        "prix_unitaire": random.choice([
            round(random.uniform(20, 15000), 2),
            0
        ]),
        "statut": random.choice(statuts),
        "ville_livraison": random.choice(villes_commandes),
        "mode_paiement": random.choice([
            "Carte", "Cash", "Virement"
        ]),
        "id_livreur": random.choice([
            f"L{random.randint(1,20):03}",
            None
        ]),
        "date_livraison": str(
            date_cmd + timedelta(days=random.randint(1, 7))
        )
    }

    commandes.append(commande)

df_commandes = pd.DataFrame(commandes)

# Ajouter doublons
df_commandes = pd.concat([
    df_commandes,
    df_commandes.sample(50)
])

df_commandes.to_csv("data/commandes_mexora.csv", index=False)

print("commandes_mexora.csv créé")

print("TOUS LES FICHIERS ONT ÉTÉ GÉNÉRÉS")
