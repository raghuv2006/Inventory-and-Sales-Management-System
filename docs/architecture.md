# Architecture

```text
CLI
 |
v
Validation
 |
v
ProductRepository
 |
v
Database Connection
 |
v
MySQL
```

The separation allows the user interface to be replaced later by Tkinter, FastAPI or another frontend without rewriting the database model.
