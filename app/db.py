import os
from getpass import getpass

import mysql.connector


def get_connection(database=None):
    password = os.getenv("DB_PASSWORD")
    if password is None:
        password = getpass("MySQL password: ")
    return mysql.connector.connect(
        host=os.getenv("DB_HOST", "localhost"),
        port=int(os.getenv("DB_PORT", "3306")),
        database=database or os.getenv("DB_NAME", "inventario_portafolio"),
        user=os.getenv("DB_USER", "root"),
        password=password,
        autocommit=True,
    )
