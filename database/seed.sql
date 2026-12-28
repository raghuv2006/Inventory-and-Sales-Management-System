USE inventario_portafolio;

-- Fictional demo prices. Only seed an empty catalogue.
INSERT INTO products (name, category, price, stock)
SELECT demo.name, demo.category, demo.price, demo.stock
FROM (
    SELECT 'Wireless Mouse' AS name, 'Accessories' AS category, 799.00 AS price, 20 AS stock
    UNION ALL SELECT 'Mechanical Keyboard', 'Accessories', 2499.00, 12
    UNION ALL SELECT '24-inch Monitor', 'Displays', 12999.00, 7
    UNION ALL SELECT '16GB RAM', 'Memory', 3499.00, 15
    UNION ALL SELECT '1TB SSD', 'Storage', 5499.00, 10
) AS demo
WHERE NOT EXISTS (SELECT 1 FROM products);
