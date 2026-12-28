# Five-minute demonstration

Start with a fresh demo database, or use the read-only demo for the first two checks.

| Check | Expected result |
|---|---|
| Ask “How many mice are available and what is the warranty?” | 20 and the text from warranty.txt |
| Ask “What is the supplier address?” | No matching information |
| List products in the full app | Five rows on a freshly seeded database |
| Calculate total inventory value | 244,436.00 on untouched demo data |
| Create a test item called Blue Speaker at 200 with stock 4 | A new ID appears |
| Ask “Blue Speaker stock?” | 4 units |
| Edit that test item to 3 units and ask again | 3 units |
| Delete only the test item and ask again | Prompt for an exact product name |

If you use an existing catalogue, prices, IDs and quantities will differ.
