# Database design

[database/schema.sql](../database/schema.sql) defines two InnoDB tables. One product can have many sales. Each sale references one product.

| Table | Key | Other fields |
| --- | --- | --- |
| products | id (primary key) | name, category, price, stock, created_at, updated_at |
| sales | id (primary key), product_id (foreign key) | product_name, quantity, unit_price, sold_at |

A primary key uniquely identifies a row. The foreign key prevents a sale from pointing to a missing product. MySQL also blocks deleting a referenced product. A sale keeps its own copy of the product name and unit price, so editing the catalogue preserves the original receipt.

Prices use `DECIMAL(10,2)` in MySQL and `Decimal` in Python. The line total is computed as quantity times unit price. Checks require nonnegative stock and prices, and a strictly positive sale quantity.

## Try a daily report

Run this in MySQL after making a sale in the app.

```sql
USE inventario_portafolio;
SELECT p.id, p.name, COUNT(*) AS sales_count,
       SUM(s.quantity) AS units_sold,
       SUM(s.quantity * s.unit_price) AS revenue
FROM sales AS s
JOIN products AS p ON p.id = s.product_id
WHERE s.sold_at >= CURRENT_DATE
  AND s.sold_at < CURRENT_DATE + INTERVAL 1 DAY
GROUP BY p.id, p.name
ORDER BY units_sold DESC, p.id;
```

The report displays current product names and uses historical sale prices. Two different products with the same name remain separate because their IDs differ. The range starts at midnight and excludes the next midnight in the MySQL session's time zone. An index on `(sold_at, id)` supports date ranges and recent-sale ordering.

## Permissions

Use a setup account to create the schema. The running app needs SELECT, INSERT, UPDATE and DELETE on products, plus SELECT and INSERT on sales. The optional database tests use a separate local test account with additional permissions described in [CONTRIBUTING.md](../CONTRIBUTING.md).
