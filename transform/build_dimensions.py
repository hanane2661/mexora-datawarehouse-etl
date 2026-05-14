import pandas as pd


def build_dim_temps(
    date_debut="2022-01-01",
    date_fin="2026-12-31"
) -> pd.DataFrame:
    """
    Construction de la dimension temps.
    """

    dates = pd.date_range(
        start=date_debut,
        end=date_fin,
        freq="D"
    )

    df = pd.DataFrame({
        "id_date": dates.strftime("%Y%m%d").astype(int),
        "date_complete": dates,
        "jour": dates.day,
        "mois": dates.month,
        "trimestre": dates.quarter,
        "annee": dates.year,
        "semaine": dates.isocalendar().week,
        "libelle_jour": dates.strftime("%A"),
        "libelle_mois": dates.strftime("%B"),
        "est_weekend": dates.dayofweek >= 5
    })

    # -----------------------------
    # Ramadan
    # -----------------------------

    df["periode_ramadan"] = False

    ramadan_2024 = (
        (df["date_complete"] >= "2024-03-10") &
        (df["date_complete"] <= "2024-04-09")
    )

    df.loc[
        ramadan_2024,
        "periode_ramadan"
    ] = True

    # -----------------------------
    # Jours fériés
    # -----------------------------

    jours_feries = [
        "2024-01-01",
        "2024-05-01",
        "2024-07-30",
        "2024-11-18"
    ]

    df["est_ferie_maroc"] = (
        df["date_complete"]
        .astype(str)
        .isin(jours_feries)
    )

    return df


def build_dim_client(
    df_clients: pd.DataFrame
) -> pd.DataFrame:
    """
    Construction DIM_CLIENT.
    """

    dim_client = pd.DataFrame({

        "id_client_sk": range(
            1,
            len(df_clients) + 1
        ),

        "id_client_nk": df_clients["id_client"],

        "nom_complet": (
            df_clients["prenom"]
            + " "
            + df_clients["nom"]
        ),

        "tranche_age": pd.cut(
            df_clients["age"].fillna(0),
            bins=[0, 18, 25, 35, 45, 55, 65, 120],
            labels=[
                "<18",
                "18-24",
                "25-34",
                "35-44",
                "45-54",
                "55-64",
                "65+"
            ]
        ),

        "sexe": df_clients["sexe"],

        "ville": df_clients["ville"],

        "region_admin": "Maroc",

        "segment_client": df_clients["segment_client"],

        "canal_acquisition": (
            df_clients["canal_acquisition"]
        ),

        # SCD Type 2

        "date_debut": pd.Timestamp.today(),

        "date_fin": pd.Timestamp(
            "9999-12-31"
        ),

        "est_actif": True
    })

    return dim_client


def build_dim_produit(
    df_produits: pd.DataFrame
) -> pd.DataFrame:
    """
    Construction DIM_PRODUIT.
    """

    dim_produit = pd.DataFrame({

        "id_produit_sk": range(
            1,
            len(df_produits) + 1
        ),

        "id_produit_nk": (
            df_produits["id_produit"]
        ),

        "nom_produit": (
            df_produits["nom"]
        ),

        "categorie": (
            df_produits["categorie"]
        ),

        "sous_categorie": (
            df_produits["sous_categorie"]
        ),

        "marque": (
            df_produits["marque"]
        ),

        "fournisseur": (
            df_produits["fournisseur"]
        ),

        "prix_standard": (
            df_produits["prix_catalogue"]
        ),

        "origine_pays": (
            df_produits["origine_pays"]
        ),

        # SCD Type 2

        "date_debut": pd.Timestamp.today(),

        "date_fin": pd.Timestamp(
            "9999-12-31"
        ),

        "est_actif": True
    })

    return dim_produit


def build_dim_region(
    df_regions: pd.DataFrame
) -> pd.DataFrame:
    """
    Construction DIM_REGION.
    """

    dim_region = pd.DataFrame({

        "id_region": range(
            1,
            len(df_regions) + 1
        ),

        "ville": (
            df_regions["nom_ville_standard"]
        ),

        "province": (
            df_regions["province"]
        ),

        "region_admin": (
            df_regions["region_admin"]
        ),

        "zone_geo": (
            df_regions["zone_geo"]
        ),

        "pays": "Maroc"
    })

    return dim_region


def build_dim_livreur(
    df_commandes: pd.DataFrame
) -> pd.DataFrame:
    """
    Construction DIM_LIVREUR.
    """

    livreurs = (
        df_commandes[
            ["id_livreur"]
        ]
        .drop_duplicates()
        .reset_index(drop=True)
    )

    dim_livreur = pd.DataFrame({

        "id_livreur": range(
            1,
            len(livreurs) + 1
        ),

        "id_livreur_nk": (
            livreurs["id_livreur"]
        ),

        "nom_livreur": (
            "Livreur_"
            + livreurs.index.astype(str)
        ),

        "type_transport": "Moto",

        "zone_couverture": "Maroc"
    })

    return dim_livreur


def build_fait_ventes(
    df_commandes: pd.DataFrame,
    dim_client: pd.DataFrame,
    dim_produit: pd.DataFrame,
    dim_region: pd.DataFrame
) -> pd.DataFrame:
    """
    Construction FAIT_VENTES.
    """

    # -----------------------------
    # Calcul mesures
    # -----------------------------

    df_commandes["montant_ht"] = (
        df_commandes["quantite"].astype(float)
        * df_commandes["prix_unitaire"].astype(float)
    )

    df_commandes["montant_ttc"] = (
        df_commandes["montant_ht"] * 1.2
    )

    df_commandes["cout_livraison"] = 30

    df_commandes["delai_livraison_jours"] = 3

    df_commandes["remise_pct"] = 0

    # -----------------------------
    # Jointure CLIENT
    # -----------------------------

    fait = df_commandes.merge(
        dim_client[
            ["id_client_sk", "id_client_nk"]
        ],
        left_on="id_client",
        right_on="id_client_nk",
        how="left"
    )

    # -----------------------------
    # Jointure PRODUIT
    # -----------------------------

    fait = fait.merge(
        dim_produit[
            ["id_produit_sk", "id_produit_nk"]
        ],
        left_on="id_produit",
        right_on="id_produit_nk",
        how="left"
    )

    # -----------------------------
    # Création id_date
    # -----------------------------

    fait["id_date"] = (
        fait["date_commande"]
        .dt.strftime("%Y%m%d")
        .astype(int)
    )

    # -----------------------------
    # Région simplifiée
    # -----------------------------

    mapping_region = {
        "Tanger": 1,
        "Casablanca": 2,
        "Rabat": 3,
        "Marrakech": 4
    }

    fait["id_region"] = (
        fait["ville_livraison"]
        .map(mapping_region)
    )

    # -----------------------------
    # id_livreur simplifié
    # -----------------------------

    fait["id_livreur"] = 1

    # -----------------------------
    # Table finale
    # -----------------------------

    fait_ventes = pd.DataFrame({

        "id_date": fait["id_date"],

        "id_client": fait["id_client_sk"],

        "id_produit": fait["id_produit_sk"],

        "id_region": fait["id_region"],

        "id_livreur": fait["id_livreur"],

        "quantite_vendue": (
            fait["quantite"].astype(float)
        ),

        "montant_ht": fait["montant_ht"],

        "montant_ttc": fait["montant_ttc"],

        "cout_livraison": (
            fait["cout_livraison"]
        ),

        "delai_livraison_jours": (
            fait["delai_livraison_jours"]
        ),

        "remise_pct": fait["remise_pct"],

        "statut_commande": fait["statut"]
    })

    return fait_ventes
