# Five-minute checkout demo

Use a fresh local database with the [sample products](../database/seed.sql). These steps save real changes in the connected database. Use a test catalogue for practice.

1. Choose **1** and find the ID of Wireless Mouse. It should have 20 units at ₹799. Use that ID throughout.
2. Choose **7**, enter the ID and sell **5**. The receipt shows a total of **3,995.00** and **15** remaining.
3. Choose **7** again and try selling **16**. You should see “Insufficient stock. Only 15 available.” Choose **8** and verify that only the first sale appears.
4. Sell **7** more. The balance falls to **8** and the low-stock warning appears. Choose **11** to find the mouse in the list.
5. Choose **10** and receive **12** more. The balance returns to **20** and the mouse leaves the low-stock list.
6. Choose **8** to see the date on the receipts. Choose **9** and enter that date as YYYY-MM-DD. If both sales were on that date, the mouse row shows **2 sales**, **12 units** and **9,588.00** revenue.

## One more check

Choose **4** and change the mouse price to ₹899, keeping its name and category. Choose **8** again. Each old receipt still shows ₹799 because the sale stores its own unit price.

See [how checkout works](architecture.md) for the code behind these steps.
