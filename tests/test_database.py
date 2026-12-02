
from src.database.connection import get_connection


def test_database_connection():
    connection = get_connection()

    try:
        with connection.cursor() as cursor:
            cursor.execute("SELECT USER FROM DUAL")
            usuario = cursor.fetchone()[0]

            print("Conexão com Oracle realizada com sucesso!")
            print("Usuário conectado:", usuario)

    finally:
        connection.close()
        print("Conexão encerrada.")


if __name__ == "__main__":
    test_database_connection()
