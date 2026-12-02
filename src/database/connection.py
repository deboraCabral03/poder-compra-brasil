
import os
import oracledb
from pathlib import Path
from dotenv import load_dotenv

# Localiza o .env na raiz do projeto
PROJECT_ROOT = Path(__file__).resolve().parents[2]
load_dotenv(PROJECT_ROOT / ".env")


def get_connection():
    required_variables = [
        "DB_USER",
        "DB_PASSWORD",
        "DB_TNS_NAME",
        "DB_WALLET_DIR",
        "DB_WALLET_PASSWORD",
    ]

    missing = [
        variable
        for variable in required_variables
        if not os.getenv(variable)
    ]

    if missing:
        raise ValueError(
            f"Variáveis ausentes no .env: {', '.join(missing)}"
        )

    connection = oracledb.connect(
        user=os.getenv("DB_USER"),
        password=os.getenv("DB_PASSWORD"),
        dsn=os.getenv("DB_TNS_NAME"),
        config_dir=os.getenv("DB_WALLET_DIR"),
        wallet_location=os.getenv("DB_WALLET_DIR"),
        wallet_password=os.getenv("DB_WALLET_PASSWORD"),
    )

    return connection
