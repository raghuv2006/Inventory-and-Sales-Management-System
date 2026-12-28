# Code guide

| File | Responsibility |
|---|---|
| [demo.py](../app/demo.py) | Run a single support question using two sample Python objects |
| [main.py](../app/main.py) | Open the full app and close the database connection on exit |
| [db.py](../app/db.py) | Read connection settings and prompt for the password |
| [cli.py](../app/cli.py) | Run the menu and collect input |
| [models.py](../app/models.py) | Store ID, name, category, price and stock in a Product object |
| [validators.py](../app/validators.py) | Reject empty names, invalid prices and negative quantities |
| [repository.py](../app/repository.py) | Run SQL and turn rows into Product objects |
| [assistant.py](../app/assistant.py) | Match products and topics, read policy files and prepare an optional prompt |

In the full app, the assistant gets a fresh product list from the menu. It receives no database cursor. A prompt only contains the question and retrieved information. The application itself sends no model requests.
