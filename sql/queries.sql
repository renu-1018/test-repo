
-- 1. Count total records
SELECT COUNT(*) AS total_records
FROM sales;

-- 2. Calculate total quantity
SELECT SUM(qty) AS total_quantity
FROM sales;

-- 3. Calculate gross sales
SELECT SUM(qty * unit_price_inr) AS gross_sales
FROM sales;

-- 4. Calculate total discount
SELECT SUM(discount_inr) AS total_discount
FROM sales;

-- 5. Product-wise sales analysis

SELECT
    sku,
    SUM(qty) AS total_quantity,
    SUM(qty * unit_price_inr) AS total_revenue
FROM sales
GROUP BY sku
ORDER BY total_revenue DESC
LIMIT 10;

-- 6. City-wise sales analysis

SELECT
    city,
    COUNT(*) AS total_orders,
    SUM(qty) AS total_quantity,
    SUM(qty * unit_price_inr) AS total_revenue
FROM sales
GROUP BY city
ORDER BY total_revenue DESC;

-- 7. Payment mode analysis

SELECT
    pay_mode,
    COUNT(*) AS total_transactions,
    SUM(qty) AS total_quantity,
    SUM(qty * unit_price_inr) AS total_revenue
FROM sales
GROUP BY pay_mode
ORDER BY total_transactions DESC;

-- 8. Discount analysis

SELECT
    city,
    SUM(discount_inr) AS total_discount,
    SUM(qty * unit_price_inr) AS gross_revenue,
    SUM(qty * unit_price_inr) - SUM(discount_inr) AS net_revenue
FROM sales
GROUP BY city
ORDER BY total_discount DESC;
SELECT
    pay_mode,
    COUNT(*) AS total_orders,
    SUM(qty * unit_price_inr - discount_inr) AS net_revenue
FROM sales
GROUP BY pay_mode
ORDER BY net_revenue DESC;