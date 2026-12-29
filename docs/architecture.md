# How checkout works

[main.py](../app/main.py) opens a MySQL connection and passes two repositories to the [terminal menu](../app/cli.py). A repository is a class that keeps related database operations together.

| Module | Responsibility |
| --- | --- |
| [models.py](../app/models.py) | Represent a product in Python |
| [validators.py](../app/validators.py) | Check names, categories, prices, stock and quantities |
| [repository.py](../app/repository.py) | Create, search, edit, delete and restock products |
| [sales.py](../app/sales.py) | Record a sale, read recent receipts and calculate daily totals |
| [db.py](../app/db.py) | Read connection settings and open MySQL |

## Follow option 7

1. The cashier enters a product ID and quantity. The program rejects zero, negative or fractional quantities.
2. `record_sale` starts a transaction. `SELECT ... FOR UPDATE` reads and locks the product row.
3. If the ID is missing or stock is insufficient, the program rolls back and reports the reason.
4. The program subtracts the quantity and inserts the sale with the product name and price it just read.
5. A successful `COMMIT` saves both changes. If the insert fails, `ROLLBACK` restores the previous stock.
6. The menu prints the receipt number, total and remaining stock. Below ten units it also shows a warning.

## Two cashiers, one unit

If cashier A holds the lock, cashier B's locking read waits. After A commits, B reads zero units and cannot sell the same item. If A rolls back, B can buy the remaining unit. The program asks for all input before taking the lock.

Ordinary edits and restocks each use a single statement with autocommit. Editing product details never writes the stock column. Restocking adds the delivery quantity directly to the current database value.

[MySQL tests](../tests/test_mysql.py) exercise the last-unit race, rollbacks, receipt history and the date boundaries used in reporting.
