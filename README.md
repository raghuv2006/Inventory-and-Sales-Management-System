# Inventory and Sales Management System

A Python and MySQL terminal application for a small shop. A cashier can record sales and check stock. A shop owner can see what sold on a given day, how much revenue it earned and what needs restocking.

**Example** — A shop has 20 wireless mice at ₹799 each. Selling five records ₹3,995 in revenue and leaves 15 in stock. A request for another 16 is rejected. The first sale and its original price stay on record.

```text
INVENTORY AND SALES
 1. List products     2. Search products   3. Add product
 4. Edit details      5. Delete product    6. Inventory value
 7. Record sale       8. Recent sales      9. Daily sales report
10. Restock          11. Stock below 10    0. Exit
```

## Run locally

Use Python 3.10+ and MySQL 8.0.16+ with InnoDB. Run these commands from the project root.

1. Install the database connector.

   ```sh
   python -m pip install -r requirements.txt
   ```

2. Start the MySQL client with a setup account, for example `mysql -u root -p`. Run the following inside MySQL.

   ```sql
   SOURCE database/schema.sql;
   SOURCE database/seed.sql;
   EXIT;
   ```

   **Upgrading an existing installation?** Run only `SOURCE database/schema.sql;` to add the sales table. It leaves the existing products in place. The optional seed file loads five sample products only when the catalogue is empty.

3. Start the application.

   ```sh
   python -m app.main
   ```

   The default connection is `root@localhost:3306` with database `inventario_portafolio`. The program prompts for a password unless `DB_PASSWORD` is set. See [.env.example](.env.example) for settings to export in your shell or IDE. The program does not load a file automatically. For routine use, choose an account with only the table permissions in the [database notes](docs/database-design.md).

4. Try the [five-minute checkout demo](docs/demo.md).

## How it works

- **Checkout** locks one product row, checks the quantity, deducts stock and saves the sale in one transaction. A failed insert rolls back the deduction.
- **Stock control** separates restocking from price and name changes. The low-stock list includes products with 0–9 units.
- **History** shows the latest 20 sales with the names and prices used at checkout. A foreign key protects products referenced by sales.
- **Reporting** groups a selected day's sales by product, ranks them by units sold and totals revenue. Inventory value uses today's selling prices.

## Tests

```sh
python -m unittest discover -s tests -v
```

By default, 14 tests run and 7 MySQL tests are skipped. For all 21 tests, follow the [integration test instructions](CONTRIBUTING.md). These include a simulated write failure and two connections competing for the last unit.

## Design and scope

See the [project overview](PROJECT_OVERVIEW.md), [checkout walkthrough](docs/architecture.md) and [schema and report examples](docs/database-design.md).

Each sale covers one product and a positive number of units. The program does not handle shopping carts, returns, taxes, payments or staff accounts. Revenue is the sum of sale amounts. Profit would also require product costs.

## Project history

The [original inventory code](https://github.com/raghuv2006/Inventory-and-Sales-Management-System/commit/eab4fba4d9b2a1294a9de6f3060f5bdeb0f406bd) was imported under the [MIT License](LICENSE). This version adds a terminal checkout, stock controls, sales reports and database tests.
