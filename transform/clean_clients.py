import pandas as pd
import logging
import re
from datetime import date


def transform_clients(df: pd.DataFrame) -> pd.DataFrame:
    """
    Nettoyage des clients Mexora.
    """

    initial = len(df)

    # -----------------------------
    # R1 — Déduplication email
    # -----------------------------

    df["email_norm"] = (
        df["email"]
        .str.lower()
        .str.strip()
    )

    df = (
        df.sort_values("date_inscription")
        .drop_duplicates(
            subset=["email_norm"],
            keep="last"
        )
    )

    logging.info(
        f"[TRANSFORM CLIENTS] Doublons supprimés : {initial - len(df)}"
    )

    # -----------------------------
    # R2 — Standardisation sexe
    # -----------------------------

    mapping_sexe = {
        "m": "m",
        "f": "f",
        "1": "m",
        "0": "f",
        "homme": "m",
        "femme": "f",
        "male": "m",
        "female": "f"
    }

    df["sexe"] = (
        df["sexe"]
        .str.lower()
        .str.strip()
        .map(mapping_sexe)
        .fillna("inconnu")
    )

    # -----------------------------
    # R3 — Validation âge
    # -----------------------------

    df["date_naissance"] = pd.to_datetime(
        df["date_naissance"],
        errors="coerce"
    )

    today = pd.Timestamp(date.today())

    df["age"] = (
        today - df["date_naissance"]
    ).dt.days // 365

    invalides = (
        (df["age"] < 16) |
        (df["age"] > 100)
    )

    df.loc[
        invalides,
        "date_naissance"
    ] = pd.NaT

    logging.info(
        f"[TRANSFORM CLIENTS] Âges invalides : {invalides.sum()}"
    )

    # -----------------------------
    # R4 — Validation email
    # -----------------------------

    pattern = r'^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$'

    invalides_email = ~df["email"].str.match(
        pattern,
        na=False
    )

    df.loc[
        invalides_email,
        "email"
    ] = None

    logging.info(
        f"[TRANSFORM CLIENTS] Emails invalides : {invalides_email.sum()}"
    )

    # -----------------------------
    # R5 — Segmentation client
    # -----------------------------

    df["segment_client"] = "Bronze"

    logging.info(
        f"[TRANSFORM CLIENTS] Clients : {initial} → {len(df)} lignes"
    )

    return df
