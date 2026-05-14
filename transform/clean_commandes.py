import pandas as pd
import logging


def charger_referentiel_villes(filepath: str) -> dict:
    """
    Charge le référentiel officiel des villes.
    """

    df_regions = pd.read_csv(filepath)

    mapping = {
        "tanger": "Tanger",
        "tng": "Tanger",
        "tnja": "Tanger",
        "casa": "Casablanca",
        "rabat": "Rabat",
        "marrakech": "Marrakech"
    }

    return mapping


def transform_commandes(df: pd.DataFrame) -> pd.DataFrame:
    """
    Nettoyage des commandes Mexora.
    """

    initial = len(df)

    # -----------------------------
    # R1 — Suppression doublons
    # -----------------------------

    df = df.drop_duplicates(
        subset=["id_commande"],
        keep="last"
    )

    logging.info(
        f"[TRANSFORM] Doublons supprimés : {initial - len(df)}"
    )

    # -----------------------------
    # R2 — Dates
    # -----------------------------

    df["date_commande"] = pd.to_datetime(
        df["date_commande"],
        format="mixed",
        dayfirst=True,
        errors="coerce"
    )

    invalides = df["date_commande"].isna().sum()

    df = df.dropna(subset=["date_commande"])

    logging.info(
        f"[TRANSFORM] Dates invalides supprimées : {invalides}"
    )

    # -----------------------------
    # R3 — Harmonisation villes
    # -----------------------------

    mapping = charger_referentiel_villes(
        "data/regions_maroc.csv"
    )

    df["ville_livraison"] = (
        df["ville_livraison"]
        .str.lower()
        .str.strip()
    )

    df["ville_livraison"] = (
        df["ville_livraison"]
        .map(mapping)
        .fillna("Non renseignée")
    )

    # -----------------------------
    # R4 — Standardisation statuts
    # -----------------------------

    mapping_statuts = {
        "livré": "livré",
        "DONE": "livré",
        "OK": "en_cours",
        "KO": "annulé",
        "annulé": "annulé",
        "retourné": "retourné"
    }

    df["statut"] = (
        df["statut"]
        .replace(mapping_statuts)
    )

    # -----------------------------
    # R5 — Quantités négatives
    # -----------------------------

    avant = len(df)

    df = df[
        df["quantite"].astype(float) > 0
    ]

    logging.info(
        f"[TRANSFORM] Quantités invalides supprimées : {avant - len(df)}"
    )

    # -----------------------------
    # R6 — Prix à 0
    # -----------------------------

    avant = len(df)

    df = df[
        df["prix_unitaire"].astype(float) > 0
    ]

    logging.info(
        f"[TRANSFORM] Prix nuls supprimés : {avant - len(df)}"
    )

    # -----------------------------
    # R7 — Livreurs manquants
    # -----------------------------

    manquants = df["id_livreur"].isna().sum()

    df["id_livreur"] = (
        df["id_livreur"]
        .fillna("-1")
    )

    logging.info(
        f"[TRANSFORM] Livreurs manquants remplacés : {manquants}"
    )

    logging.info(
        f"[TRANSFORM] Commandes : {initial} → {len(df)} lignes"
    )

    return df
