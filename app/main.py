from mysql.connector import Error

from .cli import InventoryCLI
from .db import get_connection
from .repository import ProductRepository


def main():
    try:
        with get_connection() as connection:
            with connection.cursor() as cursor:
                repository = ProductRepository(cursor)
                InventoryCLI(repository).run()
    except (Error, ValueError) as error:
        print("Check your MySQL settings and database setup.", error)


if __name__ == "__main__":
    main()
