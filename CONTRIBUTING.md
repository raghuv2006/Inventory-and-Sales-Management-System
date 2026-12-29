# Development and testing

Install the dependency with `python -m pip install -r requirements.txt`. From the repository root, run the unit tests with the following command.

```sh
python -m unittest discover -s tests -v
```

## Run the MySQL tests

Use a local, disposable MySQL server. The test account must be able to create and drop a temporary database, create tables and triggers, and read and write test rows. Keep these privileges separate from the normal application account.

Set `DB_HOST`, `DB_PORT`, `DB_USER` and `DB_PASSWORD` in your terminal or IDE. Leave credentials out of source control. The suite creates a randomly named `inventory_test_...` database, ignores `DB_NAME`, and drops only the database it created.

On Linux or macOS run

```sh
RUN_MYSQL_TESTS=1 python -m unittest discover -s tests -v
```

On Windows PowerShell run

```powershell
$env:RUN_MYSQL_TESTS = "1"
python -m unittest discover -s tests -v
Remove-Item Env:RUN_MYSQL_TESTS
```

Before submitting a change, check the [manual demo](docs/demo.md). Keep SQL parameters separate from query text and add a regression test for any change that affects stock or revenue.
