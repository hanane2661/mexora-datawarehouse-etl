from sqlalchemy import create_engine
import logging


def get_engine():
    """
    Connexion PostgreSQL.
    """

    user = "postgres"

    password = "postgres123"

    host = "localhost"

    port = "5432"

    database = "mexora_dwh"

    url = (
        f"postgresql+psycopg2://"
        f"{user}:{password}@"
        f"{host}:{port}/{database}"
    )

    engine = create_engine(url)

    logging.info(
        "[LOAD] Connexion PostgreSQL réussie"
    )

    return engine


def load_table(
    df,
    table_name,
    engine
):
    """
    Charge une table dans PostgreSQL.
    """

    df.to_sql(
        table_name,
        engine,
        if_exists="replace",
        index=False
    )

    logging.info(
        f"[LOAD] Table {table_name} chargée"
    )
