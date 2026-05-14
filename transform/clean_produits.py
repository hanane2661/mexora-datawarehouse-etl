import pandas as pd
import logging


def transform_produits(df: pd.DataFrame) -> pd.DataFrame:
    """
    Nettoyage des produits Mexora.
    """

    initial = len(df)

    # -----------------------------
    # Standardisation catégories
    # -----------------------------

    df["categorie"] = (
        df["categorie"]
        .str.lower()
        .str.strip()
        .replace({
            "electronique": "Electronique",
            "mode": "Mode",
            "alimentation": "Alimentation"
        })
    )

    logging.info(
        "[TRANSFORM PRODUITS] Catégories standardisées"
    )

    # -----------------------------
    # Prix catalogue manquants
    # -----------------------------

    manquants = df["prix_catalogue"].isna().sum()

    moyenne = pd.to_numeric(
        df["prix_catalogue"],
        errors="coerce"
    ).mean()

    df["prix_catalogue"] = (
        pd.to_numeric(
            df["prix_catalogue"],
            errors="coerce"
        )
        .fillna(moyenne)
    )

    logging.info(
        f"[TRANSFORM PRODUITS] Prix manquants remplacés : {manquants}"
    )

    logging.info(
        f"[TRANSFORM PRODUITS] Produits : {initial} → {len(df)} lignes"
    )

    return df
