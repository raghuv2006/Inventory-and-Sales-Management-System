# Database Design

| Column | Type | Rules |
|---|---|---|
| id | INT | PK, auto increment |
| name | VARCHAR(120) | required |
| category | VARCHAR(80) | required |
| price | DECIMAL(10,2) | >= 0 |
| stock | INT | >= 0 |
| created_at | TIMESTAMP | automatic |
| updated_at | TIMESTAMP | automatic update |

Inventory value = `SUM(price * stock)`.
