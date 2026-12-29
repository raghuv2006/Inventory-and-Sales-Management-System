# Shop inventory and sales

A shopkeeper needs two answers at closing time. How many units are still on the shelf? How much did today's sales bring in? Keeping only the current stock loses the history needed to answer the second question.

The application keeps one row per product and adds a separate row for each sale. This makes it possible to count units sold even after restocking, and to reproduce past receipts even when a price changes.

## Example day

| Action | Units on hand | Revenue so far |
| --- | ---: | ---: |
| Start with 20 mice at ₹799 | 20 | ₹0 |
| Sell five | 15 | ₹3,995 |
| Try to sell 16 | 15 | ₹3,995 |
| Sell seven | 8 | ₹9,588 |
| Receive 12 new units | 20 | ₹9,588 |

The starting and ending stock counts are identical. The sales table still shows that 12 mice were sold. The low-stock warning appears after the second successful sale.

## Decisions

- Python handles input, validation and the checkout steps. MySQL stores rows, locks stock during checkout and calculates report totals.
- The stored unit price preserves the value of an earlier sale. The current product price determines the value of stock on hand.
- A receipt covers one product. A multi-product bill would need a bill header and separate line items.
- A restock increases the on-hand count. Tracking deliveries by supplier would require a separate stock movement history.

[Run this example](docs/demo.md) · [Read the sales code](app/sales.py)
