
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

-- 9. Category-wise net revenue using JOIN
SELECT
    p.category,
    SUM(s.qty * s.unit_price_inr - s.discount_inr) AS net_revenue_inr
FROM sales s
JOIN products p ON s.sku = p.sku
WHERE p.active = 1
GROUP BY p.category
ORDER BY net_revenue_inr DESC;

-- 10. GROUP BY with HAVING
SELECT
    pay_mode,
    COUNT(*) AS total_transactions,
    SUM(qty * unit_price_inr - discount_inr) AS net_revenue_inr
FROM sales
GROUP BY pay_mode
HAVING COUNT(*) > 5000
ORDER BY net_revenue_inr DESC;

-- 11.  -- 11. Source-wise performance summary using CTE
WITH source_summary AS (
    SELECT
        source,
        COUNT(*) AS kept_rows,
        SUM(qty * unit_price_inr) AS gross_revenue_inr,
        SUM(discount_inr) AS total_discount_inr,
        SUM(qty * unit_price_inr - discount_inr) AS net_revenue_inr,
        COUNT(DISTINCT order_id) AS total_orders,
        COUNT(DISTINCT week) AS active_weeks
    FROM sales
    GROUP BY source
)
SELECT
    source,
    kept_rows,
    net_revenue_inr,
    total_orders,
    ROUND(
        100.0 * total_discount_inr / gross_revenue_inr, 1
    ) AS discount_rate_pct,
    ROUND(1.0 * net_revenue_inr / total_orders) AS net_per_order_inr,
    active_weeks,
    ROUND(1.0 * net_revenue_inr / active_weeks) AS net_per_active_week_inr
FROM source_summary
ORDER BY net_revenue_inr DESC;
-- 12. JOIN row multiplication check
SELECT
    (SELECT COUNT(*) FROM sales) AS kept_rows,
    (SELECT COUNT(*)
     FROM sales s
     JOIN products p ON s.sku = p.sku
     WHERE p.active = 1) AS joined_active_only,
    (SELECT COUNT(*)
     FROM sales s
     JOIN products p ON s.sku = p.sku) AS joined_all_products;
