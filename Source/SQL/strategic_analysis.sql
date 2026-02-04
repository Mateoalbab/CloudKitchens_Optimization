-- Script: strategic_analysis.sql
-- Location: Source/SQL/
-- Note: To view each KPI individually in DBeaver, highlight the specific block of code and press Ctrl + Enter.

-- KPI 1: Efficiency by Kitchen (Identifying logistical bottlenecks)
-- Analyzes kitchen prep speed vs courier pickup wait time
SELECT 
    kitchen_id,
    COUNT(order_id) as total_orders,
    ROUND(AVG(prep_time_mins)::numeric, 2) as avg_prep_time,
    ROUND(AVG(handover_wait_mins)::numeric, 2) as avg_driver_wait
FROM orders_metrics
GROUP BY kitchen_id
ORDER BY avg_driver_wait DESC;

-- KPI 2: Top 5 Brands with the highest preparation delays
-- Identifies complex menus or operational inefficiencies by brand
SELECT 
    brand_name,
    COUNT(order_id) as orders,
    ROUND(AVG(prep_time_mins)::numeric, 2) as avg_prep_mins
FROM orders_metrics
GROUP BY brand_name
HAVING COUNT(order_id) > 100
ORDER BY avg_prep_mins DESC
LIMIT 5;

-- KPI 3: Critical Time Slot Analysis
-- Detects specific hours where the handover process experiences peak delays
SELECT 
    EXTRACT(HOUR FROM created_at) as hour_of_day,
    COUNT(order_id) as volume,
    ROUND(AVG(handover_wait_mins)::numeric, 2) as avg_wait
FROM orders_metrics
GROUP BY hour_of_day
ORDER BY avg_wait DESC
LIMIT 10;