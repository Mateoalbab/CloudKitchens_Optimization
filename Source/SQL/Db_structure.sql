-- Script: db_structure.sql
-- Location: Source/SQL/

-- Drop table if it already exists to avoid errors on re-execution
DROP TABLE IF EXISTS orders_metrics;

-- Create the master table structure for PostgreSQL
CREATE TABLE orders_metrics (
    order_id VARCHAR(50) PRIMARY KEY,
    brand_name VARCHAR(100),
    kitchen_id VARCHAR(50),
    channel VARCHAR(50),
    created_at TIMESTAMP,
    ready_at TIMESTAMP,
    picked_up_at TIMESTAMP,
    total_value DECIMAL(12, 2),
    prep_time_mins FLOAT,
    handover_wait_mins FLOAT,
    total_cycle_time_mins FLOAT
);