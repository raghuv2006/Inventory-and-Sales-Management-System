# Python MySQL Inventory Management System

A portfolio-ready inventory management application built with **Python 3.11+** and **MySQL 8+**. It demonstrates CRUD, relational database design, parameterized SQL, validation, environment-based configuration, modular architecture and automated tests.

> Educational portfolio project. It is not a production system without authentication, authorization, auditing, backups and deployment hardening.

## Features

- Create, list, search, update and delete products.
- Calculate total inventory value.
- Validate product name, category, price and stock.
- Use parameterized SQL queries.
- Keep credentials in `.env`, excluded from Git.
- Include schema and sample data.
- Include tests for validation and domain logic.

## Tech Stack

- Python 3.11+
- MySQL 8+
- mysql-connector-python
- python-dotenv
- pytest
- SQL / relational modeling
- Object-Oriented Programming

## Architecture

```text
User
  |
  v
CLI -> Validation -> ProductRepository -> DatabaseConnection -> MySQL
```

### Main modules

| Module | Responsibility |
|---|---|
| `app/main.py` | Application entry point |
| `app/cli.py` | Terminal menu and input/output |
| `app/models.py` | Product domain model |
| `app/validators.py` | Business-rule validation |
| `app/repository.py` | SQL and CRUD operations |
| `app/db.py` | MySQL connection |
| `database/schema.sql` | Database/table definition |
| `database/seed.sql` | Sample records |

## Structure

```text
python-mysql-inventory-management-system/
├── app/
│   ├── __init__.py
│   ├── cli.py
│   ├── db.py
│   ├── main.py
│   ├── models.py
│   ├── repository.py
│   └── validators.py
├── database/
│   ├── schema.sql
│   └── seed.sql
├── docs/
│   ├── architecture.md
│   ├── database-design.md
│   └── screenshots.md
├── tests/
│   ├── test_repository_helpers.py
│   └── test_validators.py
├── .env.example
├── .gitignore
├── CONTRIBUTING.md
├── LICENSE
├── PROJECT_OVERVIEW.md
├── README.md
└── requirements.txt
```

## Setup

### 1. Clone

```bash
git clone https://github.com/TU-USUARIO/python-mysql-inventory-management-system.git
cd python-mysql-inventory-management-system
```

### 2. Virtual environment

Windows:

```bash
python -m venv .venv
.venv\Scripts\activate
```

macOS/Linux:

```bash
python3 -m venv .venv
source .venv/bin/activate
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Create the database

Run `database/schema.sql` in MySQL, then `database/seed.sql`.

### 5. Configure `.env`

Copy `.env.example` to `.env` and set your local MySQL credentials. Never commit the real `.env`.

### 6. Run

```bash
python -m app.main
```

Example menu:

```text
========================================
 INVENTORY MANAGEMENT SYSTEM
========================================
1. Listar productos
2. Buscar productos
3. Crear producto
4. Actualizar producto
5. Eliminar producto
6. Valor total del inventario
0. Salir
```

## Testing

```bash
pytest
```

## Database model

```text
products
----------------------------------
id           PK
name
category
price
stock
created_at
updated_at
```

Inventory value is calculated as `SUM(price * stock)`.

## Security notes

- Parameterized SQL avoids string interpolation in queries.
- Secrets are loaded from environment variables.
- `.env` is ignored by Git.
- Database resources are closed after operations.

For production, add authentication, roles, migrations, auditing, backups, structured logging and secret management.

## Future improvements

- Tkinter or web interface
- Supplier and purchase-order modules
- Stock movement history
- User authentication and roles
- FastAPI REST API
- Docker Compose
- GitHub Actions CI
- Charts and reports

## Portfolio value

This project demonstrates practical work with Python, SQL, MySQL integration, CRUD, validation, modular architecture, testing and Git/GitHub project organization.

## Author

**Duván** — Student / Junior Software Development Candidate

## License

MIT
