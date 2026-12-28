# AI-Powered Inventory and Product Support Assistant

A Python terminal app for a small electronics shop. Manage products in MySQL and answer questions about stock, prices and four sample store policies.

**How AI fits in** — Python finds the facts and shows their sources. If you want a customer-friendly reply, the app prepares a prompt for you to paste into ChatGPT. This is a manual retrieval-augmented generation (RAG) workflow. No model runs inside the app. Nothing is sent automatically.

## Try it in one minute

Download and extract this repository. Open a terminal in the folder containing `app` and `database`. Use Python 3.11 or newer.

```bash
python -m app.demo
```

On Windows you can also use `py -m app.demo`. This read-only demo uses two sample products and needs no database, package installation or API key.

> How many wireless mice are in stock and what is the warranty?

```text
[Demo] Wireless Mouse stock = 20 units.
[warranty.txt] All five demo products have a 12-month warranty from purchase for manufacturing defects. Accidental damage is excluded.
```

Press Enter to finish or type `y` to see the optional prompt. Use fictional data when copying a prompt into an external service. Check any generated wording against the displayed sources.

## Run the full application

1. Install the single Python dependency with `python -m pip install -r requirements.txt`.
2. In MySQL Workbench, connect to your local MySQL 8 server. Open and run [schema.sql](database/schema.sql), then [seed.sql](database/seed.sql). This creates the database `inventario_portafolio`. The sample script inserts five products only if the table is empty.
3. From the project folder, run `python -m app.main`. Enter the MySQL password at the terminal prompt. The default connection is local, on port 3306, with username `root`. For a different user or server, set the variables shown in [.env.example](.env.example) in your terminal or IDE. Existing users should move settings from any local .env file into their environment. The app no longer loads that file.
4. Select **1** to check the catalogue, then **7** to ask a question. After any stock change use **7** again for a fresh read.

| Option | What happens |
|---|---|
| 1 or 2 | List all products or search by part of the stored name |
| 3 or 4 | Add a product or edit it by ID |
| 5 | Delete a product by ID after typing YES |
| 6 | Sum unit price times quantity across the catalogue |
| 7 | Look up stock, price or policy information without changing data |
| 0 | Close the application |

## Questions to try

- What is the price of the 1TB SSD?
- How many keyboards are available and can I return one?
- When will I get my money back?
- Who is the supplier?

Use one product per question and its full name for newly added products. The five sample products also have short English aliases. For example, “mice” matches “Wireless Mouse” and the original “Mouse inalámbrico”.

## Scope

The assistant checks keywords against a small catalogue and local text files. It can miss unfamiliar phrasing and may answer only the recognised part of a question. Store policies and prices are fictional. There is no order processing or sales history. The original repository URL is retained for existing links.

## Verify and explore

Run `python -m unittest discover -s tests -v` for the offline checks. See the [walkthrough](PROJECT_OVERVIEW.md), [code guide](docs/architecture.md), [database notes](docs/database-design.md) and [manual checks](docs/screenshots.md).

## Credits

The inventory foundation comes from [Duván’s Python and MySQL inventory project](https://github.com/duvanc15/python-mysql-inventory-management-system/tree/87d48bdd099ca18c7c11e88df4421590a8ef520a) under the [MIT License](LICENSE). This version adds product and policy lookup, a manual AI prompt, an offline demo and an English terminal interface.
